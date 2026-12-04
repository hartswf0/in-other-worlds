#!/usr/bin/env python3
"""Cell CALL: frame-by-frame mattes. cv2.grabCut (no SAM model installed) + rule-based hand corrections.
child  : cd47717f frames 1..154  -> layers/child/c%04d.png  (RGBA, x1.6, mirrored left-right: declared in ledger)
women  : 03ee79a6 frames 100..170 -> layers/dark/d%04d.png, layers/light/l%04d.png (RGBA, each normalised to 150 px tall)
Run: python3 build/01_matte.py [test]
"""
import cv2, numpy as np, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.join(CELL, '..', '..', 'sources', 'call')
UP = 3
def interp(keys, f):
    ks = sorted(keys); f = min(max(f, ks[0]), ks[-1])
    for a, b in zip(ks, ks[1:]):
        if a <= f <= b:
            t = (f - a) / (b - a); return [keys[a][i] * (1 - t) + keys[b][i] * t for i in range(4)]
    return keys[ks[0]]
def gc(img, mask, it=4):
    bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
    cv2.grabCut(img, mask, None, bgd, fgd, it, cv2.GC_INIT_WITH_MASK)
    return ((mask == 1) | (mask == 3)).astype(np.uint8)
def biggest(m, n=1):
    k, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if k <= 1: return m
    order = 1 + np.argsort(-st[1:, 4]); out = np.zeros_like(m)
    for i in order[:n]: out[lab == i] = 1
    return out
def save(path, bgr, m, scale, flip=False):
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)       # soften the x3 stair-steps only (B31: edge alpha)
    a = np.clip((a - 0.35) / 0.3, 0, 1)
    rgba = np.dstack([bgr, (a * 255).astype(np.uint8)])
    ys, xs = np.nonzero(m); pad = 6
    y0, y1, x0, x1 = max(ys.min() - pad, 0), min(ys.max() + pad, m.shape[0]), max(xs.min() - pad, 0), min(xs.max() + pad, m.shape[1])
    rgba = rgba[y0:y1, x0:x1]
    rgba = cv2.resize(rgba, None, fx=scale / UP, fy=scale / UP, interpolation=cv2.INTER_AREA)
    if flip: rgba = rgba[:, ::-1]
    cv2.imwrite(path, rgba)
    return dict(src_box=[x0 / UP, y0 / UP, x1 / UP, y1 / UP], scale=scale, flip=flip, bottom_at_frame_edge=bool(ys.max() >= m.shape[0] - 2))

# ---------------- child ----------------
# hand-placed head ellipses (source px: cx, cy, rx, ry) read off gridded enlargements; interpolated between keys.
HEAD = {1: (187, 84, 40, 44), 12: (200, 84, 35, 42), 24: (215, 82, 31, 38), 36: (219, 90, 36, 43), 44: (220, 90, 37, 43), 50: (214, 86, 37, 42),
        56: (204, 80, 41, 43), 62: (190, 87, 40, 47), 68: (190, 79, 35, 48), 76: (187, 78, 33, 47), 90: (190, 78, 33, 47), 110: (211, 80, 34, 47),
        130: (205, 85, 35, 50), 154: (207, 87, 35, 50)}
# static lit door parts, source px (x0, y0, x1, y1), read off a gridded temporal-percentile image; with a margin for gate weave
DOOR = [(172, 0, 208, 45), (186, 0, 208, 100), (246, 112, 320, 240), (262, 0, 320, 240)]
def door_boxes(f):   # keyframed by hand: the stile highlight beside the shoulder is masked lower while the child's back is to us
    return DOOR + [(230, 0, 259, 130 if f < 95 else 122)]
