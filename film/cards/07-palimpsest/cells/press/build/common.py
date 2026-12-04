"""Cell press: shared geometry and drawing. Sheet px; card-scale window = sheet 960..1920 (frame px = sheet px - 960)."""
import os, json, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(CARD, 'sources', 'press'); KIT = '/home/user/bolas/tools/allways-forage'
PAPER = (249, 241, 230); BLACK = (29, 22, 7); OCHRE = (188, 136, 46)
G = json.load(open(os.path.join(CARD, 'ref/geometry.json')))['frame_960']
MISS = json.load(open(os.path.join(CARD, 'state/miss.json')))
STRATA = json.load(open(os.path.join(CARD, 'cells/see-through/state/strata.json')))
SCALE = STRATA['sheet']['source_to_sheet']['scale']
# r1 (amendment press-r1, option b): the offset between ring 1 and the pressed disc is the EXPLORATORY first-rest vector of state/miss.json
# (cup 2 first rest minus cup 1 last rest, 2.75 source px, not preregistered), in its own direction, unrotated, carried to plan by the same recorded affine as the ring.
A = dict(cx=960 + G['A']['cx'], cy=960 + G['A']['cy'], r=G['A']['r'])
DISC = dict(cx=960 + G['disc']['cx'], cy=960 + G['disc']['cy'], r=G['disc']['r'])
_pts = np.array(next(c for c in STRATA['contexts'] if c['id'] == 'C3_ring1')['contour_sheet'], np.float32)
(EX, EY), (_d1, _d2), EANG = cv2.fitEllipse(_pts); SEMI_X, SEMI_Y = max(_d1, _d2) / 2, min(_d1, _d2) / 2
SX, SY = G['B']['r'] / SEMI_X, G['B']['r'] / SEMI_Y            # oblique -> plan (axis scaling)
EXPL = MISS['exploratory_not_preregistered']                     # vector = cup2 - cup1, source px
OFF = (-EXPL['vector'][0] * SCALE * SX, -EXPL['vector'][1] * SCALE * SY)   # ring (cup 1) minus disc (second placement), plan sheet px
MISS_LEN = float(np.hypot(*OFF))
_sc = np.array(EXPL['local_scatter'], float); _sd = np.sqrt((_sc ** 2).sum(0))
OFF_SD = (float(_sd[0] * SCALE * SX), float(_sd[1] * SCALE * SY))          # 1 sd of the offset in plan px from the recorded local scatter
RING = dict(cx=DISC['cx'] + OFF[0], cy=DISC['cy'] + OFF[1], r=G['B']['r'])
LID_R = 270.0
STROKE = 9.0
CARDVIEW = (960.0, 960.0, 1.0)   # x0, y0, scale
_u = np.array(OFF) / MISS_LEN; _cc = np.array([DISC['cx'], DISC['cy']]) + _u * (DISC['r'] + MISS_LEN / 2)
CLOSEVIEW = (float(_cc[0] - 240), float(_cc[1] - 240), 2.0)   # x2 on the crescent

def circle_cov(c, view, kind, N=960, ss=3, stroke=STROKE):
    """coverage 0..1 of a disc ('fill') or line ring ('line') in a frame at this view; supersampled."""
    x0, y0, s = view; n = N * ss
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    d = np.hypot((xx + .5) / ss / s + x0 - c['cx'], (yy + .5) / ss / s + y0 - c['cy'])
    m = (d <= c['r']) if kind == 'fill' else (np.abs(d - c['r']) <= stroke / 2)
    return cv2.resize(m.astype(np.float32), (N, N), interpolation=cv2.INTER_AREA)

def comp(base, rgb, cov):
    return base * (1 - cov[..., None]) + np.array(rgb, np.float32) * cov[..., None] if np.ndim(rgb) == 1 or isinstance(rgb, tuple) else base * (1 - cov[..., None]) + rgb * cov[..., None]

def paper(N=960): return np.full((N, N, 3), PAPER, np.float32)
def save(path, img): cv2.imwrite(path, cv2.cvtColor(np.clip(img + .5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
def load_rgb(path): return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
