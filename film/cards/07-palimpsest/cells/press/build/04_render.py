"""r1. Render screen frames 1080-1391 to sources/press/frames-press/.
Shots: (1) man and lid, per-frame hand-traced matte; (2) the press goes dark, the lid lands, cut to their own contours;
(3) plan view: lid down, lifted -> first pull lies on its mark (no crescent); lid down again, SHOVED by the exploratory vector, lifted -> the ring stands across the print; then the run; (4) the mark."""
import json, os, glob
from common import *
OUT = os.path.join(SRC, 'frames-press'); os.makedirs(OUT, exist_ok=True)
for f in glob.glob(OUT + '/*.png'): os.remove(f)
assert os.path.exists(os.path.join(HERE, 'contract-r1.json')), 'contract r1 first (S131)'
P = {p['pid']: p for p in json.load(open(os.path.join(CELL, 'state/prints.json')))}
ATLAS = json.load(open(os.path.join(CELL, 'state/atlas.json'))); ORDER = next(v for v in ATLAS['panels'] if v['version'] == ATLAS['chosen'])['sequence']
log = dict(revision='r1', shots=[], press=[], pulse=[])
src = lambda f: cv2.imread(os.path.join(SRC, 'src', '%04d.png' % f))
def polymask(polys, h=240, w=320, ss=4):
    m = np.zeros((h * ss, w * ss), np.uint8)
    for p in polys: cv2.fillPoly(m, [np.round(np.array(p, np.float32) * ss).astype(np.int32)], 255)
    return m
def place(im, m4, s, ox, oy, fr=None):
    """im: source BGR; m4: matte at 4x; scale s; top-left (ox,oy) on the frame."""
    h, w = im.shape[:2]; W, H = int(round(w * s)), int(round(h * s))
    big = cv2.cvtColor(cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4), cv2.COLOR_BGR2RGB).astype(np.float32); mb = cv2.resize(m4, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.
    fr = paper() if fr is None else fr; x0, y0 = max(0, ox), max(0, oy); x1, y1 = min(960, ox + W), min(960, oy + H)
    a = mb[y0 - oy:y1 - oy, x0 - ox:x1 - ox, None]; fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - a) + big[y0 - oy:y1 - oy, x0 - ox:x1 - ox] * a
    return fr
def ell(cx, cy, a, b, n=48): t = np.linspace(0, 2 * np.pi, n, endpoint=False); return np.c_[cx + a * np.cos(t), cy + b * np.sin(t)]
# ---------- shot 1: clip frames 380-443 on ones (64 distinct). Scissor line traced by hand on 9 key frames (looked at on a 20 px grid), 14 points, interpolated for the frames between.
KEYS = {380: [(100,72),(120,58),(146,68),(146,95),(136,110),(130,135),(142,200),(140,228),(122,200),(128,240),(36,240),(36,160),(46,118),(74,94)],
        388: [(106,70),(127,56),(152,68),(150,95),(142,110),(136,135),(150,200),(148,230),(128,200),(132,240),(36,240),(36,160),(50,112),(80,90)],
        396: [(98,58),(123,44),(150,56),(152,86),(176,98),(186,140),(192,172),(184,186),(160,170),(150,240),(40,240),(40,165),(56,104),(84,86)],
        404: [(94,60),(118,42),(144,56),(146,84),(168,96),(204,160),(236,206),(226,226),(168,200),(150,240),(40,240),(38,150),(50,100),(80,86)],
        412: [(90,58),(114,40),(140,54),(142,82),(166,94),(204,158),(240,206),(230,228),(170,202),(150,240),(40,240),(34,150),(44,100),(76,84)],
        420: [(86,50),(110,32),(136,46),(138,76),(162,92),(186,150),(214,196),(206,232),(160,225),(150,240),(40,240),(34,150),(42,100),(72,80)],
        428: [(88,36),(113,20),(138,34),(140,64),(164,84),(172,130),(160,165),(150,196),(100,240),(96,240),(24,240),(22,170),(40,90),(74,70)],
        436: [(88,30),(112,14),(138,28),(140,58),(162,78),(170,125),(152,160),(150,180),(100,226),(96,240),(30,240),(26,170),(34,90),(72,64)],
        443: [(94,22),(119,6),(144,20),(146,50),(160,70),(168,120),(186,150),(184,185),(140,205),(150,240),(44,240),(44,170),(50,90),(80,56)]}
