#!/usr/bin/env python3
"""Check 'centre distance (studs) = (t1+t2)/16' against measured gear radii.

For each gear: outer (tip) radius = max vertex distance from the axis;
For a pair at centre distance d = 20*(t1+t2)/16 LDU we report
  overlap = r_tip1 + r_tip2 - d   (> 0 means the tip circles intersect, i.e. teeth can engage;
                                   for ideal module-m gears it equals 2m = 2 addenda).
A root-radius estimate was tried and dropped: vertex sampling of the tooth
flanks made it unreliable (it gave a root radius above the pitch radius for 8t).
Usage: python3 gear_rule.py
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from ldraw_bbox import Library  # noqa: E402
from gears import gear_axis  # noqa: E402

GEARS = [("3647.dat", 8), ("4019.dat", 16), ("3648b.dat", 24), ("3649.dat", 40),
         ("32270.dat", 12), ("32269.dat", 20), ("69778.dat", 12), ("69779.dat", 20)]


def tip_radius(lib, name):
    V, ax, _c, _how = gear_axis(lib, name)
    ax = ax / np.linalg.norm(ax)
    lo, hi = V.min(axis=0), V.max(axis=0)
    c = (lo + hi) / 2
    d = V - c
    perp = d - np.outer(d @ ax, ax)
    r = np.linalg.norm(perp, axis=1)
    return float(r.max())


def main():
    lib = Library()
    R = {}
    print("file\tteeth\tr_tip\t1.25t (pitch r implied by rule)\ttip-1.25t (addendum)")
    for f, t in GEARS:
        rt = tip_radius(lib, f)
        R[f] = (t, rt)
        print(f"{f}\t{t}\t{rt:.3f}\t{1.25*t:.2f}\t{rt-1.25*t:.3f}")
    print()
    print("pair\td_rule(LDU)\toverlap=tip1+tip2-d")
    spur = ["3647.dat", "4019.dat", "3648b.dat", "3649.dat", "69778.dat", "69779.dat"]
    bev = ["32270.dat", "32269.dat"]
    for group in (spur, bev):
        for a, b in itertools.combinations_with_replacement(group, 2):
            (t1, a1), (t2, a2) = R[a], R[b]
            if (t1 + t2) % 8:
                continue  # only pairs on a whole or half-stud... keep (t1+t2)/16 a multiple of 0.5
            d = 20 * (t1 + t2) / 16
            print(f"{t1}t {a} + {t2}t {b}\t{d:.1f}\t{a1+a2-d:.3f}")


if __name__ == "__main__":
    main()
