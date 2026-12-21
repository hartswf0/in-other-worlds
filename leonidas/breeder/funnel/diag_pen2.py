"""Re-run the champion on holdout seed 90004 (75 commands) with the deepest-penetration pair logged."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G, fsim as F
g = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "best_genome.json")))["genome"]
ep = F.Episode(G.spec_from_genome(g), 50, 90004)
r = ep.run(75)
o = {"seed": 90004, "max_pen_mm": r["max_pen_mm"], "pair": r["max_pen_pair"], "one": r["one"], "commands": r["commands"]}
print(o)
json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "diag_pen2.json"), "w"))
