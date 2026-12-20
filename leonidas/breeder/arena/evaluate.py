"""Evaluate one candidate in the arena.

    /home/user/s3dvenv/bin/python evaluate.py CANDIDATE.py [--quick] [--seeds 3] [--commands 20]
        [--balls 60] [--modes closed,open] [--no-fill] [--out DIR] [--video] [--jobs 4]

Writes OUT/metrics.json (summary + per-seed runs + failure traces), OUT/machine.json, OUT/model_seed*.xml,
OUT/rec_closed_seed0.npz (poses for render.py) and, with --video, OUT/run.mp4 + OUT/still.png.
"""
import argparse
import json
import math
import multiprocessing as mp
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import legality  # noqa: E402
import loader  # noqa: E402
import sim  # noqa: E402


def _job(args):
    machine_path, cfg, mode, seed, record, outdir = args
    machine = json.load(open(machine_path))
    t0 = time.time()
    try:
        if mode == "fill":
            cap = sim.capacity_from_volume(machine, cfg)
            n = int(min(cfg["fill_max_balls"], math.ceil(1.25 * cap["estimate"]) + 10))
            ep = sim.Episode(machine, cfg, seed=seed, mode="fill", randomize=False, n_balls=n)
            res = ep.fill_test()
        else:
            ep = sim.Episode(machine, cfg, seed=seed, mode=mode, record=record)
            res = ep.run_commands()
            with open(os.path.join(outdir, f"model_{mode}_seed{seed}.xml"), "w") as f:
                f.write(ep.xml)
            if record:
                rp = os.path.join(outdir, f"rec_{mode}_seed{seed}.npz")
                np.savez_compressed(rp, t=np.array([f[0] for f in ep.frames]),
                                    qpos=np.array([f[1] for f in ep.frames]),
                                    overlay=np.array([json.dumps(f[2]) for f in ep.frames]),
                                    xml=np.array(ep.xml), state=ep.state)
                res["recording"] = rp
        res["ok"] = True
    except Exception as e:
        import traceback
        res = {"ok": False, "mode": mode, "seed": seed, "error": repr(e), "traceback": traceback.format_exc()[-2000:]}
    res["job_wall_seconds"] = round(time.time() - t0, 2)
    return res


KEYS_HI = ["exactly_one_rate"]                       # higher is better
KEYS_LO = ["zero_rate", "double_rate", "jams", "commands_with_jam", "mean_seconds_per_dispense",
           "balls_lost", "max_penetration_mm", "penetration_fail_ticks", "leaked_before_start"]


def aggregate(runs):
    out = {}
    for k in KEYS_HI + KEYS_LO + ["balls_remaining", "balls_dispensed"]:
        vals = [r[k] for r in runs if r.get(k) is not None]
        if not vals:
            out[k] = {"mean": None, "worst": None}
            continue
        worst = min(vals) if k in KEYS_HI else (max(vals) if k in KEYS_LO else None)
        out[k] = {"mean": round(float(np.mean(vals)), 4), "worst": worst, "per_seed": vals}
    out["physics_failure_any"] = any(r["physics_failure"] for r in runs)
    out["seeds"] = [r["seed"] for r in runs]
    return out


