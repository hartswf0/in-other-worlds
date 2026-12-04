#!/usr/bin/env python3
"""r1, montage editor: the tilt from the oblique sheet to plan, and cell 5 re-made on the film's one geometry.

ONE VECTOR. The ochre lies where cell 3 poured it. Ring 1 minus the ochre's centroid is measured on
see-through's delivered frames (screen px), carried to plan by the one affine that makes ring 1's
ellipse a circle of the card's radius, and used unchanged in the pressing, the run and the last frame.
The exploratory first-rest vector of press r1 is not used. state/miss.json (H-hit) is not used either:
no measured miss stands behind the offset. It is where the pour landed, and cell cover's contract set
that place (length from the registered 0.75 px, direction set to the card's by cell cover: staged).
ROTATION. The tilt also turns the camera about the sheet's normal, on screen, by a recorded angle, so
the measured direction arrives at the card's direction. The vector's length is not altered.
RING A is the trace of the press lid's rim: it is laid when the lid lifts and not before. Where the lid
is put down relative to the disc is taken from the card (ref/geometry.json): staged, declared.
The wheel contour under the same plan map has radius about 2100 px and lies outside every plan frame.

Writes sources/edit/r1/tilt/, sources/edit/r1/c5/, state/plan-r1.json."""
import os, sys, json, shutil, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheetlib import *
OUT = os.path.join(SRC, 'edit', 'r1'); PC = os.path.join(CARD, 'cells/press'); PS = os.path.join(SRC, 'press')
G = json.load(open(os.path.join(CARD, 'ref/geometry.json')))['frame_960']
ST = os.path.join(SRC, 'see-through/work/frames')
def rgb(p): return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32)
# ---- measured on see-through's delivered frames
closed = rgb(ST + '/0965.png'); final = rgb(ST + '/1079.png')
om = ((closed[..., 0] - closed[..., 2]) > 60) & (closed[..., 0] > 110)
ys, xs = np.where(om); C_O = np.array([xs.mean(), ys.mean()])
lm = (final.sum(2) < 200).astype(np.uint8)
cs, _ = cv2.findContours(lm, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); es = [cv2.fitEllipse(c) for c in cs if len(c) > 400]
C_R = np.mean([e[0] for e in es], 0); SA = np.mean([max(e[1]) for e in es]) / 2; SB = np.mean([min(e[1]) for e in es]) / 2
RB = float(G['B']['r']); KX, KY = RB / SA, RB / SB
v0 = (C_R - C_O) * [KX, KY]                       # ring minus ochre centroid, plan px, before the camera turn
u = np.array([G['B']['cx'] - G['disc']['cx'], G['B']['cy'] - G['disc']['cy']], float)
TH = float(np.arctan2(u[1], u[0]) - np.arctan2(v0[1], v0[0]))
def rot(a): return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
DISC = dict(cx=float(G['disc']['cx']), cy=float(G['disc']['cy']), r=float(G['disc']['r']))
vB = rot(TH) @ v0
B = dict(cx=DISC['cx'] + vB[0], cy=DISC['cy'] + vB[1], r=RB)
A = dict(cx=float(G['A']['cx']), cy=float(G['A']['cy']), r=float(G['A']['r']))
STROKE = 9.0
def circ(c, n=720): t = np.linspace(0, 2 * np.pi, n, endpoint=False); return np.c_[c['cx'] + c['r'] * np.cos(t), c['cy'] + c['r'] * np.sin(t)]
def fillmask(c, view=(0, 0, 1.0), ss=3):
    x0, y0, s = view; n = 960 * ss; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    d = np.hypot((xx + .5) / ss / s + x0 - c['cx'], (yy + .5) / ss / s + y0 - c['cy'])
    return cv2.resize((d <= c['r']).astype(np.float32), (960, 960), interpolation=cv2.INTER_AREA)
