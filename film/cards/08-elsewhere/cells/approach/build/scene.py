"""B5 Norstein multiplane: THE ROOM as glass planes at stated z (d = distance in front of the wall, world px).
Scene graph (far to near):
  d = -120  dot (handmade, stage)           d = 0     wall, parked shutter and its rail stub (handmade)
  d = 1050  boy (foraged)                   d = 1250  sheet S3 (handmade tracing paper)
  d = 1600  row of people (foraged)         d = 1750  sheet S2
  d = 1850  woman (foraged)                 d = 2300  sheet S1
Each tracing-paper sheet is a plane of flat paper colour at a fixed opacity. It veils only what stands behind it
(the veil is painted in depth order, not laid over the finished frame), it has torn edges fixed in its own plane,
it covers only part of the room, and it has a tear on the aisle through which the camera passes. No blur anywhere.
A plane the camera has passed (d >= D) is no longer drawn."""
import os, sys, json, math, numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL))
sys.path.insert(0, FILM)
import stage
W = H = stage.W
VEIL = 0.42                                   # opacity of one sheet toward paper
SHUTTER_C = (stage.OP['c'][0] - stage.SHUTTER_TRAVEL * stage.SHUTTER_PARK, stage.OP['c'][1]); SHUTTER_R = (stage.OP['rx'] + 1.5, stage.OP['ry'] + 1.5)
RAIL = dict(y=230.0, x0=-309.0, x1=SHUTTER_C[0] + SHUTTER_R[0], ticks=(-309.0, -209.0, -109.0))

# ---- standees: foraged cut-outs; box = the fixed source crop all their frames share ----
STANDEES = dict(
    boy=dict(d=1050.0, world_h=200.0, side='left', inner=56.0, fps=29.97, frames=list(range(96, 120)), title='Let Yourself Go (1940)'),
    row=dict(d=1600.0, world_h=250.0, side='right', inner=40.0, fps=25.0, frames=list(range(49, 73)), title='Winter in Den Haag / IJs in Den Haag (1922)'),
    woman=dict(d=1850.0, world_h=230.0, side='left', inner=62.8, fps=25.0, frames=list(range(49, 73)), title='Winter in Den Haag / IJs in Den Haag (1922)'),
)
_cache = {}
def standee_img(nm, n):
    k = (nm, n)
    if k not in _cache: _cache[k] = Image.open(os.path.join(CELL, 'layers', nm, '%04d.png' % n)).convert('RGBA')
    return _cache[k]
def standee_rect(nm):
    """world rectangle x0, y0, x1, y1 of the standee's box on its plane (feet on the floor line)."""
    st = STANDEES[nm]; im = standee_img(nm, st['frames'][0]); w = st['world_h'] * im.width / im.height
    if st['side'] == 'left': x1 = stage.CARD_C[0] - st['inner']; x0 = x1 - w
    else: x0 = stage.CARD_C[0] + st['inner']; x1 = x0 + w
    return (x0, stage.FLOOR_Y - st['world_h'], x1, stage.FLOOR_Y)
def standee_frame(nm, f):
    """source frame shown at film frame f: real speed, played forward then back (ping-pong) over all its distinct frames."""
    st = STANDEES[nm]; n = len(st['frames']); i = int(math.floor(f / 24.0 * st['fps'])) % (2 * n - 2); i = i if i < n else 2 * n - 2 - i
    return st['frames'][i]

# ---- sheets: handmade tracing paper ----
def _noise(seed, n, amp):
    r = np.random.RandomState(seed); return (r.rand(n) * 2 - 1) * amp
SHEETS = dict(
    S1=dict(d=2300.0, kind='x_ge', edge=160.0, seed=11),      # hangs across the right-hand part of the room; torn left edge
    S2=dict(d=1750.0, kind='x_le', edge=200.0, seed=22),      # hangs across the left-hand part; torn right edge
    S3=dict(d=1250.0, kind='y_le', edge=195.0, seed=33),      # hangs from above; torn hem
)
KNOT = 1.5                                    # world px between tear knots along an edge
for _nm, _s in SHEETS.items():
    _s['jit'] = _noise(_s['seed'], 1200, 1.6) + np.repeat(_noise(_s['seed'] + 1, 150, 2.4), 8)     # fine tear + coarse wander
    _s['tear'] = 2.6 + _noise(_s['seed'] + 2, 36, 0.6)                                                # radius of the aisle tear by angle (36 knots)