KK = sorted(KEYS)
def manpoly(f):
    k0 = max(k for k in KK if k <= f); k1 = min(k for k in KK if k >= f)
    if k0 == k1: return np.array(KEYS[k0], np.float32)
    t = (f - k0) / (k1 - k0); return np.array(KEYS[k0], np.float32) * (1 - t) + np.array(KEYS[k1], np.float32) * t
BENCH = [ell(196, 187, 46, 17), ell(228, 212, 52, 25), [(205, 176), (250, 176), (250, 200), (205, 200)]]   # the press ring, the domed lid and its handle: fixed objects, own outlines
n = 1080; os.makedirs(os.path.join(CELL, 'layers'), exist_ok=True)
for f in glob.glob(os.path.join(CELL, 'layers', 'man_*.png')) + glob.glob(os.path.join(CELL, 'layers', 'lid_*.png')): os.remove(f)
for i, f in enumerate(range(380, 444)):
    m4 = polymask([manpoly(f)] + BENCH); im = src(f)
    if i % 7 == 0: cv2.imwrite(os.path.join(CELL, 'layers', 'man_%04d.png' % f), np.dstack([im, cv2.resize(m4, (320, 240), interpolation=cv2.INTER_AREA)]))
    save(f'{OUT}/{n:04d}.png', place(im, m4, 3.0, 0, 240)); n += 1
log['shots'].append(dict(shot=1, screen=[1080, n - 1], clip_frames=[380, 443], distinct=64, on='ones',
    matte='hand-traced 14-point polygon on 9 key frames (every 8th), linearly interpolated per frame; press ring and domed lid kept as fixed outlines. Not a pixel matte: a loose scissor line that follows the body.'))
# ---------- shot 2a: the press opening goes dark as the lid comes over (clip 448-470 on twos), cut to the opening's own rim
RIM = ell(163, 100, 166, 142, 96)
a2 = n
for f in range(448, 472, 2):
    save(f'{OUT}/{n:04d}.png', place(src(f), polymask([RIM]), 3.0, 0, 120)); n += 1
log['shots'].append(dict(shot='2a', screen=[a2, n - 1], clip_frames=[448, 470], distinct=12, matte='ellipse set by eye on the outer rim of the press opening at clip frame 448 (centre 163,100 semi-axes 166,142 source px); the source frame edge clips it at top and sides'))
# ---------- shot 2b: the lid lands, hand on the handle (clip 472-496 on twos), per-frame matte = the lid's own bright body (threshold, largest piece, holes filled) inside the rim
def lidmatte(im):
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (7, 7), 0); b = (g > 52).astype(np.uint8)
    b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); cs = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
    m = np.zeros_like(b)
    if cs: cv2.drawContours(m, [max(cs, key=cv2.contourArea)], -1, 1, -1)
    m4 = cv2.resize(m * 255, None, fx=4, fy=4, interpolation=cv2.INTER_LINEAR); m4 = ((cv2.GaussianBlur(m4, (0, 0), 3) > 127) * 255).astype(np.uint8)
    return cv2.bitwise_and(m4, polymask([RIM]))
a2b = n; areas = []
for i, f in enumerate(range(472, 498, 2)):
    im = src(f); m4 = lidmatte(im); areas.append(round(float((m4 > 0).mean()), 3))
    if i % 4 == 0: cv2.imwrite(os.path.join(CELL, 'layers', 'lid_%04d.png' % f), np.dstack([im, cv2.resize(m4, (320, 240), interpolation=cv2.INTER_AREA)]))
    save(f'{OUT}/{n:04d}.png', place(im, m4, 3.0, 0, 120)); n += 1
