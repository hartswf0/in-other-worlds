"""Run the clog ensembles used in granular.md. Output: JSONL to argv[1]."""
import sys, json, os
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from silo_clog import run

def job(kw):
    tag = kw.pop("_tag", None)
    try:
        r = run(**kw)
    except Exception as e:  # keep going
        r = dict(kw, error=repr(e))
    r["tag"] = tag
    return r

def strip(kw):
    tag = kw.pop("_tag")
    return kw, tag

if __name__ == "__main__":
    out = sys.argv[1]
    which = sys.argv[2]
    jobs = []
    N = 200
    if which == "ratio":
        for D in [1.8, 2.2, 2.6, 3.0, 3.4, 3.8]:
            for s in range(12):
                jobs.append(dict(D_over_d=D, seed=s, n=N, _tag="ratio"))
    elif which == "perturb":
        for s in range(6):
            for eps in [0.0, 0.0, 1e-9, 1e-6]:
                jobs.append(dict(D_over_d=3.0, seed=100 + s, n=N, eps=eps, _tag="perturb"))
    elif which == "vib":
        for s in range(6):
            for G in [0.5, 1.5, 3.0]:
                jobs.append(dict(D_over_d=2.6, seed=200 + s, n=N, vib_gamma=G, vib_hz=30.0, _tag="vib"))
    elif which == "cone":
        for s in range(8):
            for c in [None, 30.0]:
                jobs.append(dict(D_over_d=3.0, seed=300 + s, n=N, cone_deg=c, _tag="cone"))
    def call(kw):
        return kw
    tagged = []
    for kw in jobs:
        tagged.append(kw)
    k = 0
    with Pool(4) as p, open(out, "a") as f:
        for r in p.imap_unordered(job, [dict(kw) for kw in tagged]):
            f.write(json.dumps(r) + "\n"); f.flush(); k += 1
    print("done", which, k, flush=True)
