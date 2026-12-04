"""Render screen frames 1080-1391 to sources/press/frames-press/. Shots: man and lid (medium), lid lands (close), the run of prints (plan view), the mark."""
import json, os, glob
from common import *
OUT = os.path.join(SRC, 'frames-press'); os.makedirs(OUT, exist_ok=True)
for f in glob.glob(OUT + '/*.png'): os.remove(f)
P = {p['pid']: p for p in json.load(open(os.path.join(CELL, 'state/prints.json')))}
ATLAS = json.load(open(os.path.join(CELL, 'state/atlas.json'))); ORDER = next(v for v in ATLAS['panels'] if v['version'] == ATLAS['chosen'])['sequence']
log = dict(shots=[], pulse=[])
# ---------- shot 1: the man lifts the lid and swings it over (clip frames 362-443, 72 distinct frames on ones)
POLY = np.array([(0, 70), (45, 45), (60, 12), (150, 12), (170, 50), (185, 110), (245, 118), (320, 125), (320, 240), (0, 240)], np.int32)  # one fixed scissor line, source px
def cut(srcf, poly, s, ox, oy, name=None):
    im = cv2.imread(os.path.join(SRC, 'src', '%04d.png' % srcf)); h, w = im.shape[:2]
    m = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(m, [poly * 4], 255)
    big = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_LANCZOS4); mb = cv2.resize(m, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    if name: cv2.imwrite(name, np.dstack([im, cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)]))
    fr = paper(); x0, y0 = max(0, ox), max(0, oy); x1, y1 = min(960, ox + big.shape[1]), min(960, oy + big.shape[0])
    sub = cv2.cvtColor(big, cv2.COLOR_BGR2RGB)[y0 - oy:y1 - oy, x0 - ox:x1 - ox].astype(np.float32); a = mb[y0 - oy:y1 - oy, x0 - ox:x1 - ox, None] / 255.
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - a) + sub * a
    return fr
n = 1080
s1 = np.round(np.linspace(362, 443, 72)).astype(int)
for i, f in enumerate(s1):
    save(f'{OUT}/{n:04d}.png', cut(int(f), POLY, 3.0, 0, 120, os.path.join(CELL, 'layers', 'man_%04d.png' % f) if i % 6 == 0 else None)); n += 1
log['shots'].append(dict(shot=1, screen=[1080, n - 1], clip_frames=[int(s1[0]), int(s1[-1])], distinct=len(set(s1.tolist())), matte='one fixed hand-set polygon (scissor line), not a per-frame matte'))
# ---------- shot 2: close, the lid comes over and lands (clip 448-468 and 472-496 on twos of the source = 24 distinct frames)
RECT = np.array([(4, 4), (316, 4), (316, 236), (4, 236)], np.int32)
s2 = list(range(448, 470, 2)) + list(range(472, 498, 2)); a2 = n
for i, f in enumerate(s2):
    save(f'{OUT}/{n:04d}.png', cut(f, RECT, 3.6, -96, 48, os.path.join(CELL, 'layers', 'lid_%04d.png' % f) if i % 6 == 0 else None)); n += 1
log['shots'].append(dict(shot=2, screen=[a2, n - 1], clip_frames=[s2[0], s2[-1]], distinct=len(s2), landing_screen_frame=a2 + 11, matte='frame edge trimmed 4 px'))
# ---------- plan view: one recorded affine (a homography with no perspective term) takes the measured oblique ring-1 ellipse to circle ring 1
ring_c = next(c for c in STRATA['contexts'] if c['id'] == 'C3_ring1'); pts = np.array(ring_c['contour_sheet'], np.float32)
(ex, ey), (d1, d2), ang = cv2.fitEllipse(pts); semi_x, semi_y = max(d1, d2) / 2, min(d1, d2) / 2   # major axis horizontal within 1.3 deg (ang ~ 91)
sx, sy = RING['r'] / semi_x, RING['r'] / semi_y
Hm = np.array([[sx, 0, RING['cx'] - sx * ex], [0, sy, RING['cy'] - sy * ey], [0, 0, 1]])
mp = pts * [sx, sy] + [Hm[0, 2], Hm[1, 2]]; rr = np.hypot(mp[:, 0] - RING['cx'], mp[:, 1] - RING['cy'])
pool = cv2.imread(os.path.join(CARD, 'cells/cover/layers/pool_final_ochre_rgba.png'), -1); po = json.load(open(os.path.join(CARD, 'cells/cover/layers/pool_final_ochre_rgba.json')))['origin_sheet']
Mp = np.float32([[sx, 0, Hm[0, 2] + sx * po[0] - 960], [0, sy, Hm[1, 2] + sy * po[1] - 960]])
poolw = cv2.warpAffine(pool, Mp, (960, 960), flags=cv2.INTER_LANCZOS4)   # the cover cell's real cut stock, carried to plan
pm = poolw[..., 3] > 127; dc = circle_cov(DISC, CARDVIEW, 'fill') > .5
ys, xs = np.nonzero(pm); pool_centre = [float(xs.mean() + 960), float(ys.mean() + 960)]
homog = dict(matrix=Hm.tolist(), kind='affine (axis scaling + translation), applied once at the landing frame', from_='C3_ring1 ellipse centre (%.1f,%.1f) semi-axes (%.1f,%.1f) angle %.1f' % (ex, ey, semi_x, semi_y, ang),
    to=RING, ring_contour_residual_px=dict(mean_abs=float(np.abs(rr - RING['r']).mean()), max_abs=float(np.abs(rr - RING['r']).max())),
    pool_under_same_map=dict(centre_sheet=pool_centre, iou_with_disc=float((pm & dc).sum() / (pm | dc).sum()), offset_from_disc=[pool_centre[0] - DISC['cx'], pool_centre[1] - DISC['cy']]),
    note='the ring line and the disc edge are circle-fitted from this frame on; the disc is the pool stock cut to the fitted circle')
