#!/usr/bin/env python3
"""Read an LDraw .mpd and flatten it to placed parts (world transform, colour, step).

Submodels (0 FILE ... 0 NOFILE) are expanded; each placed part keeps the path of
submodel names it came through (e.g. ("rotor.ldr",)) so tools can tell the
rotating assembly from the frame.  Uses the Observer's resolver
(forge/facts/tools/ldraw_bbox.py) for part boxes and descriptions.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "facts", "tools"))
import ldraw_bbox as LB  # noqa: E402

_LIB = None
def lib():
    global _LIB
    if _LIB is None:
        _LIB = LB.Library()
    return _LIB

def read_mpd(path):
    files, order, cur = {}, [], None
    for raw in open(path):
        l = raw.strip()
        if l.startswith("0 FILE "):
            cur = l[7:].strip().lower(); files[cur] = []; order.append(cur)
        elif l.startswith("0 NOFILE"):
            cur = None
        elif cur is not None:
            files[cur].append(l)
    return files, order

def flatten(path):
    files, order = read_mpd(path)
    out = []
    def walk(name, M, t, color, via, step0):
        step = step0
        for l in files[name]:
            if l.startswith("0 STEP"):
                step += 1; continue
            tok = l.split()
            if not tok or tok[0] != "1":
                continue
            c = int(tok[1]); c = color if c == 16 else c
            v = [float(x) for x in tok[2:14]]
            pt = np.array(v[0:3]); R = np.array(v[3:12]).reshape(3, 3)
            ref = " ".join(tok[14:]).lower()
            Mw, tw = M @ R, M @ pt + t
            rot_ok = np.all(np.isin(np.round(R, 9), (-1.0, 0.0, 1.0))) and abs(abs(np.linalg.det(R)) - 1) < 1e-9
            if ref in files:
                walk(ref, Mw, tw, c, via + (ref,), step)
            else:
                out.append(dict(part=ref, color=c, R=Mw, t=tw, via=via, step=step, axis_aligned=bool(rot_ok),
                                line=l))
        return step
    walk(order[0], np.eye(3), np.zeros(3), 16, (), 1)
    for i, p in enumerate(out):
        p["id"] = "P%03d" % (i + 1)
    return out

def local_bbox(part):
    r = LB.analyse(lib(), part)
    return np.array(r["bbox_min"]), np.array(r["bbox_max"]), r.get("description", "")

def world_box(p, body_only=False):
    lo, hi, _ = local_bbox(p["part"])
    lo = lo.copy()
    if body_only and lo[1] < 0 <= hi[1] and lo[1] >= -4.0001 and hi[1] > 0:
        lo[1] = 0.0           # drop the 4-LDU stud layer above y=0 of a brick/plate
    corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    w = corners @ p["R"].T + p["t"]
    return w.min(0), w.max(0)

def resolves(part):
    return lib().find(part) is not None
