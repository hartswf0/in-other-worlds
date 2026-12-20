#!/usr/bin/env python3
"""Exploration geometry (boxes, not parts) for the rotor redesign.  Results are exploration only.

Coordinates: x right, Y up (LDraw y = -Y), rotor axle at (0,0), channel z -10..40, rotor z -5..35.
Arm k points at angle 90k deg; canonical arm (pointing +x): u in [0,L], v in [-a,a];
lip on the ccw face: u in [L-w, L], v in [a, a+h]; lip on the cw face (if both): v in [-a-h, -a].
"""
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cycles as C

def rot(u, v, k):
    return [(u, v), (-v, u), (-u, -v), (v, -u)][k % 4]

def rect(u0, u1, v0, v1, k):
    pts = [rot(u, v, k) for u in (u0, u1) for v in (v0, v1)]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)

def geometry(P):
    boxes = []
    zr = (-5, 35)
    def add(name, x0, x1, Y0, Y1, z0, z1, is_rot):
        boxes.append((name, (x0, -Y1, z0), (x1, -Y0, z1), is_rot))
    add("HUB", -P["a"], P["a"], -P["a"], P["a"], *zr, True)
    for k in range(4):
        L, a, h, w = P["L"][k], P["a"], P["h"][k], P["w"]
        x0, x1, y0, y1 = rect(0, L, -a, a, k); add("ARM%d" % k, x0, x1, y0, y1, *zr, True)
        if h > 0:
            x0, x1, y0, y1 = rect(L - w, L, a, a + h, k); add("LIPC%d" % k, x0, x1, y0, y1, *zr, True)
            if P.get("both"):
                x0, x1, y0, y1 = rect(L - w, L, -a - h, -a, k); add("LIPW%d" % k, x0, x1, y0, y1, *zr, True)
    # channel side walls (out of plane)
    add("NEAR", -200, 200, -250, 400, -30, -10, False)
    add("FAR", -200, 200, -250, 400, 40, 60, False)
    tx0, tx1, YB = P["tube"][0], P["tube"][1], P["YB"]
    add("TUBEL", tx0 - 20, tx0, P.get("YBL", YB), 400, -10, 40, False)
    add("TUBER", tx1, tx1 + 20, YB, 400, -10, 40, False)
    for extra in P.get("static", []):
        add(*extra, False)
    return boxes

def run(P, seeds, turns=5, balls=8, cap=0.5, verbose=False):
    tally = {}
    rows = []
    for s in seeds:
        m = C.Machine(None, s, lambda rng: C.column(rng, balls, P["x0"], P.get("Ycol", P["YB"] + 8)), cap, boxes=geometry(P),
                      y_out=P.get("y_out", 100.0), rest_deg=P.get("rest", 0.0),
                      slopes=[("SLOPE%d" % i, A, B, -10, 40, 6) for i, (A, B) in enumerate(P.get("slopes", []))])
        res = []
        for t in range(turns):
            r = m.cycle(); res.append(r)
            if r["result"] in ("JAM", "SIMFAULT"): break
        key = " ".join("%s%d" % (r["result"][:2], r["out"]) for r in res)
        rows.append((s, key, max(r["pen_mm"] for r in res)))
        for r in res[1:]:
            tally[r["result"]] = tally.get(r["result"], 0) + 1
        if verbose: print(s, key, flush=True)
    return tally, rows

BASE = dict(a=20, L=[80, 82, 80, 86], h=[8, 10, 8, 10], w=20, both=True, tube=(-30, 30), YB=96, x0=0)
if __name__ == "__main__":
    P = dict(BASE); P.update(json.loads(sys.argv[1]) if len(sys.argv) > 1 else {})
    s0, s1 = (int(v) for v in (sys.argv[2] if len(sys.argv) > 2 else "1000:1006").split(":"))
    t, rows = run(P, range(s0, s1), verbose=True)
    print("TALLY (cycles 2..):", t)

def snap(P, seed, png, turns=3):
    import snap2d
    return snap2d.sheet(None, seed, turns, png, boxes=geometry(P), x0=P["x0"], y0=P.get("Ycol", P["YB"] + 8), y_out=P.get("y_out", 100.0), rest_deg=P.get("rest", 0.0),
                       slopes=[("SLOPE%d" % i, A, B, -10, 40, 6) for i, (A, B) in enumerate(P.get("slopes", []))])
