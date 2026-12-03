#!/usr/bin/env python3
"""Named icons, real pixels. Two sheets print a labelled icon set: V033 (32 glossy icons on a dark ground, four rows) and V023
(40 numbered workshop symbols on paper, each with a gloss). Every cell is cut on hand-set lines, keyed out of its ground colour,
and saved under the name the sheet prints. Then each icon is broken into its connected parts (atoms, see segment.py).
Names and glosses are transcribed by one reader from the 1.5k copies."""
import os, json
import numpy as np
from PIL import Image
import segment as SG

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "disassembly/cut/icons")
V033 = [("Media", (382, 452), [30, 243, 437, 634, 829, 1027, 1221, 1420], "text image video film audio archive database".split()),
        ("Operations", (523, 596), [30, 202, 355, 507, 657, 808, 957, 1113, 1268, 1420], "describe imagine build render compare branch regenerate transform loop".split()),
        ("World / Game", (669, 752), [30, 222, 392, 562, 732, 905, 1073, 1245, 1420], "world portal path grid map player executable simulation".split()),
        ("Relations", (821, 902), [30, 215, 392, 552, 714, 877, 1035, 1198, 1420], "translate overlap remix recurse layer network signal variant".split())]
V023 = """cut|A hole in reality
subjunctive|A parallel possibility
playworld|A temporary world
magic circle|Rules for an act apart
translation|Across media
operative|Description that acts
pataphor|Make the metaphor live
loop|A system that remakes
compound view|Many perspectives
interference|Meaning in between
branch|Divergent futures
archive|A reusable past
splice|A cut that connects
looping film|The same, otherwise
dissolve|One form becoming another
viewfinder|Framed world
door|Condition of entry
ladder|Passage of scales
house of rules|World by design
toolkit|Make what makes
terrarium|A world in a world
weather|Change of conditions
strata|Accumulated worlds
current|Flows of meaning
lens array|A swarm of views
reflection|A world through a surface
negative mirror|What you are not
palimpsest|Layers that persist
print run|Reproduce to differ
annotation|A world in the margins
errata|Revision as method
database|A store of possibilities
simulation|World to test
game space|Rules, agency, consequence
soft cinema|A film that recomposes
cineosis|Cinema in becoming
swarm|A system of systems
institution|Medium that organizes
transformation|Change the means
otherwise|Everything could be otherwise"""
ROWS23 = [(137, 245), (299, 397), (454, 547), (594, 680), (736, 814)]  # icon bands, found from the blank rows between icon, name and gloss


def key(rgb, dark):
    a = rgb.astype(np.float32)
    if dark:  # light on dark: opacity from brightness, colour divided back out so glows stay bright on any ground
        m = a.max(2); al = np.clip((m - 20) / 95.0, 0, 1); col = np.clip(a / np.maximum(al, .12)[..., None], 0, 255)
    else:
        edge = np.concatenate([a[:3].reshape(-1, 3), a[-3:].reshape(-1, 3)]); bg = np.median(edge, 0); al = np.clip((np.abs(a - bg).sum(2) - 40) / 70.0, 0, 1); col = a
    return np.dstack([col, al * 255]).astype(np.uint8)


def save(name, rgba, rec):
    al = rgba[..., 3]; ys, xs = np.nonzero(al > 50)
    if len(ys) < 20: return None
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; im = Image.fromarray(rgba[y0:y1, x0:x1], "RGBA"); fn = name.replace(" ", "-") + ".webp"; im.save(os.path.join(OUT, fn), "WEBP", quality=88, method=4)
    at = []; kinds = {}
    for px in SG.comps(al[y0:y1, x0:x1] > 120):
        if len(px) < 6: continue
        k, box, n = SG.atom_kind(px); at.append([k] + box + [n]); kinds[k] = kinds.get(k, 0) + 1
    rec.update({"src": "icons/" + fn, "w": int(x1 - x0), "h": int(y1 - y0), "atoms": at, "kinds": kinds}); return rec


def build():
    os.makedirs(OUT, exist_ok=True); out = {}
    im = np.asarray(Image.open(os.path.join(ROOT, "field-atlas/media/V033.webp")).convert("RGB"))
    for row, (y0, y1), xs, names in V033:
        for i, n in enumerate(names):
            r = save("v033-" + n, key(im[y0:y1, xs[i] + 14:xs[i + 1] - 14], True), {"name": n, "sheet": "V033", "set": row, "ground": "dark", "box": [xs[i] + 14, y0, xs[i + 1] - 14, y1]})
            if r: out["v033-" + n] = r
    im = np.asarray(Image.open(os.path.join(ROOT, "field-atlas/media/V023.webp")).convert("RGB"))
    for i, l in enumerate(V023.split("\n")):
        n, g = l.split("|"); c, r_ = i % 8, i // 8; x0, (y0, y1) = c * 192 + 12, ROWS23[r_]
        r = save("v023-%02d-%s" % (i + 1, n), key(im[y0:y1, x0:x0 + 168], False), {"name": n, "number": i + 1, "gloss": g, "sheet": "V023", "set": "Workshop symbols", "ground": "paper", "box": [x0, y0, x0 + 168, y1]})
        if r: out["v023-%02d" % (i + 1)] = r
    json.dump({"note": "Icons cut on hand-set cell lines and keyed from their ground colour (V033: brightness on dark; V023: distance from paper). atoms: connected parts named by geometry, rows [kind, x, y, w, h, px].", "icons": out}, open(os.path.join(ROOT, "disassembly/cut/icons.json"), "w"), separators=(",", ":"))
    open(os.path.join(ROOT, "disassembly/cut/icons.js"), "w").write("/* generated by tools/icons.py: real cut icons by name */\nwindow.IOW_PICS=" + json.dumps({k: {"s": v["src"], "w": v["w"], "h": v["h"], "n": v["name"], "g": v.get("gloss", ""), "d": v["ground"] == "dark", "k": v["kinds"], "t": v["set"]} for k, v in out.items()}, separators=(",", ":")) + ";\n")
    print("icons:", len(out), "atoms:", sum(len(v["atoms"]) for v in out.values())); return out


if __name__ == "__main__":
    build()
