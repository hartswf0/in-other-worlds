#!/usr/bin/env python3
"""B29 GrabCut + B31 alpha matte, frame by frame, of the 1940 hand and pencil.
(No SAM model is installed; segmentation is cv2.grabCut seeded from luminance, then a
local foreground/background colour-line alpha estimate in the boundary band.)
Also tracks the rig landmarks (pencil point T, grip G) with pyramidal Lucas-Kanade.
Out: sources/round/cut/f_XXX.png (RGBA, 320x240), landmarks.json, layers/ copies."""
import cv2, numpy as np, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CELL = os.path.dirname(HERE)
CARD = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(CARD, 'sources', 'round', 'src')
OUT = os.path.join(CARD, 'sources', 'round', 'cut')
os.makedirs(OUT, exist_ok=True)
F0, F1 = 1, 116            # draw-pose frames of the clip (point on the paper)
KEY = 40                   # landmarks read off a gridded enlargement of frame 40
T40, G40 = (152.0, 127.0), (192.0, 112.0)

def load(i):
    return cv2.imread(os.path.join(SRC, 'f_%03d.png' % i))

# ---- landmarks by LK, forward and backward from the key frame
lm = {KEY: [T40, G40]}
lk = dict(winSize=(21, 21), maxLevel=2, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
for rng in (range(KEY + 1, F1 + 1), range(KEY - 1, F0 - 1, -1)):
    prev = cv2.cvtColor(load(KEY), cv2.COLOR_BGR2GRAY); pts = np.float32([T40, G40]).reshape(-1, 1, 2)
    for i in rng:
        g = cv2.cvtColor(load(i), cv2.COLOR_BGR2GRAY)
        nxt, st, err = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, **lk)
        pts = nxt; prev = g
        lm[i] = [tuple(map(float, pts[0, 0])), tuple(map(float, pts[1, 0]))]
ids = list(range(F0, F1 + 1))
arr = np.array([[lm[i][0], lm[i][1]] for i in ids])      # n,2,2
# 5-frame median to take out LK jitter
sm = arr.copy()
for k in range(len(ids)):
    a, b = max(0, k - 2), min(len(ids), k + 3)
    sm[k] = np.median(arr[a:b], axis=0)

def matte(i, T, G):
    im = load(i); h, w = im.shape[:2]
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    mb = cv2.medianBlur(g, 9)                       # removes the map's thin lines
    xs0 = np.arange(w)[None, :].repeat(h, 0)
    m = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
    m[(mb < 118)] = cv2.GC_PR_FGD
    m[(mb > 168)] = cv2.GC_BGD
    m[(mb > 148) & (xs0 > G[0] + 6) & (np.arange(h)[:, None].repeat(w, 1) > G[1] + 28)] = cv2.GC_BGD   # bright paper under the hand is never hand
    xs = np.arange(w)[None, :].repeat(h, 0); ys = np.arange(h)[:, None].repeat(w, 1)
    m[xs < T[0] - 4] = cv2.GC_BGD                   # nothing of the hand lies left of the point
    m[(ys < 40) & (xs < G[0] + 8)] = cv2.GC_BGD     # dark room behind the sheet, left of the hand
    m[(ys > T[1] + 14) & (xs < G[0] + 6)] = cv2.GC_BGD
    m[(mb > 122) & (ys > G[1] + 40)] = cv2.GC_BGD     # lit paper below the hand's shadow edge
    core = (mb < 62) & (xs > G[0] + 14) & (ys > 44)
    m[core] = cv2.GC_FGD
    m[(xs > G[0] + 30) & (ys < 44) & (ys > 3)] = cv2.GC_PR_FGD
    pen = np.zeros((h, w), np.uint8)
    cv2.line(pen, (int(round(T[0] + 2)), int(round(T[1] - 0.5))), (int(round(G[0])), int(round(G[1]))), 255, 3)
    m[pen > 0] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(im, m, None, bg, fg, 4, cv2.GC_INIT_WITH_MASK)
    hard = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)
    # keep the component that holds the grip; fill holes
    n, lab = cv2.connectedComponents(hard)
    keep = lab[int(round(G[1])), int(round(G[0]))]
    hard = (lab == keep).astype(np.uint8) if keep > 0 else hard
    hard = cv2.morphologyEx(hard, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    inv = 1 - hard; n, lab = cv2.connectedComponents(inv)
    edge = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    for k in range(1, n):
        if k not in edge: hard[lab == k] = 1
    # ---- alpha matte in a 3 px band: alpha = (I-B).(F-B)/|F-B|^2 with local F, B
    k3 = np.ones((3, 3), np.uint8)
    sure_f = cv2.erode(hard, k3, iterations=2); sure_b = 1 - cv2.dilate(hard, k3, iterations=2)
    I = im.astype(np.float32)
    def local(mask):
        mk = mask.astype(np.float32)
        num = cv2.GaussianBlur(I * mk[..., None], (0, 0), 5); den = cv2.GaussianBlur(mk, (0, 0), 5)[..., None]
        return num / np.maximum(den, 1e-4)
    Fm, Bm = local(sure_f), local(sure_b)
    d = Fm - Bm
    a = ((I - Bm) * d).sum(2) / np.maximum((d * d).sum(2), 25.0)
    a = np.clip(a, 0, 1)
    alpha = np.where(sure_f > 0, 1.0, np.where(sure_b > 0, 0.0, a)).astype(np.float32)
    alpha[:2, :] = 0                                  # scissor edge at the top of the print
    alpha[xs < T[0] - 2] = 0                          # nothing left of the point
    alpha *= cv2.dilate(hard, k3, iterations=2)       # no stray specks away from the body
    return im, alpha, hard

rec = {}
for k, i in enumerate(ids):
    T, G = sm[k, 0], sm[k, 1]
    im, alpha, hard = matte(i, T, G)
    rgba = np.dstack([im, (alpha * 255).astype(np.uint8)])
    cv2.imwrite(os.path.join(OUT, 'f_%03d.png' % i), rgba)
    rec[i] = dict(T=[float(T[0]), float(T[1])], G=[float(G[0]), float(G[1])], area=int(hard.sum()),
                  method='cv2.grabCut (mask init, 4 iter) + band alpha (I-B).(F-B)/|F-B|^2')
    if k % 20 == 0: print(i, rec[i]['T'], rec[i]['G'], rec[i]['area'], flush=True)
json.dump(dict(frames=rec, key=KEY, note='T pencil point, G grip; source px, 320x240; LK tracked from frame 40, 5-frame median'),
          open(os.path.join(OUT, 'landmarks.json'), 'w'), indent=0)
# check sheet
tiles = []
for i in (1, 20, 40, 60, 80, 100, 116):
    r = cv2.imread(os.path.join(OUT, 'f_%03d.png' % i), cv2.IMREAD_UNCHANGED)
    a = r[..., 3:4] / 255.0
    comp = (r[..., :3] * a + np.array([231, 242, 250]) * (1 - a)).astype(np.uint8)
    T = rec[i]['T']; G = rec[i]['G']
    cv2.circle(comp, (int(T[0]), int(T[1])), 2, (0, 0, 255), -1); cv2.circle(comp, (int(G[0]), int(G[1])), 2, (0, 160, 0), -1)
    tiles.append(cv2.resize(comp, (640, 480), interpolation=cv2.INTER_CUBIC))
tiles.append(np.full_like(tiles[0], 255))
cv2.imwrite(os.path.join(CARD, 'sources', 'round', 'sheets', 'cut_check.jpg'),
            np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:])]))
