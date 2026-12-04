"""Key contours, correspondences and interpolation rules for cell B (proposal), card 06. REPAIR r1.
B7 primitives live here as data: the traced house (key contour), LANDMARKS / IDX (point correspondences),
key() (hand-set contours built from named parts), on_curves() (the span contours). World units are card px (stage.py)."""
import numpy as np, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, CARD); import stage
N = 240
# ---- key 0: the house. 16 points read by eye off a gridded 9x enlargement of Fundo in Chile clip frame 0340 after the frame was
# turned 19.7 degrees about (120,165) so the drawing's ground line is level (sources/proposal/house_grid.jpg). Coordinates are
# px of that levelled frame. No stretch. Clockwise on screen from the base-left corner. It is the silhouette of the lower-left
# perspective drawing: gable end with overhanging eave at left, ridge, chimney, far roof end, far wall, ground line, the dark doorway.
LEVEL_C, LEVEL_DEG = (120.0, 165.0), -19.7
HOUSE_SRC = [(80, 179.5), (80, 157.5), (72, 156), (90, 146), (144, 144.5), (144, 136), (149.5, 136), (149.5, 144.5),
             (154, 145.5), (160, 158.5), (158, 160), (168, 179), (117.5, 179.5), (117.5, 158.5), (110.5, 158.5), (110.5, 179.5)]
ORDER = ['base_left', 'wall_left_top', 'eave_left', 'peak_left', 'ridge_right', 'chim_a', 'chim_b', 'chim_c', 'chim_d',
         'eave_right', 'wall_right_top', 'base_right', 'door_r_foot', 'door_r_head', 'door_l_head', 'door_l_foot']
KS = 0.47                                             # world px per levelled source px (invention: the house is 45 world px wide)
ORG_SRC, ORG_W = (80.0, 179.5), (249.0, 156.5)        # base-left corner of the house in levelled source px and in the world (invention)
def src2world(p): p = np.asarray(p, float); return (p - ORG_SRC) * KS + ORG_W
T = {n: src2world(HOUSE_SRC[i]) for i, n in enumerate(ORDER)}          # the trace in the world
A_T, A_B, B_T, B_B = map(np.array, (stage.A_TOP, stage.A_BOT, stage.B_TOP, stage.B_BOT))
IDX = dict(base_left=0, wall_left_top=10, eave_left=14, peak_left=30, ridge_right=78, chim_a=84, chim_b=88, chim_c=94, chim_d=100,
           eave_right=120, wall_right_top=126, base_right=134, door_r_foot=168, door_r_head=184, door_l_head=196, door_l_foot=212)
CAP_GREEN = (IDX['base_left'], IDX['eave_left'])       # vertices 0..14 become the end on the green flat (discontinuity marker)
CAP_OCHRE = (IDX['eave_right'], IDX['base_right'])     # vertices 120..134 become the end on the ochre rim (discontinuity marker)
def from_landmarks(L):
    out = np.zeros((N, 2)); idx = [IDX[n] for n in ORDER]
    for j in range(16):
        i0, i1 = idx[j], (idx[(j + 1) % 16] or N); a, b = np.array(L[ORDER[j]], float), np.array(L[ORDER[(j + 1) % 16]], float)
        for i in range(i0, i1): out[i] = a + (b - a) * (i - i0) / (i1 - i0)
    return out
def on_curves(top, bot):
    top, bot = np.array(top, float), np.array(bot, float)
    def samp(pl, u):
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(pl, axis=0).T))]; s /= s[-1]
        return np.c_[np.interp(u, s, pl[:, 0]), np.interp(u, s, pl[:, 1])]
    out = np.zeros((N, 2)); i0, i1 = CAP_GREEN; j0, j1 = CAP_OCHRE
    out[i0:i1] = bot[0] + (top[0] - bot[0]) * (np.arange(i1 - i0) / (i1 - i0))[:, None]
    out[i1:j0] = samp(top, np.arange(j0 - i1) / (j0 - i1))
    out[j0:j1] = top[-1] + (bot[-1] - top[-1]) * (np.arange(j1 - j0) / (j1 - j0))[:, None]
    out[j1:] = samp(bot[::-1], np.arange(N - j1) / (N - j1))
    return out