log['shots'].append(dict(shot='2b', screen=[a2b, n - 1], clip_frames=[472, 496], distinct=13, matte='per frame: brightness threshold 52 on a 7 px blur, largest piece, holes filled, inside the rim ellipse', matte_area_fraction=areas))
# ---------- plan view. One recorded affine takes the measured oblique ring-1 ellipse to the ring circle.
Hm = np.array([[SX, 0, RING['cx'] - SX * EX], [0, SY, RING['cy'] - SY * EY], [0, 0, 1]])
pts = np.array(next(c for c in STRATA['contexts'] if c['id'] == 'C3_ring1')['contour_sheet'], np.float32)
mp = pts * [SX, SY] + [Hm[0, 2], Hm[1, 2]]; rr = np.hypot(mp[:, 0] - RING['cx'], mp[:, 1] - RING['cy'])
# wheel line: the stored wheel contour under the same map, then the SECOND recorded factor it needs to reach the card's ring A
wp = np.array(next(c for c in STRATA['contexts'] if c['id'] == 'C1_wheel_contour')['contour_sheet'], np.float32) * [SX, SY] + [Hm[0, 2], Hm[1, 2]]
Mx = np.c_[2 * wp[:, 0], 2 * wp[:, 1], np.ones(len(wp))]; sol = np.linalg.lstsq(Mx, (wp ** 2).sum(1), rcond=None)[0]; wr = float(np.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2))
wres = np.abs(np.hypot(wp[:, 0] - sol[0], wp[:, 1] - sol[1]) - wr); k2 = A['r'] / wr
homog = dict(revision='r1', matrix=Hm.tolist(), kind='affine (axis scaling + translation), applied once at the cut to plan',
    from_='C3_ring1 ellipse centre (%.1f,%.1f) semi-axes (%.1f,%.1f) angle %.1f' % (EX, EY, SEMI_X, SEMI_Y, EANG), to=RING,
    ring_contour_residual_px=dict(mean_abs=float(np.abs(rr - RING['r']).mean()), max_abs=float(np.abs(rr - RING['r']).max())),
    offset_ring_minus_disc_plan_px=list(OFF), offset_length_px=MISS_LEN, offset_1sd_plan_px=list(OFF_SD), offset_source='state/miss.json exploratory_not_preregistered.vector (cup 2 first rest minus cup 1 last rest), sign reversed, unrotated',
    offset_status='EXPLORATORY: seen in the data before being stated; counts for nothing as a test. The y term is enlarged %.2fx by the plan map, so 1 sd in y is %.0f px against an offset of %.0f px in y.' % (SY, OFF_SD[1], OFF[1]),
    wheel_line=dict(stored_contour_under_same_map=dict(circle_fit_centre=[float(sol[0]), float(sol[1])], radius=wr, mean_abs_residual=float(wres.mean()), max_abs_residual=float(wres.max())),
        second_factor=dict(scale=k2, shift=[A['cx'] - k2 * float(sol[0]), A['cy'] - k2 * float(sol[1])]),
        status='ring A on screen is CARD GEOMETRY. The stored wheel contour reaches it only through this second scale and shift, which were chosen to hit the card; it is therefore not a trace at the shared scale and is not claimed as one.'),
    disc=dict(status='the disc circle (centre, radius) is CARD GEOMETRY; the cover cell\'s pool lies where ring 1 lies, i.e. under the first pull, not under the run prints', value=DISC))
