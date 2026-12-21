"""Summaries + plots from evals.jsonl / holdout.jsonl -> convergence.png, pareto.png, best_genome.json,
report.json (numbers quoted in README.md)."""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom as G  # noqa: E402
import fsim as F  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def wilson(x, n, z=1.96):
    if n == 0:
        return (0.0, 1.0)
    p = x / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def fail_upper(f, n):
    """95 % upper bound on a per-dispense failure probability: rule of three if f = 0, else Wilson upper."""
    if n == 0:
        return 1.0
    return 3.0 / n if f == 0 else wilson(f, n)[1]


def pooled(runs):
    tot = {"commands": 0, "one": 0, "double": 0, "zero": 0, "jam": 0, "stalls": 0}
    pk, rms, rad, rad50, pen, tms = 0, 0, 0, 0, 0, []
    for r in runs:
        if "error" in r:
            continue
        for k in tot:
            tot[k] += r.get(k, 0)
        pk, rms = max(pk, r["peak_tau_Nm"]), max(rms, r["rms_tau_Nm"])
        rad, rad50 = max(rad, r["radial_peak_N"]), max(rad50, r.get("radial_peak50ms_N", 0))
        pen = max(pen, r["max_pen_mm"])
        if r.get("mean_cmd_s"):
            tms.append(r["mean_cmd_s"])
    n = tot["commands"]
    lo, _ = wilson(tot["one"], n)
    tot.update({
        "exactly_one_rate": round(tot["one"] / n, 4) if n else None, "wilson95_lo_exactly_one": round(lo, 4),
        "unrecovered_jam_upper95": round(fail_upper(tot["jam"], n), 4),
        "jam_or_zero_upper95": round(fail_upper(tot["jam"] + tot["zero"], n), 4),
        "peak_tau_Ncm": round(pk * 100, 2), "rms_tau_Ncm": round(rms * 100, 2),
        "peak_tau_frac_of_18Ncm": round(pk / 0.18, 3), "rms_frac": round(rms / 0.18, 3),
        "gear_tooth_force_N_at_peak": None,
        "radial_axle_peak_N": round(rad, 2), "radial_axle_peak_50ms_N": round(rad50, 2), "max_pen_mm": round(pen, 3),
        "mean_s_to_ball": round(float(np.mean(tms)), 3) if tms else None,
    })
    return tot


