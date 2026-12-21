#!/usr/bin/env python3
"""Export a built candidate (export/machine.trace.json) to a real LDraw .mpd.

Every part whose name ends in _<LDrawID> (an ID the local library knows) is
placed as a type-1 line referencing the real LDraw part. The rotation is the
axis-aligned rotation that maps the part's exact LDraw bounding box onto the
sand3d bounding box (studs may be omitted in sand3d: the vertical extent may be
4 LDU shorter). Translation aligns the bottom face and the horizontal centre.
Parts without a known ID (declared custom parts) are listed as comments and
counted, so the .mpd shows exactly how much of the machine is real LEGO.

Usage: to_ldraw.py EXPORT_DIR/machine.trace.json OUT.mpd [--report OUT.json]

Coordinates: sand3d is metres, Z up. LDraw is LDU (0.4 mm), -Y up.
Mapping (x, y, z)_m -> (x, -z, y)/0.0004 LDU (a proper rotation, no mirror).
Rung: this is a geometric export of the simulated design, not a verified build;
connections (studs, pins, axles) are not checked here.
"""
import argparse
import itertools
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "forge", "facts", "tools"))
from ldraw_bbox import Library, DEFAULT_LIB  # noqa: E402

LDU = 0.0004
M2L = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)  # sand3d -> LDraw axes


def rotations():
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            R = np.zeros((3, 3))
            for i, (p, s) in enumerate(zip(perm, signs)):
                R[i, p] = s
            if round(np.linalg.det(R)) == 1:
                out.append(R)
    return out


ROTS = rotations()


def load_colours(lib_root):
    cols = []
    path = os.path.join(lib_root, "LDConfig.ldr")
    rx = re.compile(r"!COLOUR\s+(\S+)\s+CODE\s+(\d+)\s+VALUE\s+#([0-9A-Fa-f]{6})")
    for line in open(path, encoding="utf-8", errors="replace"):
        m = rx.search(line)
        if m and "TRANSPARENT" not in line.upper() and "ALPHA" not in line.upper():
            code = int(m.group(2))
            if code < 512:
                h = m.group(3)
                cols.append((code, tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))))
    return cols


def nearest_colour(material, cols):
    m = re.search(r"#([0-9A-Fa-f]{6})", material or "")
    if not m:
        return 71
    h = m.group(1)
    rgb = np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)])
    best = min(cols, key=lambda c: np.sum((np.array(c[1]) - rgb) ** 2))
    return best[0]


def leaves(node, out):
    kids = node.get("parts") or []
    if not kids and node.get("bbox"):
        out.append(node)
    for k in kids:
        leaves(k, out)
    return out


def all_parts(tr, trace_path):
    """Every physical part of the trace: the leaves, plus (fix 2026-12-21) the parts that are joint parents. A part
    used as a joint frame (`s3d.joint(..., on=local(part, ...))`) becomes a trace node WITH children, and its trace
    bbox is the union with its children, so leaves() alone dropped it from the export (ref_wheel's base0 plate, for
    one). Its own bbox is read from the GLB written next to the trace (glTF is Y-up: sand3d (x, y, z) = (X, -Z, Y))."""
    out = leaves(tr, [])
    parents = []

    def walk(n):
        for k in n.get("parts") or []:
            if k.get("parts") and k.get("volume"):
                parents.append(k)
            walk(k)
    walk(tr)
    if not parents:
        return out, []
    unresolved = []
    glb = os.path.splitext(os.path.splitext(trace_path)[0])[0] + ".glb"
    try:
        import trimesh
        sc = trimesh.load(glb)
        names = set(sc.graph.nodes_geometry)
    except Exception as e:  # no GLB: report the parents as unresolved
        return out, [{"part": p["name"], "why": f"no GLB ({e!r})"[:200]} for p in parents]
    for p in parents:
        if p["name"] not in names:
            unresolved.append({"part": p["name"], "why": "not a GLB geometry node"})
            continue
        T, g = sc.graph[p["name"]]
        m = sc.geometry[g].copy()
        m.apply_transform(T)
        lo, hi = m.bounds
        bb = [[float(lo[0]), float(-hi[2]), float(lo[1])], [float(hi[0]), float(-lo[2]), float(hi[1])]]
        out.append(dict(p, bbox=bb, parts=[], own_bbox_from="glb"))
    return out, unresolved