json.dump(homog, open(os.path.join(CELL, 'state/homography.json'), 'w'), indent=1)
OCH = cv2.cvtColor(cv2.imread(os.path.join(CELL, 'layers', 'ochre_disc_plan.png'), -1)[..., :3], cv2.COLOR_BGR2RGB).astype(np.float32)   # pool stock carried to plan (r0 step d5, kept), 960x960 at card view
def stock(view, centre, shift=(0, 0)):
    x0, y0, s = view; ox = 960 + centre[0] - DISC['cx'] + shift[0]; oy = 960 + centre[1] - DISC['cy'] + shift[1]
    return cv2.warpAffine(OCH, np.float32([[s, 0, (ox - x0) * s], [0, s, (oy - y0) * s]]), (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
LINEC = {}
def lines(fr, view, ring=True):
    for c in ((A, RING) if ring else (A,)):
        k = (c['r'], view)
        if k not in LINEC: LINEC[k] = circle_cov(c, view, 'line')
        fr = fr * (1 - LINEC[k][..., None]) + np.array(BLACK, np.float32) * LINEC[k][..., None]
    return fr
def plan(view, content, centre=None, ring=True, shift=(0, 0)):
    """paper; then the print (a photograph pid, or 'ochre') cut to the disc circle at `centre`; then the lines, full black, last."""
    x0, y0, s = view; fr = paper(); centre = centre or (DISC['cx'], DISC['cy'])
    if content is not None:
        dcov = circle_cov(dict(cx=centre[0], cy=centre[1], r=DISC['r']), view, 'fill')
        if content == 'ochre': lay = stock(view, centre, shift)
        else:
            im = cv2.imread(os.path.join(CELL, P[content]['layer']), -1); s_ = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2RGB).astype(np.float32)
            lay = cv2.warpAffine(s_, np.float32([[s, 0, (centre[0] - DISC['r'] - x0) * s], [0, s, (centre[1] - DISC['r'] - y0) * s]]), (960, 960), flags=cv2.INTER_LANCZOS4 if s != 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        fr = fr * (1 - dcov[..., None]) + lay * dcov[..., None]
    return lines(fr, view, ring)
# the lid in plan: the close shot's own lid top, handle and hand (clip 480-508), cut by a circle (the scissor's circle, not the lid's rim: the rim is out of frame in the close shot)
LC, LR0 = (170.0, 120.0), 118.0
def lid_on(fr, f, cx, cy, k=1.0):
    im = cv2.cvtColor(src(f), cv2.COLOR_BGR2RGB).astype(np.float32); s = LID_R * k / LR0
    M = np.float32([[s, 0, cx - 960 - LC[0] * s], [0, s, cy - 960 - LC[1] * s]])
    lay = cv2.warpAffine(im, M, (960, 960), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    cov = circle_cov(dict(cx=cx, cy=cy, r=LID_R * k), CARDVIEW, 'fill')
    return fr * (1 - cov[..., None]) + lay * cov[..., None]
cv2.imwrite(os.path.join(CELL, 'layers', 'lid_plan_0500.png'), cv2.cvtColor(np.dstack([np.clip(lid_on(paper(), 500, 1440, 1440), 0, 255).astype(np.uint8), (circle_cov(dict(cx=1440, cy=1440, r=LID_R), CARDVIEW, 'fill') * 255).astype(np.uint8)]), cv2.COLOR_RGBA2BGRA))
RC = np.array([RING['cx'], RING['cy']]); DC = np.array([DISC['cx'], DISC['cy']]); UP = np.array([0.92, -0.39])   # the lid leaves and comes back up-right, toward where the man stands in shot 1
LIFT = [(10, 1.02), (45, 1.06), (110, 1.12), (230, 1.2), (420, 1.3), (760, 1.42)]   # distance px, scale: slow off the surface, then away (weight)
a3 = n
def emit(fr, what, **kw):
    global n
    save(f'{OUT}/{n:04d}.png', fr); log['press'].append(dict(screen_frame=n, what=what, **kw)); n += 1
P1 = plan(CARDVIEW, 'ochre', tuple(RC)); P2 = plan(CARDVIEW, 'ochre')
for f in (498, 500, 502, 504, 506, 508): emit(lid_on(lines(paper(), CARDVIEW, False), f, *RC), 'A lid down on the mark, hand leaving; ring not visible', lid_src=f, lid_centre=RC.tolist())
for f in (506, 502, 498): emit(lid_on(lines(paper(), CARDVIEW, False), f, *RC), 'B hand back on the handle', lid_src=f, lid_centre=RC.tolist())
for (d, k), f in zip(LIFT, (496, 494, 492, 490, 488, 486)): emit(lid_on(P1.copy(), f, *(RC + UP * d), k), 'B lid lifted: first pull uncovered', lid_src=f, lid_centre=(RC + UP * d).tolist())
first_pull = n
for _ in range(8): emit(P1, 'C first pull: print on its mark, even line round it, no crescent')
for (d, k), f in zip(LIFT[::-1][1:], (482, 484, 486, 488, 490)): emit(lid_on(P1.copy(), f, *(RC + UP * d), k), 'D lid comes back', lid_src=f, lid_centre=(RC + UP * d).tolist())
for j, f in enumerate((492, 494, 496, 496)): emit(lid_on(lines(paper(), CARDVIEW, False), f, *(RC + (UP * 5 if j == 1 else 0)), 1.0), 'D lid down on the mark again', lid_src=f, lid_centre=RC.tolist())
land2 = n - 4
shove0 = n
for t, f in zip((0.07, 0.24, 0.5, 0.76, 0.94, 1.04, 1.0), (496, 494, 492, 490, 492, 494, 496)):
    c = RC + (DC - RC) * t; emit(lid_on(lines(paper(), CARDVIEW, True), f, *c), 'E the lid is shoved while down; the ring comes out from under it', lid_src=f, lid_centre=c.tolist(), fraction_of_offset=t)
for f in (498, 502): emit(lid_on(lines(paper(), CARDVIEW, True), f, *DC), 'F hand leaves', lid_src=f, lid_centre=DC.tolist())
for (d, k), f in zip(LIFT, (496, 494, 492, 490, 488, 486)): emit(lid_on(P2.copy(), f, *(DC + UP * d), k), 'F lid lifted: second pull uncovered', lid_src=f, lid_centre=(DC + UP * d).tolist())
second_pull = n
for _ in range(5): emit(P2, 'G second pull: the ring stands across the print; the crescent holds paper')
log['shots'].append(dict(shot='3 pressing', screen=[a3, n - 1], first_plan_frame=a3, first_pull_frame=first_pull, second_landing_frame=land2, shove=[shove0, shove0 + 6], second_pull_frame=second_pull,
    animated='frame by frame: 52 frames, lid positions and scales set per frame (LIFT table, shove fractions with one overshoot), the lid picture itself changes every frame (clip 480-508, the hand on and off the handle)'))
# ---------- the run (B4)
HOLD1, HOLD2 = 6, 17; CLOSE = range(15, 20); pulse = []; j = 0
for i, pid in enumerate(ORDER):
    view = CLOSEVIEW if i in CLOSE else CARDVIEW
    if i in (HOLD1, HOLD2): pulse.append(('hold', pid, 18, view))
    else: pulse.append(('print', pid, 3 if j % 2 == 0 else 2, view)); j += 1
dur = sum(p[2] for p in pulse); last = 1320 - n - dur; assert 2 <= last <= 4, (last, dur, n)
pulse.append(('last print', 'ochre', last, CARDVIEW)); a4 = n
os.makedirs(os.path.join(SRC, 'prints-card'), exist_ok=True)
for f in glob.glob(os.path.join(SRC, 'prints-card/*.png')): os.remove(f)
for kind, c, d, view in pulse:
    fr = plan(view, c)
    save(os.path.join(SRC, 'prints-card', c + '.png'), fr if view == CARDVIEW else plan(CARDVIEW, c))
    log['pulse'].append(dict(kind=kind, content=c, name=P[c]['name'] if c in P else 'ochre paper disc (pool stock)', frames=d, first_screen_frame=n, view='card' if view == CARDVIEW else 'close x2'))
    for _ in range(d): save(f'{OUT}/{n:04d}.png', fr); n += 1
log['shots'].append(dict(shot='3 run', screen=[a4, n - 1], images=len(pulse), holds=[p for p in log['pulse'] if p['kind'] == 'hold'], close_view_prints=[ORDER[i] for i in CLOSE]))
# ---------- shot 4: the mark and nothing else, 72 frames. The ochre stock is re-laid every 8 frames (same paper, moved a few px under the same circle): 9 lays, geometry fixed.
a5 = n; SH = [(0, 0), (3, -2), (-2, 3), (4, 1), (-3, -3), (1, 4), (-4, 1), (2, -4), (0, 0)]
for sh in SH:
    fr = plan(CARDVIEW, 'ochre', shift=sh)
    for _ in range(8): save(f'{OUT}/{n:04d}.png', fr); n += 1
log['shots'].append(dict(shot=4, screen=[a5, n - 1], stock_lays=SH, note='handmade: the same real paper stock re-laid under the same circle every 8 frames; lines and circle do not move')); assert n == 1392, n
json.dump(log, open(os.path.join(CELL, 'state/render_log.json'), 'w'), indent=1)
print('frames', n - 1080, 'plan from', a3, 'pull1', first_pull, 'land2', land2, 'shove', shove0, 'pull2', second_pull, 'run', a4, 'k2', k2, wr)