def fitness(summary):
    """Suggested scalar (the breeder may define its own): see README."""
    c = summary.get("closed")
    if not c:
        return None
    rel = 0.5 * (c["exactly_one_rate"]["mean"] + c["exactly_one_rate"]["worst"])
    K = summary["commands"]
    jam_pc = (c["jams"]["mean"] or 0) / K
    lost_frac = (c["balls_lost"]["mean"] or 0) / summary["balls"]
    phys = 1.0 if c["physics_failure_any"] else 0.0
    return round(rel - 0.1 * min(1.0, jam_pc) - 0.2 * phys - 0.2 * lost_frac, 4)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate")
    ap.add_argument("--quick", action="store_true", help="1 seed, 8 commands, closed loop + fill")
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--commands", type=int, default=20)
    ap.add_argument("--balls", type=int, default=60)
    ap.add_argument("--modes", default="closed,open")
    ap.add_argument("--no-fill", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=180, help="build timeout, s")
    a = ap.parse_args(argv)
    t0 = time.time()
    if a.quick:
        a.seeds, a.commands, a.modes = 1, 8, "closed"
    stem = os.path.splitext(os.path.basename(a.candidate))[0]
    out = os.path.abspath(a.out or os.path.join(HERE, "runs", stem + ("_quick" if a.quick else "")))
    os.makedirs(out, exist_ok=True)
    result = {"candidate": os.path.abspath(a.candidate), "arena_version": "leonidas-arena-0.1",
              "started": time.strftime("%Y-%m-%dT%H:%M:%S"), "quick": a.quick}
    try:
        machine = loader.load(a.candidate, out, timeout=a.timeout)
    except loader.LoadError as e:
        result.update({"ok": False, "stage": "load", "error": str(e)})
        json.dump(result, open(os.path.join(out, "metrics.json"), "w"), indent=1)
        print(json.dumps(result, indent=1))
        return result
    cfg = sim.load_cfg({"commands": a.commands, "n_balls": a.balls})
    result["config"] = {k: v for k, v in cfg.items()}
    result["META"] = machine["META"]
    result["load"] = {"stats": machine["stats"], "timing": machine["timing"], "build": machine["build"],
                      "markers_mm": {k: (np.array(v) * 1000).round(2).tolist() for k, v in machine["markers"].items()},
                      "aabb_mm": (np.array(machine["aabb"]) * 1000).round(2).tolist(), "log": machine["log"][:50],
                      "links": {n: {"parts": len(L["parts"]), "mass_g": round(L["mass_kg"] * 1000, 2)}
                                for n, L in machine["links"].items()}}
    result["legality"] = legality.score(machine)
    mpath = os.path.join(out, "machine.json")
    modes = [m for m in a.modes.split(",") if m]
    jobs = []
    for mode in modes:
        for s in range(a.seeds):
            jobs.append((mpath, cfg, mode, s, mode == "closed" and s == 0, out))
    if not a.no_fill:
        jobs.insert(0, (mpath, cfg, "fill", 0, False, out))
    t_sim = time.time()
    with mp.get_context("fork").Pool(min(a.jobs, len(jobs))) as pool:
        res = pool.map(_job, jobs, chunksize=1)
    sim_wall = time.time() - t_sim
    runs = [r for r in res if r.get("ok") and r.get("mode") in ("closed", "open")]
    errs = [r for r in res if not r.get("ok")]
    fill = [r for r in res if r.get("ok") and "poured" in r]
    summary = {"commands": a.commands, "balls": a.balls, "seeds": a.seeds}
    for mode in modes:
        rr = [r for r in runs if r["mode"] == mode]
        if rr:
            summary[mode] = aggregate(rr)
    summary["capacity"] = {"from_volume": sim.capacity_from_volume(machine, cfg),
                           "fill_test": fill[0] if fill else None,
                           "claim": machine["META"].get("hopper_capacity_claim")}
    summary["parts_count"] = machine["stats"]["parts"]
    summary["legality"] = result["legality"]["legality"]
    summary["fitness"] = fitness(summary)
    result["summary"] = summary
    result["runs"] = runs
    result["errors"] = errs
    result["ok"] = not errs
    result["seconds_per_eval"] = round(time.time() - t0, 2)
    result["sim_wall_seconds"] = round(sim_wall, 2)
    result["jobs"] = len(jobs)
    with open(os.path.join(out, "metrics.json"), "w") as f:
        json.dump(result, f, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    if a.video:
        import subprocess
        rec = os.path.join(out, "rec_closed_seed0.npz")
        if os.path.exists(rec):
            subprocess.run([sys.executable, os.path.join(HERE, "render.py"), rec, os.path.join(out, "run.mp4"),
                            "--still", os.path.join(out, "still.png")], check=False)
    short = {"ok": result["ok"], "seconds_per_eval": result["seconds_per_eval"], "fitness": summary["fitness"],
             "legality": summary["legality"], "parts": summary["parts_count"]}
    for mode in modes:
        if mode in summary:
            s = summary[mode]
            short[mode] = {k: (s[k]["mean"], s[k]["worst"]) for k in
                           ("exactly_one_rate", "zero_rate", "double_rate", "jams", "mean_seconds_per_dispense",
                            "balls_lost", "max_penetration_mm")}
            short[mode]["physics_failure_any"] = s["physics_failure_any"]
    short["capacity"] = {"volume_estimate": summary["capacity"]["from_volume"]["estimate"],
                         "fill_test": summary["capacity"]["fill_test"]["held_level_full"] if fill else None}
    short["out"] = out
    if errs:
        short["errors"] = [e["error"] for e in errs]
    print(json.dumps(short, indent=1))
    return result


if __name__ == "__main__":
    main()
