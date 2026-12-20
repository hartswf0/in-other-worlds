#!/usr/bin/env python3
"""A/B probe for the Critic's smallest test (one variable: arm-tip land width 40 -> 60 LDU).
B = rev A + four box 'heads' 60 LDU wide at the arm tips, placed so the sweep radius stays
65.15 LDU (head outer face at 57.7 LDU from the axle).  The heads are PROBE BOXES, not LEGO
parts: this tests the wedge hypothesis, it is not a design.  Same seeds, harness, cap as rev A."""
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run as R
L, W, T = 57.7, 30.0, 8.0          # outer face radius, half-width, head thickness (LDU)
Z0, Z1 = -5.0, 35.0                # rotor depth (LDraw z)
# LDraw y is down: the up arm head is at y = -L .. -(L-T)
HEADS = [((-W, -L, Z0), (W, -(L - T), Z1)), ((-W, L - T, Z0), (W, L, Z1)),
         ((L - T, -W, Z0), (L, W, Z1)), ((-L, -W, Z0), (-(L - T), W, Z1))]
if __name__ == "__main__":
    n, base, log = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    c = collections.Counter()
    with open(log, "w") as f:
        for i in range(n):
            r = R.episode(os.path.join(os.path.dirname(__file__), "..", "model", "first-fight.mpd"), base + i, extra_rotor=HEADS)
            c[r["result"]] += 1; f.write(json.dumps(r) + "\n"); f.flush()
    print(dict(c), {k: [round(x, 4) for x in R.wilson(v, n)] for k, v in c.items()})
