"""Fidelity re-check (condim 6 rolling friction + Newton) of the two baselines on the fidelity seeds."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G, holdout as H
jobs = []
for s in H.FID_SEEDS:
    jobs.append(("baseline_ref_wheel_fidelity", "ref", None, s, 30, 50, H.FIDELITY, True, "endurance"))
    jobs.append(("baseline_naive_fidelity", "genome", G.repair(G.naive_spec()), s, 30, 50, H.FIDELITY, True, "endurance"))
if __name__ == "__main__":
    H.run_jobs(jobs, 2)
