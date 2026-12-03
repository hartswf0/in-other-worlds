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


def save(a, m, box, stem, out, size=192):
    import numpy as np
    from PIL import Image
    y0, y1, x0, x1 = box
    crop, mk = a[y0:y1, x0:x1].astype(float), m[y0:y1, x0:x1]
    mx, mn = crop.max(2), crop.min(2)
    acc = mk & ((mx - mn) > 45)
    ink = mk & ~acc
    side = max(y1 - y0, x1 - x0) + 8
    files = []
    for name, layer in (("ink", ink), ("acc", acc)):
        if layer.sum() < 12: continue
        g = Image.new("L", (side, side), 0)
        g.paste(Image.fromarray((layer * 255).astype("uint8")), ((side - (x1 - x0)) // 2, (side - (y1 - y0)) // 2))
        g = g.resize((size, size), Image.LANCZOS)
        im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); im.putalpha(g)
        im.save(out / ("%s-%s.png" % (stem, name)), optimize=True); files.append(name)
    return files


def build():
    import numpy as np
    from PIL import Image
    out = ROOT / "design/marks"; out.mkdir(parents=True, exist_ok=True)
    recs = []
    for vid, fam, first in SHEETS:
        a = np.asarray(Image.open(ROOT / "field-atlas/media" / (vid + ".webp")).convert("RGB")).astype(int)
        m = np.abs(a - np.median(a.reshape(-1, 3), 0)).sum(2) > 90
        rows = sorted(sorted(bands(m.sum(1), 1, 0), key=lambda b: b[0] - b[1])[:2])
        n = first
        for y0, y1 in rows:
            cols = [c for c in bands(m[y0:y1].sum(0), 1, 40) if c[1] - c[0] > 20]
            assert len(cols) == 4, (vid, cols)
            for x0, x1 in cols:
                ys = np.where(m[y0:y1, x0:x1].any(1))[0]
                layers = save(a, m, (y0 + ys[0], y0 + ys[-1] + 1, x0, x1), "m%02d" % n, out)
                recs.append({"id": "m%02d" % n, "number": n, "name": NAMES[n - 49], "family": fam, "source": vid, "layers": layers}); n += 1
    for vid, fam, name in EMBLEMS:
        a = np.asarray(Image.open(ROOT / "field-atlas/media" / (vid + ".webp")).convert("RGB")).astype(int)
        m = np.abs(a - np.median(a.reshape(-1, 3), 0)).sum(2) > 90
        y0, y1 = sorted(bands(m.sum(1), 1, 12), key=lambda b: b[0] - b[1])[0]
        xs = np.where(m[y0:y1].any(0))[0]
        layers = save(a, m, (y0, y1, xs[0], xs[-1] + 1), "e" + vid[1:], out, 320)
        recs.append({"id": "e" + vid[1:], "number": None, "name": name, "family": fam, "source": vid, "layers": layers})
    (ROOT / "design/marks.json").write_text(json.dumps({"note": "Alpha masks cut by rule from field-atlas/media. ink = dark layer, acc = coloured layer. Names of marks 49-96 are transcribed from the sheets.", "marks": recs}, indent=1) + "\n")
    return recs


if __name__ == "__main__":
    print(len(build()))
