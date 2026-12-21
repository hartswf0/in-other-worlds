"""Arena v2: evaluate one candidate against FITNESS.md (staged S1/S2/S3, gates G1-G10, rank key).

    PY=/home/user/s3dvenv/bin/python
    $PY evaluate_v2.py CANDIDATE.py                      # --auto: S1, then S2 (+G9) if S1 passes, then S3 if S2 passes
    $PY evaluate_v2.py CANDIDATE.py --stages S1,S2 --force --g9     # run the listed stages whatever happens
    $PY evaluate_v2.py CANDIDATE.py --stages S2 --payloads P2,P4    # G10 payload classes at S2
    $PY evaluate_v2.py CANDIDATE.py --upto S1            # screen only (what a breeder runs on every phenotype)
    $PY contract.py runs/<stem>_v2/report.json           # re-print the verdict
    $PY contract.py rank runs/*_v2/report.json           # rank many candidates + Pareto front

Writes OUT/report.json (static checks, fill test, per-stage per-seed metrics, verdict with per-gate status
and the rank key), OUT/traces/<stage>_<ctrl>_<payload>_seed<k>.json (failure traces) and, with --clips,
OUT/clips/*.npz (2 s before a failure; render with render.py).
v1 (evaluate.py) is untouched.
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
import contract  # noqa: E402
import g8  # noqa: E402
import legality  # noqa: E402
import loader  # noqa: E402
import selfcontained  # noqa: E402
import sim  # noqa: E402
import sim2  # noqa: E402

SEED_BASE = {"S1": 0, "S2": 100, "S3": 200}


def _job(args):
    (mpath, cfg, stage, kind, seed, n_balls, n_cmds, cap, ctrl, payload, clips, outdir) = args
    machine = json.load(open(mpath))
    t0 = time.time()
    try:
        if kind == "fill":
            ep = sim.Episode(machine, cfg, seed=seed, mode="fill", randomize=False, n_balls=n_balls)
            res = ep.fill_test()
        else:
            ep = sim2.Episode2(machine, cfg, seed=seed, n_balls=n_balls, kind=kind, clips=clips, ctrl=ctrl, payload=payload)
            res = ep.run(n_commands=n_cmds, cap=cap)
            tag = f"{stage}_{ctrl}_{payload}_seed{seed}"
            fails = res.pop("failures")
            os.makedirs(os.path.join(outdir, "traces"), exist_ok=True)
            tp = os.path.join(outdir, "traces", tag + ".json")
            for k, buf in enumerate(ep.clip_saves):
                os.makedirs(os.path.join(outdir, "clips"), exist_ok=True)
                cp = os.path.join(outdir, "clips", f"{tag}_fail{k}.npz")
                np.savez_compressed(cp, t=np.array([f[0] for f in buf]), qpos=np.array([f[1] for f in buf]),
                                    overlay=np.array([json.dumps(f[2]) for f in buf]), xml=np.array(ep.xml),
                                    state=buf[-1][3] if buf else ep.state)
            json.dump({"run": tag, "n": len(fails), "failures": fails}, open(tp, "w"), indent=1,
                      default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
            res["traces_file"] = os.path.relpath(tp, outdir)
            res["n_failure_traces"] = len(fails)
            res["failure_kinds"] = {k: sum(1 for f in fails if f["kind"] == k) for k in sorted({f["kind"] for f in fails})}
            res["stage"] = stage
        res["ok"] = True
    except Exception as e:
        import traceback
        res = {"ok": False, "stage": stage, "kind": kind, "seed": seed, "ctrl": ctrl, "payload": payload,
               "error": repr(e), "traceback": traceback.format_exc()[-2500:]}
    res["job_wall_seconds"] = round(time.time() - t0, 2)
    return res


def static_checks(machine, candidate, outdir):
    L = legality.score(machine)
    META = machine.get("META", {})
    declared = set()
    for p in META.get("parts", []) or []:
        if isinstance(p, dict):
            declared.add(str(p.get("ldraw_id", p.get("name", ""))))
        else:
            declared.add(str(p))
    declared |= set(map(str, META.get("custom_parts", []) or []))
    custom = [p["name"] for Lk in machine["links"].values() for p in Lk["parts"] if not p.get("ldraw_id")]
    undeclared = [c for c in custom if c not in declared]
    ctl = g8.find_control(candidate, META)
    t0 = time.time()
    ix = g8.index_kwargs(META)   # META['index'] (2026-12-21): 'rotary' (default) -> {} = unchanged
    if g8.is_dc(META):   # motor without rotation sensor (21980): DCMotor mock, one ball per open_loop_s pulse
        g8res = g8.run(ctl, deg_per_ball=g8.deg_per_ball(META), workdir=os.path.join(outdir, "g8"), **g8.dc_kwargs(META), **ix)
    else:
        g8res = g8.run(ctl, deg_per_ball=g8.deg_per_ball(META), workdir=os.path.join(outdir, "g8"), **ix)
    g8res["wall_seconds"] = round(time.time() - t0, 2)
    # SELF-CONTAINED, FULLY BUILT rule (G7, 2026-12-21): to_ldraw.py + connect.py on the build in outdir/export
    t0 = time.time()
    sc = selfcontained.check(outdir, machine)
    sc["wall_seconds"] = round(time.time() - t0, 2)
    out = {"legality": L, "parts": machine["stats"]["parts"], "custom_parts": custom, "custom_undeclared": undeclared,
           "g8": g8res, "self_contained": sc}
    spec = sim2.clutch_spec(META) if META.get("clutch") else None   # META['clutch'] (2026-12-21): the part must exist
    if spec:
        ids = {p.get("ldraw_id") for Lk in machine["links"].values() for p in Lk["parts"]}
        present = sorted(i for i in ids if i and sim2.CLUTCH_PARTS.get(i) == spec[0])
        out["clutch_part"] = {"declared": spec[0], "joint": spec[1] or "drive", "present": present, "ok": bool(present)}
    return out


def change_part_build(candidate, out, cls, p1_machine, a):
    """G10 change parts (2026-12-21): rebuild the candidate with LEONIDAS_PAYLOAD=<cls> into OUT/payload_<cls>/,
    check that it differs from the P1 build only by the class's declared change part (META['change_parts'][cls],
    at most one), and run G7's legality + self-contained checks on the class build. Returns (mpath, info)."""
    META = p1_machine.get("META", {})
    decl = (META.get("change_parts") or {})
    wd = os.path.join(out, f"payload_{cls}")
    mpath = os.path.join(wd, "machine.json")
    info = {"class": cls, "declared": list(decl.get(cls) or []), "build_dir": os.path.relpath(wd, out)}
    old = os.environ.get("LEONIDAS_PAYLOAD")
    os.environ["LEONIDAS_PAYLOAD"] = cls
    try:
        if a.reuse_machine and os.path.exists(mpath):
            m = json.load(open(mpath))
        else:
            m = loader.load(candidate, wd, timeout=a.timeout)
    except loader.LoadError as e:
        info.update({"ok": False, "why": f"class build failed: {e}"[:800]})
        return None, info
    finally:
        if old is None:
            os.environ.pop("LEONIDAS_PAYLOAD", None)
        else:
            os.environ["LEONIDAS_PAYLOAD"] = old
    if m.get("META", {}).get("change_parts") != META.get("change_parts"):
        info.update({"ok": False, "why": "META['change_parts'] differs between the P1 build and this class build"})
        return None, info
    D = selfcontained.change_diff(out, wd, info["declared"], (decl.get("P1") or []))
    L = legality.score(m)
    custom = [p["name"] for Lk in m["links"].values() for p in Lk["parts"] if not p.get("ldraw_id")]
    sc = selfcontained.check(wd, m)
    leg_ok = not L["unknown_ids"] and not L["ldraw_mismatches"] and L["legality"] >= contract.LIMITS["legality"][0] and not custom
    ok = D["ok"] and leg_ok and sc["pass"]
    why = [D["why"]] if not D["ok"] else []
    if not leg_ok:
        why.append(f"class build legality {L['legality']}, unknown IDs {L['unknown_ids']}, bbox mismatches "
                   f"{len(L['ldraw_mismatches'])}, custom {custom}")
    if not sc["pass"]:
        why.append("class build not self-contained: " + sc["why"])
    info.update({"ok": ok, "diff": D, "legality": {k: L[k] for k in ("legality", "unknown_ids", "ldraw_mismatches")},
                 "custom_parts": custom, "self_contained": {k: sc.get(k) for k in ("pass", "custom_parts", "self_contained",
                                                                                   "components", "sensor_on_ball_path", "why")},
                 "why": "; ".join(why) if why else D["why"] + "; class build legal and self-contained"})
    return mpath, info


