"""fitring.py -- register the end-card ring to ref/card.png (B5). Coordinate descent on 12 numbers (outer and inner ellipse centre and
semi-axes, two exponents, the band rows), starting from ref/geometry.json, maximising IoU with the card's ring (pixels nearer the sampled
green than the sampled paper). Writes build/ringfit.json. Used ONLY for the last two shots (Z1, Z2); every other ring in the film is
build/ring.py from ref/geometry.json, whose unfitted IoU with the card is recorded here too."""
import os, sys, json, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import ring as R
S = 960 / 361.0; PAPER = np.array([251, 243, 234], np.float32); GREEN = np.array([26, 66, 56], np.float32)
ys, xs = np.mgrid[0:960, 0:960].astype(np.float32); X = (xs + 0.5) / S; Y = (ys + 0.5) / S
def card_mask():
    c = np.asarray(Image.open(os.path.join(ROOT, 'ref', 'card.png')).convert('RGB').resize((960, int(round(359 * S))), Image.LANCZOS)).astype(np.float32)
    c = np.vstack([c, np.tile(c[-1:], (960 - c.shape[0], 1, 1))]); a = ((PAPER - c) @ (PAPER - GREEN)) / ((PAPER - GREEN) @ (PAPER - GREEN))
    m = (a > 0.5) & (c[..., 1] - c[..., 0] > 8); m[:int(56 * S)] = 0; m[int(246 * S):] = 0; return m
def mask(p, ss=1):
    ocx, ocy, oa, ob, icx, icy, ia, ib, no, ni, b0, b1 = p
    o = (np.abs((X - ocx) / oa) ** no + np.abs((Y - ocy) / ob) ** no) <= 1; i = (np.abs((X - icx) / ia) ** ni + np.abs((Y - icy) / ib) ** ni) > 1
    return o & i & ~((Y >= b0) & (Y < b1))
def alpha(p, ss=3):          # antialiased version for drawing
    import cv2
    n = 960 * ss; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); Xs = (xx + 0.5) / ss / S; Ys = (yy + 0.5) / ss / S
    ocx, ocy, oa, ob, icx, icy, ia, ib, no, ni, b0, b1 = p
    m = ((np.abs((Xs - ocx) / oa) ** no + np.abs((Ys - ocy) / ob) ** no) <= 1) & ((np.abs((Xs - icx) / ia) ** ni + np.abs((Ys - icy) / ib) ** ni) > 1) & ~((Ys >= b0) & (Ys < b1))
    return cv2.resize(m.astype(np.float32), (960, 960), interpolation=cv2.INTER_AREA)
if __name__ == '__main__':
    mb = card_mask(); iou = lambda p: float((mask(p) & mb).sum() / (mask(p) | mb).sum())
    p = [R.OCX, R.OCY, R.OA, R.OB, R.ICX, R.ICY, R.IA, R.IB, 2.0, 2.0, float(R.BAND[0]), float(R.BAND[1])]; start = iou(p); best = start
    steps = [0.5] * 8 + [0.05, 0.05, 0.25, 0.25]
    for it in range(12):
        imp = False
        for k in range(len(p)):
            for sg in (1, -1):
                q = list(p); q[k] += sg * steps[k]; v = iou(q)
                if v > best + 1e-5: p, best, imp = q, v, True
        if not imp: steps = [s / 2 for s in steps]
    json.dump({'params': ['outer cx', 'outer cy', 'outer a', 'outer b', 'inner cx', 'inner cy', 'inner a', 'inner b', 'outer exponent', 'inner exponent', 'band y0', 'band y1'],
               'start_from_geometry_json': [R.OCX, R.OCY, R.OA, R.OB, R.ICX, R.ICY, R.IA, R.IB, 2.0, 2.0, float(R.BAND[0]), float(R.BAND[1])], 'fit': p,
               'iou_unfitted_ring_py': start, 'iou_fitted': best, 'units': 'card px (ref/card.png, 361x359)'}, open(os.path.join(HERE, 'ringfit.json'), 'w'), indent=1)
    print(start, best, p)
