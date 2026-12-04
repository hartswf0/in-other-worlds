#!/usr/bin/env python3
"""Segmentation, second half. tools/ml/sam.mjs runs SAM 2.1 (hiera-small, ONNX, local CPU) over a grid of points on every
field-atlas image and writes first-pass masks. This file: packs those masks into the repo, works out which mask sits inside
which (the layer tree), writes the list of crops for the second SAM pass (tools/ml/refine.mjs), and cuts the pieces.
Run by hand, in stages; the site build only reads what this leaves in research/visual/sam and disassembly/cut.
  python3 tools/segment.py pack  <ml dir>        first-pass .bin/.json  -> research/visual/sam/Vnnn.npz + tree
  python3 tools/segment.py jobs  <ml dir> V..    crops for the second pass -> <ml dir>/jobs.json
  python3 tools/segment.py cut   <ml dir> V..    second-pass masks -> disassembly/cut/<id>/*.webp + <id>.json"""
import os, sys, json
import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAM = os.path.join(ROOT, "research/visual/sam")
CUT = os.path.join(ROOT, "disassembly/cut")
MINA = 36  # smallest first-pass mask kept, in cells of the 256 x 256 mask grid


def load(ml, v):
    m = json.load(open(os.path.join(ml, "seg/%s.json" % v))); q = np.fromfile(os.path.join(ml, "seg/%s.bin" % v), dtype=np.uint8).reshape(-1, 256, 256)
    return m, q


def tree(B, areas):
    """parent = smallest mask that holds at least 85% of this one and is at least 1.25x its size"""
    n = len(B); F = B.reshape(n, -1).astype(np.float32); inter = F @ F.T; par = [-1] * n
    for i in range(n):
        best = None
        for j in range(n):
            if i != j and areas[j] >= 1.25 * areas[i] and inter[i, j] >= .85 * areas[i] and (best is None or areas[j] < areas[best]): best = j
        par[i] = -1 if best is None else best
    depth = [0] * n
    for i in range(n):
        d, k = 0, i
        while par[k] >= 0 and d < 12: k = par[k]; d += 1
        depth[i] = d
    return par, depth


def pack(ml):
    os.makedirs(SAM, exist_ok=True); idx = {}
    for f in sorted(os.listdir(os.path.join(ml, "seg"))):
        if not f.endswith(".json"): continue
        v = f[:-5]; m, q = load(ml, v); B = q > 127; areas = B.reshape(len(B), -1).sum(1)
        keep = [i for i in range(len(B)) if areas[i] >= MINA]; B = B[keep]; areas = areas[keep]; par, depth = tree(B, areas)
        union = B.any(0).mean() if len(B) else 0
        np.savez_compressed(os.path.join(SAM, v + ".npz"), bits=np.packbits(B.reshape(len(B), -1), axis=1))
        idx[v] = {"w": m["w"], "h": m["h"], "grid": m["grid"], "candidates": m["candidates"], "masks": len(keep), "covered": round(float(union), 3), "depth": max(depth) if depth else 0,
                  "leaves": sum(1 for i in range(len(keep)) if i not in set(par)), "m": [{"src": int(keep[i]), "box": m["masks"][keep[i]]["box"], "area": int(areas[i]), "iou": m["masks"][keep[i]]["iou"], "parent": par[i], "depth": depth[i]} for i in range(len(keep))]}
    json.dump({"note": "First-pass masks from SAM 2.1 hiera-small (ONNX, onnx-community/sam2.1-hiera-small-ONNX) run locally on CPU through transformers.js. Point grid 32x32 on dense sheets, 20x20 elsewhere; three masks per point; kept if predicted IoU >= .7 and stability >= .8; duplicates over .8 IoU dropped. Masks are on a 256x256 grid stretched over the image. Boxes are in grid cells. parent/depth come from containment (85% inside, 1.25x larger).",
               "images": idx}, open(os.path.join(SAM, "index.json"), "w"))
    print("packed", len(idx), "images,", sum(v["masks"] for v in idx.values()), "masks")


def interior(b):
    """a point well inside the mask: erode until nothing is left, keep the last survivor"""
    cur = b.copy(); last = cur
    for _ in range(128):
        nx = cur & np.roll(cur, 1, 0) & np.roll(cur, -1, 0) & np.roll(cur, 1, 1) & np.roll(cur, -1, 1)
        if not nx.any(): break
        last = nx; cur = nx
    ys, xs = np.nonzero(last); k = len(ys) // 2
    return int(xs[k]), int(ys[k])


