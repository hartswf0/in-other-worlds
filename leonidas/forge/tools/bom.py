#!/usr/bin/env python3
"""Generate bom.csv from the .mpd: part file, colour, count, LDraw description, resolves."""
import csv, sys, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpd

src = sys.argv[1]; dst = sys.argv[2]
parts = mpd.flatten(src)
cnt = Counter((p["part"], p["color"]) for p in parts)
bad = [p for p in parts if not p["axis_aligned"]]
with open(dst, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["part", "color", "count", "description", "resolves_in_library"])
    for (part, color), n in sorted(cnt.items()):
        ok = mpd.resolves(part)
        desc = mpd.local_bbox(part)[2] if ok else "UNRESOLVED"
        w.writerow([part, color, n, desc, "yes" if ok else "NO"])
print("parts placed:", len(parts), "distinct (part,colour):", len(cnt), "not axis-aligned:", len(bad))
print("unresolved:", [k for k in cnt if not mpd.resolves(k[0])])