def place(lib, pid, bb_m):
    V, _ = lib.flatten(pid + ".dat")
    lo, hi = V.min(0), V.max(0)
    # target box in LDraw axes
    c = np.array(bb_m) @ M2L.T / LDU
    tlo, thi = c.min(0), c.max(0)
    text = thi - tlo
    best = None
    for R in ROTS:
        corners = np.array(list(itertools.product(*zip(lo, hi)))) @ R.T
        rlo, rhi = corners.min(0), corners.max(0)
        ext = rhi - rlo
        for studs in (0.0, 4.0):
            e2 = ext.copy()
            e2[1] -= studs  # vertical (LDraw Y) may lose the 4 LDU studs
            err = np.abs(e2 - text).max()
            upright = 0 if np.allclose(R @ [0, 1, 0], [0, 1, 0]) else 1
            ident = 0 if np.allclose(R, np.eye(3)) else 1
            key = (round(err, 2), studs, upright, ident)
            if best is None or key < best[0]:
                best = (key, R, rlo, rhi, studs)
    (err, studs, _, _), R, rlo, rhi, studs = best[0], best[1], best[2], best[3], best[4]
    # align bottom (max LDraw Y) and the horizontal centres
    T = np.zeros(3)
    T[0] = (tlo[0] + thi[0]) / 2 - (rlo[0] + rhi[0]) / 2
    T[2] = (tlo[2] + thi[2]) / 2 - (rlo[2] + rhi[2]) / 2
    T[1] = thi[1] - rhi[1]
    return R, T, err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("trace")
    ap.add_argument("out")
    ap.add_argument("--report")
    ap.add_argument("--lib", default=DEFAULT_LIB)
    ap.add_argument("--names", action="store_true", help="write '0 // part <name>' before each part line (viewer)")
    a = ap.parse_args()
    lib = Library(a.lib)
    cols = load_colours(a.lib)
    tr = json.load(open(a.trace))
    parts, unresolved = all_parts(tr, a.trace)
    lines = [f"0 FILE {os.path.basename(a.out)}", f"0 {tr.get('name', 'machine')} (LEONIDAS breeder export)",
             "0 Name: " + os.path.basename(a.out), "0 Author: LEONIDAS to_ldraw.py (geometric export of a simulated design)"]
    rep = {"real": 0, "custom": [], "unmatched": [], "max_fit_err_ldu": 0.0, "joint_parents_unresolved": unresolved}
    for u in unresolved:   # a part we could not place is counted as not real LEGO (honest: it is missing)
        rep["custom"].append(u["part"])
        lines.append(f"0 // CUSTOM (joint parent, own bbox unknown): {u['part']}")
    for p in parts:
        name = p["name"]
        tok = name.split("_")[-1] if "_" in name else ""
        cands = [tok] + ([tok[:-3]] if len(tok) > 4 and re.search(r"\d{3}$", tok) else [])
        pid = None
        for cand in cands:
            if not cand:
                continue
            try:
                lib.find(cand + ".dat")
                pid = cand
                break
            except FileNotFoundError:
                pass
        if not pid or name.startswith("marker"):
            if not name.startswith("marker"):
                rep["custom"].append(name)
                lines.append(f"0 // CUSTOM (not real LEGO): {name} bbox_mm={np.round(np.array(p['bbox'])*1000,1).tolist()}")
            continue
        R, T, err = place(lib, pid, p["bbox"])
        rep["max_fit_err_ldu"] = max(rep["max_fit_err_ldu"], float(err))
        if err > 2.0:
            rep["unmatched"].append({"part": name, "id": pid, "fit_err_ldu": round(float(err), 2)})
        col = nearest_colour(p.get("material"), cols)
        r = R.flatten()
        nums = " ".join(f"{v:g}" for v in [*np.round(T, 2), *r])
        if a.names:
            lines.append(f"0 // part {name}")
        lines.append(f"1 {col} {nums} {pid}.dat")
        rep["real"] += 1
    lines.append("0 NOFILE")
    open(a.out, "w").write("\n".join(lines) + "\n")
    rep["total_parts"] = rep["real"] + len(rep["custom"])
    rep["real_fraction"] = round(rep["real"] / rep["total_parts"], 3) if rep["total_parts"] else 0
    if a.report:
        json.dump(rep, open(a.report, "w"), indent=1)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in rep.items()}))


if __name__ == "__main__":
    main()
