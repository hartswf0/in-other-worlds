"""Which contact pair carries the deepest ball-part penetration? (champion + finalist1, 1 seed, 14 commands)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G, fsim as F
fin = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "finalists.json")))["finalists"]
out = {}
for i, f in enumerate(fin[:2]):
    ep = F.Episode(G.spec_from_genome(f["genome"]), 50, 93001)
    r = ep.run(14)
    out[f"finalist{i}"] = {"max_pen_mm": r["max_pen_mm"], "pair": r["max_pen_pair"], "one": r["one"], "peak_tau_Nm": r["peak_tau_Nm"]}
    print(i, out[f"finalist{i}"], flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "diag_pen.json"), "w"), indent=1)