def main():
    rows = [json.loads(l) for l in open(os.path.join(HERE, "evals.jsonl"))]
    gens = sorted(set(r["gen"] for r in rows))
    # running per-genome mean
    hist = {}
    best_so_far, gen_best_mean, gen_med, gen_max = [], [], [], []
    for g in gens:
        for r in rows:
            if r["gen"] == g and r["kind"] == "genome":
                hist.setdefault(tuple(r["genome"]), []).append(r["fitness"])
        means = {k: np.mean(v) for k, v in hist.items()}
        multi = {k: m for k, m in means.items() if len(hist[k]) >= 2}
        gen_best_mean.append(max(multi.values()) if multi else max(means.values()))
        raw = [r["fitness"] for r in rows if r["gen"] == g and r["kind"] == "genome"]
        gen_med.append(np.median(raw))
        gen_max.append(max(raw))
    base = [r for r in rows if r["kind"] == "ref"]
    naive_g = tuple(G.repair(G.naive_spec()))
    naive = [r["fitness"] for r in rows if r["kind"] == "genome" and tuple(r["genome"]) == naive_g]
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    xs = [r["gen"] + np.random.default_rng(i).uniform(-0.2, 0.2) for i, r in enumerate(rows) if r["kind"] == "genome"]
    ys = [r["fitness"] for r in rows if r["kind"] == "genome"]
    ax[0].scatter(xs, ys, s=12, color="#9aa4b1", label="every evaluation (2 seeds, worst-seed score)")
    ax[0].plot(gens, gen_med, color="#5b6b7f", lw=1.5, label="generation median")
    ax[0].plot(gens, gen_best_mean, color="#1f5fbf", lw=2.5, marker="o",
               label="best genome, mean over its evaluations (elites re-scored on new seeds)")
    if base:
        ax[0].axhline(base[0]["fitness"], color="#c0392b", ls="--", lw=1.2, label=f"ref_wheel baseline (gen-0 seeds) {base[0]['fitness']:.2f}")
    if naive:
        ax[0].axhline(naive[0], color="#e67e22", ls=":", lw=1.5, label=f"naive 45-deg funnel {naive[0]:.2f}")
    ax[0].set_xlabel("generation")
    ax[0].set_ylabel("fitness (1 = every command exactly one ball, minus penalties)")
    ax[0].set_title("Funnel GA convergence")
    ax[0].legend(fontsize=7, loc="lower right")
    ax[0].grid(alpha=0.3)
    # pareto: exactly-one (worst seed) vs peak torque
    eo, pk, col = [], [], []
    for r in rows:
        if r["kind"] != "genome" or any("error" in x for x in r["runs"]):
            continue
        eo.append(min(F.seed_score(x, r["K"]) for x in r["runs"]))
        pk.append(max(x["peak_tau_Nm"] for x in r["runs"]) * 100)
        col.append(r["gen"])
    sc = ax[1].scatter(pk, eo, c=col, cmap="viridis", s=16)
    plt.colorbar(sc, ax=ax[1], label="generation")
    ax[1].axvline(9.0, color="#c0392b", ls="--", lw=1, label="G4 peak limit 9 N.cm")
    ax[1].set_xlabel("peak motor torque over the run (N.cm)")
    ax[1].set_ylabel("worst-seed dispense score")
    ax[1].set_title("Clog/feed score vs motor torque (every evaluation)")
    ax[1].legend(fontsize=7)
    ax[1].grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(HERE, "convergence.png"), dpi=130)
    # best genome
    means = {k: (np.mean(v), len(v)) for k, v in hist.items()}
    rank = sorted(means.items(), key=lambda kv: -(kv[1][0] - (0.0 if kv[1][1] > 1 else 0.05)))
    rep = {"generations": len(gens), "evaluations": len([r for r in rows if r["kind"] == "genome"]),
           "baseline_evals": len(base), "gen_best_mean": [round(x, 4) for x in gen_best_mean],
           "gen_median": [round(float(x), 4) for x in gen_med], "gen_max": [round(x, 4) for x in gen_max],
           "top": [{"genome": list(k), "mean_fit": round(v[0], 4), "n_evals": v[1], "params": G.decode(list(k))}
                   for k, v in rank[:5]],
           "ref_gen0_fitness": base[0]["fitness"] if base else None, "naive_gen0_fitness": naive}
    # holdout
    hp = os.path.join(HERE, "holdout.jsonl")
    if os.path.exists(hp):
        H = [json.loads(l) for l in open(hp)]
        groups = {}
        for h in H:
            groups.setdefault(h["label"], []).append(h)
        rep["holdout"] = {}
        for lab, hs in groups.items():
            if lab.startswith("sens"):
                continue
            pr = pooled([h["run"] for h in hs])
            pr["seeds"] = [h["seed"] for h in hs]
            pr["genome"] = hs[0]["genome"]
            pr["wall_s"] = sum(h["wall_s"] for h in hs)
            if hs[0]["mode"] == "drain":
                r = hs[0]["run"]
                pr["drain"] = {k: r.get(k) for k in ("n_balls", "one", "double", "zero", "jam", "empty", "remaining",
                                                     "commands", "lost", "first_fail_cmd", "wall_limited")}
                pr["drain"]["n_balls"] = hs[0]["n_balls"]
            spec = G.ref_spec() if hs[0]["kind"] == "ref" else G.spec_from_genome(hs[0]["genome"])
            if spec["gear"] > 1:
                pr["gear_tooth_force_N_at_peak"] = round(pr["peak_tau_Ncm"] / 100 / (F.CFG["pinion_r_mm"] / 1000), 1)
            rep["holdout"][lab] = pr
        # sensitivity
        sens = {h["label"]: h for h in H if h["label"].startswith("sens")}
        if "sens_center" in sens:
            K = sens["sens_center"]["K"]
            f0 = F.fitness([sens["sens_center"]["run"]], K, None)
            rep["sensitivity"] = {"seed": sens["sens_center"]["seed"], "K": K, "center_fitness": f0, "genes": {}}
            for lab, h in sorted(sens.items()):
                if lab == "sens_center":
                    continue
                fv = F.fitness([h["run"]], K, None)
                r = h["run"]
                rep["sensitivity"]["genes"][lab[5:]] = {"fitness": fv, "delta": round(fv - f0, 4),
                                                       "one": r.get("one"), "zero": r.get("zero"), "jam": r.get("jam"),
                                                       "double": r.get("double"), "peak_Ncm": round(r.get("peak_tau_Nm", 0) * 100, 2)}
    json.dump(rep, open(os.path.join(HERE, "report.json"), "w"), indent=1)
    best = rank[0]
    g_ga = list(best[0])
    g_rep = G.repair(g_ga)
    diff = [(G.GN[k], G.decode(g_ga)[G.GN[k]], G.decode(g_rep)[G.GN[k]]) for k in range(G.NG) if g_ga[k] != g_rep[k]]
    json.dump({"genome": g_rep, "params": G.decode(g_rep), "genome_as_evolved": g_ga, "params_as_evolved": G.decode(g_ga),
               "lattice_repair_changes": diff, "train_mean_fitness": round(best[1][0], 4), "train_n_evals": best[1][1],
               "gene_names": G.GN,
               "note": ("integer indices into geom.GENES choices; geom.spec_from_genome(genome) rebuilds the geometry. "
                        "'genome' is the buildable phenotype used by the holdout, the sensitivity map and hopper_lib (throat "
                        "and exit snapped to the 4 mm lattice after the GA, then repair()); 'genome_as_evolved' is what the "
                        "GA scored.")},
              open(os.path.join(HERE, "best_genome.json"), "w"), indent=1)
    print(json.dumps({k: rep[k] for k in rep if k not in ("top",)}, indent=1)[:6000])
    print(json.dumps(rep["top"][:3], indent=1))


if __name__ == "__main__":
    main()