def child(frames):
    out = os.path.join(CELL, 'layers', 'child'); os.makedirs(out, exist_ok=True); idx = {}
    for f in frames:
        im = cv2.imread(os.path.join(SRC, 'child', 'f%04d.png' % f))
        big = cv2.resize(im, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC); g = cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)
        H, W = g.shape
        cx, cy, rx, ry = [v * UP for v in interp(HEAD, f)]
        ell = np.zeros((H, W), np.uint8); cv2.ellipse(ell, (int(cx), int(cy)), (int(rx * 1.04), int(ry * 1.04)), 0, 0, 360, 1, -1)
        elli = np.zeros((H, W), np.uint8); cv2.ellipse(elli, (int(cx), int(cy)), (int(rx * 0.78), int(ry * 0.78)), 0, 0, 360, 1, -1)
        # REPAIR r1: the lit parts of the door are static; they are masked by hand as certain background (source px boxes),
        # except where the hand-placed head ellipse covers them. This replaces the render-time trim of r0.
        door = np.zeros((H, W), np.uint8)
        for x0, y0, x1, y1 in door_boxes(f): door[y0 * UP:y1 * UP, x0 * UP:x1 * UP] = 1
        ell9 = np.zeros((H, W), np.uint8); cv2.ellipse(ell9, (int(cx), int(cy)), (int(rx * 0.92), int(ry * 0.92)), 0, 0, 360, 1, -1)
        door[(ell9 > 0) & ~((g > 170) & (elli == 0))] = 0     # inside the head's rim a door strip is still door where it is paper-white
        # body: bright clothes/skin below the head; thin vertical door highlights removed by a wide horizontal opening
        br = (g > 105).astype(np.uint8); br[:int(cy)] = 0; br[door > 0] = 0
        br = cv2.morphologyEx(br, cv2.MORPH_OPEN, np.ones((1, 15 * UP), np.uint8))
        br = biggest(br, 1)
        # arm and hand: on the door side (source left of the head centre) the door is in shadow, anything lit is the child
        arm = (g > 78).astype(np.uint8); arm[:, int(cx - 0.2 * rx):] = 0; arm[:int(cy - 1.25 * ry)] = 0; arm[door > 0] = 0
        arm = cv2.morphologyEx(arm, cv2.MORPH_OPEN, np.ones((2 * UP, 2 * UP), np.uint8))
        # REPAIR r1: head and body are both kept by rule (r0 kept only what touched the head ellipse, and lost the body or
        # the head whenever the shadowed neck opened a gap: source frames 23-29, 32-35). Arm pieces must touch head or body.
        core = ((br | elli) > 0).astype(np.uint8)
        k, lab = cv2.connectedComponents(cv2.dilate(((arm | core) > 0).astype(np.uint8), np.ones((2 * UP + 1, 2 * UP + 1), np.uint8)), connectivity=8)
        keep = (np.isin(lab, np.unique(lab[(core > 0) & (lab > 0)])) & ((arm | core) > 0))
        neck = np.zeros((H, W), np.uint8); neck[int(cy):int(cy + 1.5 * ry), int(cx - 0.7 * rx):int(cx + 0.7 * rx)] = 1
        allowed = cv2.dilate(keep.astype(np.uint8), np.ones((3 * UP, 3 * UP), np.uint8)) | ell | neck
        mask = np.full((H, W), cv2.GC_BGD, np.uint8)
        allowed[:int(cy - 1.3 * ry)] = 0; mask[allowed > 0] = cv2.GC_PR_BGD
        mask[ell > 0] = cv2.GC_PR_FGD; mask[(neck > 0) & (g > 60)] = cv2.GC_PR_FGD
        mask[(g < 24) & (elli == 0)] = cv2.GC_BGD
        mask[door > 0] = cv2.GC_BGD
        mask[keep] = cv2.GC_FGD
        m = gc(big, mask, 3)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3 * UP, 3 * UP)))
        m[door > 0] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * UP + 1, 2 * UP + 1)))   # spurs off
        k, lab = cv2.connectedComponents(m, connectivity=8); m = (np.isin(lab, np.unique(lab[keep & (lab > 0)])) & (m > 0)).astype(np.uint8)
        idx[f] = save(os.path.join(out, 'c%04d.png' % f), big, m, 1.6, flip=True)
        idx[f]['head_ellipse_src'] = [cx / UP, cy / UP, rx / UP, ry / UP]
        # hand tip: the lit point furthest toward the door, above the waist (source px)
        ys, xs = np.nonzero(m[:int(cy + 2.2 * ry)]); i = xs.argmin(); idx[f]['hand_src'] = [xs[i] / UP, ys[i] / UP]
    return idx

