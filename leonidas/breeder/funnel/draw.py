"""Top view + section of a genome's hopper floor (cover, throat, slope staircase) and rotor -> PNG."""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom as G  # noqa: E402
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon, Rectangle, Circle  # noqa: E402


def draw(spec, title, ax_top, ax_side):
    f, t, z = spec["foot"], spec["throat"], spec["z"]
    ext = max(spec["rotor"]["R"] + 20, max(abs(v) for v in f) + 10)
    xs = np.linspace(-ext, ext, 300)
    X, Y = np.meshgrid(xs, xs)
    H = G.surface_height(spec, X, Y)
    Hm = np.where(np.isfinite(H), H, np.nan)
    im = ax_top.imshow(Hm, origin="lower", extent=[-ext, ext, -ext, ext], cmap="YlOrBr", alpha=0.85)
    plt.colorbar(im, ax=ax_top, label="floor height above deck (mm)", shrink=0.8)
    r = spec["rotor"]
    for poly in G.rotor_pieces(r["N"], r["w"], r["l"], r["R"], r.get("r_out")):
        ax_top.add_patch(Polygon(poly, closed=True, fc="#1f5fbf", alpha=0.35, ec="#1f5fbf"))
    ax_top.add_patch(Rectangle((t[0], t[2]), t[1] - t[0], t[3] - t[2], fill=False, ec="k", lw=2, label="throat"))
    e = spec["exit_hole"]
    ax_top.add_patch(Rectangle((e[0], e[2]), e[1] - e[0], e[3] - e[2], fill=False, ec="#c0392b", lw=2, ls="--", label="exit hole"))
    ax_top.add_patch(Rectangle((f[0], f[2]), f[1] - f[0], f[3] - f[2], fill=False, ec="#555", lw=1, label="hopper footprint"))
    ax_top.annotate("", xy=(0, r["R"] + 8), xytext=(r["R"] + 8, 0),
                    arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0.4", color="#1f5fbf"))
    ax_top.set_aspect("equal")
    ax_top.set_xlim(-ext, ext)
    ax_top.set_ylim(-ext, ext)
    ax_top.set_title(title, fontsize=9)
    ax_top.legend(fontsize=7, loc="lower left")
    ax_top.set_xlabel("x (mm)")
    # section along y = throat centre and along x = throat centre
    cy, cx = (t[2] + t[3]) / 2, (t[0] + t[1]) / 2
    xs2 = np.linspace(f[0] - 4, f[1] + 4, 400)
    ax_side.plot(xs2, G.surface_height(spec, xs2, np.full_like(xs2, cy)), color="#b35900", label="section along x (y = throat centre)")
    ys2 = np.linspace(f[2] - 4, f[3] + 4, 400)
    ax_side.plot(ys2, G.surface_height(spec, np.full_like(ys2, cx), ys2), color="#1f5fbf", label="section along y (x = throat centre)")
    ax_side.axhline(z["rotor_top"], color="#555", ls=":", lw=1, label="rotor top")
    ax_side.axhline(z["cover_bot"], color="#999", ls="--", lw=1, label="cover underside")
    ax_side.set_aspect("equal")
    ax_side.set_ylim(-5, max(z["funnel_top"], z["cover_top"]) + 15)
    ax_side.set_xlabel("mm")
    ax_side.set_ylabel("z above deck (mm)")
    ax_side.legend(fontsize=7)
    ax_side.grid(alpha=0.3)


def main():
    best = json.load(open(os.path.join(HERE, "best_genome.json")))["genome"]
    specs = [(G.spec_from_genome(best), "evolved champion"), (G.ref_spec(), "arena ref_wheel (baseline)"),
             (G.spec_from_genome(G.naive_spec()), "naive 45-deg funnel (baseline)")]
    fig, ax = plt.subplots(2, 3, figsize=(17, 10))
    for k, (s, title) in enumerate(specs):
        p = s.get("params") or {}
        sub = (f"\nN={s['rotor']['N']} pocket {s['rotor']['w']}x{s['rotor']['l']}x{s['rotor']['h']} R={s['rotor']['R']} "
               f"throat {s['throat'][1]-s['throat'][0]:.0f}x{s['throat'][3]-s['throat'][2]:.0f} gear {s['gear']} {s['speed_dps']} dps")
        draw(s, title + sub, ax[0, k], ax[1, k])
    plt.tight_layout()
    plt.savefig(os.path.join(HERE, "geometry.png"), dpi=110)


if __name__ == "__main__":
    main()
