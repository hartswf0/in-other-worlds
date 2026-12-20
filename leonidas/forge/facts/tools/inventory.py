#!/usr/bin/env python3
"""Build the candidate part inventory: ../parts.csv and ../parts_features.json.

Every number comes from ldraw_bbox.analyse() run on the library files.
File names were found by searching the first ('0 ') description line of
parts/*.dat (see ../parts.md for the searches).
"""
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ldraw_bbox import Library, analyse  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

INVENTORY = [
    ("brick", "3005 3004 3622 3010 3009 3008 3003 3002 3001 2456 3007 3065 3066 3067a 2357 3245a 2454a 3754"),
    ("plate", "3024 3023 3623 3710 3666 3460 3022 3021 3020 3795 3034 3031 3032 3035 3958 41539 3176 2817"),
    ("tile", "3070b 3069b 63864 2431 6636 4162 3068b 26603 87079 69729"),
    ("technic-brick", "6541 3700 32000 3701 3894 3702 2730 3895 32018 3703 32064b 32064a"),
    ("axle", "3704 4519 3705 32073 3706 44294 3707 60485 3737 3708 24316 87083 15462 55013 32062"),
    ("axle-connector", "6538a 6536 41678 32039 26287"),
    ("bush", "3713 4265a 6577 32123a 32123b"),
    ("pin", "3673 4459 2780 61332 6558 32556 42924 4274 43093 3749 32054"),
    ("liftarm", "43857 32523 32316 32524 40490 32525 41239 32278 6632 32449 32063 32065 32140 32526 32056 32348 32271 60483"),
    ("gear", "3647 10928 4019 94925 3648b 3649 69778 69779 32270 32269 6589 32198 4716 27938 15457 6542b 18946 76019 3743"),
    ("clutch", "46834 46835"),
    ("turntable", "3680 3679 3680c02 3403 3404 3403c01 61485 30658 61485c01 48452 48168 99009 99010 18939 18938"),
    ("round-with-axle-hole", "4032a 4032b 3941 6143 15469 6222 87081 60474 11213 74611 30367b 3062b 6141"),
    ("round-large", "6177 74611 11213 98606 3961 50990a 50990b 44375b 2598 2418b"),
    ("slope", "3040b 3039 3038 3037 3043 3665a 3660a 4286 3298 4161 3297 3747b 2449"),
    ("transparent-wall-candidate", "4864b 2362b 87544 4215b 60581 59349 3754 2454a 2408 2352 2598 2418b 20455 18729 20684 24248 3855b 2494"),
    ("hinge", "2429c01 2429 2430 3149dc01 3324dc01 3597 30383 30364 30365 30389b 18455"),
    ("ratchet-latch-coin", "70501a 70501b 70501c 70501d 70501 96904 96905 96906 96907 604615 65128"),
    ("baseplate", "3811"),
]


def fmt_tech(t):
    return "; ".join(f"{x['kind']}@({x['pos'][0]:g},{x['pos'][1]:g},{x['pos'][2]:g})"
                     f" ax({x['axis'][0]:g},{x['axis'][1]:g},{x['axis'][2]:g})" for x in t)


def stud_grid(studs):
    if not studs:
        return ""
    import numpy as np
    P = np.array([s["pos"] for s in studs])
    A = {tuple(s["axis"]) for s in studs}
    return (f"x {P[:,0].min():g}..{P[:,0].max():g}, y {P[:,1].min():g}..{P[:,1].max():g}, "
            f"z {P[:,2].min():g}..{P[:,2].max():g}; axes {sorted(A)}")


def main():
    lib = Library()
    rows, full = [], []
    for cat, names in INVENTORY:
        for n in names.split():
            f = n + ".dat"
            try:
                r = analyse(lib, f)
            except FileNotFoundError:
                print("missing", f, file=sys.stderr)
                continue
            full.append({"category": cat, **r})
            holes = [t for t in r["technic"] if t["kind"].startswith("technic-hole")]
            axles = [t for t in r["technic"] if t["kind"] == "technic-axle"]
            rows.append({
                "category": cat, "file": f, "description": r["description"],
                "ldraw_org": r["ldraw_org"], "unofficial": "yes" if r["unofficial"] else "no",
                "bbox_min": " ".join(f"{v:g}" for v in r.get("bbox_min", [])),
                "bbox_max": " ".join(f"{v:g}" for v in r.get("bbox_max", [])),
                "size": " ".join(f"{v:g}" for v in r.get("size", [])),
                "studs": len(r["studs"]), "stud_positions": stud_grid(r["studs"]),
                "antistud_tubes": len(r["antistud_tubes"]),
                "technic_holes": len(holes), "technic_axles": len(axles),
                "technic_features": fmt_tech(r["technic"]),
                "tooth_primitives": r["gear_teeth_primitives"],
                "clutch_rings": len(r["clutch_rings"]),
            })
    with open(os.path.join(OUT, "parts.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(OUT, "parts_features.json"), "w") as fh:
        json.dump(full, fh, indent=1)
    print(len(rows), "parts written")


if __name__ == "__main__":
    main()
