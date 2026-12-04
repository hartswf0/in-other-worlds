"""S131 Variable Media Contract for the run of prints. Written and hashed BEFORE any print is built (02_prints.py refuses to run without it)."""
import json, os, hashlib, time
from common import *
c = {
 "schema": "variable-media-contract/1", "work": "card 07 cell press: the run of prints",
 "written": time.strftime('%Y-%m-%dT%H:%M:%S'), "written_before": "02_prints.py, 03_render.py",
 "medium_independent_behaviours": "a run of interchangeable prints from one press; what makes a thing a print of this run is the trace on it, not the picture in it",
 "must_preserve": [
  {"id": "P1", "clause": "ring 1 stands at fixed sheet coordinates on every print", "value": RING, "test": "the set of core ring pixels (line coverage 1.0 at card view) is the same set in every print and every one of those pixels is the line colour", "kind": "automated"},
  {"id": "P2", "clause": "ring 1 is full black (29,22,7), never blended with the photograph", "test": "every core ring pixel equals (29,22,7) exactly in the PNG of every print", "kind": "automated"},
  {"id": "P3", "clause": "the crescent of ring 1 outside the disc holds paper", "test": "pixels inside the ring's inner edge and outside the disc edge (+1 px antialiasing margin; the figure without margin is also reported) are >= 95 % within 6 levels of (249,241,230)", "kind": "automated"},
  {"id": "P4", "clause": "the print is a disc of the fixed radius at the fixed centre", "value": DISC, "test": "circle fitted to the non-paper, non-line region of each print: radius within 2 px of 241, centre within 2 px", "kind": "automated"},
  {"id": "P5", "clause": "photographs occupy the disc area only", "test": "outside the disc (+1 px) and off the two lines, 100 % of pixels within 6 levels of paper", "kind": "automated"},
  {"id": "P6", "clause": "the wheel line (ring A) stands at fixed sheet coordinates, full black", "value": A, "test": "as P1/P2 for ring A", "kind": "automated"},
  {"id": "P7", "clause": "a stranger sees the same ring on every print and can name it as what recurs", "test": "fresh reader after one pass through the frames", "kind": "judgement", "note": "not automatable; not run by the maker (the reader is run separately)"},
  {"id": "P8", "clause": "each photograph is a nameable round thing", "test": "names assigned by the maker looking at each cut", "kind": "judgement"}
 ],
 "may_vary": [
  {"id": "V1", "what": "the photograph inside the disc (any foraged still of a round thing, its own greys and substrate)"},
  {"id": "V2", "what": "its registration residual: the difference between the kit's stored circle (circles-still.json) and measure.py's re-measurement, recorded per print, not corrected to zero"},
  {"id": "V3", "what": "order and duration of prints (S120 panels, B4 pulse)"},
  {"id": "V4", "what": "the view (card scale or close); tests run at card scale"}
 ],
 "must_not": ["a photograph inside the crescent", "a translucent ring", "a print without the ring", "re-centring the ring on the disc"],
 "last_print": "plain ochre paper disc: same clauses"
}
p = os.path.join(HERE, 'contract.json')
if os.path.exists(p): raise SystemExit('contract.json exists; it is frozen. Delete by hand to rewrite.')
json.dump(c, open(p, 'w'), indent=1)
open(os.path.join(HERE, 'contract.sha256'), 'w').write(hashlib.sha256(open(p, 'rb').read()).hexdigest() + '  contract.json\n')
print('contract written', MISS_LEN, RING, MISS_ROT_DEG)