json.dump(homog, open(os.path.join(CELL, 'state/homography.json'), 'w'), indent=1)
# ochre stock for the disc: the warped pool stock where it exists; where the fitted circle runs past the pool's own edge, the same stock mirrored in
st = cv2.cvtColor(poolw[..., :3], cv2.COLOR_BGR2RGB).astype(np.float32)
fill = cv2.inpaint(cv2.cvtColor(poolw[..., :3], cv2.COLOR_BGR2RGB), (~pm).astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA).astype(np.float32)
OCH = np.where(pm[..., None], st, fill)
ys, xs = np.mgrid[0:960, 0:960]
cv2.imwrite(os.path.join(CELL, 'layers', 'ochre_disc_plan.png'), np.dstack([cv2.cvtColor(OCH.astype(np.uint8), cv2.COLOR_RGB2BGR), (circle_cov(DISC, CARDVIEW, 'fill') * 255).astype(np.uint8)]))
def plan(view, content):
    """content: pid of a print, 'ochre', or None (bare paper in the disc). Lines last, full black."""
    x0, y0, s = view; fr = paper(); dcov = circle_cov(DISC, view, 'fill')
    if content is not None:
        if content == 'ochre': src, ox, oy, sc = OCH, 960, 960, 1.0
        else:
            im = cv2.imread(os.path.join(CELL, P[content]['layer']), -1); src = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2RGB).astype(np.float32); ox, oy, sc = DISC['cx'] - DISC['r'], DISC['cy'] - DISC['r'], 1.0
        M = np.float32([[s, 0, (ox - x0) * s], [0, s, (oy - y0) * s]])
        lay = cv2.warpAffine(src, M, (960, 960), flags=cv2.INTER_LANCZOS4 if s != 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        fr = fr * (1 - dcov[..., None]) + lay * dcov[..., None]
    for c in (A, RING):
        cov = circle_cov(c, view, 'line', stroke=STROKE); fr = fr * (1 - cov[..., None]) + np.array(BLACK, np.float32) * cov[..., None]
    return fr
# ---------- shot 3: the run (B4): pulse table
HOLD1, HOLD2 = 7, 20; pulse = [('pool', 'ochre', 6, CARDVIEW)]
for i, pid in enumerate(ORDER):
    if i == HOLD1: pulse.append(('hold', pid, 20, CARDVIEW))
    elif i == HOLD2: pulse.append(('hold', pid, 20, CLOSEVIEW))
    else: pulse.append(('print', pid, 4 if i % 5 == 2 else 3, CARDVIEW))
dur = sum(p[2] for p in pulse); last = 144 - dur; assert 4 <= last <= 12, last
pulse.append(('last print', 'ochre', last, CARDVIEW)); a3 = n
os.makedirs(os.path.join(SRC, 'prints-card'), exist_ok=True); cache = {}
for kind, c, d, view in pulse:
    key = (c, view)
    if key not in cache: cache[key] = plan(view, c)
    if c != 'ochre': save(os.path.join(SRC, 'prints-card', c + '.png'), cache.get((c, CARDVIEW)) if (c, CARDVIEW) in cache else cache.setdefault((c, CARDVIEW), plan(CARDVIEW, c)))
    log['pulse'].append(dict(kind=kind, content=c, name=P[c]['name'] if c in P else 'ochre paper disc (pool stock)', frames=d, first_screen_frame=n, view='card' if view == CARDVIEW else 'close x2'))
    for _ in range(d): save(f'{OUT}/{n:04d}.png', cache[key]); n += 1
save(os.path.join(SRC, 'prints-card', 'ochre.png'), cache[('ochre', CARDVIEW)])
log['shots'].append(dict(shot=3, screen=[a3, n - 1], images=len(ORDER) + 1, holds=[p for p in log['pulse'] if p['kind'] == 'hold']))
# ---------- shot 4: the mark and nothing else, 72 frames
a4 = n
for _ in range(72): save(f'{OUT}/{n:04d}.png', cache[('ochre', CARDVIEW)]); n += 1
log['shots'].append(dict(shot=4, screen=[a4, n - 1])); assert n == 1392, n
json.dump(log, open(os.path.join(CELL, 'state/render_log.json'), 'w'), indent=1)
print(json.dumps(homog, indent=1)[:900]); print('frames', n - 1080)
