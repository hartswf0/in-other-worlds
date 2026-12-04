"""Editor r1: closed-loop check of build/refit.json. Fits a circle to the stroke centres of each ring on ref/card.png scaled to 960 and on the film's last ring frame, and prints the differences."""
import sys, os, json, math, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import restage, stage
def strokes(img):
    dark = (img.max(2) < 110); dark[:180] = False; dark[650:] = False; dark[:, 620:] = False; pts = []
    for y in range(180, 650):
        xs = np.nonzero(dark[y])[0]
        if len(xs):
            for r in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1): pts.append((r.mean(), y))
    for x in range(100, 620):
        ys = np.nonzero(dark[:, x])[0]
        if len(ys):
            for r in np.split(ys, np.nonzero(np.diff(ys) > 1)[0] + 1): pts.append((x, r.mean()))
    return np.array(pts)
def fit_all(img, prior, tol=7.0, max_ang=75.0):
    """one fit for film and card alike: stroke points within tol px of the prior circle and within max_ang degrees of due left."""
    P = strokes(img); out = []
    d = np.stack([np.abs(np.hypot(P[:, 0] - c[0], P[:, 1] - c[1]) - r) for c, r in prior], 1); k = d.argmin(1)
    for i, (c, r) in enumerate(prior):
        ang = np.degrees(np.arctan2(P[:, 1] - c[1], P[:, 0] - c[0])); m = (k == i) & (d[:, i] < tol) & (np.abs((ang + 360) % 360 - 180) < max_ang); p = P[m]
        A = np.c_[2 * p, np.ones(len(p))]; s = np.linalg.lstsq(A, (p ** 2).sum(1), rcond=None)[0]
        out.append((np.array([s[0], s[1], math.sqrt(s[2] + s[0] ** 2 + s[1] ** 2)]), int(m.sum())))
    return out
if __name__ == '__main__':
    card = np.asarray(Image.open(os.path.join(restage.CARD, 'ref/card.png')).convert('RGB').resize((960, 960), Image.LANCZOS)).astype(np.float32)
    last = np.asarray(restage.draw_rings_and_disc(Image.new('RGB', (960, 960), stage.PAPER), 1490)).astype(np.float32)
    for tol in (5.0, 7.0, 10.0):
        for (f, nf), (k, nk) in zip(fit_all(last, restage.RING_FINAL_R1, tol), fit_all(card, restage.RING_FINAL_R1, tol)):
            print(tol, 'film', f.round(1), nf, 'card', k.round(1), nk, 'd_centre %.1f d_radius %.1f' % (math.hypot(*(k - f)[:2]), abs(k[2] - f[2])))
    Image.fromarray(np.hstack([last, card]).astype(np.uint8)).save(os.path.join(restage.CARD, 'frames-r1/end_vs_card.png'))
    Image.fromarray((0.5 * last + 0.5 * card).astype(np.uint8)).save(os.path.join(restage.CARD, 'frames-r1/end_blend.png'))