def fill_n(machine, cfg):
    cap = sim.capacity_from_volume(machine, cfg)
    return int(min(cfg["fill_max_balls"], max(180, math.ceil(1.25 * cap["estimate"]) + 10))), cap


def stage_jobs(stage, mpath, cfg, fill_held, outdir, a, ctrl="closed", payload="P1"):
    spec = contract.STAGE_SPEC[stage]
    seeds = a.seeds_override or spec["seeds"]
    jobs = []
    for k in range(seeds):
        seed = SEED_BASE[stage] + k
        if stage == "S1":
            jobs.append((mpath, cfg, stage, "screen", seed, a.s1_balls, a.s1_commands, None, ctrl, payload, a.clips, outdir))
        else:
            nb = int(np.clip(fill_held or 150, 150, 300))
            if a.full_fill_override:
                nb = a.full_fill_override
            cap = spec["cap"] if stage == "S2" else nb + 50     # S3 "until empty": cap at load + 50 (referee rule)
            jobs.append((mpath, cfg, stage, "empty", seed, nb, None, cap, ctrl, payload, a.clips and stage == "S3", outdir))
    return jobs


def run_pool(jobs, n, partial=None):
    """Run jobs in a process pool; every finished job is appended to `partial` (jsonl) at once,
    so an interrupted stage keeps the seeds that finished."""
    if not jobs:
        return []
    out = []
    with mp.get_context("fork").Pool(min(n, len(jobs))) as pool:
        for r in pool.imap_unordered(_job, jobs, chunksize=1):
            out.append(r)
            if partial:
                with open(partial, "a") as f:
                    f.write(json.dumps(r, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o)) + "\n")
                print(f"  job done: {r.get('stage')} {r.get('ctrl')} {r.get('payload')} seed {r.get('seed')} "
                      f"ok={r.get('ok')} wall {r.get('job_wall_seconds')} s", flush=True)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate")
    ap.add_argument("--stages", default=None, help="comma list, e.g. S1,S2 (default: --auto)")
    ap.add_argument("--upto", default="S3")
    ap.add_argument("--force", action="store_true", help="run every listed stage even if the previous one failed")
    ap.add_argument("--g9", action="store_true", help="run the open-loop S2 (G9) even outside --auto")
    ap.add_argument("--g9-only", action="store_true", help="with --stages S2: run only the open-loop S2 (G9) jobs, "
                    "keep the closed-loop S2 already in the report (needs --reuse-machine)")
    ap.add_argument("--payloads", default="", help="G10 classes to run at S2, e.g. P2,P3,P4,P5,P6,P7")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--out", default=None)
    ap.add_argument("--clips", action="store_true", help="save 2 s qpos clips before failures (S3)")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--reuse-machine", action="store_true", help="reuse OUT/machine.json (skip the build)")
    # development overrides (a report made with them is marked non-contract)
    ap.add_argument("--seeds-override", type=int, default=None)
    ap.add_argument("--s1-balls", type=int, default=80)
    ap.add_argument("--s1-commands", type=int, default=60)
    ap.add_argument("--full-fill-override", type=int, default=None)
    a = ap.parse_args(argv)
    t_all = time.time()
    stem = os.path.splitext(os.path.basename(a.candidate))[0]
    out = os.path.abspath(a.out or os.path.join(HERE, "runs", stem + "_v2"))
    os.makedirs(out, exist_ok=True)
    rpath = os.path.join(out, "report.json")
    report = json.load(open(rpath)) if (a.reuse_machine and os.path.exists(rpath)) else {}
    report.update({"candidate": os.path.abspath(a.candidate), "arena_version": "leonidas-arena-0.2 (FITNESS.md)",
                   "contract_sha256_16": contract.contract_sha(), "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
                   "nonstandard_overrides": {k: v for k, v in {"seeds": a.seeds_override, "s1_balls": a.s1_balls if a.s1_balls != 80 else None,
                                                               "s1_commands": a.s1_commands if a.s1_commands != 60 else None,
                                                               "full_fill": a.full_fill_override}.items() if v is not None}})
    report.setdefault("stages", {})
    report.setdefault("wall_seconds", {})
    mpath = os.path.join(out, "machine.json")
    t0 = time.time()
    try:
        if a.reuse_machine and os.path.exists(mpath):
            machine = json.load(open(mpath))
        else:
            os.environ["LEONIDAS_PAYLOAD"] = "P1"   # G10 change parts (2026-12-21): the main build is the P1 build
            machine = loader.load(a.candidate, out, timeout=a.timeout)
    except loader.LoadError as e:
        report.update({"ok": False, "load_error": str(e)})
        report["verdict"] = contract.evaluate(report)
        json.dump(report, open(rpath, "w"), indent=1)
        print(json.dumps({"load_error": str(e)}))
        return report
    report["wall_seconds"]["load"] = round(time.time() - t0, 2)
    cfg = sim2.motor_for(sim2.cfg_v2(), machine.get("META"))   # META['motor'] / clutch_Ncm; default: unchanged
    if machine.get("META", {}).get("clutch_Ncm") is not None:   # fixed clutch override (2026-12-21): not the 76019 model
        report["nonstandard_overrides"]["clutch_Ncm"] = machine["META"]["clutch_Ncm"]
    report["config"] = cfg
    report["META"] = machine["META"]
    t0 = time.time()
    report["static"] = static_checks(machine, a.candidate, out)
    dp1 = (machine.get("META", {}).get("change_parts") or {}).get("P1")
    if dp1:      # the P1 build's own change part (2026-12-21): at most one, and present in the main build
        D = selfcontained.change_diff(out, out, dp1, dp1)
        report["static"].setdefault("change_parts", {})["P1"] = {
            "class": "P1", "declared": list(dp1), "build_dir": ".", "ok": D["ok"] and report["static"]["self_contained"]["pass"],
            "diff": D, "why": D["why"] + ("" if report["static"]["self_contained"]["pass"] else "; main build not self-contained")}
    report["wall_seconds"]["static_G7_G8"] = round(time.time() - t0, 2)
    errors = report.setdefault("errors", [])

    def save():
        report["verdict"] = contract.evaluate(report)
        report["wall_seconds"]["total"] = round(time.time() - t_all, 2)
        json.dump(report, open(rpath, "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))

    stages = a.stages.split(",") if a.stages else [s for s in contract.STAGES if contract.STAGES.index(s) <= contract.STAGES.index(a.upto)]
    auto = a.stages is None
    for st in stages:
        if auto or not a.force:
            v = contract.evaluate(report) if report.get("stages") else None
            prev = contract.STAGES[contract.STAGES.index(st) - 1] if st != "S1" else None
            if prev and (v is None or not v["stage_passed"].get(prev, False)):
                report["stages"][st] = {"skipped": f"{prev} not passed"}
                print(f"[{st}] skipped: {prev} not passed")
                continue
        t0 = time.time()
        jobs = []
        if st == "S1" and not report.get("fill"):
            n, capest = fill_n(machine, cfg)
            report["fill_estimate"] = capest
            jobs.append((mpath, cfg, "fill", "fill", 0, n, None, None, "closed", "P1", False, out))
        fill_held = (report.get("fill") or {}).get("held_level_full")
        if st != "S1" and fill_held is None:
            n, capest = fill_n(machine, cfg)
            report["fill_estimate"] = capest
            r = _job((mpath, cfg, "fill", "fill", 0, n, None, None, "closed", "P1", False, out))
            report["fill"] = r
            fill_held = r.get("held_level_full")
        if not (st == "S2" and a.g9_only):
            jobs += stage_jobs(st, mpath, cfg, fill_held, out, a)
        n_main = len(jobs)
        if st == "S2" and (a.g9 or a.g9_only or auto):
            jobs += stage_jobs("S2", mpath, cfg, fill_held, out, a, ctrl="open")
        if st == "S2":
            cps = machine.get("META", {}).get("change_parts") or {}
            for c in [c for c in a.payloads.split(",") if c]:
                mp_c = mpath
                if c in cps:      # G10 change part: rebuild with LEONIDAS_PAYLOAD=c (2026-12-21)
                    mp_c, cinfo = change_part_build(a.candidate, out, c, machine, a)
                    report.setdefault("g10", {}).setdefault(c, {})["change"] = cinfo
                    report["static"].setdefault("change_parts", {})[c] = cinfo
                    print(f"[S2] change part for {c}: ok={cinfo['ok']} {cinfo['why']}", flush=True)
                    if mp_c is None:
                        continue
                jobs += stage_jobs("S2", mp_c, cfg, fill_held, out, a, payload=c)
        print(f"[{st}] {len(jobs)} jobs on {min(a.jobs, len(jobs))} processes ...", flush=True)
        res = run_pool(jobs, a.jobs, os.path.join(out, f"partial_{st}.jsonl"))
        errors += [r for r in res if not r.get("ok")]
        for r in res:
            if r.get("ok") and "poured" in r:
                report["fill"] = r
        main_runs = [r for r in res if r.get("ok") and r.get("stage") == st and r.get("ctrl") == "closed" and r.get("payload") == "P1"]
        if st == "S2" and a.g9_only:
            main_runs = (report["stages"].get("S2") or {}).get("runs", [])
        report["stages"][st] = {"runs": main_runs, "spec": contract.STAGE_SPEC[st], "wall_seconds": round(time.time() - t0, 2),
                                "jobs": len(jobs), "jobs_main": n_main}
        if st == "S2":
            o = [r for r in res if r.get("ok") and r.get("ctrl") == "open"]
            if o:
                report["g9"] = {"S2": {"runs": o}}
            for c in [c for c in a.payloads.split(",") if c]:
                pr = [r for r in res if r.get("ok") and r.get("payload") == c]
                report.setdefault("g10", {}).setdefault(c, {})["S2"] = {"runs": pr}
        report["wall_seconds"][st] = round(time.time() - t0, 2)
        save()
        v = report["verdict"]
        print(f"[{st}] wall {report['wall_seconds'][st]} s; stage passed: {v['stage_passed'].get(st)}", flush=True)
    if "S2" not in stages and not report.get("g9"):
        report["g9"] = {"note": "S2 not run"}
    save()
    print(contract.table(report["verdict"]))
    if errors:
        print("ERRORS:", [e.get("error") for e in errors])
    print("report:", rpath)
    return report


if __name__ == "__main__":
    main()
