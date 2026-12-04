import os, sys, json, math
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(CARD, 'sources', 'other-bodies'); RAW = os.path.join(SRC, 'raw'); LAY = os.path.join(CELL, 'layers')
CLIP_ID = '652e9a2d-1bf9-57bb-9a49-33397e9432e5'
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/%s.mp4' % CLIP_ID
sys.path.insert(0, CARD)
UP = 4
BOYS = {'A': (12, 46), 'B': (78, 108), 'C': (146, 171)}     # usable frames (0-based) inside the plan's ranges 0-54, 72-117, 141-180
# hand-read rough positions from the contact strips (frame -> x, y in source px); only used to pick the right moving component
HINT = {'A': {3: (15, 100), 9: (25, 90), 12: (60, 85), 15: (95, 90), 18: (118, 105), 21: (135, 120), 24: (145, 125), 27: (160, 120), 30: (170, 105), 33: (200, 110), 36: (210, 112), 39: (222, 125), 42: (240, 150), 45: (250, 170), 48: (268, 185), 51: (280, 200)},
        'B': {73: (12, 110), 75: (20, 110), 78: (25, 110), 81: (40, 115), 84: (50, 100), 87: (75, 105), 90: (85, 112), 93: (95, 115), 96: (110, 110), 99: (110, 105), 102: (120, 120), 105: (125, 135), 108: (135, 150), 111: (140, 165), 114: (150, 175)},
        'C': {142: (15, 55), 144: (20, 60), 147: (22, 80), 150: (30, 70), 153: (40, 85), 156: (50, 80), 159: (55, 75), 162: (60, 78), 165: (70, 85), 168: (75, 100), 171: (82, 115), 174: (95, 125), 177: (92, 140)}}
def raw(k, gray=True): return cv2.imread(os.path.join(RAW, '%04d.png' % (k + 1)), 0 if gray else 1)
def hint(b, k):
    ks = sorted(HINT[b]); xs = [HINT[b][q][0] for q in ks]; ys = [HINT[b][q][1] for q in ks]
    return float(np.interp(k, ks, xs)), float(np.interp(k, ks, ys))
def axis_of(a):
    ys, xs = np.nonzero(a > 127)
    c = np.array([xs.mean(), ys.mean()]); d = np.stack([xs, ys], 1) - c
    w, v = np.linalg.eigh(np.cov(d.T)); ax = v[:, 1]; p = d @ ax
    return c, math.degrees(math.atan2(ax[1], ax[0])) % 180.0, float(p.max() - p.min()), float(np.ptp(d @ v[:, 0]))
