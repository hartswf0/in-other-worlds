#!/usr/bin/env python3
"""Pairwise box interference on the .mpd (informal support for T5; NOT a proof, NOT R2).

* Every part -> world axis-aligned box from the resolver's exact bbox (studs included).
* Two boxes that overlap with positive volume are a violation unless the overlap is
  a modelled connection:
    - stud: the overlap is the 4-LDU stud layer (y-depth <= 4) of one part's top
      against the other's bottom;
    - axle-in-hole: an axle box against a part with a hole on that axis
      (Technic brick, axle-hole brick, bush).
* Rotor sweep: the rotating submodel (rotor.ldr) sweeps a cylinder about the axle;
  every frame box inside the rotor's z range must lie outside that cylinder.
* Also reports the T3 dimensions as read from the file, so the constants in
  spec/src/T3.antt can be compared with the file (by eye; R2 would prove this).
"""
import sys, os, math, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpd

AXLES = {"3707.dat", "3706.dat", "3704.dat", "4519.dat"}
HOLED = {"2730.dat", "32064b.dat", "3713.dat", "3702.dat", "3895.dat"}
EPS = 1e-6

def check(path, verbose=True):
    parts = mpd.flatten(path)
    boxes = [mpd.world_box(p) for p in parts]
    viol, conns = [], []
    for i, j in itertools.combinations(range(len(parts)), 2):
        (a0, a1), (b0, b1) = boxes[i], boxes[j]
        ov = np.minimum(a1, b1) - np.maximum(a0, b0)
        if np.all(ov > EPS):
            pi, pj = parts[i], parts[j]
            names = {pi["part"], pj["part"]}
            if ov[1] <= 4 + EPS:
                conns.append((pi["id"], pj["id"], "stud")); continue
            if names & AXLES and (names - AXLES) <= HOLED:
                conns.append((pi["id"], pj["id"], "axle-in-hole")); continue
            viol.append((pi["id"], pi["part"], pj["id"], pj["part"], tuple(np.round(ov, 2))))
    rot = [k for k, p in enumerate(parts) if "rotor.ldr" in p["via"]]
    frame = [k for k, p in enumerate(parts) if "rotor.ldr" not in p["via"] and p["part"] not in AXLES]
    rz0 = min(boxes[k][0][2] for k in rot); rz1 = max(boxes[k][1][2] for k in rot)
    sweep = max(math.hypot(x, y) for k in rot for x in (boxes[k][0][0], boxes[k][1][0]) for y in (boxes[k][0][1], boxes[k][1][1]))
    sweep_v, margins = [], []
    for k in frame:
        b0, b1 = boxes[k]
        if b1[2] <= rz0 + EPS or b0[2] >= rz1 - EPS:
            continue
        dx = max(b0[0], 0, -b1[0]); dy = max(b0[1], 0, -b1[1])
        dist = math.hypot(dx, dy)
        margins.append((round(dist - sweep, 2), parts[k]["id"], parts[k]["part"]))
        if dist <= sweep + EPS:
            sweep_v.append((parts[k]["id"], parts[k]["part"], round(dist, 2)))
    margins.sort()
    if verbose:
        print("parts:", len(parts), " modelled connections:", len(conns), " box violations:", len(viol))
        for v in viol: print("  VIOLATION", v)
        print("rotor z range: [%g, %g]  sweep radius: %.2f LDU" % (rz0, rz1, sweep))
        print("sweep violations:", len(sweep_v), sweep_v)
        print("smallest frame-to-sweep margins (LDU):", margins[:4])
    return parts, boxes, viol, sweep_v, sweep, (rz0, rz1)

def t3_dims(parts, boxes):
    """Channel width (z) and feed width (x) at the feed tube, read from the file."""
    near = [b for p, b in zip(parts, boxes) if p["part"] == "2730.dat" and b[1][2] <= 0]
    far = [b for p, b in zip(parts, boxes) if p["part"] == "2730.dat" and b[0][2] >= 0]
    zw = min(b[0][2] for b in far) - max(b[1][2] for b in near)
    tube = [(p, b) for p, b in zip(parts, boxes) if p["part"] == "3004.dat" and b[1][1] < -82 + EPS]
    left = max(b[1][0] for p, b in tube if b[1][0] <= 20 + EPS)
    right = min(b[0][0] for p, b in tube if b[0][0] >= 80 - EPS)
    return zw, right - left, left, right

if __name__ == "__main__":
    parts, boxes, viol, sv, sweep, rz = check(sys.argv[1])
    zw, xw, l, r = t3_dims(parts, boxes)
    print("T3 from file: channel z-width %g LDU, feed x-width %g LDU (x %g..%g); rotor sweep %.2f" % (zw, xw, l, r, sweep))
    sys.exit(1 if (viol or sv) else 0)
