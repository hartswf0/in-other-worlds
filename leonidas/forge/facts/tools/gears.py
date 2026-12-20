#!/usr/bin/env python3
"""Count gear teeth from LDraw geometry and measure outer radius.

Axis: the axis of the gear's Technic axle-hole feature (from ldraw_bbox); if
none is found (e.g. 3648b models its hole inline) the thinnest bbox direction.
Centre: the bounding-box centre.  Radius = distance from that axis line.
Outer radius = max vertex radius.
Teeth (geometry): take vertices within TIP_TOL LDU of the outer radius, sort
their angles; a tooth tip shows as 1 or 2 angular clusters, and the gaps
between teeth are the largest gaps, so teeth = number of gaps > 0.6 * max gap.
Teeth (primitives): number of distinct "tooth*.dat" ("Single Tooth for
Technic Gear ...") references.  Not valid for worms or single-bevel gears.

Usage: python3 gears.py [--json] PART.dat ...
"""
import json
import sys

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from ldraw_bbox import Library, dedupe, hole_lines  # noqa: E402

TIP_TOL = 0.6     # LDU
GAP_DEG = 4.0     # degrees (only for the raw tip-cluster count)


def gear_axis(lib, name):
    V, feats = lib.flatten(name)
    lines = hole_lines(dedupe(feats))
    holes = [L for L in lines if "axle" in L["kind"] or L["kind"].startswith("technic-hole")]
    if not holes:
        # fallback: thinnest bounding-box direction, centre of the box
        lo, hi = V.min(axis=0), V.max(axis=0)
        k = int(np.argmin(hi - lo))
        ax = np.zeros(3); ax[k] = 1.0
        return V, ax, (lo + hi) / 2, "bbox-thinnest"
    # choose the hole line nearest the origin (centre of the gear)
    L = min(holes, key=lambda L: np.linalg.norm(L["pos"] - (L["pos"] @ L["axis"]) * L["axis"]))
    return V, L["axis"], L["pos"], "axle-hole feature"


def analyse(lib, name):
    V, ax, c, how = gear_axis(lib, name)
    desc, org = lib.header(name)
    out = {"file": name, "description": desc}
    if ax is None:
        out["error"] = "no axle hole found"
        return out
    ax = ax / np.linalg.norm(ax)
    # radial centre: centre of the bounding box (the axle-hole feature fixes the axis direction)
    lo, hi = V.min(axis=0), V.max(axis=0)
    c = (lo + hi) / 2
    d = V - c
    along = d @ ax
    perp = d - np.outer(along, ax)
    rad = np.linalg.norm(perp, axis=1)
    rmax = float(rad.max())
    # basis in the plane
    e1 = np.cross(ax, [1.0, 0, 0])
    if np.linalg.norm(e1) < 1e-6:
        e1 = np.cross(ax, [0, 0, 1.0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(ax, e1)
    tip = rad >= rmax - TIP_TOL
    ang = np.degrees(np.arctan2(perp[tip] @ e2, perp[tip] @ e1)) % 360
    ang = np.unique(np.round(ang, 3))
    ang.sort()
    gaps = np.diff(np.concatenate([ang, [ang[0] + 360]]))
    clusters = int((gaps > GAP_DEG).sum())
    # teeth from tip clusters: a tooth tip may show as 1 cluster (pointed
    # tip) or 2 clusters (two tip corners).  Gaps between teeth are the
    # largest gaps; count gaps > 0.6 * largest gap.
    teeth_geom = int((gaps > 0.6 * gaps.max()).sum())
    _V, feats = lib.flatten(name)
    teeth_prims = len([f for f in dedupe(feats) if f["kind"] == "gear-tooth"])
    out.update({
        "axis": [round(float(x), 4) for x in ax],
        "centre": [round(float(x), 3) for x in c],
        "outer_radius": round(rmax, 3),
        "thickness_along_axis": round(float(along.max() - along.min()), 3),
        "axis_from": how,
        "tip_vertex_clusters": clusters,
        "teeth_from_tip_gaps": teeth_geom,
        "tooth_primitives": teeth_prims,
    })
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lib = Library()
    res = [analyse(lib, a) for a in args]
    if "--json" in sys.argv:
        json.dump(res, sys.stdout, indent=1)
        print()
    else:
        for r in res:
            print(r)


if __name__ == "__main__":
    main()
