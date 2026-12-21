"""Holdout, fidelity, drain and sensitivity runs for the evolved funnel (fresh seeds, never used in evolution).

modes:
  --baselines        ref_wheel + naive funnel on the holdout seeds (endurance)
  --finalists        best 3 genomes from evals.jsonl: endurance on fresh seeds (evolution model) +
                     fidelity re-check (condim 6 rolling friction, Newton solver) on fresh seeds
  --drain            champion: full fill (>= 150 balls), no recycling, dispense until empty (G3)
  --sens             champion: every gene +-1 lattice step, 1 fresh seed each, same protocol as evolution
Every run appends one line to holdout.jsonl.
"""
import argparse
import copy
import json
import math
import multiprocessing as mp
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom as G  # noqa: E402
import fsim as F  # noqa: E402

OUT = os.path.join(HERE, "holdout.jsonl")
HOLD_SEEDS = [90001, 90002, 90003, 90004]
FID_SEEDS = [91001, 91002]
SENS_SEED = 70001
FIDELITY = {"condim": 6, "solver": "Newton"}


def spec_of(kind, genome):
    if kind == "ref":
        return G.ref_spec()
    return G.spec_from_genome(genome)


def job(j):
    label, kind, genome, seed, K, nb, over, recycle, mode = j
    cfg = copy.deepcopy(F.CFG)
    cfg.update(over or {})
    spec = spec_of(kind, genome)
    t0 = time.time()
    try:
        ep = F.Episode(spec, nb, seed, cfg, recycle=recycle)
        if mode == "drain":
            r = ep.run(K, stop_on_jam=True, drain=True, max_zero_streak=2, wall_limit=2400)
        else:
            r = ep.run(K, wall_limit=1500)
    except Exception as ex:
        r = {"error": repr(ex)[:300], "commands": 0}
    return {"label": label, "kind": kind, "genome": spec["genome"], "seed": seed, "K": K, "n_balls": nb,
            "cfg_over": over, "recycle": recycle, "mode": mode, "run": r, "wall_s": round(time.time() - t0, 1)}


def ranking(path=os.path.join(HERE, "evals.jsonl")):
    rows = [json.loads(l) for l in open(path)]
    agg = {}
    for r in rows:
        if r["kind"] != "genome":
            continue
        k = tuple(r["genome"])
        agg.setdefault(k, []).append(r["fitness"])
    rank = sorted(agg.items(), key=lambda kv: (-(np.mean(kv[1]) - (0.0 if len(kv[1]) > 1 else 0.05)), -len(kv[1])))
    return rank, rows


def run_jobs(jobs, workers):
    with mp.Pool(workers) as pool, open(OUT, "a") as f:
        for o in pool.imap_unordered(job, jobs):
            f.write(json.dumps(o) + "\n")
            f.flush()
            r = o["run"]
            print(o["label"], o["seed"], {k: r.get(k) for k in ("one", "double", "zero", "jam", "stalls", "commands",
                                                                  "peak_tau_Nm", "max_pen_mm", "remaining")}, o["wall_s"],
                  flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baselines", action="store_true")
    ap.add_argument("--finalists", action="store_true")
    ap.add_argument("--drain", action="store_true")
    ap.add_argument("--sens", action="store_true")
    ap.add_argument("--K", type=int, default=50)
    ap.add_argument("--balls", type=int, default=50)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--top", type=int, default=3)
    a = ap.parse_args()
    jobs = []
    if a.baselines:
        for s in HOLD_SEEDS:
            jobs.append(("baseline_ref_wheel", "ref", None, s, a.K, a.balls, None, True, "endurance"))
            jobs.append(("baseline_naive", "genome", G.repair(G.naive_spec()), s, a.K, a.balls, None, True, "endurance"))
    if a.finalists or a.drain or a.sens:
        rank, _ = ranking()
        top = [list(k) for k, v in rank[:a.top]]
        json.dump({"finalists": [{"genome": list(k), "train_fitness": v} for k, v in rank[:a.top]]},
                  open(os.path.join(HERE, "finalists.json"), "w"), indent=1)
    if a.finalists:
        for i, g in enumerate(top):
            for s in HOLD_SEEDS:
                jobs.append((f"finalist{i}", "genome", g, s, a.K, a.balls, None, True, "endurance"))
            for s in FID_SEEDS:
                jobs.append((f"finalist{i}_fidelity", "genome", g, s, 30, a.balls, FIDELITY, True, "endurance"))
    if a.drain:
        jobs.append(("champion_drain", "genome", top[0], 92001, 220, 160, None, False, "drain"))
    if a.sens:
        g0 = top[0]
        jobs.append(("sens_center", "genome", g0, SENS_SEED, 14, 50, None, True, "endurance"))
        for i, (name, ch, _) in enumerate(G.GENES):
            for step in (-1, 1):
                v = g0[i] + step
                if 0 <= v < len(ch):
                    g = list(g0)
                    g[i] = v
                    rg = G.repair(g)
                    jobs.append((f"sens_{name}_{'+' if step > 0 else '-'}1", "genome", rg, SENS_SEED, 14, 50, None, True,
                                 "endurance"))
    # longest first
    jobs.sort(key=lambda j: -(j[4] * (3 if j[8] == "drain" else 1) * (2 if j[6] else 1)))
    run_jobs(jobs, a.workers)


if __name__ == "__main__":
    main()
