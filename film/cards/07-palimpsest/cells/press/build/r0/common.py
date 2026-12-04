"""Cell press: shared geometry and drawing. Sheet px; card-scale window = sheet 960..1920 (frame px = sheet px - 960)."""
import os, json, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(CARD, 'sources', 'press'); KIT = '/home/user/bolas/tools/allways-forage'
PAPER = (249, 241, 230); BLACK = (29, 22, 7); OCHRE = (188, 136, 46)
G = json.load(open(os.path.join(CARD, 'ref/geometry.json')))['frame_960']
MISS = json.load(open(os.path.join(CARD, 'state/miss.json')))
STRATA = json.load(open(os.path.join(CARD, 'cells/see-through/state/strata.json')))
SCALE = STRATA['sheet']['source_to_sheet']['scale']
v = np.array(MISS['miss_vector_source_px'], float)
MISS_LEN = float(np.hypot(*v) * SCALE)                       # measured length, sheet px, not altered
u = np.array([31.0, 8.0]); u /= np.hypot(*u)                 # card direction disc -> ring B
MISS_ROT_DEG = float(np.degrees(np.arctan2(u[1], u[0]) - np.arctan2(-v[1], -v[0])))  # recorded rotation (ring = cup1, disc = cup2: ring - disc = -v)
A = dict(cx=960 + G['A']['cx'], cy=960 + G['A']['cy'], r=G['A']['r'])
DISC = dict(cx=960 + G['disc']['cx'], cy=960 + G['disc']['cy'], r=G['disc']['r'])
RING = dict(cx=DISC['cx'] + u[0] * MISS_LEN, cy=DISC['cy'] + u[1] * MISS_LEN, r=G['B']['r'])
STROKE = 9.0
CARDVIEW = (960.0, 960.0, 1.0)   # x0, y0, scale
CLOSEVIEW = (960 + 650 - 240, 960 + 523 - 240, 2.0)

def circle_cov(c, view, kind, N=960, ss=4, stroke=STROKE):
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
