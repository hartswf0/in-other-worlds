"""Shared sheet geometry for the r1 assembly (montage editor). One ring 1 for the whole film:
lift's stored ellipse (cells/lift/state/strata.json, context C3_ring1, ellipse_src), in 320x240
source px of POTTERY clip 163bcd54. Nothing here fits or moves it."""
import os, json, numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(CARD, 'sources')
PAPER = (249, 241, 230); BLACK = (29, 22, 7); OCHRE = (188, 136, 46)
_s = json.load(open(os.path.join(CARD, 'cells/lift/state/strata.json')))
RING = [c for c in _s['contexts'] if c['id'] == 'C3_ring1'][0]['ellipse_src']
def ring_src(n=720):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([RING['cx'] + RING['a'] * np.cos(t), RING['cy'] + RING['b'] * np.sin(t)], 1)
def line_mask(pts_screen, lw, closed=True, SS=3):
    m = np.zeros((960 * SS, 960 * SS), np.uint8)
    p = np.round(np.asarray(pts_screen) * SS * 16).astype(np.int32)
    cv2.polylines(m, [p], closed, 255, int(round(lw * SS)), cv2.LINE_AA, shift=4)
    return cv2.resize(m, (960, 960), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
def paper():
    im = np.empty((960, 960, 3), np.float32); im[:] = PAPER; return im
def ink(img, L, col=BLACK):
    return img * (1 - L[..., None]) + np.array(col, np.float32) * L[..., None]
