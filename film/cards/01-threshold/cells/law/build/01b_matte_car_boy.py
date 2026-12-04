#!/usr/bin/env python3
"""Second body: one model car cut from Formations (1936), clip 6eb03e7f, clip frame 60 (cv2.grabCut, rect init),
with a rough scrap of road round it. Boy: the frame-by-frame GrabCut mattes already cut by cell twins from
Let Yourself Go (1940), clip 46874a7c, are copied (walk poses 165..193 step 2) so this cell is self-contained."""
import cv2, numpy as np, json, os, shutil
CELL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = cv2.imread(os.path.join(CELL, '..', '..', 'sources', 'law', 'car', 'f0060.png'))
S = 3.0; x0, y0, w, h = 146, 150, 48, 60
big = cv2.resize(g[y0:y0 + h, x0:x0 + w], None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4)
mask = np.zeros(big.shape[:2], np.uint8); bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
rect = (int((159 - x0) * S), int((160 - y0) * S), int(22 * S), int(40 * S))
cv2.grabCut(big, mask, rect, bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
body = ((mask == 1) | (mask == 3)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(body, 8); i = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); body = (lab == i).astype(np.uint8)
body = cv2.morphologyEx(body, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
ys, xs = np.nonzero(body); bx, by = xs.mean(), ys.mean(); rng = np.random.RandomState(1936); pts = []
ex, ey = (xs.max() - xs.min()) / 2 + 9, (ys.max() - ys.min()) / 2 + 9
for q in range(9):
    a = 2 * np.pi * (q + rng.uniform(-.3, .3)) / 9; r = ex * ey / np.hypot(ey * np.cos(a), ex * np.sin(a)) + rng.uniform(2, 10)
    pts.append([bx + r * np.cos(a), by + r * np.sin(a)])
scrap = np.zeros_like(body); cv2.fillPoly(scrap, [np.array(pts, np.int32)], 1); scrap = np.maximum(scrap, body)
ys2, xs2 = np.nonzero(scrap); a0, a1, b0, b1 = xs2.min(), xs2.max() + 1, ys2.min(), ys2.max() + 1
os.makedirs(os.path.join(CELL, 'layers', 'car'), exist_ok=True)
cv2.imwrite(os.path.join(CELL, 'layers', 'car', 'car.png'), np.dstack([big[b0:b1, a0:a1], scrap[b0:b1, a0:a1] * 255]))
cv2.imwrite(os.path.join(CELL, 'layers', 'car', 'car_matte.png'), body[b0:b1, a0:a1] * 255)
json.dump({'src_frame': 60, 'src_time_s': round(59 / 29.97, 3), 'anchor': [round(float(bx - a0), 1), round(float(by - b0), 1)], 'scale': S,
           'body_px': int(body.sum())}, open(os.path.join(CELL, 'layers', 'car', 'index.json'), 'w'))
src = os.path.join(CELL, '..', 'twins', 'layers', 'boy'); dst = os.path.join(CELL, 'layers', 'boy')
for f in range(165, 194, 2): shutil.copy(os.path.join(src, 'b%04d.png' % f), dst)
print('car', body.sum(), (a1 - a0, b1 - b0))