# ---------------- women ----------------
DK = {74: (78, 62, 127, 228), 90: (98, 63, 147, 212), 110: (120, 68, 160, 196), 130: (135, 65, 173, 182), 150: (150, 60, 181, 162), 170: (160, 69, 183, 159)}
LK = {74: (120, 60, 202, 238), 90: (125, 63, 196, 222), 110: (140, 68, 212, 202), 130: (162, 68, 226, 192), 150: (165, 66, 223, 174), 170: (182, 69, 223, 162)}
RIM = 2   # source px of sunlit pavement left round each figure: a scissor margin, so a dark dress reads on the black disc
def women(frames):
    od = os.path.join(CELL, 'layers', 'dark'); ol = os.path.join(CELL, 'layers', 'light'); os.makedirs(od, exist_ok=True); os.makedirs(ol, exist_ok=True)
    idx = {'dark': {}, 'light': {}}
    for f in frames:
        im = cv2.imread(os.path.join(SRC, 'women', 'f%04d.png' % f))
        big = cv2.resize(im, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC); g = cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)
        H, W = g.shape
        rd = [int(v * UP) for v in interp(DK, f)]; rl = [int(v * UP) for v in interp(LK, f)]
        pav = float(np.median(g[rl[1] + (rl[3] - rl[1]) // 2:rl[3], rl[2] + 4 * UP:rl[2] + 20 * UP]))
        # --- dark woman: core = dark connected blob in her rect (dress, hair, bag), thin bridges cut
        z = np.zeros((H, W), np.uint8); z[rd[1]:rd[1] + int(0.80 * (rd[3] - rd[1])), rd[0]:rd[2]] = 1
        core = ((g < 66) & (z > 0)).astype(np.uint8)
        core = biggest(cv2.morphologyEx(core, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3 * UP, 3 * UP))), 1)
        cy_, cx_ = np.nonzero(core); yb = cy_.max(); lx0, lx1 = np.percentile(cx_[cy_ > yb - 10 * UP], [8, 92]).astype(int)
        legs = np.zeros((H, W), np.uint8); legs[yb - UP:rd[3], lx0 - 2 * UP:lx1 + 3 * UP] = 1
        legs &= (g < pav - 14).astype(np.uint8)
        mask = np.full((H, W), cv2.GC_BGD, np.uint8)
        mask[rd[1] - 2 * UP:rd[3] + 2 * UP, rd[0] - 2 * UP:rd[2] + 2 * UP] = cv2.GC_PR_BGD
        mask[cv2.dilate(core | legs, np.ones((5, 5), np.uint8)) > 0] = cv2.GC_PR_FGD
        mask[(core | legs) > 0] = cv2.GC_FGD
        md = gc(big, mask.copy(), 3)
        md = cv2.morphologyEx(md, cv2.MORPH_CLOSE, np.ones((2 * UP, 2 * UP), np.uint8))
        k, lab = cv2.connectedComponents(md, connectivity=8); md = np.isin(lab, np.unique(lab[core > 0])).astype(np.uint8) & md
        # --- light woman: dress highlights + dark hat + shoes as seeds, grabCut inside her rect, the dark woman held out
        w, h = rl[2] - rl[0], rl[3] - rl[1]
        inner = np.zeros((H, W), np.uint8); inner[rl[1] + int(0.04 * h):rl[1] + int(0.80 * h), rl[0] + int(0.15 * w):rl[0] + int(0.88 * w)] = 1
        centre = np.zeros((H, W), np.uint8); centre[rl[1] + int(0.20 * h):rl[1] + int(0.72 * h), rl[0] + int(0.36 * w):rl[0] + int(0.66 * w)] = 1
        hat = np.zeros((H, W), np.uint8); hat[rl[1]:rl[1] + int(0.20 * h), rl[0] + int(0.25 * w):rl[2]] = 1; hat &= (g < 80).astype(np.uint8)
        feet = np.zeros((H, W), np.uint8); feet[rl[1] + int(0.76 * h):rl[3], rl[0] + int(0.22 * w):rl[0] + int(0.66 * w)] = 1; feet &= (g < pav - 16).astype(np.uint8)
        dress = ((g > pav + 14) & (inner > 0)).astype(np.uint8)
        mdd = cv2.dilate(md, np.ones((3, 3), np.uint8))
        mask = np.full((H, W), cv2.GC_BGD, np.uint8)
        mask[rl[1] - 2 * UP:rl[3] + 2 * UP, rl[0]:rl[2] + 2 * UP] = cv2.GC_PR_BGD
        mask[inner > 0] = cv2.GC_PR_FGD
        mask[(dress | centre | hat | feet) > 0] = cv2.GC_FGD
        shadow = np.zeros((H, W), np.uint8); shadow[rl[1] + int(0.80 * h):, rl[0] + int(0.70 * w):] = 1   # REPAIR r1: her cast shadow is not her
        mask[mdd > 0] = cv2.GC_BGD; mask[shadow > 0] = cv2.GC_BGD
        ml = gc(big, mask.copy(), 3)
        ml = cv2.morphologyEx(ml, cv2.MORPH_CLOSE, np.ones((3 * UP, 3 * UP), np.uint8))
        ml = cv2.morphologyEx(ml, cv2.MORPH_OPEN, np.ones((2 * UP, 2 * UP), np.uint8))
        k, lab = cv2.connectedComponents(ml, connectivity=8); ml = np.isin(lab, np.unique(lab[centre > 0])).astype(np.uint8) & ml
        ke = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * RIM * UP + 1, 2 * RIM * UP + 1))
        md2 = cv2.dilate(md, ke); ml2 = cv2.dilate(ml, ke) & (1 - md)
        for name, m, r, o, pre in (('dark', md2, rd, od, 'd'), ('light', ml2, rl, ol, 'l')):
            # REPAIR r1: at the feet keep shoes and ankles only (darker than the pavement, or the lit calves just above), not slabs of pavement
            fy = r[1] + int(0.88 * (r[3] - r[1])); shoe = cv2.dilate((g < pav - 28).astype(np.uint8), np.ones((3, 3), np.uint8))
            if name == 'light': shoe[:, r[0] + int(0.70 * (r[2] - r[0])):] = 0
            m = m.copy(); m[fy:] &= shoe[fy:]
            # ...and below the hem only the columns that hold a shoe or leg of some height (thin cast-shadow lines and slabs fall away)
            tall = cv2.morphologyEx(shoe & m, cv2.MORPH_OPEN, np.ones((5 * UP, 1), np.uint8)); cols = tall[fy:].any(0).astype(np.uint8)[None, :]
            cols = cv2.dilate(cols, np.ones((1, 2 * UP + 1), np.uint8))[0]; hy = r[1] + int(0.76 * (r[3] - r[1]))
            if cols.any(): m[hy:] &= cols[None, :]
            m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((UP, UP), np.uint8))
            k, lab, stt, _ = cv2.connectedComponentsWithStats(m, 8)
            if k > 2: m = (np.isin(lab, [i for i in range(1, k) if stt[i, 4] > 0.03 * stt[1:, 4].max()]) & (m > 0)).astype(np.uint8)
            sc = 150.0 / ((r[3] - r[1]) / UP)
            d = save(os.path.join(o, '%s%04d.png' % (pre, f)), big, m, sc)
            d['rect_src'] = [v / UP for v in r]; idx[name][f] = d
    return idx