def vline(c, view): x0, y0, s = view; return line_mask((circ(c) - [x0, y0]) * s, STROKE * s)
def save(p, im): cv2.imwrite(p, cv2.cvtColor(np.clip(im + .5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
# ---- the tilt: one affine per frame, ochre pixels of the closed sheet carried with it, ring drawn last
def lin(e): return rot(TH * e) @ np.diag([1 + (KX - 1) * e, 1 + (KY - 1) * e])
def tilt_frame(e):
    L = lin(e); pos = C_R + (np.array([B['cx'], B['cy']]) - C_R) * e
    Mx = np.float32(np.c_[L, pos - L @ C_R])
    al = cv2.warpAffine(om.astype(np.float32), Mx, (960, 960), flags=cv2.INTER_LINEAR)
    col = cv2.warpAffine(closed * om[..., None], Mx, (960, 960), flags=cv2.INTER_LINEAR) / np.maximum(al, 1e-3)[..., None]
    al = np.clip((al - 0.5) * 3 + 0.5, 0, 1)
    img = paper() * (1 - al[..., None]) + col * al[..., None]
    t = np.linspace(0, 2 * np.pi, 720, endpoint=False); ell = np.c_[SA * np.cos(t), SB * np.sin(t)] @ L.T + pos
    return ink(img, line_mask(ell, 16.0 + (STROKE - 16.0) * e)), al
# ---- plan stock: cell cover's inked 1883 paper cut, one piece, under the same plan affine (no tiling, no inpaint)
_st = rgb(os.path.join(CARD, 'cells/cover/layers/stock_inked_crop.png')); sh_, sw_ = _st.shape[:2]
def stock(shift=(0, 0)):
    L = rot(TH) @ np.diag([1.0, KY / KX]); c = np.array([sw_ / 2, sh_ / 2]); pos = np.array([DISC['cx'] + shift[0], DISC['cy'] + shift[1]])
    return cv2.warpAffine(_st, np.float32(np.c_[L, pos - L @ c]), (960, 960), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT), \
           cv2.warpAffine(np.ones((sh_, sw_), np.float32), np.float32(np.c_[L, pos - L @ c]), (960, 960), flags=cv2.INTER_LINEAR)
CARDVIEW = (0.0, 0.0, 1.0)
_uu = vB / np.hypot(*vB); _cc = np.array([DISC['cx'], DISC['cy']]) + _uu * (DISC['r'] + np.hypot(*vB) / 2)
CLOSEVIEW = (float(_cc[0] - 240), float(_cc[1] - 240), 2.0)
P = {p['pid']: p for p in json.load(open(os.path.join(PC, 'state/prints.json')))}
ATLAS = json.load(open(os.path.join(PC, 'state/atlas.json'))); ORDER = next(v for v in ATLAS['panels'] if v['version'] == ATLAS['chosen'])['sequence']
_cache = {}
def lines(fr, view, withA=True):
    for nm, c in (('A', A), ('B', B)):
        if nm == 'A' and not withA: continue
        k = (nm, view)
        if k not in _cache: _cache[k] = vline(c, view)
        fr = ink(fr, _cache[k])
    return fr
def plan(view, content, shift=(0, 0), withA=True):
    x0, y0, s = view; fr = paper()
    if content is not None:
        dcov = fillmask(DISC, view)
        if content == 'ochre':
            lay, cov = stock(shift); assert cov[fillmask(DISC) > 0].min() > 0.99, 'stock does not cover the disc'
        else:
            lay = rgb(os.path.join(PC, P[content]['layer']))[..., :3]
            lay = cv2.warpAffine(lay, np.float32([[1, 0, DISC['cx'] - DISC['r']], [0, 1, DISC['cy'] - DISC['r']]]), (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if s != 1: lay = cv2.warpAffine(lay, np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]]), (960, 960), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
        fr = fr * (1 - dcov[..., None]) + lay * dcov[..., None]
    return lines(fr, view, withA)
LC, LR0 = (170.0, 120.0), 118.0
def lid_on(fr, f, cx, cy, k=1.0):
    im = rgb(os.path.join(PS, 'src', '%04d.png' % f)); s = A['r'] * k / LR0
    lay = cv2.warpAffine(im, np.float32([[s, 0, cx - LC[0] * s], [0, s, cy - LC[1] * s]]), (960, 960), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    cov = fillmask(dict(cx=cx, cy=cy, r=A['r'] * k))
    return fr * (1 - cov[..., None]) + lay * cov[..., None]
def main():
    for d in ('tilt', 'c5'):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True); os.makedirs(os.path.join(OUT, d))
    log = dict(measured=dict(ring_centre_screen=C_R.tolist(), ring_semi_axes_screen=[float(SA), float(SB)], ochre_centroid_screen=C_O.tolist(), from_='sources/see-through/work/frames 0965 (ochre) and 1079 (ring line)'),
               plan_affine=dict(kx=float(KX), ky=float(KY), camera_turn_deg=float(np.degrees(TH)), note='diag(kx,ky) takes ring 1 to a circle of radius %.0f; then the camera turn; then a translation putting the ochre centroid on the disc centre' % RB),
               vector_ring_minus_ochre_plan=dict(before_turn=v0.tolist(), after_turn=vB.tolist(), length_px=float(np.hypot(*v0)), in_disc_radii=float(np.hypot(*v0) / DISC['r']), card_in_disc_radii=0.47),
               A=A, disc=DISC, B=B, card_B=G['B'], B_centre_off_card_px=float(np.hypot(B['cx'] - G['B']['cx'], B['cy'] - G['B']['cy'])), segments=[])
    n = 0
    def seg(name, a, **kw): log['segments'].append(dict(name=name, first=a, last=n - 1, **kw))
    NT = 36
    for i in range(NT):
        t = (i + 1) / NT; e = t * t * (3 - 2 * t); fr, al = tilt_frame(e); save(f'{OUT}/tilt/{i:04d}.png', fr)
    blob, blob_al = tilt_frame(1.0)
    for i in range(NT, NT + 10): save(f'{OUT}/tilt/{i:04d}.png', blob)
    cv2.imwrite(os.path.join(OUT, 'pool_plan_alpha.png'), (blob_al * 255).astype(np.uint8))
    log['tilt'] = dict(frames=NT, hold=10)
    D = f'{OUT}/c5'
    def emit(fr):
        nonlocal n; save(f'{D}/{n:04d}.png', fr); n += 1
    # shots 1, 2a, 2b: cell press's delivered build frames 1080-1168, unchanged
    for f in range(1080, 1169): shutil.copy(os.path.join(PS, 'frames-press', '%04d.png' % f), f'{D}/{n:04d}.png'); n += 1
    seg('man and lid; press goes dark; lid lands (cell press build frames 1080-1168, unchanged)', 0)
    # the pressing, plan view, frame by frame
    a = n; AC = np.array([A['cx'], A['cy']]); UP = np.array([0.92, -0.39])
    LIFT = [(10, 1.02), (45, 1.06), (110, 1.12), (230, 1.2), (420, 1.3), (760, 1.42)]
    pre = lines(blob.copy(), CARDVIEW, False)                 # the sheet as the tilt left it: poured ochre and ring 1
    post = plan(CARDVIEW, 'ochre')                            # after the press: disc, ring 1 across it, the lid's rim line
    for (d, k), f in zip(LIFT[::-1], (480, 482, 484, 486, 488, 490)): emit(lines(lid_on(pre.copy(), f, *(AC + UP * d), k), CARDVIEW, False))
    for f in (492, 494, 496, 496, 498, 500, 502, 504, 506, 508): emit(lines(lid_on(pre.copy(), f, *AC), CARDVIEW, False))
    for f in (506, 502, 498): emit(lines(lid_on(pre.copy(), f, *AC), CARDVIEW, False))
    for (d, k), f in zip(LIFT, (496, 494, 492, 490, 488, 486)): emit(lines(lid_on(post.copy(), f, *(AC + UP * d), k), CARDVIEW, True))
    for _ in range(10): emit(post)
    seg('pressing in plan: lid comes down on the poured ochre, lies, is lifted; ring 1 drawn over the lid in every frame; ring A laid at the lift', a, frame_by_frame=True)
    # the run (cell press panel v3, its order and pulse)
    a = n; HOLD1, HOLD2 = 6, 17; CLOSE = range(15, 20); j = 0; pulse = []
    for i, pid in enumerate(ORDER):
        view = CLOSEVIEW if i in CLOSE else CARDVIEW
        if i in (HOLD1, HOLD2): d = 18
        else: d = 3 if j % 2 == 0 else 2; j += 1
        fr = plan(view, pid); pulse.append(dict(pid=pid, name=P[pid]['name'], frames=d, first=n, view='card' if view == CARDVIEW else 'close x2'))
        for _ in range(d): emit(fr)
    for _ in range(3): emit(post)
    seg('the run: 26 prints, each cut to the disc, rings A and B whole across each', a, pulse=pulse)
    a = n
    for sh in [(0, 0), (3, -2), (-2, 3), (4, 1), (-3, -3), (1, 4), (-4, 1), (2, -4), (0, 0)]:
        fr = plan(CARDVIEW, 'ochre', shift=sh)
        for _ in range(8): emit(fr)
    seg('the mark alone, 72 frames; the same stock re-laid every 8 frames', a)
    log['n'] = n
    json.dump(log, open(os.path.join(CARD, 'state', 'plan-r1.json'), 'w'), indent=1)
    print('tilt', NT + 10, 'c5', n, 'turn deg', np.degrees(TH), 'v0', v0, 'vB', vB, 'B', B)
if __name__ == '__main__': main()