def job_for(I, q, n, m):
    W, H = I["w"], I["h"]; x0, y0, x1, y1 = m["box"]; px0, py0, px1, py1 = x0 * W / 256, y0 * H / 256, (x1 + 1) * W / 256, (y1 + 1) * H / 256
    mx, my = max(12, .22 * (px1 - px0)), max(12, .22 * (py1 - py0)); bx0, by0, bx1, by1 = int(max(0, px0 - mx)), int(max(0, py0 - my)), int(min(W, px1 + mx)), int(min(H, py1 + my))
    ix, iy = interior(q[m["src"]] > 127); ptx, pty = (ix + .5) * W / 256 - bx0, (iy + .5) * H / 256 - by0
    return {"n": m["src"], "k": n, "box": [bx0, by0, bx1, by1], "inner": [round(px0 - bx0 - 3, 1), round(py0 - by0 - 3, 1), round(px1 - bx0 + 3, 1), round(py1 - by0 + 3, 1)], "pt": [round(ptx, 1), round(pty, 1)]}


def jobs(ml, ids):
    idx = json.load(open(os.path.join(SAM, "index.json")))["images"]; out = {}
    for v in ids:
        _, q = load(ml, v); out[v] = [job_for(idx[v], q, n, m) for n, m in enumerate(idx[v]["m"])]
    json.dump(out, open(os.path.join(ml, "jobs.json"), "w")); print("jobs", {k: len(v) for k, v in out.items()})


def one_piece(im, W, H, q1m, job, qref, agree):
    """one piece as RGBA: second-pass mask if it agrees with the first, keyed from the ground colour when the ground is flat"""
    bx0, by0, bx1, by1 = job["box"]
    if agree >= .5: a = Image.fromarray(qref).resize((bx1 - bx0, by1 - by0), Image.BICUBIC); src = "second pass"
    else: a = Image.fromarray(q1m).resize((W, H), Image.BICUBIC).crop((bx0, by0, bx1, by1)).filter(ImageFilter.GaussianBlur(1.5)); src = "first pass"
    a = a.point(lambda t: 0 if t < 96 else 255 if t > 160 else int((t - 96) * 255 / 64))
    rgb = np.asarray(im.crop((bx0, by0, bx1, by1))).astype(np.int16); hard = np.asarray(a) > 127; fat = np.asarray(a.filter(ImageFilter.MaxFilter(9))); ring = (np.asarray(a.filter(ImageFilter.MaxFilter(25))) > 127) & ~(fat > 127)
    if ring.sum() > 80 and hard.sum() > 30:
        bg = np.median(rgb[ring], axis=0); spread = np.abs(rgb[ring] - bg).sum(1).mean()
        if spread < 30:
            key = np.clip((np.abs(rgb - bg).sum(2) - 36) / 60.0, 0, 1)
            if (key[hard] > .5).mean() > .12: a = Image.fromarray((fat / 255.0 * key * 255).astype(np.uint8)); src = "keyed from ground"
    A = np.asarray(a); ys, xs = np.nonzero(A > 40)
    if len(ys) < 30: return None
    tx0, ty0, tx1, ty1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    rgba = im.crop((bx0 + tx0, by0 + ty0, bx0 + tx1, by0 + ty1)).convert("RGBA"); rgba.putalpha(a.crop((tx0, ty0, tx1, ty1)))
    return rgba, (int(bx0 + tx0), int(by0 + ty0), int(tx1 - tx0), int(ty1 - ty0)), A[ty0:ty1, tx0:tx1] > 127, src


