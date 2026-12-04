"""Shared stage for card 06, The Bridge. FROZEN with plan.json (director, 2026-12-04).
World units are pixels of ref/card.png (363 x 362). Every cell and the editor import this
so that the two banks, the gap and the span sit in the same place in every shot.
Nothing here draws footage; it draws only the paper, the two paper discs and the two ink lines."""
import json, os, numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
GEO = json.load(open(os.path.join(HERE, 'ref', 'geometry.json')))
W = H = 960; FPS = 24; SS = 2                      # output size, frame rate, supersample
PAPER = tuple(GEO['colours']['paper']); GREEN = tuple(GEO['colours']['green'])
OCHRE = tuple(GEO['colours']['ochre']); INK = tuple(GEO['colours']['black'])
GC, GR = GEO['green_disc']['c'], GEO['green_disc']['r']      # what is
OC, OR_ = GEO['ochre_disc']['c'], GEO['ochre_disc']['r']     # what could be
CHORD_X = GEO['chord_x']                                     # the flat bank cut on the green disc
A_TOP, A_BOT = (CHORD_X, 122.0), (CHORD_X, 169.0)            # span anchors on the green bank
B_TOP, B_BOT = (226.0, 119.5), (226.0, 168.0)                # span anchors on the ochre rim
def _smooth(a, pts, b, n=48):
    """quartic least-squares fit through the measured samples and both anchors (removes 3 px sampling steps)."""
    p = np.array([list(a)] + pts + [list(b)], float); c = np.polyfit(p[:, 0], p[:, 1], 4)
    xs = np.linspace(a[0], b[0], n); ys = np.polyval(c, xs); ys[0], ys[-1] = a[1], b[1]
    return [[float(x), float(y)] for x, y in zip(xs, ys)]
TOP = _smooth(A_TOP, GEO['top_line'], B_TOP)                 # the card's measured top line
BOT = _smooth(A_BOT, GEO['bottom_line'], B_BOT)              # the card's measured bottom line
WAIST = (189.0, 139.0, 148.5)                                # x, y of top line, y of bottom line
MARK_C = (181.5, 146.0)                                      # centre of the mark on the card
S0 = W / 363.0                                               # wide shot: 1 world px = 2.645 screen px
CARD_C = (181.5, 181.0)                                     # centre of the card: the WIDE shot is the card's own framing
WIDE = dict(cx=CARD_C[0], cy=CARD_C[1], zoom=1.0)
SHOE_LEN = 18.0                                              # world length of one shoe (48 px wide, 333 px at zoom 7)
FLOOR_Y = A_TOP[1]                                           # the bank floor the feet walk on meets the top line
def _sag(a, b, sag, n=48):
    xs = np.linspace(a[0], b[0], n); u = (xs - a[0]) / (b[0] - a[0])
    return [[float(x), float(a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t))] for x, t in zip(xs, u)]
SLACK_TOP = _sag(A_TOP, B_TOP, 9.0)                          # the span as first laid: two parallel edges, bellied down
SLACK_BOT = _sag(A_BOT, B_BOT, 9.0)                          # (handoff state between cells B, C and D)

def cam(pt, cx=181.5, cy=181.0, zoom=1.0):
    """world (card px) -> screen px for a camera centred on (cx, cy) at zoom x the wide scale."""
    k = S0 * zoom
    return ((pt[0] - cx) * k + W / 2, (pt[1] - cy) * k + H / 2)

def neck_interior_mask(top=TOP, bot=BOT, shot=WIDE, shrink=1.2):
    """Boolean HxW mask of the RESERVED ABSENCE: the paper between the two lines, inset by
    `shrink` world px so the ink itself is excluded. Used by every cell's emptiness check."""
    t = [(x, y + shrink) for x, y in top]; b = [(x, y - shrink) for x, y in bot]
    poly = [cam(p, **shot) for p in t] + [cam(p, **shot) for p in reversed(b)]
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    return np.asarray(m) > 0

def base(shot=WIDE, top=TOP, bot=BOT, lines=True, green=True, ochre=True, flat=True, lw=2.0):
    """Paper, discs and (optionally) the two lines for one shot. Returns an RGB PIL image.
    top/bot are world polylines, so a cell passes its own simulated curves; None omits a line."""
    k = SS; im = Image.new('RGB', (W * k, H * k), PAPER); d = ImageDraw.Draw(im)
    z = S0 * shot['zoom'] * k
    def P(p): x, y = cam(p, **shot); return (x * k, y * k)
    if green:
        x, y = P(GC); r = GR * z; d.ellipse([x - r, y - r, x + r, y + r], fill=GREEN)
        if flat:                                   # the bank: everything right of the chord is paper
            cx, _ = P((CHORD_X, 0)); d.rectangle([cx, y - r - 2, x + r + 2, y + r + 2], fill=PAPER)
    if ochre:
        x, y = P(OC); r = OR_ * z; d.ellipse([x - r, y - r, x + r, y + r], fill=OCHRE)
    if lines:
        for pl in (top, bot):
            if pl: d.line([P(p) for p in pl], fill=INK, width=max(2, int(round(lw * z))), joint='curve')
    return im.resize((W, H), Image.LANCZOS)

if __name__ == '__main__':
    base().save(os.path.join(HERE, 'ref', 'stage-wide.png'))
    base(shot=dict(cx=189, cy=140, zoom=4.0)).save(os.path.join(HERE, 'ref', 'stage-close.png'))
    base(top=SLACK_TOP, bot=SLACK_BOT).save(os.path.join(HERE, 'ref', 'stage-slack.png'))
    c = Image.open(os.path.join(HERE, 'ref', 'card.png')).resize((960, 957))
    s = Image.new('RGB', (1920, 960), PAPER); s.paste(c, (0, 0)); s.paste(base(), (960, 0)); s.resize((1200, 600)).save(os.path.join(HERE, 'sources', 'beside.png'))
    print('neck interior px (wide):', int(neck_interior_mask().sum()))
