#!/usr/bin/env python3
"""Cut the marks out of the Volume 02 sheets and the single-emblem images.

Each mark is saved as two alpha masks: the ink layer (dark, low chroma) and the accent layer (the family colour).
A page can then paint either layer in any colour with CSS mask-image, so one mark can live in every world.
Cutting is by rule (ground distance, row and column bands); nothing is redrawn. Source: field-atlas/media."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SHEETS = [("V022", 1, 49), ("V021", 2, 57), ("V020", 3, 65), ("V019", 4, 73), ("V017", 5, 81), ("V016", 6, 89)]
NAMES = """The Mold|The Impression|Factum|The Useful Fiction|The Performative|The Cast-Off|Word / Deed|The Consequence|As If|The Subjunctive Mood|Alternity|The Conditional|Otherwise|The Not-Yet|Different Gravity|A Changed Rule|The Plough|The Stanza|Version|The New Verse|Boustrophedon|The Room Within|Refrain|The Pivot|Rewording|Transmutation|Carried Across|Operative Translation|The Surplus|Unearned Affordance|Translation Loss|Untranslated|In-Play|Spoil-Sport|The Screen Is a Court|A Situation|Change the Die|The Playground Moves|Liminal Interval|The Guest Rule|Cosmos|No-Place|The Spell|Worlds Make Us|The Other Speaks|The Turning Tool|The Pluriverse|World in the Making""".split("|")
EMBLEMS = [("V009", 5, "The route that crosses itself"), ("V011", 4, "Passage through three arches"), ("V027", 6, "An unfinished hexagonal world"),
           ("V030", 2, "A sphere with a crescent opening"), ("V032", 4, "A doorway cut through film")]


def bands(v, t, gap):
    out, s, last = [], None, None
    for i, x in enumerate(list(v) + [0]):
        if x >= t:
            if s is None: s = i
            last = i
        elif s is not None and i - last > gap:
            out.append((s, last + 1)); s = None
    return out


def loops(mask):
    """Outline a binary mask as closed polygons. Vertices sit on the midpoints of boundary pixel edges, so stair-steps become straight diagonals."""
    import numpy as np
    m = np.pad(mask.astype(bool), 1); nxt = {}
    ys, xs = np.nonzero(m)
    for y, x in zip(ys.tolist(), xs.tolist()):  # directed unit edges, filled cell on the left
        if not m[y - 1, x]: nxt.setdefault((x, y), []).append((x + 1, y))
        if not m[y, x + 1]: nxt.setdefault((x + 1, y), []).append((x + 1, y + 1))
        if not m[y + 1, x]: nxt.setdefault((x + 1, y + 1), []).append((x, y + 1))
        if not m[y, x - 1]: nxt.setdefault((x, y + 1), []).append((x, y))
    out = []
    while nxt:
        start = next(iter(nxt)); cur = start; prev = None; pts = []
        while True:
            opts = nxt[cur]
            if len(opts) > 1 and prev is not None:  # at a pinch point turn left-most to keep loops separate
                dx, dy = cur[0] - prev[0], cur[1] - prev[1]
                opts.sort(key=lambda q: -((q[0] - cur[0]) * dy - (q[1] - cur[1]) * dx))
            n = opts.pop(0)
            if not opts: del nxt[cur]
            pts.append(((cur[0] + n[0]) / 2 - 1, (cur[1] + n[1]) / 2 - 1)); prev, cur = cur, n
            if cur == start and (start not in nxt or True): break
        out.append(pts)
    return out


def simplify(pts, eps):
    def dp(p):
        if len(p) < 3: return p
        (x0, y0), (x1, y1) = p[0], p[-1]; L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5 or 1e-9
        k, d = max(((i, abs((x1 - x0) * (y0 - q[1]) - (x0 - q[0]) * (y1 - y0)) / L) for i, q in enumerate(p[1:-1], 1)), key=lambda t: t[1])
        return dp(p[:k + 1])[:-1] + dp(p[k:]) if d > eps else [p[0], p[-1]]
    far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
    return dp(pts[:far + 1])[:-1] + dp(pts[far:] + [pts[0]])[:-1]


def trace(layer, off, scale, eps=.9):
    d = []
    for lp in loops(layer):
        area = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(lp, lp[1:] + lp[:1]))) / 2
        if area < 5: continue
        q = simplify(lp, eps)
        if len(q) < 3: continue
        d.append("M" + "L".join("%g %g" % (round((x + off[0]) * scale, 1), round((y + off[1]) * scale, 1)) for x, y in q) + "Z")
    return "".join(d)


def save(a, m, box, stem, out, size=192, acc_rule=None):
    import numpy as np
    from PIL import Image
    y0, y1, x0, x1 = box
    crop, mk = a[y0:y1, x0:x1].astype(float), m[y0:y1, x0:x1]
    mx, mn = crop.max(2), crop.min(2)
    acc = mk & (acc_rule(crop) if acc_rule else (mx - mn) > 45)
    ink = mk & ~acc
    side = max(y1 - y0, x1 - x0) + 8
    off = ((side - (x1 - x0)) / 2, (side - (y1 - y0)) / 2); files, paths = [], {}
    for name, layer in (("ink", ink), ("acc", acc)):
        if layer.sum() < 12: continue
        g = Image.new("L", (side, side), 0)
        g.paste(Image.fromarray((layer * 255).astype("uint8")), (int(off[0]), int(off[1])))
        g = g.resize((size, size), Image.LANCZOS)
        im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); im.putalpha(g)
        im.save(out / ("%s-%s.png" % (stem, name)), optimize=True); files.append(name)
        paths[name] = trace(layer, off, 100 / side)
    (out / (stem + ".svg")).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" fill-rule="evenodd"><path class="ink" fill="currentColor" d="%s"/>%s</svg>\n' % (
        paths.get("ink", ""), '<path class="acc" fill="var(--fc,#2550cc)" d="%s"/>' % paths["acc"] if "acc" in paths else ""))
    return files, paths


EXTRA = [  # (sheet, row y-ranges, column x-ranges, family or None, set name, names, accent rule)
 ("V001", [(160, 445), (600, 870)], [(30, 300), (320, 575), (600, 850), (875, 1125), (1150, 1420)], None, "Ten marks (earlier series)",
  "One Letter|Film Kept Off|Two Lists|Not Quite|Subjunctive|Stanza|Make the Means|Negative Mirror|Worlds Make Worlds|Potential Workshops", None),
 ("V057", [(55, 250), (415, 602)], [(20, 350), (380, 715), (745, 1085), (1115, 1445), (1475, 1805)], None, "Ten encounters (green and ochre)",
  "The Threshold|The Encounter|The Nested World|The Open World|The Variation|The Bridge|The Palimpsest|The Elsewhere|The Loop|The Constellation", lambda c: (c[..., 0] - c[..., 2]) > 60),
 ("V012", [(150, 332)], [(30, 255), (280, 505), (530, 765), (795, 1005), (1040, 1270), (1295, 1515)], 5, "Six relational forces",
  "Attraction / Repulsion|Concealment / Revelation|Anticipation / Interruption|Pursuit / Escape|Repetition / Deviation|Knowledge / Ignorance", None),
]


def cells(m, nrows, ncols, gap=40):
    rows = sorted(sorted(bands(m.sum(1), 1, 0), key=lambda b: b[0] - b[1])[:nrows])
    out = []
    for y0, y1 in rows:
        cols = [c for c in bands(m[y0:y1].sum(0), 1, gap) if c[1] - c[0] > 20]
        if len(cols) != ncols: return None, (y0, y1, cols)
        out += [(y0, y1, x0, x1) for x0, x1 in cols]
    return out, None


def build():
    import numpy as np
    from PIL import Image
    out = ROOT / "design/marks"; out.mkdir(parents=True, exist_ok=True)
    recs, skipped = [], []
    def load(vid):
        a = np.asarray(Image.open(ROOT / "field-atlas/media" / (vid + ".webp")).convert("RGB")).astype(int)
        return a, np.abs(a - np.median(a.reshape(-1, 3), 0)).sum(2) > 90
    def tight(m, y0, y1, x0, x1):
        ys = np.where(m[y0:y1, x0:x1].any(1))[0]; return (y0 + ys[0], y0 + ys[-1] + 1, x0, x1)
    for vid, fam, first in SHEETS:
        a, m = load(vid); cs, err = cells(m, 2, 4); assert cs, (vid, err)
        for k, c in enumerate(cs):
            n = first + k; layers, paths = save(a, m, tight(m, *c), "m%02d" % n, out)
            recs.append({"id": "m%02d" % n, "set": "Volume 02", "number": n, "name": NAMES[n - 49], "family": fam, "source": vid, "layers": layers, "paths": paths})
    for vid, fam, name in EMBLEMS:
        a, m = load(vid)
        y0, y1 = sorted(bands(m.sum(1), 1, 12), key=lambda b: b[0] - b[1])[0]
        xs = np.where(m[y0:y1].any(0))[0]
        layers, paths = save(a, m, (y0, y1, xs[0], xs[-1] + 1), "e" + vid[1:], out, 320)
        recs.append({"id": "e" + vid[1:], "set": "Emblems", "number": None, "name": name, "family": fam, "source": vid, "layers": layers, "paths": paths})
    for vid, rows, cols, fam, setname, names, rule in EXTRA:
        a, m = load(vid); k = 0; nm = names.split("|")
        for y0, y1 in rows:
            for x0, x1 in cols:
                xs = np.where(m[y0:y1, x0:x1].any(0))[0]
                sid = "x%s-%02d" % (vid[1:], k + 1); layers, paths = save(a, m, tight(m, y0, y1, x0 + xs[0], x0 + xs[-1] + 1), sid, out, acc_rule=rule)
                recs.append({"id": sid, "set": setname, "number": None, "name": nm[k], "family": fam, "source": vid, "layers": layers, "paths": paths}); k += 1
    (ROOT / "design/marks.json").write_text(json.dumps({"note": "Cut by rule from field-atlas/media, then outlined as polygons (tools/marks.py). ink = dark layer, acc = coloured layer. Paths are in a 100 x 100 box. Names are transcribed from the sheets.", "skipped": skipped, "marks": recs}, indent=1) + "\n")
    return recs


if __name__ == "__main__":
    print(len(build()))
