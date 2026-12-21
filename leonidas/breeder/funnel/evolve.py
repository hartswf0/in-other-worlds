"""Genetic algorithm over the integer funnel/meter genome (geom.GENES). No LLM in the loop.

  * population P, elitism E (elites are RE-EVALUATED every generation on that generation's fresh seeds
    and their fitness is the mean over all their evaluations: a lucky seed cannot keep a genome on top),
  * tournament selection (size 3), uniform crossover (p = 0.5 per gene),
  * mutation: each gene with p = 2/NG: 75 % one lattice step up/down, 25 % uniform reset; then repair,
  * every evaluation: S seeds x K commands (endurance protocol with recycling, fsim.evaluate),
    fitness = worst seed score minus torque/load penalties (fsim.fitness).
Logs every evaluation to evals.jsonl.

usage: evolve.py --pop 12 --gens 8 --budget-min 60
"""
import argparse
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom as G  # noqa: E402
import fsim as F  # noqa: E402

LOG = os.path.join(HERE, "evals.jsonl")


def _eval_job(job):
    kind, genome, seeds, K, nb, tag = job
    t0 = time.time()
    spec = G.ref_spec() if kind == "ref" else G.spec_from_genome(genome)
    runs, fit = F.evaluate(spec, seeds, K=K, n_balls=nb, wall_limit=150)
    return {"tag": tag, "kind": kind, "genome": genome if kind != "ref" else None, "genome_built": spec["genome"], "seeds": seeds, "K": K, "n_balls": nb,
            "fitness": fit, "runs": runs, "wall_s": round(time.time() - t0, 1),
            "params": spec.get("params")}


def key(g):
    return ",".join(map(str, g))


def tournament(rng, pop, fit, k=3):
    idx = rng.choice(len(pop), size=k, replace=False)
    return pop[max(idx, key=lambda i: fit[i])]


def crossover(rng, a, b):
    m = rng.random(G.NG) < 0.5
    return [a[i] if m[i] else b[i] for i in range(G.NG)]


def mutate(rng, g, rate=None):
    rate = rate if rate is not None else 2.0 / G.NG
    g = list(g)
    for i, (_, ch, _) in enumerate(G.GENES):
        if rng.random() < rate:
            if rng.random() < 0.75:
                g[i] = int(np.clip(g[i] + rng.choice([-1, 1]), 0, len(ch) - 1))
            else:
                g[i] = int(rng.integers(len(ch)))
    return G.repair(g)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pop", type=int, default=12)
    ap.add_argument("--elite", type=int, default=2)
    ap.add_argument("--gens", type=int, default=8)
    ap.add_argument("--K", type=int, default=20)
    ap.add_argument("--balls", type=int, default=56)
    ap.add_argument("--seeds", type=int, default=2)
    ap.add_argument("--budget-min", type=float, default=60)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--rng", type=int, default=7)
    a = ap.parse_args()
    rng = np.random.default_rng(a.rng)
    t_start = time.time()
    hist = {}      # key -> list of fitness values
    best_log = []
    # initial population: the naive funnel + random genomes (repaired)
    pop = [G.repair(G.naive_spec())] + [G.repair(G.random_genome(rng)) for _ in range(a.pop - 1)]
    cache = {}
    if os.path.exists(LOG):      # resume: reuse evaluations already logged (same genome, same seeds)
        for l in open(LOG):
            o = json.loads(l)
            o["cached"] = True
            cache[(o["kind"], key(o["genome"]) if o["genome"] else "ref", key(o["seeds"]))] = o
    logf = open(LOG, "a")
    with mp.Pool(a.workers) as pool:
        for gen in range(a.gens):
            seeds = [1000 * (gen + 1) + s for s in range(a.seeds)]
            jobs = [("genome", g, seeds, a.K, a.balls, f"g{gen}i{i}") for i, g in enumerate(pop)]
            if gen == 0:
                jobs.append(("ref", None, seeds, a.K, a.balls, "baseline_ref_wheel"))
            t0 = time.time()
            todo = [j for j in jobs if (j[0], key(j[1]) if j[1] else "ref", key(j[2])) not in cache]
            done = [cache[(j[0], key(j[1]) if j[1] else "ref", key(j[2]))] for j in jobs if (j[0], key(j[1]) if j[1] else "ref", key(j[2])) in cache]
            out = done + pool.map(_eval_job, todo, chunksize=1)
            for o in out:
                if o.get("cached"):
                    if o["kind"] == "genome":
                        hist.setdefault(key(o["genome"]), []).append(o["fitness"])
                    continue
                o["gen"] = gen
                o["t_wall_since_start"] = round(time.time() - t_start, 1)
                logf.write(json.dumps(o) + "\n")
                if o["kind"] == "genome":
                    hist.setdefault(key(o["genome"]), []).append(o["fitness"])
            logf.flush()
            fit = [float(np.mean(hist[key(g)])) for g in pop]
            order = np.argsort(fit)[::-1]
            raw = [o["fitness"] for o in out if o["kind"] == "genome"]
            best_log.append({"gen": gen, "best_mean_fit": fit[order[0]], "best_genome": pop[order[0]],
                             "n_evals_best": len(hist[key(pop[order[0]])]),
                             "gen_raw_max": max(raw), "gen_raw_median": float(np.median(raw)),
                             "gen_raw_mean": float(np.mean(raw)), "wall_s": round(time.time() - t0, 1),
                             "seeds": seeds})
            print(json.dumps(best_log[-1]), flush=True)
            elapsed = (time.time() - t_start) / 60
            per_gen = elapsed / (gen + 1)
            if gen == a.gens - 1 or elapsed + per_gen > a.budget_min:
                break
            # next generation
            elites = [pop[i] for i in order[:a.elite]]
            children, seen = [], set(key(e) for e in elites)
            tries = 0
            while len(children) < a.pop - a.elite and tries < 500:
                tries += 1
                p1, p2 = tournament(rng, pop, fit), tournament(rng, pop, fit)
                c = crossover(rng, p1, p2) if rng.random() < 0.8 else list(p1)
                c = mutate(rng, c)
                if key(c) in seen:
                    c = mutate(rng, c, rate=0.15)
                if key(c) in seen:
                    continue
                seen.add(key(c))
                children.append(c)
            pop = elites + children
    json.dump({"generations": best_log, "hist": {k: v for k, v in hist.items()}, "args": vars(a)},
              open(os.path.join(HERE, "ga_state.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
