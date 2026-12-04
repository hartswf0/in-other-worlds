import os, sys, json, math
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(CARD, 'sources', 'as-it-was'); RAW = os.path.join(SRC, 'raw'); LAY = os.path.join(CELL, 'layers')
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/55c605ed-9ddd-563f-89b4-acf69aaed8f6.mp4'
sys.path.insert(0, CARD)
UP = 4  # cut-outs are stored at 4x source resolution (cubic upsample before grabCut, for smoother contours)
def raw(k, gray=True): return cv2.imread(os.path.join(RAW, '%04d.png' % (k + 1)), 0 if gray else 1)
def refine(gray, m0, box, sure=None, iters=2, feather=1.2):
    """threshold/hand mask m0 (uint8 0/1, source res) -> grabCut on a 4x cubic upsample of the crop -> feathered alpha.
    returns (L 4x crop, alpha 4x crop)"""
    x0, y0, x1, y1 = box
    g = cv2.resize(gray[y0:y1, x0:x1], None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
    m = cv2.resize(m0[y0:y1, x0:x1], None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR)
    core = cv2.erode((m > 0.6).astype(np.uint8), np.ones((5, 5), np.uint8))
    wide = cv2.dilate((m > 0.3).astype(np.uint8), np.ones((9, 9), np.uint8))
    gm = np.full(m.shape, cv2.GC_BGD, np.uint8); gm[wide > 0] = cv2.GC_PR_BGD; gm[m > 0.5] = cv2.GC_PR_FGD; gm[core > 0] = cv2.GC_FGD
    if sure is not None:
        s = cv2.resize(sure[y0:y1, x0:x1], None, fx=UP, fy=UP, interpolation=cv2.INTER_NEAREST); gm[s > 0] = cv2.GC_FGD
    try:
        bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
        cv2.grabCut(cv2.cvtColor(g, cv2.COLOR_GRAY2BGR), gm, None, bg, fg, iters, cv2.GC_INIT_WITH_MASK)
        a = ((gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)).astype(np.uint8)
    except cv2.error:
        a = (m > 0.5).astype(np.uint8)
    if a.sum() < 0.4 * (m > 0.5).sum(): a = (m > 0.5).astype(np.uint8)   # grabCut collapsed: keep the threshold mask
    n, lab, st, _ = cv2.connectedComponentsWithStats(a)
    if n > 2: a = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    al = cv2.GaussianBlur(a.astype(np.float32), (0, 0), feather)
    return g, np.clip(al * 255, 0, 255).astype(np.uint8)
def save_la(path, g, a):
    cv2.imwrite(path, np.dstack([g, g, g, a]))
def axis_of(a):
    """centroid, body-axis angle (deg, image coords, 0..180), length along axis, from an alpha (any scale)"""
    ys, xs = np.nonzero(a > 127)
    c = np.array([xs.mean(), ys.mean()]); d = np.stack([xs, ys], 1) - c
    w, v = np.linalg.eigh(np.cov(d.T)); ax = v[:, 1]; p = d @ ax
    return c, math.degrees(math.atan2(ax[1], ax[0])) % 180.0, float(p.max() - p.min()), float(np.ptp(d @ v[:, 0]))