def cut(ml, ids):
    idx = json.load(open(os.path.join(SAM, "index.json")))["images"]; J = json.load(open(os.path.join(ml, "jobs.json")))
    for v in ids:
        I = idx[v]; W, H = I["w"], I["h"]; im = Image.open(os.path.join(ROOT, "field-atlas/media/%s.webp" % v)).convert("RGB"); _, q1 = load(ml, v)
        meta = json.load(open(os.path.join(ml, "ref/%s.json" % v))); q = np.fromfile(os.path.join(ml, "ref/%s.bin" % v), dtype=np.uint8).reshape(-1, 256, 256)
        d = os.path.join(CUT, v); os.makedirs(d, exist_ok=True); pieces = []; cover = np.zeros((H, W), bool); weak = 0
        for j, (job, r) in enumerate(zip(J[v], meta)):
            m = I["m"][job["k"]]; got = one_piece(im, W, H, q1[m["src"]], job, q[j], r["agree"])
            if got is None: continue
            rgba, (px, py, pw, ph), solid, src = got; weak += src == "first pass"
            fn = "%03d.webp" % len(pieces); rgba.save(os.path.join(d, fn), "WEBP", quality=82, method=4)
            cover[py:py + ph, px:px + pw] |= solid
            pieces.append({"i": len(pieces), "k": job["k"], "x": px, "y": py, "w": pw, "h": ph, "area": int(solid.sum()), "agree": r["agree"], "edge": src})
        k2i = {p["k"]: p["i"] for p in pieces}
        for p in pieces:
            par = I["m"][p["k"]]["parent"]
            while par >= 0 and par not in k2i: par = I["m"][par]["parent"]
            p["parent"] = k2i.get(par, -1)
        for p in pieces:
            dd, k = 0, p
            while k["parent"] >= 0 and dd < 12: k = pieces[k["parent"]]; dd += 1
            p["depth"] = dd; p["kids"] = [c["i"] for c in pieces if c["parent"] == p["i"]]
        # ground layer: the sheet with every top-level piece removed; it stays opaque wherever a piece is not fully solid, so soft edges stack back exactly
        g = im.convert("RGBA"); top = np.zeros((H, W), np.uint8)
        for p in pieces:
            if p["depth"] == 0:
                a = np.asarray(Image.open(os.path.join(d, "%03d.webp" % p["i"])).convert("RGBA").split()[3]); sl = top[p["y"]:p["y"] + p["h"], p["x"]:p["x"] + p["w"]]; np.maximum(sl, a, out=sl)
        g.putalpha(Image.fromarray(np.where(top >= 250, 0, 255).astype(np.uint8))); g.save(os.path.join(d, "ground.webp"), "WEBP", quality=80, method=4)
        json.dump({"id": v, "w": W, "h": H, "covered": round(float(cover.mean()), 3), "first_pass_edges": weak, "pieces": pieces}, open(os.path.join(CUT, v + ".json"), "w"))
        print(v, len(pieces), "pieces, covered %.0f%%, depth %d, first-pass edges %d" % (100 * cover.mean(), max(p["depth"] for p in pieces), weak))