def straight(a, b, n=48): return [[a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t] for t in np.linspace(0, 1, n)]
XL0, XR0, TOP0, BOT0 = T['base_left'][0], T['wall_right_top'][0], T['peak_left'][1], T['base_left'][1]
def key(xL, xR, tL, tR, bL, bR, g=1.0, c=1.0, d=1.0):
    """A hand-set contour made of the house's named parts on a box (xL..xR; top line tL->tR; bottom line bL->bR).
    Parts keep their traced size and ride with the wall they belong to: the gable end with the left wall; chimney, roof end and
    door with the right wall. g, c, d in 0..1 say how much of the gable/eaves, the chimney and the door is left."""
    top = lambda x: tL + (tR - tL) * (x - xL) / (xR - xL); bot = lambda x: bL + (bR - bL) * (x - xL) / (xR - xL)
    L = {}
    L['base_left'] = (xL, bL)
    by = tL + (bL - tL) * 4 / 14.0; L['wall_left_top'] = (xL, by + g * (tL + (T['wall_left_top'][1] - TOP0) - by))
    L['eave_left'] = (xL + g * (T['eave_left'][0] - XL0), tL + g * (T['eave_left'][1] - TOP0))
    x = xL + (T['peak_left'][0] - XL0); L['peak_left'] = (x, top(x))
    for n, w in (('ridge_right', g), ('chim_a', c), ('chim_b', c), ('chim_c', g), ('chim_d', g)):
        x = xR + (T[n][0] - XR0); L[n] = (x, top(x) + w * (T[n][1] - TOP0))
    L['eave_right'] = (xR + g * (T['eave_right'][0] - XR0), tR + g * (T['eave_right'][1] - TOP0))
    by = tR + (bR - tR) * 6 / 14.0; L['wall_right_top'] = (xR, by + g * (tR + (T['wall_right_top'][1] - TOP0) - by))
    L['base_right'] = (xR + g * (T['base_right'][0] - XR0), bR + g * (T['base_right'][1] - BOT0))
    for n in ('door_r_foot', 'door_l_foot'): x = xR + (T[n][0] - XR0); L[n] = (x, bot(x))
    for n in ('door_r_head', 'door_l_head'): x = xR + (T[n][0] - XR0); L[n] = (x, bot(x) + d * (T[n][1] - BOT0))
    return from_landmarks(L)
def band(e, sag=0.0):
    """two-edged outline whose far end is e px short of the green flat, edges bellied by `sag`."""
    at, ab = A_T + [e, 1.5 * min(1, e / 9.5)], A_B + [e, -1.5 * min(1, e / 9.5)]
    return on_curves(stage._sag(at, B_T, sag), stage._sag(ab, B_B, sag))
def seg_intersections(P):
    n = len(P); A = P; B = np.roll(P, -1, axis=0); d = B - A; cnt = 0
    def cr(u, v): return u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]
    for i in range(n):
        j = np.arange(i + 2, n if i > 0 else n - 1)
        if len(j) == 0: continue
        r = d[i]; s = d[j]; qp = A[j] - A[i]; den = cr(r, s)
        with np.errstate(divide='ignore', invalid='ignore'):
            t = cr(qp, s) / den; u = cr(qp, r) / den
        cnt += int(np.sum((np.abs(den) > 1e-12) & (t > 1e-9) & (t < 1 - 1e-9) & (u > 1e-9) & (u < 1 - 1e-9)))
    return cnt
def min_clearance(P, skip=6):
    D = np.hypot(P[:, None, 0] - P[None, :, 0], P[:, None, 1] - P[None, :, 1]); n = len(P); i = np.arange(n)
    sep = np.abs(i[:, None] - i[None, :]); sep = np.minimum(sep, n - sep); D[sep <= skip] = 1e9
    return float(D.min())
