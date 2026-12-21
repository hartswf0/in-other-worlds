import sys
sys.path.insert(0, "/home/user/in-other-worlds/leonidas/breeder/funnel")
import holdout as H, json
o = H.job(("baseline_ref_drain", "ref", None, 92001, 220, 160, None, False, "drain"))
open(H.OUT, "a").write(json.dumps(o) + "\n")
r = o["run"]; print({k: r.get(k) for k in ("one","double","zero","jam","empty","commands","remaining","fill","lost","wall_s")})