if __name__ == '__main__':
    test = len(sys.argv) > 1
    cf = [1, 22, 24, 28, 30, 33, 36, 50, 60, 80, 110, 150] if test else range(1, 155)
    wf = [100, 108, 116, 124, 132, 140, 150, 160] if test else range(96, 171)
    ci = child(cf); wi = women(wf)
    if not test:
        json.dump({str(k): v for k, v in ci.items()}, open(os.path.join(CELL, 'layers', 'child', 'index.json'), 'w'), indent=0)
        for n in ('dark', 'light'): json.dump({str(k): v for k, v in wi[n].items()}, open(os.path.join(CELL, 'layers', n, 'index.json'), 'w'), indent=0)
    # check sheet on mid grey
    def sheet(d, pre, fr, hh):
        row = []
        for f in fr:
            im = cv2.imread(os.path.join(CELL, 'layers', d, '%s%04d.png' % (pre, f)), -1)
            c = np.full((hh, 240, 3), (26, 28, 28) if d!='child' or True else 0, np.uint8); c[:, :60] = (90,160,90); h, w = im.shape[:2]; h = min(h, hh); w = min(w, 240)
            a = im[:h, :w, 3:4] / 255.; c[:h, :w] = (im[:h, :w, :3] * a + c[:h, :w] * (1 - a)).astype(np.uint8); row.append(c)
        return np.hstack(row)
    cs = list(cf)[::max(1, len(list(cf)) // 12)][:12]; ws = list(wf)[::max(1, len(list(wf)) // 8)][:8]
    cv2.imwrite(os.path.join(SRC, 'matte_child.jpg'), sheet('child', 'c', cs, 340))
    cv2.imwrite(os.path.join(SRC, 'matte_women.jpg'), np.vstack([sheet('dark', 'd', ws, 170), sheet('light', 'l', ws, 170)]))
