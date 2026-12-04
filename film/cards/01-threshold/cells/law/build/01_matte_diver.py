#!/usr/bin/env python3
"""Cut the diver from 55c605ed (Wings of a Century, 1933) frame by frame.
Per frame: Lanczos x2.2 crop round the tracked body; cv2.grabCut (mask init) seeded from a dark-body threshold;
tight body matte kept (for the contour); a rough scissor-cut scrap of sky round the body (seeded jagged polygon,
different every frame) is the photographic cut-out. No SAM model is installed: GrabCut only.
Out: layers/diver/d####.png (RGBA scrap), layers/diver/m####.png (body matte), layers/diver/index.json"""
import cv2, numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.join(CELL, '..', '..', 'sources', 'law', 'diver'); OUT = os.path.join(CELL, 'layers', 'diver')
S = 2.2; HALF = 46                      # crop half-size in source px
FRAMES = list(range(312, 451, 3))       # 47 frames of the dive, clear of the tower
prev = (228.0, 113.0); idx = {}
rng = np.random.RandomState(1933)
for f in FRAMES:
    g0 = cv2.imread(os.path.join(SRC, 'f%04d.png' % f)); gray = cv2.cvtColor(g0, cv2.COLOR_BGR2GRAY)
    # track: darkest compact blob near the previous centre
    x0, y0 = int(prev[0]) - HALF, int(prev[1]) - HALF
    x0 = max(0, min(320 - 2 * HALF, x0)); y0 = max(0, min(240 - 2 * HALF, y0))
    roi = gray[y0:y0 + 2 * HALF, x0:x0 + 2 * HALF].astype(np.float32)
    bgl = cv2.medianBlur(roi.astype(np.uint8), 31).astype(np.float32)
    dark = ((bgl - roi) > 38).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark, 8)
    best = None
    for i in range(1, n):
        a = st[i, cv2.CC_STAT_AREA]; h = st[i, cv2.CC_STAT_HEIGHT]; w = st[i, cv2.CC_STAT_WIDTH]
        if a < 25 or h > 60 or (st[i, cv2.CC_STAT_TOP] == 0 and h > 30): continue      # tower: tall, touches the top
        d = np.hypot(cen[i][0] + x0 - prev[0], cen[i][1] + y0 - prev[1])
        if d < 26 and (best is None or a > best[0]): best = (a, i)
    assert best is not None, f
    i = best[1]; seed = (lab == i)
    # include near fragments (pale limbs) within 7 px of the main blob
    near = cv2.dilate(seed.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    soft = (((bgl - roi) > 20) & near)
    cx, cy = cen[i][0] + x0, cen[i][1] + y0; prev = (cx, cy)
    big = cv2.resize(g0[y0:y0 + 2 * HALF, x0:x0 + 2 * HALF], None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4)
    up = lambda m: cv2.resize(m.astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST) > 0
    sure, prob = up(seed), up(soft)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    mask = np.full(big.shape[:2], cv2.GC_BGD, np.uint8)
    mask[cv2.dilate(prob.astype(np.uint8), k) > 0] = cv2.GC_PR_BGD
    mask[prob] = cv2.GC_PR_FGD; mask[cv2.erode(sure.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = cv2.GC_FGD
    bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
    try: cv2.grabCut(big, mask, None, bgd, fgd, 5, cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    body = ((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD)).astype(np.uint8)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(body, 8)             # keep the body, drop specks
    keep = np.zeros_like(body)
    for j in range(1, n2):
        if st2[j, cv2.CC_STAT_AREA] >= 0.06 * body.sum(): keep[lab2 == j] = 1
    body = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    ys, xs = np.nonzero(body); bx, by = xs.mean(), ys.mean()
    # the scrap: a jagged scissor polygon round the body, new every frame
    ex = max(xs.max() - bx, bx - xs.min()); ey = max(ys.max() - by, by - ys.min())
    nv = 9 + rng.randint(0, 4); pts = []
    for q in range(nv):
        ang = 2 * np.pi * (q + rng.uniform(-0.3, 0.3)) / nv
        r = (ex + 10) * (ey + 10) / np.hypot((ey + 10) * np.cos(ang), (ex + 10) * np.sin(ang)) + rng.uniform(3, 15)
        pts.append([bx + r * np.cos(ang), by + r * np.sin(ang)])
    scrap = np.zeros_like(body); cv2.fillPoly(scrap, [np.array(pts, np.int32)], 1)
    scrap = np.maximum(scrap, cv2.dilate(body, np.ones((7, 7), np.uint8)))
    ys2, xs2 = np.nonzero(scrap); a0, a1, b0, b1 = xs2.min(), xs2.max() + 1, ys2.min(), ys2.max() + 1
    rgba = np.dstack([big[b0:b1, a0:a1], scrap[b0:b1, a0:a1] * 255])
    cv2.imwrite(os.path.join(OUT, 'd%04d.png' % f), rgba); cv2.imwrite(os.path.join(OUT, 'm%04d.png' % f), body[b0:b1, a0:a1] * 255)
    idx[f] = {'src_frame': f, 'src_time_s': round((f - 1) / 29.97, 3), 'src_body_centre': [round(float(cx), 1), round(float(cy), 1)],
              'anchor': [round(float(bx - a0), 1), round(float(by - b0), 1)], 'size': [int(a1 - a0), int(b1 - b0)],
              'body_px': int(body.sum()), 'scrap_px': int(scrap.sum()), 'scale': S}
json.dump(idx, open(os.path.join(OUT, 'index.json'), 'w'), indent=1)
# look sheet
tiles = []
for f in FRAMES:
    d = cv2.imread(os.path.join(OUT, 'd%04d.png' % f), -1); m = cv2.imread(os.path.join(OUT, 'm%04d.png' % f), 0)
    t = np.full((230, 520, 3), (234, 243, 251), np.uint8); h, w = m.shape
    a = d[..., 3:4] / 255.; t[10:10 + h, 10:10 + w] = (t[10:10 + h, 10:10 + w] * (1 - a) + d[..., :3] * a).astype(np.uint8)
    e = cv2.dilate(m, np.ones((3, 3))) - cv2.erode(m, np.ones((3, 3)))
    sub = t[10:10 + h, 260:260 + w]; sub[e > 0] = (26, 28, 28)
    cv2.putText(t, str(f), (4, 225), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1); tiles.append(t)
while len(tiles) % 6: tiles.append(np.full_like(tiles[0], 255))
sheet = np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)])
cv2.imwrite(os.path.join(CELL, '..', '..', 'sources', 'law', 'diver_cut_sheet.jpg'), cv2.resize(sheet, None, fx=0.7, fy=0.7))
print(len(FRAMES), 'frames cut')
