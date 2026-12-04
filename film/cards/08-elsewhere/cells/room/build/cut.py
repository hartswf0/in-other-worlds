"""B29/B31 (no SAM installed): cut the boy out of clip 46874a7c frame by frame with cv2.grabCut.
Seed frame 200 gets a matte drawn by hand as polygons; every other frame carries its neighbour's matte across by
Farneback optical flow and re-solves grabCut only inside a 2 px band round the carried edge. Edge alpha: 2x-supersampled
mask, small gaussian feather. Writes layers/boy/NNNN.png (RGBA, source px x2), layers/boy/track.json."""
import cv2, numpy as np, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.join(CELL, '..', '..', 'sources', 'room', 'f46874')
OUT = os.path.join(CELL, 'layers', 'boy'); os.makedirs(OUT, exist_ok=True)
A, B, SEED, K = 150, 253, 200, 2
RECT = (86, 50, 122, 190)   # x, y, w, h in source px at frame 200 (hand-set from the enlarged frame)
def load(i):
    return cv2.resize(cv2.imread(os.path.join(SRC, f'{i:04d}.png')), None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
def solve(img, init):
    bg = np.zeros((1, 65)); fg = np.zeros((1, 65)); m = init.copy()
    cv2.grabCut(img, m, None, bg, fg, 3, cv2.GC_INIT_WITH_MASK)
    return ((m == 1) | (m == 3)).astype(np.uint8)
def biggest(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n <= 1: return m
    k = 1 + np.argmax(st[1:, 4]); return (lab == k).astype(np.uint8)
masks = {}
# SEED MATTE drawn by hand on frame 200 from a gridded 6x enlargement (source px), then snapped by a band-limited grabCut
POLY = [
 [(150,90),(178,86),(186,92),(190,112),(186,130),(152,132),(150,115),(146,100)],                       # shirt
 [(155,78),(172,78),(176,90),(152,92)],                                                                 # neck, collar
 [(150,90),(142,97),(138,108),(125,116),(100,118),(93,120),(92,128),(100,128),(126,124),(146,116),(152,105)],  # leading arm and hand
 [(184,92),(192,105),(195,120),(191,129),(185,128)],                                                    # trailing arm
 [(152,131),(186,129),(194,150),(197,185),(193,197),(180,199),(172,182),(165,199),(150,204),(143,200),(146,170),(149,145)],  # breeches
 [(146,199),(160,199),(160,226),(162,233),(144,233),(147,215)],                                         # near leg, sock, shoe
 [(183,196),(194,196),(197,228),(201,237),(185,237),(186,215)]]                                         # far leg, sock, shoe
def seed_mask(shape):
    m = np.zeros(shape, np.uint8)
    for p in POLY: cv2.fillPoly(m, [np.array(p, np.int32) * K], 1)
    cv2.ellipse(m, (159 * K, 68 * K), (11 * K, 13 * K), 0, 0, 360, 1, -1)                              # head
    return m
ker = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
def snap(img, prior, band):
    """grabCut allowed to move the edge only inside a band round the prior matte."""
    m = np.zeros(prior.shape, np.uint8); m[cv2.dilate(prior, ker(band)) == 1] = 2; m[prior == 1] = 3; m[cv2.erode(prior, ker(band)) == 1] = 1
    out = solve(img, m); out = cv2.morphologyEx(out, cv2.MORPH_OPEN, ker(1))
    if abs(int(out.sum()) - int(prior.sum())) > 0.10 * prior.sum(): return prior, False     # reject a runaway solve, keep the carried matte
    return out, True
img0 = load(SEED); masks[SEED], _ = snap(img0, seed_mask(img0.shape[:2]), 2)
rejected = []
for order in (range(SEED + 1, B + 1), range(SEED - 1, A - 1, -1)):
    prev = masks[SEED]; pimg = cv2.cvtColor(img0, cv2.COLOR_BGR2GRAY)
    for i in order:
        img = load(i); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        fl = cv2.calcOpticalFlowFarneback(g, pimg, None, 0.5, 4, 21, 4, 7, 1.5, 0)          # backward flow: where each new pixel came from
        hh, ww = g.shape; gx, gy = np.meshgrid(np.arange(ww, dtype=np.float32), np.arange(hh, dtype=np.float32))
        warped = (cv2.remap(prev.astype(np.float32), gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_LINEAR) > 0.5).astype(np.uint8)
        cur, ok = snap(img, warped, 2)
        if not ok: rejected.append(i)
        masks[i] = cur; prev = cur; pimg = g
print('band solves rejected at frames', rejected)
track = {}
for i in range(A, B + 1):
    img = load(i); m = masks[i]
    al = cv2.GaussianBlur((m * 255).astype(np.uint8), (0, 0), 0.9)
    al = np.clip((al.astype(float) - 70) * 255 / 150, 0, 255).astype(np.uint8)   # pull the feather inside the edge (no halo)
    ys, xs = np.where(m > 0); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    rgba = np.dstack([img[y0:y1, x0:x1], al[y0:y1, x0:x1]])
    cv2.imwrite(os.path.join(OUT, f'{i:04d}.png'), rgba)
    hh = y1 - y0; band = m[y0 + int(.12 * hh):y0 + int(.50 * hh)]            # arm band: shoulders to waist
    bx = np.where(band.any(0))[0]; hand_x = float(bx.min())                  # leading (left) hand = leftmost matte column in the band
    hy = np.where(band[:, int(hand_x):int(hand_x) + 6].any(1))[0]; hand_y = float(y0 + int(.12 * hh) + hy.mean())
    foot = m[y1 - int(.06 * hh):y1]; fx = np.where(foot.any(0))[0]
    track[i] = dict(bbox=[int(x0), int(y0), int(x1), int(y1)], hand=[hand_x / K, hand_y / K], feet_x=[fx.min() / K, fx.max() / K],
                    bottom=y1 / K, top=y0 / K, area=int(m.sum()))
json.dump(dict(k=K, frames=track, rejected=rejected, note='coordinates in source px (320x240); png crops are at k x source px; bbox in k x px'), open(os.path.join(OUT, 'track.json'), 'w'))
