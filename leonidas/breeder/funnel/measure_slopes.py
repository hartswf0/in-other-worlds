"""Measure the slope-face angles of LEGO slope bricks from LDraw geometry (type 3/4 polygons).
For each part: area-weighted histogram of face tilt from horizontal (deg), for non-horizontal,
non-vertical faces; report the dominant tilt, the part's bbox (LDU) and the stack envelope angle
atan(body height / horizontal run of the slope face)."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, "/home/user/in-other-worlds/leonidas/forge/facts/tools")
from ldraw_bbox import Library, classify

lib = Library()

def polys(name, M=np.eye(3), T=np.zeros(3), depth=0, out=None):
    out = [] if out is None else out
    path = lib.find(name)
    for line in open(path, encoding="utf-8", errors="replace"):
        tok = line.split()
        if not tok:
            continue
        if tok[0] == "1" and len(tok) >= 15:
            x, y, z = map(float, tok[2:5]); a, b, c, d, e, f, g, h, i = map(float, tok[5:14])
            sub = " ".join(tok[14:])
            if "stud" in sub.lower() and depth == 0:
                pass
            M2 = M @ np.array([[a, b, c], [d, e, f], [g, h, i]]); T2 = M @ np.array([x, y, z]) + T
            try:
                polys(sub, M2, T2, depth + 1, out)
            except FileNotFoundError:
                pass
        elif tok[0] in ("3", "4"):
            n = int(tok[0]); P = np.array(list(map(float, tok[2:2 + 3 * n]))).reshape(n, 3)
            out.append(P @ M.T + T)
    return out

PARTS = {"3039": "Slope 45 2x2", "3298": "Slope 33 3x2", "4286": "Slope 33 3x1", "60481": "Slope 65 2x1x2",
         "4460a": "Slope 75 2x1x3", "3684a": "Slope 75 2x2x3", "3040b": "Slope 45 2x1", "60477": "Slope 18 4x1",
         "3660a": "Slope 45 2x2 inverted", "2449": "Slope 75 2x1x3 inverted"}
res = {}
for pid, nm in PARTS.items():
    try:
        P = polys(pid + ".dat")
    except FileNotFoundError:
        res[pid] = "missing"; continue
    V = np.vstack(P)
    hist = {}
    for poly in P:
        tris = [(poly[0], poly[k], poly[k + 1]) for k in range(1, len(poly) - 1)]
        for a, b, c in tris:
            nrm = np.cross(b - a, c - a); A = np.linalg.norm(nrm) / 2
            if A < 1e-6:
                continue
            nrm /= np.linalg.norm(nrm)
            tilt = math.degrees(math.acos(min(1, abs(nrm[1]))))   # LDraw Y is vertical
            if 1 < tilt < 89:
                k = round(tilt, 1); hist[k] = hist.get(k, 0) + A
    top = sorted(hist.items(), key=lambda kv: -kv[1])[:3]
    lo, hi = V.min(0), V.max(0)
    tilt = top[0][0] if top else None
    res[pid] = {"name": nm, "bbox_ldu": [lo.round(2).tolist(), hi.round(2).tolist()],
                "dominant_face_tilt_deg": tilt, "face_tilt_area_top3": [(k, round(v, 1)) for k, v in top]}
    print(pid, nm, "tilt", top, "bbox", lo.round(1), hi.round(1))
json.dump(res, open(os.path.join(os.path.dirname(__file__), "slopes_measured.json"), "w"), indent=1)
