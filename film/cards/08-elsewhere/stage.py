"""Shared stage for card 08, The Elsewhere. FROZEN with plan.json (director, 2026-12-04).
A multiplane stage seen in elevation. World x, y are pixels of ref/card.png (361 x 361) measured on the WALL
plane; d is distance in front of the wall toward the viewer (d > 0 is the room, d = 0 the wall, d < 0 the
elsewhere). Nothing here draws footage: it draws paper, the green wall, the round shutter and the ochre dot,
places RGBA layers at a depth, and measures the reserved absence.
THE LAW OF THE ELSEWHERE (every cell and the editor obey it): nothing foraged is ever drawn at d < 0, and
nothing but paper and the one handmade ochre dot is ever drawn inside the uncovered opening at d <= 0."""
import json, os, numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
GEO = json.load(open(os.path.join(HERE, 'ref', 'geometry.json')))
W = H = 960; FPS = 24; SS = 2
PAPER, GREEN, OCHRE, INK = (tuple(GEO['colours'][k]) for k in ('paper', 'green', 'ochre', 'black'))
SQ = GEO['square']; OP = GEO['opening']; DOT = GEO['dot']
CARD_C = (180.5, 180.5); D_CARD = 1000.0; F = D_CARD * W / 361.0      # focal: wall fills the card framing at D_CARD
D_DOT = -120.0            # the dot hangs 120 world px behind the wall (so it moves less than the wall in a glide)
D_AT_WALL = (8.0, 60.0)   # cells A and B: figures and modules working at the wall stand between these depths
D_ROOM = (1050.0, 2000.0) # cell D: the watchers stand back in the room between these depths (beyond D_CARD, so the camera passes them)
FLOOR_Y = 310.0           # world y of the floor line at every depth; feet are anchored here
SHUTTER_TRAVEL = 190.0    # shutter = 1.0: slid this far left (world px), the opening is completely clear
SHUTTER_PARK = 1.5        # shutter = 1.5: parked 285 px left, wholly outside the CARD framing (it must rest here)

def cam(cx=CARD_C[0], cy=CARD_C[1], D=D_CARD):
    """a camera station: looks square at the wall from distance D, centred on wall point (cx, cy)."""
    return dict(cx=float(cx), cy=float(cy), D=float(D))
CARD = cam()                                                   # the card's own framing; the film ends here
WIDE_ROOM = cam(CARD_C[0], CARD_C[1], 2600.0)                  # cell D starts here: the long room, the wall small and far
AT_WALL = cam(150.0, 215.0, 1300.0)                            # a medium station for work at the wall (cells may define closer ones)
D_MIN = D_CARD                                                 # no camera may come nearer the wall than this: the edge beyond is not recorded

def scale(c, d=0.0):
    """screen px per world px for a plane at depth d seen from camera c."""
    return F / (c['D'] - d)
def project(pt, c, d=0.0):
    s = scale(c, d); return ((pt[0] - c['cx']) * s + W / 2, (pt[1] - c['cy']) * s + H / 2)
def dot_world(at=None):
    """world x, y (on the D_DOT plane) at which the dot projects to the card's dot position from CARD."""
    at = at or DOT['c']; k = scale(CARD, 0.0) / scale(CARD, D_DOT)
    return (CARD_C[0] + (at[0] - CARD_C[0]) * k, CARD_C[1] + (at[1] - CARD_C[1]) * k)
DOT_R_WORLD = DOT['r'] * scale(CARD, 0.0) / scale(CARD, D_DOT)

def _ell(dr, c, cxy, rx, ry, d, fill):
    x, y = project(cxy, c, d); s = scale(c, d) * SS
    dr.ellipse([x * SS - rx * s, y * SS - ry * s, x * SS + rx * s, y * SS + ry * s], fill=fill)

def opening_mask(c, shutter=1.0):
    """bool HxW: screen pixels that look through the uncovered part of the opening (shutter 0 = shut, 1 = clear)."""
    m = Image.new('L', (W * SS, H * SS), 0); dr = ImageDraw.Draw(m)
    _ell(dr, c, OP['c'], OP['rx'], OP['ry'], 0.0, 255)
    if shutter < 1.0:
        _ell(dr, c, (OP['c'][0] - SHUTTER_TRAVEL * shutter, OP['c'][1]), OP['rx'] + 1.5, OP['ry'] + 1.5, 0.0, 0)
    return np.asarray(m.resize((W, H), Image.LANCZOS)) > 127

