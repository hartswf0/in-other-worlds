#!/usr/bin/env python3
"""S217: precommit the outcome classes BEFORE any sweep is run. Refuses to overwrite."""
import json, hashlib, time, os, sys
CELL = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = os.path.join(CELL, 'prior_option_space.json')
if os.path.exists(p): sys.exit('prior_option_space.json exists; it is not rewritten')
classes = [
 {"id": "P1", "name": "falls short", "rule": "region sequence has no L: the body never reaches the lens"},
 {"id": "P2", "name": "through and down", "rule": "D L R P..., at most 2 ring-to-paper crossings, one lens transit, leaves by the bottom edge"},
 {"id": "P3", "name": "through and out another side", "rule": "as P2 but leaves by the right, top or left edge"},
 {"id": "P4", "name": "thrown back", "rule": "D L R L D...: the ring's law sends it back through the lens into the disc; it then leaves without a further lens transit"},
 {"id": "P5", "name": "rides the line", "rule": "3 or more ring-to-paper crossings: ring law and field law oppose across the ring's line"},
 {"id": "P6", "name": "misses the ring", "rule": "D L D...: crosses a corner of the lens and comes back into the disc without entering the ring"},
 {"id": "P7", "name": "falls back into the disc from the field", "rule": "after the ring, on paper, it re-enters the disc from outside (sequence contains P D), one lens transit only"},
 {"id": "P8", "name": "comes round again", "rule": "more than one lens transit after a re-entry of the disc from the field (contains P D ... L)"},
]
d = {"scion": "S217", "written_before_sweep": True,
     "what": "outcome classes the maker expected for a body launched high in the disc, swept over ring turn angle and launch speed",
     "honesty_note": "P5, P7 and P8 were reasoned out by the maker while writing the simulation and before any run; they are listed because they were foreseen. Not listed and not expected: a body that never leaves the frame within 12 s; any sequence not matched by P1-P8.",
     "sweep_declared": {"theta_deg": "0..355 step 5", "launch_speed_px_s": "150..450 step 25", "launch_point": [255, 250], "launch_direction_deg": -33, "g_px_s2": 300, "tmax_s": 12},
     "classes": classes, "outside_label": "OUTSIDE"}
body = json.dumps(d, sort_keys=True).encode()
d["sha256_of_content"] = hashlib.sha256(body).hexdigest(); d["written_unix"] = time.time(); d["written_utc"] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
json.dump(d, open(p, 'w'), indent=1); print(d["sha256_of_content"], d["written_utc"])
