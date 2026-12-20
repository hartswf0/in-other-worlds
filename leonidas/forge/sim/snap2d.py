#!/usr/bin/env python3
"""2-D snapshot sheet (x-y plane, y up) of a recorded run: parts as rectangles, balls as circles."""
import sys, os, math, json
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene as S
import cycles as C
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import mpd

def sheet(mpd_path, seed, turns, out_png, n_frames=24, balls=8, x0=0, y0=95, cap=0.05, xlim=(-140, 160), ylim=(-200, 260), boxes=None, y_out=100.0, rest_deg=0.0, slopes=()):
    rec = []
    m = C.Machine(mpd_path, seed, lambda rng: C.column(rng, balls, x0, y0), cap, record=rec, boxes=boxes, y_out=y_out, rest_deg=rest_deg, slopes=slopes)
    res = []
    for k in range(turns):
        r = m.cycle(); res.append(r["result"] + "(%d)" % r["out"])
        if r["result"] in ("JAM", "SIMFAULT"): break
    stat, rot = [], []
    if boxes is not None:
        for pid, b0, b1, r in boxes:
            (rot if r else stat).append((np.array(b0, float), np.array(b1, float), pid))
    else:
        for p in mpd.flatten(mpd_path):
            if p["part"] in ("3707.dat", "3713.dat"): continue
            b0, b1 = mpd.world_box(p, body_only=True)
            (rot if "rotor.ldr" in p["via"] else stat).append((b0, b1, p["id"]))
    idx = np.linspace(0, len(rec) - 1, n_frames).astype(int)
    cols = 6; rows = math.ceil(n_frames / cols)
    fig, axs = plt.subplots(rows, cols, figsize=(cols * 3, rows * 4.2))
    diam = [b[0] / 0.4 for b in m.balls]
    for ax, i in zip(axs.flat, idx):
        t, ang, bp, polys = rec[i]
        for b0, b1, pid in stat:
            if b1[2] < -9 or b0[2] > 39: continue          # side walls (out of plane) not drawn
            ax.add_patch(Rectangle((b0[0], -b1[1]), b1[0] - b0[0], b1[1] - b0[1], fc="#bbb", ec="#555", lw=0.4))
        for q in polys:
            ax.add_patch(plt.Polygon(np.array(q), fc="#d33", ec="#600", lw=0.4, alpha=0.8))
        for nm, A, B, z0, z1, t in slopes:
            ax.plot([A[0], B[0]], [A[1], B[1]], color="#555", lw=2)
        for k, p in enumerate(bp):
            ax.add_patch(Circle((p[0], -p[1]), diam[k] / 2, fc="#3a6", ec="k", lw=0.4, alpha=0.8))
            ax.text(p[0], -p[1], str(k), fontsize=6, ha="center", va="center")
        ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
        ax.set_title("t=%.2f s  %.0f deg" % (t, math.degrees(ang)), fontsize=8)
    fig.suptitle("%s seed %d: %s" % (os.path.basename(mpd_path or "boxes"), seed, " ".join(res)), fontsize=10)
    fig.tight_layout(); fig.savefig(out_png, dpi=70)
    return res

if __name__ == "__main__":
    print(sheet(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