def wall(c, shutter=1.0, dot=None, dot_r=None, dot_alpha=1.0):
    """RGB frame: paper, the green wall with its opening, the shutter at its slide position, and (optionally)
    the ochre dot at world point `dot` on the D_DOT plane. The dot is drawn only where the opening is uncovered."""
    im = Image.new('RGB', (W * SS, H * SS), PAPER); dr = ImageDraw.Draw(im)
    if dot is not None:
        col = tuple(int(round(PAPER[i] + (OCHRE[i] - PAPER[i]) * dot_alpha)) for i in range(3))
        _ell(dr, c, dot, dot_r or DOT_R_WORLD, dot_r or DOT_R_WORLD, D_DOT, col)
    g = Image.new('L', (W * SS, H * SS), 0); dg = ImageDraw.Draw(g)
    (x0, y0), (x1, y1) = project((SQ['x0'], SQ['y0']), c), project((SQ['x1'], SQ['y1']), c)
    dg.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=255)
    _ell(dg, c, OP['c'], OP['rx'], OP['ry'], 0.0, 0)
    if shutter < 1.0:
        _ell(dg, c, (OP['c'][0] - SHUTTER_TRAVEL * shutter, OP['c'][1]), OP['rx'] + 1.5, OP['ry'] + 1.5, 0.0, 255)
    im.paste(Image.new('RGB', im.size, GREEN), (0, 0), g)
    return im.resize((W, H), Image.LANCZOS)

def place(frame, rgba, anchor_world, world_h, c, d, anchor=(0.5, 1.0)):
    """paste an RGBA cut-out standing at depth d (must be >= 0). `anchor_world` is the wall-plane point its
    anchor (default bottom centre) sits over; `world_h` its height in world px. Lanczos scaling only."""
    assert d >= 0.0, 'law of the elsewhere: nothing foraged behind the wall'
    s = scale(c, d); h = max(1, int(round(world_h * s))); w = max(1, int(round(rgba.width * h / rgba.height)))
    r = rgba.resize((w, h), Image.LANCZOS); x, y = project(anchor_world, c, d)
    frame.paste(r, (int(round(x - anchor[0] * w)), int(round(y - anchor[1] * h))), r); return frame

def card_type(frame):
    """the card's own type, taken from the plate crop, in the card's positions (only for the last shot at CARD)."""
    card = Image.open(os.path.join(HERE, 'ref', 'card.png')).convert('RGB').resize((W, H), Image.LANCZOS)
    a = np.asarray(card).astype(float); ink = np.clip((np.array(PAPER).mean() - a.mean(2)) / 150.0, 0, 1)
    k = H / 361.0; keep = np.zeros((H, W), bool)
    for y0, y1 in GEO['type_bands'].values(): keep[int(y0 * k):int(y1 * k)] = True
    al = Image.fromarray((ink * keep * 255).astype('uint8'))
    frame.paste(Image.new('RGB', (W, H), INK), (0, 0), al); return frame

def absence_report(frame, c, shutter=1.0, dot=None, dot_r=None, tol=28):
    """MEASURE the reserved absence: among screen pixels that look through the uncovered opening (eroded 3 px),
    count those that are neither paper nor ochre-toward-paper nor inside the dot's own disc (+2 px)."""
    a = np.asarray(frame.convert('RGB')).astype(int); m = opening_mask(c, shutter)
    e = m.copy()
    for _ in range(3): e[1:-1, 1:-1] &= e[:-2, 1:-1] & e[2:, 1:-1] & e[1:-1, :-2] & e[1:-1, 2:]
    if dot is not None:
        x, y = project(dot, c, D_DOT); r = (dot_r or DOT_R_WORLD) * scale(c, D_DOT) + 2
        yy, xx = np.mgrid[0:H, 0:W]; e &= ((xx - x) ** 2 + (yy - y) ** 2) > r * r
    bad = e & (np.abs(a - np.array(PAPER)).sum(2) > tol)
    return dict(opening_px=int(e.sum()), not_paper_px=int(bad.sum()))

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'ref'), exist_ok=True)
    f = card_type(wall(CARD, 1.0, dot_world())); f.save(os.path.join(HERE, 'ref', 'stage-card.png'))
    ref = np.asarray(Image.open(os.path.join(HERE, 'ref', 'card.png')).convert('RGB').resize((W, H), Image.LANCZOS)).astype(int)
    print('mean abs diff to card', float(np.abs(np.asarray(f).astype(int) - ref).mean()), absence_report(f, CARD, 1.0, dot_world()))
    wide = cam(150, 190, 2300)
    g = wall(wide, 0.35, dot_world()); g.save(os.path.join(HERE, 'ref', 'stage-wide-shutter.png'))
    print('wide, shutter 0.35', absence_report(g, wide, 0.35, dot_world()), 'wall scale', scale(wide), 'room scale at d=400', scale(wide, 400))