def crops(ml):
    """every first-pass mask as a small picture on grey, for CLIP"""
    idx = json.load(open(os.path.join(SAM, "index.json")))["images"]; d = os.path.join(ml, "crops"); os.makedirs(d, exist_ok=True); n = 0
    for v, I in sorted(idx.items()):
        im = Image.open(os.path.join(ROOT, "field-atlas/media/%s.webp" % v)).convert("RGB"); W, H = im.size; _, q = load(ml, v)
        for k, m in enumerate(I["m"]):
            if m["area"] < 70 or m["area"] > 46000: continue
            x0, y0, x1, y1 = m["box"]; b = (int(x0 * W / 256), int(y0 * H / 256), int((x1 + 1) * W / 256), int((y1 + 1) * H / 256)); a = Image.fromarray(q[m["src"]]).resize((W, H), Image.BILINEAR).crop(b).point(lambda t: 255 if t > 127 else 0)
            c = Image.composite(im.crop(b), Image.new("RGB", (b[2] - b[0], b[3] - b[1]), (127, 127, 127)), a); s = max(c.size); sq = Image.new("RGB", (s, s), (127, 127, 127)); sq.paste(c, ((s - c.width) // 2, (s - c.height) // 2))
            sq.resize((224, 224), Image.LANCZOS).save(os.path.join(d, "%s_%03d.jpg" % (v, k)), quality=88); n += 1
    print("crops", n)


def comps(b):
    """connected parts of a small boolean image (8-neighbour), by flood fill"""
    H, W = b.shape; lab = np.zeros((H, W), np.int32); out = []; n = 0
    for y0, x0 in zip(*np.nonzero(b)):
        if lab[y0, x0]: continue
        n += 1; st = [(y0, x0)]; lab[y0, x0] = n; px = []
        while st:
            y, x = st.pop(); px.append((y, x))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < H and 0 <= xx < W and b[yy, xx] and not lab[yy, xx]: lab[yy, xx] = n; st.append((yy, xx))
        out.append(np.array(px))
    return out


def atom_kind(px):
    """name one connected part by its geometry alone"""
    y0, x0 = px.min(0); y1, x1 = px.max(0); h, w = y1 - y0 + 1, x1 - x0 + 1; m = np.zeros((h + 2, w + 2), bool); m[px[:, 0] - y0 + 1, px[:, 1] - x0 + 1] = True; fill = len(px) / float(h * w)
    out = np.zeros_like(m); st = [(0, 0)]; out[0, 0] = True  # flood the outside; clear pixels it cannot reach are holes
    while st:
        y, x = st.pop()
        for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= yy < h + 2 and 0 <= xx < w + 2 and not m[yy, xx] and not out[yy, xx]: out[yy, xx] = True; st.append((yy, xx))
    hole = (~m & ~out).sum() / float(h * w); asp = max(h, w) / float(min(h, w))
    if max(h, w) <= 9 and asp < 1.8: k = "dot"
    elif asp >= 4.5 or (min(h, w) <= 4 and asp >= 2.5): k = "bar"
    elif hole >= .28: k = "ring" if asp < 1.6 else "frame"
    elif fill >= .86: k = "block" if hole < .03 else "frame"
    elif fill >= .68 and asp < 1.35 and hole < .05: k = "disc"
    elif fill < .34: k = "stroke"
    else: k = "blob"
    return k, [int(x0), int(y0), int(w), int(h)], int(len(px))


def atoms():
    """below the piece: the connected ink parts of every keyed piece, named by geometry"""
    out = {}; tot = {}
    for f in sorted(os.listdir(CUT)):
        if not (f.endswith(".json") and f[0] == "V"): continue
        d = json.load(open(os.path.join(CUT, f))); v = d["id"]; A = {}; kinds = {}
        for p in d["pieces"]:
            if p["edge"] != "keyed from ground" or p["kids"] and p["w"] * p["h"] > 90000 or p["w"] * p["h"] > 160000: continue
            a = np.asarray(Image.open(os.path.join(CUT, v, "%03d.webp" % p["i"])).convert("RGBA").split()[3]) > 110; L = []
            for px in comps(a):
                if len(px) < 6: continue
                k, box, n = atom_kind(px); L.append([k] + box + [n]); kinds[k] = kinds.get(k, 0) + 1
            if L: A[p["i"]] = L
        out[v] = A; tot[v] = {"pieces": len(A), "atoms": sum(len(x) for x in A.values()), "kinds": kinds}
        print(v, tot[v])
    json.dump({"note": "Atoms: connected ink parts (8-neighbour, at least 6 px) of each piece that was keyed from flat ground. kind is named from geometry only (size, aspect, fill, holes): dot, bar, ring, frame, block, disc, stroke, blob. Rows are [kind, x, y, w, h, px] inside the piece.", "summary": tot, "atoms": out}, open(os.path.join(CUT, "atoms.json"), "w"), separators=(",", ":"))


MOTIFS = [("door", "Door", ["door"]), ("hexagon", "Hexagon field", ["hexagon"]), ("sphere", "Sphere and porthole", ["sphere", "porthole", "ring"]), ("frame", "Frame and screen", ["frame"]),
          ("stairs", "Stair and ladder", ["stairs"]), ("film", "Film strip", ["film"]), ("line", "Line and arrow", ["line", "arrow"]), ("waves", "Wave and contour", ["waves"])]


def motifs(ml):
    """label every first-pass segment with CLIP against a short word list; keep the surest ones for each motif"""
    meta = json.load(open(os.path.join(ml, "segclip.json"))); labels = meta["labels"]; X = np.fromfile(os.path.join(ml, "segclip.bin"), dtype=np.float32).reshape(-1, 512); T = np.fromfile(os.path.join(ml, "segtext.bin"), dtype=np.float32).reshape(-1, 512)
    Z = 100.0 * X @ T.T; Z -= Z.max(1, keepdims=True); P = np.exp(Z); P /= P.sum(1, keepdims=True); top = P.argmax(1); idx = json.load(open(os.path.join(SAM, "index.json")))["images"]
    seg = {}; count = {}
    for f, t, pr in zip(meta["files"], top, P):
        v, k = f[:-4].split("_"); seg.setdefault(v, {})[int(k)] = [labels[t], round(float(pr[t]), 2)]; count[labels[t]] = count.get(labels[t], 0) + 1
    json.dump({"note": "Every first-pass segment (70 to 46000 mask cells) labelled by CLIP ViT-B/16: the crop on grey against %d word groups, softmax at temperature 100; the top label and its share. A search aid; often wrong on small or abstract pieces." % len(labels), "labels": labels, "counts": count, "segments": seg},
              open(os.path.join(SAM, "labels.json"), "w"), separators=(",", ":"))
    lab = {}
    for f in sorted(os.listdir(CUT)):
        if f.endswith(".json") and f[0] == "V":
            d = json.load(open(os.path.join(CUT, f))); lab[d["id"]] = {p["i"]: seg.get(d["id"], {}).get(p["k"]) for p in d["pieces"] if seg.get(d["id"], {}).get(p["k"])}
    json.dump(lab, open(os.path.join(CUT, "labels.json"), "w"), separators=(",", ":"))
    jobs = {}; pick = {}; qs = {}
    for key, title, ls in MOTIFS:
        li = [labels.index(l) for l in ls]; sc = P[:, li].sum(1); order = np.argsort(-sc); per = {}; got = []
        for o in order:
            if sc[o] < .45 or len(got) >= 28: break
            v, k = meta["files"][o][:-4].split("_"); k = int(k); m = idx[v]["m"][k]
            if per.get(v, 0) >= 3 or m["area"] < 160: continue
            per[v] = per.get(v, 0) + 1; got.append((v, k, float(sc[o])))
        pick[key] = got; print(key, len(got), "from", len(per), "images; segments with this top label:", sum(count.get(l, 0) for l in ls))
        for v, k, s_ in got:
            if v not in qs: qs[v] = load(ml, v)[1]
            j = job_for(idx[v], qs[v], k, idx[v]["m"][k]); j["motif"] = key; j["p"] = round(s_, 2); jobs.setdefault(v, []).append(j)
    json.dump(jobs, open(os.path.join(ml, "jobsM.json"), "w")); print("motif jobs", sum(len(v) for v in jobs.values()))


def motifcut(ml):
    idx = json.load(open(os.path.join(SAM, "index.json")))["images"]; J = json.load(open(os.path.join(ml, "jobsM.json"))); out = {k: [] for k, _, _ in MOTIFS}; base = os.path.join(ROOT, "language/motif")
    lab = json.load(open(os.path.join(SAM, "labels.json")))["counts"]
    for v in sorted(J):
        I = idx[v]; W, H = I["w"], I["h"]; im = Image.open(os.path.join(ROOT, "field-atlas/media/%s.webp" % v)).convert("RGB"); _, q1 = load(ml, v)
        meta = json.load(open(os.path.join(ml, "refM/%s.json" % v))); q = np.fromfile(os.path.join(ml, "refM/%s.bin" % v), dtype=np.uint8).reshape(-1, 256, 256)
        for j, (job, r) in enumerate(zip(J[v], meta)):
            got = one_piece(im, W, H, q1[job["n"]], job, q[j], r["agree"])
            if got is None: continue
            rgba, (px, py, pw, ph), solid, src = got; d = os.path.join(base, job["motif"]); os.makedirs(d, exist_ok=True); fn = "%s-%03d.webp" % (v, job["k"])
            if max(pw, ph) > 520: rgba.thumbnail((520, 520), Image.LANCZOS)
            rgba.save(os.path.join(d, fn), "WEBP", quality=82, method=4); out[job["motif"]].append({"img": v, "k": job["k"], "p": job["p"], "src": "motif/%s/%s" % (job["motif"], fn), "w": rgba.width, "h": rgba.height, "x": px, "y": py, "edge": src})
    for k in out: out[k].sort(key=lambda r: -r["p"])
    json.dump({"note": "For each motif, the first-pass segments CLIP is surest about (share of the motif's word group at least .45, at most 3 per image, 28 per motif), re-cut with the second SAM pass.", "motifs": [{"key": k, "title": t, "words": ls, "labelled": sum(lab.get(l, 0) for l in ls), "pieces": out[k]} for k, t, ls in MOTIFS]},
              open(os.path.join(base, "index.json"), "w"), separators=(",", ":"))
    print({k: len(v) for k, v in out.items()})


def ink(ids=None):
    """Second cutter, for printed sheets: no model. Key the whole image out of its ground colour, join ink that sits within a few
    pixels, and take each joined group as one piece. Finds the thin things SAM returns badly: lines, arrows, small glyphs, words."""
    for f in sorted(os.listdir(CUT)):
        if not (f.endswith(".json") and f[0] == "V") or (ids and f[:-5] not in ids): continue
        d = json.load(open(os.path.join(CUT, f))); v = d["id"]; W, H = d["w"], d["h"]; d["pieces"] = [p for p in d["pieces"] if p["edge"] != "ink group"]
        im = Image.open(os.path.join(ROOT, "field-atlas/media/%s.webp" % v)).convert("RGB"); a = np.asarray(im).astype(np.int16)
        qz = (a // 24).reshape(-1, 3); key = qz[:, 0] * 144 + qz[:, 1] * 12 + qz[:, 2]; top = np.bincount(key).argmax(); bg = np.median(a.reshape(-1, 3)[key == top], axis=0); dist = np.abs(a - bg).sum(2); flat = float((dist < 40).mean())
        d["ground_share"] = round(flat, 2); n0 = len(d["pieces"])
        if flat >= .38:
            al = (np.clip((dist - 36) / 60.0, 0, 1) * 255).astype(np.uint8); A = Image.fromarray(al); half = A.resize((W // 2, H // 2), Image.BILINEAR).filter(ImageFilter.MaxFilter(5)); groups = comps(np.asarray(half) > 100)
            have = [(p["x"], p["y"], p["x"] + p["w"], p["y"] + p["h"]) for p in d["pieces"] if p["edge"] == "keyed from ground"]
            for px in groups:
                y0, x0 = px.min(0) * 2; y1, x1 = px.max(0) * 2 + 2; w, h = x1 - x0, y1 - y0
                if w * h > .12 * W * H or max(w, h) < 14 or min(w, h) < 5 or len(px) < 12: continue
                if any((min(x1, b[2]) - max(x0, b[0])) > 0 and (min(y1, b[3]) - max(y0, b[1])) > 0 and (min(x1, b[2]) - max(x0, b[0])) * (min(y1, b[3]) - max(y0, b[1])) > .7 * max(w * h, (b[2] - b[0]) * (b[3] - b[1])) for b in have): continue
                m = np.zeros((h // 2 + 1, w // 2 + 1), np.uint8); m[px[:, 0] - y0 // 2, px[:, 1] - x0 // 2] = 255; m = np.asarray(Image.fromarray(m).resize((w, h), Image.BILINEAR)); pa = (al[y0:y1, x0:x1].astype(np.float32) * (m > 60)).astype(np.uint8)
                if (pa > 127).sum() < 40: continue
                rgba = im.crop((x0, y0, x1, y1)).convert("RGBA"); rgba.putalpha(Image.fromarray(pa)); i = len(d["pieces"]); rgba.save(os.path.join(CUT, v, "%03d.webp" % i), "WEBP", quality=82, method=4)
                d["pieces"].append({"i": i, "k": -1, "x": int(x0), "y": int(y0), "w": int(w), "h": int(h), "area": int((pa > 127).sum()), "agree": 0, "edge": "ink group", "parent": -1, "depth": 0, "kids": []})
            # an ink group sits inside the smallest solid model piece that holds its centre
            solid = [p for p in d["pieces"][:n0] if p["edge"] != "keyed from ground"]
            for p in d["pieces"][n0:]:
                cx, cy = p["x"] + p["w"] / 2, p["y"] + p["h"] / 2; holders = [q for q in solid if q["x"] <= cx < q["x"] + q["w"] and q["y"] <= cy < q["y"] + q["h"] and q["w"] * q["h"] > 1.5 * p["w"] * p["h"]]
                if holders: q = min(holders, key=lambda q: q["w"] * q["h"]); p["parent"] = q["i"]; p["depth"] = q["depth"] + 1; q["kids"].append(p["i"])
        json.dump(d, open(os.path.join(CUT, f), "w")); print(v, "ground %.0f%%" % (flat * 100), "model pieces", n0, "ink groups", len(d["pieces"]) - n0)


def units(ml):
    """every cut piece and every named icon as a small picture on grey, for CLIP"""
    d = os.path.join(ml, "units"); os.makedirs(d, exist_ok=True); n = 0
    def put(rgba, name):
        s = max(rgba.size); pad = int(s * .12) + 2; sq = Image.new("RGBA", (s + 2 * pad, s + 2 * pad), (127, 127, 127, 255)); sq.alpha_composite(rgba, (pad + (s - rgba.width) // 2, pad + (s - rgba.height) // 2)); sq.convert("RGB").resize((224, 224), Image.LANCZOS).save(os.path.join(d, name + ".jpg"), quality=88)
    for f in sorted(os.listdir(CUT)):
        if not (f.endswith(".json") and f[0] == "V"): continue
        c = json.load(open(os.path.join(CUT, f)))
        for p in c["pieces"]:
            name = "%s_%03d" % (c["id"], p["i"])
            if not os.path.exists(os.path.join(d, name + ".jpg")): put(Image.open(os.path.join(CUT, c["id"], "%03d.webp" % p["i"])).convert("RGBA"), name)
            n += 1
    ic = json.load(open(os.path.join(CUT, "icons.json")))["icons"]
    for k, v in ic.items(): put(Image.open(os.path.join(CUT, v["src"])).convert("RGBA"), "icon_" + k); n += 1
    print("units", n)


TYPE = {"text", "word", "logo", "code", "blank", "swatch"}


def families(ml, K=72):
    """group the small pieces by what CLIP sees in each one: k-means on unit vectors, fixed seed"""
    meta = json.load(open(os.path.join(ml, "unitclip.json"))); labels = meta["labels"]; X = np.fromfile(os.path.join(ml, "unitclip.bin"), dtype=np.float32).reshape(-1, 512); T = np.fromfile(os.path.join(ml, "unittext.bin"), dtype=np.float32).reshape(-1, 512)
    Z = 100.0 * X @ T.T; Z -= Z.max(1, keepdims=True); P = np.exp(Z); P /= P.sum(1, keepdims=True); top = P.argmax(1)
    cuts = {f[:-5]: json.load(open(os.path.join(CUT, f))) for f in os.listdir(CUT) if f.endswith(".json") and f[0] == "V"}; ic = json.load(open(os.path.join(CUT, "icons.json")))["icons"]
    rows = []; lab = {}
    for n, f in enumerate(meta["files"]):
        a, b = f[:-4].split("_", 1)
        if a == "icon": v = ic[b]; rows.append({"n": n, "s": "icon", "i": b, "w": v["w"], "h": v["h"], "unit": True, "share": 0, "src": v["sheet"]}); continue
        if a not in cuts or int(b) >= len(cuts[a]["pieces"]): continue
        c = cuts[a]; p = c["pieces"][int(b)]; share = p["w"] * p["h"] / float(c["w"] * c["h"]); lab.setdefault(a, {})[int(b)] = [labels[top[n]], round(float(P[n, top[n]]), 2)]
        rows.append({"n": n, "s": a, "i": int(b), "w": p["w"], "h": p["h"], "share": share, "src": a, "unit": share <= .05 and max(p["w"], p["h"]) >= 20 and min(p["w"], p["h"]) >= 8})
    json.dump(lab, open(os.path.join(CUT, "labels.json"), "w"), separators=(",", ":"))
    U = [r for r in rows if r["unit"] and labels[top[r["n"]]] not in TYPE]; typ = [r for r in rows if r["unit"] and labels[top[r["n"]]] in TYPE]; big = [r for r in rows if not r["unit"]]
    NN = json.load(open(os.path.join(ml, "names.json"))); NT = np.fromfile(os.path.join(ml, "namestext.bin"), dtype=np.float32).reshape(-1, 512)
    NTYPE = {"single letter", "number", "word", "logo", "colour swatch", "blank patch", "page of text", "texture"}
    # a second pass at setting type aside, with the longer naming vocabulary: a unit whose nearest name is a type word is type
    nt = (X @ NT.T).argmax(1); moved = [r for r in U if NN[nt[r["n"]]] in NTYPE]; U = [r for r in U if NN[nt[r["n"]]] not in NTYPE]; typ += moved
    XU = X[[r["n"] for r in U]]; rng = np.random.default_rng(7); C = XU[rng.choice(len(XU), K, replace=False)].copy()
    for _ in range(80):
        a = (XU @ C.T).argmax(1); C2 = np.array([XU[a == j].mean(0) if (a == j).any() else C[j] for j in range(K)]); C2 /= np.linalg.norm(C2, axis=1, keepdims=True)
        if np.abs(C - C2).max() < 1e-5: break
        C = C2
    a = (XU @ C.T).argmax(1); fams = []
    for j in range(K):
        idx = np.nonzero(a == j)[0]
        if len(idx) < 3: continue
        sim = XU[idx] @ C[j]; order = idx[np.argsort(-sim)]; zc = C[j] @ NT.T; names = [NN[t] for t in np.argsort(-zc) if NN[t] not in NTYPE][:3]; srcs = sorted({U[o]["src"] for o in order})
        fams.append({"id": j, "names": names, "n": int(len(idx)), "images": len(srcs), "tight": round(float(sim.mean()), 3), "px": int(np.median([max(U[o]["w"], U[o]["h"]) for o in order])),
                     "members": [[U[o]["s"], U[o]["i"], U[o]["w"], U[o]["h"]] for o in order[:36]], "from": srcs})
    fams.sort(key=lambda f: (-f["images"], -f["n"]))
    # six nearest units for every unit, across all images
    near = {}; allu = U + typ; XA = X[[r["n"] for r in allu]]
    for s0 in range(0, len(allu), 500):
        S = XA[s0:s0 + 500] @ XA.T
        for q in range(S.shape[0]):
            S[q, s0 + q] = -1; o = np.argsort(-S[q])[:6]; r = allu[s0 + q]; near.setdefault(r["s"], {})[r["i"]] = [[allu[t]["s"], allu[t]["i"]] for t in o]
    json.dump(near, open(os.path.join(CUT, "near.json"), "w"), separators=(",", ":"))
    out = {"note": "Units are cut pieces whose box is at most 5%% of their image and at least 20 px on the long side, plus the 72 named icons. Each was embedded with CLIP ViT-B/16 on grey. Pieces CLIP calls type (text, word, logo, code, blank, swatch) are set aside. The rest are grouped by k-means on the unit vectors (K=%d, seed 7). names: the three nearest word groups to the family centre. tight: mean similarity of members to the centre." % K,
           "counts": {"pieces": len(rows), "units": len(U), "type": len(typ), "masses": len(big), "families": len(fams), "images": len({r["src"] for r in U})}, "families": fams}
    json.dump(out, open(os.path.join(ROOT, "research/visual/families.json"), "w"), separators=(",", ":")); print(out["counts"]); print([(f["names"][0], f["n"], f["images"]) for f in fams[:14]])


def check():
    """stack ground + pieces in order (as the stage page does) and compare with the original image"""
    cat = json.load(open(os.path.join(ROOT, "field-atlas/catalogue.json"))); cat = {r["id"]: r for r in (cat["records"] if isinstance(cat, dict) else cat)}; out = []
    for f in sorted(os.listdir(CUT)):
        if not (f.endswith(".json") and f[0] == "V"): continue
        d = json.load(open(os.path.join(CUT, f))); v = d["id"]; can = Image.new("RGBA", (d["w"], d["h"]), (0, 0, 0, 0)); can.alpha_composite(Image.open(os.path.join(CUT, v, "ground.webp")).convert("RGBA"))
        for p in sorted(d["pieces"], key=lambda p: (p["depth"], -p["area"])): can.alpha_composite(Image.open(os.path.join(CUT, v, "%03d.webp" % p["i"])).convert("RGBA"), (p["x"], p["y"]))
        a = np.asarray(can).astype(np.int16); o = np.asarray(Image.open(os.path.join(ROOT, "field-atlas/media/%s.webp" % v)).convert("RGB")).astype(np.int16); e = np.abs(a[..., :3] - o).max(2); e[a[..., 3] < 250] = 255
        out.append({"id": v, "title": cat[v]["title"], "pieces": len(d["pieces"]), "covered": d["covered"], "depths": max(p["depth"] for p in d["pieces"]) + 1, "mean_err": round(float(e.mean()), 2), "max_err": int(e.max()), "off8": round(float((e > 8).mean() * 100), 2),
                    "bytes": sum(os.path.getsize(os.path.join(CUT, v, x)) for x in os.listdir(os.path.join(CUT, v)))})
        print(v, out[-1]["pieces"], "mean err", out[-1]["mean_err"], "max", out[-1]["max_err"], "off>8: %.2f%%" % out[-1]["off8"])
    json.dump({"note": "Reassembly check: ground layer plus every piece, stacked by depth then size, compared with the source image. Errors are 0-255 per channel, worst channel per pixel. Lossy WebP accounts for small errors everywhere.", "sheets": out}, open(os.path.join(CUT, "index.json"), "w"), indent=1)


if __name__ == "__main__":
    cmd, ml = sys.argv[1], sys.argv[2]
    {"pack": lambda: pack(ml), "jobs": lambda: jobs(ml, sys.argv[3:]), "cut": lambda: cut(ml, sys.argv[3:]), "check": check, "atoms": atoms, "units": lambda: units(ml), "families": lambda: families(ml, int(sys.argv[3]) if len(sys.argv) > 3 else 72), "ink": lambda: ink(sys.argv[3:] or None), "motifs": lambda: motifs(ml), "motifcut": lambda: motifcut(ml), "crops": lambda: crops(ml)}[cmd]()