TEAR_MIN = {k: float(v['tear'].min()) for k, v in SHEETS.items()}

def _edge_offset(s, t):
    """torn edge displacement at position t (world px along the edge): hard-kneed polyline through the knots."""
    return np.interp(t / KNOT + 600.0, np.arange(1200), s['jit'])
def _tear_radius(s, ang):
    return np.interp((ang % (2 * np.pi)) / (2 * np.pi) * 36.0, np.arange(37), np.append(s['tear'], s['tear'][0]))
def sheet_cover(nm, xp, yp):
    """bool: is plane point (xp, yp) on the paper of sheet nm?"""
    s = SHEETS[nm]
    if s['kind'] == 'x_ge': c = xp >= s['edge'] + _edge_offset(s, yp)
    elif s['kind'] == 'x_le': c = xp <= s['edge'] + _edge_offset(s, yp)
    else: c = yp <= s['edge'] + _edge_offset(s, xp)
    dx = xp - stage.CARD_C[0]; dy = yp - stage.CARD_C[1]
    return c & (np.hypot(dx, dy) > _tear_radius(s, np.arctan2(dy, dx)))
def sheet_clearance(nm, x, y):
    """distance (world px) from plane point (x, y) to the nearest paper of the sheet; 0 if the point is on paper."""
    if bool(sheet_cover(nm, np.array([x]), np.array([y]))[0]): return 0.0
    for r in np.arange(0.05, 400.0, 0.05):
        a = np.linspace(0, 2 * np.pi, 180, endpoint=False)
        if sheet_cover(nm, x + r * np.cos(a), y + r * np.sin(a)).any(): return float(r)
    return 400.0
_SS = 2
_gy, _gx = np.mgrid[0:H * _SS, 0:W * _SS]; _gx = (_gx + 0.5) / _SS; _gy = (_gy + 0.5) / _SS
def sheet_mask(nm, c):
    """float HxW in 0..1: screen coverage of sheet nm from camera c (2 x 2 supersampled, hard torn edge)."""
    s = stage.scale(c, SHEETS[nm]['d']); xp = c['cx'] + (_gx - W / 2) / s; yp = c['cy'] + (_gy - H / 2) / s
    m = sheet_cover(nm, xp, yp).astype(np.float32)
    return m.reshape(H, _SS, W, _SS).mean((1, 3))

# ---- drawing ----
def place_big(frame, rgba, rect, c, d):
    """paste a cut-out whose world rectangle on plane d is rect; crops the source to what is on screen so that a
    plane close to the lens can be drawn without building a giant image. Lanczos only. Returns its on-screen alpha (HxW uint8)."""
    assert d >= 0.0, 'law of the elsewhere'
    (sx0, sy0), (sx1, sy1) = stage.project(rect[:2], c, d), stage.project(rect[2:], c, d)
    alpha = np.zeros((H, W), np.uint8)
    ix0, iy0, ix1, iy1 = max(0, int(math.floor(sx0))), max(0, int(math.floor(sy0))), min(W, int(math.ceil(sx1))), min(H, int(math.ceil(sy1)))
    if ix1 <= ix0 or iy1 <= iy0: return alpha
    kx = rgba.width / (sx1 - sx0); ky = rgba.height / (sy1 - sy0)
    box = (max(0.0, (ix0 - sx0) * kx), max(0.0, (iy0 - sy0) * ky), min(float(rgba.width), (ix1 - sx0) * kx), min(float(rgba.height), (iy1 - sy0) * ky))
    if box[2] - box[0] < 1e-3 or box[3] - box[1] < 1e-3: return alpha
    r = rgba.resize((ix1 - ix0, iy1 - iy0), Image.LANCZOS, box=box)
    frame.paste(r, (ix0, iy0), r); alpha[iy0:iy1, ix0:ix1] = np.asarray(r)[..., 3]; return alpha

