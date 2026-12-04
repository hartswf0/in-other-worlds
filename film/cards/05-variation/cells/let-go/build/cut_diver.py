"""Cut the diver out of 55c605ed frames 272-470 (dark body on bright sky).
Method: local-background difference threshold -> connected component tracked backwards from an
isolated frame -> cv2.grabCut refinement inside the tracked box -> feathered alpha (B29 GrabCut, B31 alpha matting by
gaussian feather of the hard matte; B30 SAM 2 is NOT installed and not used).
Output: sources/let-go/diver/dNNNN.png (RGBA, source scale, flipped horizontally so the dive goes left->right)
and diver.json (per frame: bbox, centroid, axis angle head-direction, length)."""
import cv2, numpy as np, json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.abspath(os.path.join(HERE, '../../../sources/let-go'))
os.makedirs(SRC + '/diver', exist_ok=True)
A, B = 272, 470
def spire_x(g):
    # mast finial/spire: darkest thin column in the rows above the A-frame (used to cut the mast away from the standing man)
    band = g[35:70, 200:310].astype(np.float32); col = (cv2.blur(band, (15, 1)) - band).sum(0)
    return 200 + int(np.argmax(col))
def darkmask(g, k=0):
    bg = cv2.medianBlur(g, 31).astype(np.int16)
    d = bg - g.astype(np.int16)
    if k > 400: return ((d > 11) & (g < 215)).astype(np.uint8)      # pale legs late in the flight
    m = ((d > 28) & (g < 150)).astype(np.uint8)
    if k and k <= 301: m[:, spire_x(g) - 9:] = 0                     # standing beside the mast: cut the mast off
    return m
frames = {k: cv2.imread(SRC + '/raw/f%04d.png' % k) for k in range(A, B + 1)}
# seed: frame 400, diver isolated left of mast: largest blob with x<200
def comps(m):
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8); return n, lab, st, cen
masks = {}
def pick(k, prev):
    g = cv2.cvtColor(frames[k], cv2.COLOR_BGR2GRAY); m = darkmask(g, k)
    if prev is None:
        m[:, 200:] = 0; n, lab, st, cen = comps(m); i = 1 + int(np.argmax(st[1:, 4])); return (lab == i).astype(np.uint8)
    near = cv2.dilate(prev, np.ones((13, 13) if k > 400 else (9, 9), np.uint8))
    m2 = m & near
    return m2
prev = None
for k in range(400, B + 1): prev = pick(k, prev); masks[k] = prev
prev = masks[400]
for k in range(399, A - 1, -1): prev = pick(k, prev); masks[k] = prev
meta = {}
for k in range(A, B + 1):
    m = masks[k]
    # keep largest component
    n, lab, st, cen = comps(m)
    if n < 2: continue
    i = 1 + int(np.argmax(st[1:, 4])); m = (lab == i).astype(np.uint8)
    x, y, w, h = cv2.boundingRect(m); p = 8
    x0, y0, x1, y1 = max(0, x - p), max(0, y - p), min(320, x + w + p), min(240, y + h + p)
    gc = np.full((240, 320), cv2.GC_BGD, np.uint8)
    gc[y0:y1, x0:x1] = cv2.GC_PR_BGD
    gc[cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0] = cv2.GC_PR_FGD
    gc[cv2.erode(m, np.ones((2, 2), np.uint8)) > 0] = cv2.GC_FGD
    try:
        cv2.grabCut(frames[k], gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK)
        r = ((gc == 1) | (gc == 3)).astype(np.uint8)
        if r.sum() < 0.6 * m.sum() or r.sum() > 2.0 * m.sum(): r = m
    except cv2.error: r = m
    r = r & cv2.dilate(m, np.ones((5, 5), np.uint8))
    crop = frames[k][y0:y1, x0:x1]; a = r[y0:y1, x0:x1].astype(np.float32)
    big = cv2.resize(crop, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    ab = cv2.resize(a, None, fx=4, fy=4, interpolation=cv2.INTER_LINEAR); ab = cv2.GaussianBlur(ab, (0, 0), 1.6)
    ab = np.clip((ab - 0.35) / 0.3, 0, 1)
    rgba = np.dstack([big, (ab * 255).astype(np.uint8)])[:, ::-1]      # flip: dive goes left -> right
    cv2.imwrite(SRC + '/diver/d%04d.png' % k, rgba)
    ys, xs = np.nonzero(rgba[:, :, 3] > 128); pts = np.stack([xs, ys], 1).astype(np.float32)
    c = pts.mean(0); _, _, vt = np.linalg.svd(pts - c, full_matrices=False); ax = vt[0]
    proj = (pts - c) @ ax; L = float(proj.max() - proj.min())
    meta[k] = dict(w=int(rgba.shape[1]), h=int(rgba.shape[0]), cx=float(c[0]), cy=float(c[1]), ax=[float(ax[0]), float(ax[1])], length4=L,
                   area=int(len(xs)), src_bbox=[x0, y0, x1, y1])
json.dump(meta, open(SRC + '/diver/diver.json', 'w'))
print(len(meta), 'frames cut')