def shutter_overlay(c):
    """RGBA: the parked cover (same green disc as cell A, off the slab so no seam) and the stub of rail it rests on."""
    SS = 2; ov = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); s = stage.scale(c) * SS
    def P(x, y): a, b = stage.project((x, y), c); return a * SS, b * SS
    X, Y = P(*SHUTTER_C); d.ellipse([X - SHUTTER_R[0] * s, Y - SHUTTER_R[1] * s, X + SHUTTER_R[0] * s, Y + SHUTTER_R[1] * s], fill=stage.GREEN + (255,))
    lw = max(2, int(round(1.2 * s))); a, b = P(RAIL['x0'], RAIL['y']); e, g = P(RAIL['x1'], RAIL['y']); d.line([a, b, e, g], fill=stage.INK + (255,), width=lw)
    for tx in RAIL['ticks']:
        a, b = P(tx, RAIL['y']); d.line([a, b, a, b + 7 * s], fill=stage.INK + (255,), width=lw)
    return ov.resize((W, H), Image.LANCZOS)

def render(c, f, dot=None, only=None):
    """one frame from camera c at film-cell frame f. Returns (RGB image, passes) where passes holds each plane's
    on-screen alpha count and, for sheets, the mask. `only` = name of a single plane to draw alone (depth pass)."""
    dot = dot or stage.dot_world(); passes = {}
    im = stage.wall(c, stage.SHUTTER_PARK, dot)
    # The frozen stage draws at 2x and reduces with Lanczos, which rings beside the dark rim and beside the dot at some
    # sub-pixel phases (measured: up to +21 above paper in blue). Any pixel of the bare stage frame that the absence
    # report itself would count (deep in the uncovered opening, outside the dot's disc, more than its tolerance from
    # paper) is that ringing and is set to paper. At stage.CARD the report counts none, so the last frame is untouched.
    a = np.asarray(im).astype(int); e = stage.opening_mask(c, stage.SHUTTER_PARK).copy()
    for _ in range(3): e[1:-1, 1:-1] &= e[:-2, 1:-1] & e[2:, 1:-1] & e[1:-1, :-2] & e[1:-1, 2:]
    dx, dy = stage.project(dot, c, stage.D_DOT); rr = stage.DOT_R_WORLD * stage.scale(c, stage.D_DOT) + 2
    yy, xx = np.mgrid[0:H, 0:W]; e &= ((xx - dx) ** 2 + (yy - dy) ** 2) > rr * rr
    over = e & (np.abs(a - np.array(stage.PAPER)).sum(2) > 28); passes['stage_overshoot_px_set_to_paper'] = int(over.sum())
    if over.any():
        a[over] = stage.PAPER; im = Image.fromarray(a.astype(np.uint8))
    ov = shutter_overlay(c); passes['shutter_px'] = int((np.asarray(ov)[..., 3] > 0).sum())
    if only is None: im.paste(ov, (0, 0), ov)
    else: im = Image.new('RGB', (W, H), stage.PAPER)
    items = [(st['d'], 'standee', nm) for nm, st in STANDEES.items()] + [(s['d'], 'sheet', nm) for nm, s in SHEETS.items()]
    for d, kind, nm in sorted(items):
        if d >= c['D']: passes[nm + '_px'] = 0; continue                 # passed: behind the lens
        if only is not None and nm != only: continue
        if kind == 'standee':
            a = place_big(im, standee_img(nm, standee_frame(nm, f)), standee_rect(nm), c, d); passes[nm + '_px'] = int((a > 127).sum()); passes[nm + '_alpha'] = a
        else:
            m = sheet_mask(nm, c); passes[nm + '_px'] = int((m > 0.5).sum()); passes[nm + '_mask'] = m
            if only is None:
                arr = np.asarray(im).astype(np.float32); k = (VEIL * m)[..., None]
                im = Image.fromarray(np.clip(np.rint(arr + (np.array(stage.PAPER, np.float32) - arr) * k), 0, 255).astype(np.uint8))
            else:
                im = Image.fromarray(np.where(m[..., None] > 0.5, np.array(stage.INK, np.uint8), np.asarray(im)).astype(np.uint8))
    return im, passes
