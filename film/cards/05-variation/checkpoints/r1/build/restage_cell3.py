"""Card 05, repair round 1: cell other-bodies re-staged by the editor. This is cells/other-bodies/build/03_render.py with five
declared changes (engine.json, the lines, the joins and every event time are the cell's own and unchanged):
 a. only ONE boy is a photograph at any moment: the waiting boys are open outlines from the start;
 b. hand-over: before each join the waiting boy's outline travels for 12 frames to the place of the join and is taken up there
    (HANDMADE blocking), instead of a one-frame swap;
 c. the approach uses the four legible drawings C_150-C_153; C_147-C_149 (mattes that are legs only / a smear) are replaced by C_150;
 d. the second ring is shown in close on the disc (cell 1's close-disc camera) from frame 226 to 270;
 e. frames go to sources/film/r1/c3 and the trace to build/cell3_restage.json; the cell's own files are not touched.
Layer order: paper, open outlines, mast + plank, the one filled body, splash, rings, disc."""
import os, sys, json, math
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); CELL = os.path.join(CARD, 'cells', 'other-bodies')
LAY = os.path.join(CELL, 'layers'); SRC = os.path.join(CARD, 'sources', 'film', 'r1')
sys.path.insert(0, HERE); import restage; restage.patch()
import stage, kit
SUB = {'C_147': 'C_150', 'C_148': 'C_150', 'C_149': 'C_150'}
ENG = json.load(open(os.path.join(CELL, 'engine.json'))); FR = ENG['frames']; S = ENG['S']; TIP = np.array(ENG['tip']); L = ENG['lines']
G0 = 600; N = 288; OUT = os.path.join(SRC, 'c3'); os.makedirs(OUT, exist_ok=True)
_sp = {}
def spr(fid):
    if fid not in _sp: _sp[fid] = cv2.imread(os.path.join(LAY, 'cut', fid + '.png'), cv2.IMREAD_UNCHANGED)
    return _sp[fid]
def foot(fid):       # lowest matte row below the centroid, source px
    a = spr(fid)[..., 3]; return (np.nonzero((a > 127).any(1))[0].max() - FR[fid]['pivot_px'][1]) / 4.0
def place(fid, world, cam):
    return kit._place(None, spr(fid), FR[fid]['pivot_px'], world, S, cam, False)
def body(img, fid, world, cam, clip_y=None):
    fid = SUB.get(fid, fid); r, x0, y0, piv = place(fid, world, cam); a = r[..., 3].astype(np.float32) / 255.0
    if clip_y is not None:
        cy = int(round(clip_y * cam[0] + cam[2])) - y0
        if cy < a.shape[0]: a[max(0, cy):] = 0
    kit._blit(img, r[..., :3].astype(np.float32), a, x0, y0); return float(a.sum())
def outline(img, fid, world, cam, vel=(1, 0), wmax=3.0):
    r, x0, y0, piv = place(fid, world, cam)
    m = np.pad((r[..., 3] > 127).astype(np.uint8), 1); d = cv2.distanceTransform(m, cv2.DIST_L2, 5)[1:-1, 1:-1]
    yy, xx = np.mgrid[0:r.shape[0], 0:r.shape[1]]; th = np.degrees(np.arctan2(yy + y0 - piv[1], xx + x0 - piv[0])); tr = math.degrees(math.atan2(-vel[1], -vel[0]))
    dl = np.abs((th - tr + 180) % 360 - 180); span = 105.0
    wd = wmax * cam[0] * np.cos(np.radians(np.clip(dl, 0, span) * 90.0 / span)) ** 0.8
    a = np.clip(wd - d + 0.5, 0, 1) * (d > 0) * np.clip(wd, 0, 1)
    kit._blit(img, tuple(float(c) for c in stage.GREEN), a.astype(np.float32), x0, y0)
# ------------------------------------------------------------------ blocking
PLANK_Y = float(TIP[1] + S * foot('B_098')) + 2.0; PLANK_X = (0.0, float(TIP[0]) + 4.0); PLANK_T = 5.0
def plank(img, cam):
    s, tx, ty = cam; x0, x1 = PLANK_X[0] * s + tx, PLANK_X[1] * s + tx; y0 = PLANK_Y * s + ty
    cv2.rectangle(img, (int(round(x0)), int(round(y0))), (int(round(x1)), int(round(y0 + PLANK_T * s))), tuple(float(c) for c in stage.GREEN), -1, cv2.LINE_AA)
def track(combo_key, upto=None):
    """per source frame of the combination: world position. Feet are pinned to the plank through the approach and released over the take-off."""
    A = ENG['arcs'][combo_key]; seq = A['seq']; pos = np.array(A['pos']); i0 = A['i0']; na = len(L['L-%s1' % combo_key[0]]['src_frames']); W = []
    for i, fid in enumerate(seq):
        w = TIP + S * pos[i]
        if i <= i0:
            rel = 0.0 if i < na else ((i - na + 1) / float(i0 - na + 1)) ** 2
            w = np.array([w[0], (1 - rel) * (PLANK_Y - S * foot(fid)) + rel * w[1]])
        W.append(w)
    return seq, np.array(W), i0, na
PICK = ENG['pick']; pseq, pW, pi0, pna = track(PICK)
bk = ENG['balk']; BKEY = bk['approach'][2] + bk['takeoff'][2] + bk['refused_flight'][2] * 2; bseq, bW, bi0, bna = track(BKEY)
assert bk['approach'] == ENG['pick_lines'][0], 'the balk must share the beginning of the dive'
bW = bW + (pW[0] - bW[0]) * np.array([1.0, 0.0])      # same beginning: the balk starts where the dive starts (x shift only; feet stay on the plank)
assert np.allclose(bW[:bna], pW[:pna], atol=0.5), 'same beginning: identical approach track'
REFUSED = bseq[bi0 + 1]; REF_W = bW[bi0] + S * np.array([30.0, -6.0]);   # HANDMADE blocking: the refused flight pose is set 30 source px ahead of him so that the gap is seen
REF_V = FR[REFUSED]['vel']
QX0 = float(pW[0][0]); WAIT = {PICK[1]: ('%s_%03d' % (PICK[1], L['L-%s2' % PICK[1]]['src_frames'][0]), QX0 - 78.0), PICK[3]: ('A_023', QX0 - 156.0)}
def wait_world(fid, x): return np.array([x, PLANK_Y - S * foot(fid)])
T = ENG['timing']; nt, nf, ne = 24, 12, 15       # take-off, flight, entry screen frames (see engine timing: Viterbi dwell proportions, flight on twos)
assert abs(nt / nf - T['viterbi_dwell_by_slot']['takeoff'] / T['viterbi_dwell_by_slot']['flight']) < 0.1 and abs(ne / nf - T['viterbi_dwell_by_slot']['entry'] / T['viterbi_dwell_by_slot']['flight']) < 0.1
na2 = 2 * pna; nb = 2 * (bi0 + 1 - bna)
t_app1 = 34; t_tk1 = t_app1 + na2; t_rock = t_tk1 + nb; t_back = t_rock + 24; t_appb = t_back + nb; t_stand = t_appb + na2
t_app2 = t_stand + 20; t_tk2 = t_app2 + na2; t_fl = t_tk2 + nt; t_en = t_fl + nf; t_wide = t_en + ne
CLOSE_S = 2.9
def cam_at(c): return (CLOSE_S, 480.0 - c[0] * CLOSE_S, 480.0 - c[1] * CLOSE_S)
WIDE = (1.0, 0.0, 0.0); CAM_BALK = cam_at((bW[bi0][0] + 22.0, bW[bi0][1] + 6.0))
slot_i = [0, pna, pi0 + 1, pi0 + 1 + len(L[ENG['pick_lines'][2]]['src_frames']), len(pseq)]     # index ranges of the four lines in pseq
def u_to_state(seq, W, a, b, u):
    """u in [0,1) through source indices a..b-1: pose = held frame (stepped), position = continuous along the measured track."""
    x = a + u * (b - a); i = min(b - 1, int(x)); j = min(len(seq) - 1, i + 1); f = x - i
    return seq[i], W[i] * (1 - f) + W[j] * f if j > i else W[i], i
GR = ENG['grav']; vlast = np.array(FR[pseq[-1]]['vel']); src_per_screen = len(L[ENG['pick_lines'][3]]['src_frames']) / float(ne)
def after(tt):       # ballistic continuation after the last measured frame (HANDMADE): tt screen frames
    q = tt * src_per_screen; return pW[-1] + S * np.array([vlast[0] * q, vlast[1] * q + 0.5 * GR * q * q])
t_splash = next(t_wide + k for k in range(0, 60) if after(t_wide - (t_en + ne) + k + ne * 0 + 0)[1] >= stage.DISC_C[1] - 20) if True else 0
RING = stage.RING_EMIT[1] - G0
HAND = 12; CAM_DISC = tuple(kit.KIT['timing']['cams']['close_disc'])
JOIN_AT = {PICK[1]: (t_tk2, pW[pna - 1]), PICK[3]: (t_en, pW[slot_i[3] - 1])}
CAMS = {}; log = []; marks = []       # marks: outlines left on the paper (fid, world, vel, from_frame)
events = dict(steps=[], knocks=[], twang=[], splash=t_splash, ring=RING, cuts=[t_tk1, t_appb, t_fl, t_wide], joins=[])
for f in range(N):
    wait = {PICK[1]: 'outline', PICK[3]: 'outline'}; cam = WIDE; clip = None; bodyst = None
    def slide(delay):      # HANDMADE: the three cut-outs are pushed in along the plank from the left edge, one after another
        u = min(1.0, max(0.0, (f - delay) / 16.0)); return -430.0 * (1 - u) ** 2
    SL = {PICK[0]: slide(0), PICK[1]: slide(7), PICK[3]: slide(14)}
    if f < t_app1: bodyst = (pseq[0], pW[0] + np.array([SL[PICK[0]], 0.0]), 0, 'comes on' if SL[PICK[0]] else 'waits')
    elif f < t_tk1: fid, w, i = u_to_state(bseq, bW, 0, bna, ((f - t_app1) // 2 * 2 + (f - t_app1) % 2) / float(na2)); fid = bseq[(f - t_app1) // 2]; bodyst = (fid, w, 0, 'approach')
    elif f < t_rock: k = f - t_tk1; fid, w, i = u_to_state(bseq, bW, bna, bi0 + 1, k / float(nb)); bodyst = (bseq[bna + k // 2], w, 1, 'takeoff'); cam = CAM_BALK
    elif f < t_back:
        k = (f - t_rock) // 2; pat = [0, 1, 2, 3, 2, 1, 0, 1, 2, 3, 2, 1]; i = bi0 - pat[k]; bodyst = (bseq[i], bW[i], 1, 'balks'); cam = CAM_BALK
    elif f < t_appb: k = nb - 1 - (f - t_back); fid, w, i = u_to_state(bseq, bW, bna, bi0 + 1, k / float(nb)); bodyst = (bseq[bna + k // 2], w, 1, 'comes back'); cam = CAM_BALK
    elif f < t_stand: k = na2 - 1 - (f - t_appb); fid, w, i = u_to_state(bseq, bW, 0, bna, k / float(na2)); bodyst = (bseq[k // 2], w, 0, 'comes back')
    elif f < t_app2: bodyst = (pseq[0], pW[0], 0, 'waits')
    elif f < t_tk2: k = f - t_app2; fid, w, i = u_to_state(pseq, pW, 0, pna, k / float(na2)); bodyst = (pseq[k // 2], w, 0, 'approach')
    elif f < t_fl: k = f - t_tk2; n = slot_i[2] - slot_i[1]; fid, w, i = u_to_state(pseq, pW, slot_i[1], slot_i[2], k / float(nt)); bodyst = (pseq[slot_i[1] + min(n - 1, k * n // nt)], w, 1, 'takeoff')
    elif f < t_en: k = f - t_fl; n = slot_i[3] - slot_i[2]; fid, w, i = u_to_state(pseq, pW, slot_i[2], slot_i[3], k / float(nf)); bodyst = (pseq[slot_i[2] + min(n - 1, k * n // nf)], w, 2, 'flight')
    elif f < t_wide: k = f - t_en; n = slot_i[4] - slot_i[3]; x = slot_i[3] + k / float(ne) * n; i = min(len(pseq) - 1, int(x)); bodyst = (pseq[i], pW[i] + (x - i) * S * np.array(FR[pseq[i]]['vel']), 3, 'entry')
    else: bodyst = (pseq[-1], after(f - t_wide + 1), 3, 'enters the disc'); clip = stage.DISC_C[1] + 30
    if t_fl <= f < t_wide:      # close on the flight: the camera travels in a straight line from the flight's first position to the entry's last
        u = (f - t_fl) / float(t_wide - 1 - t_fl); c0 = pW[slot_i[2]]; c1 = pW[-1] + S * np.array(FR[pseq[-1]]['vel']); cam = cam_at(c0 * (1 - u) + c1 * u)
    if f >= t_tk2: wait[PICK[1]] = 'taken'
    if f >= t_en: wait[PICK[3]] = 'taken'
    if f >= 226 and f < 270: cam = CAM_DISC
    # marks left on the paper
    if f == t_tk1: marks.append((REFUSED, REF_W, REF_V, f, 'refused flight %s' % bk['refused_flight'], 4.0))
    if f == t_tk2: marks.append((pseq[pna - 1], pW[pna - 1], (1, 0), f, 'join %s>%s' % tuple(ENG['pick_lines'][0:2]), 3.0)); events['joins'].append(f)
    if f == t_fl: marks.append((pseq[slot_i[2] - 1], pW[slot_i[2] - 1], FR[pseq[slot_i[2] - 1]]['vel'], f, 'join %s>%s' % tuple(ENG['pick_lines'][1:3]), 3.0)); events['joins'].append(f)
    if f == t_en: marks.append((pseq[slot_i[3] - 1], pW[slot_i[3] - 1], FR[pseq[slot_i[3] - 1]]['vel'], f, 'join %s>%s' % tuple(ENG['pick_lines'][2:4]), 3.0)); events['joins'].append(f)
    if t_tk2 < f < t_wide and f >= t_fl and (f - t_fl) % 9 == 5 and f != t_en: marks.append((bodyst[0], np.array(bodyst[1]), FR[bodyst[0]]['vel'], f + 1, 'earlier position', 2.2))
    img = kit.canvas()
    for (fid, w, v, f0, what, wm) in marks:
        if f >= f0: outline(img, fid, w, cam, v if abs(v[0]) + abs(v[1]) > 0.3 else (1, 0), wm)
    for b, (fid, x) in WAIT.items():
        if wait[b] == 'outline':
            tj, wj = JOIN_AT[b]; u = min(1.0, max(0.0, (f - (tj - HAND)) / float(HAND))); u = u * u * (3 - 2 * u)
            w0 = wait_world(fid, x + SL[b]); outline(img, fid, w0 * (1 - u) + wj * u, cam, (1, 0), 3.0)
    kit.draw_mast(img, cam); plank(img, cam)
    nph = 0
    vis = body(img, bodyst[0], bodyst[1], cam, clip)
    if f >= t_splash: kit.draw_splash(img, f - t_splash, cam)
    out = kit.finish(img, G0 + f, cam); CAMS[G0 + f] = [float(c) for c in cam]
    cv2.imwrite(os.path.join(OUT, '%04d.png' % f), cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
    line = ENG['pick_lines'][bodyst[2]] if f >= t_stand else [bk['approach'], bk['takeoff']][bodyst[2]]
    log.append(dict(frame=f, global_frame=G0 + f, shot='wide' if cam == WIDE else 'close', cam=[round(c, 2) for c in cam], body=bodyst[0], line=line, act=bodyst[3], world=[round(float(bodyst[1][0]), 1), round(float(bodyst[1][1]), 1)],
                    drawn_len=round(FR[bodyst[0]]['length'] * S * cam[0], 1), filled_diving_bodies=1, waiting_photographs=nph, outlines=sum(1 for m in marks if f >= m[3]) + sum(1 for b in wait if wait[b] == 'outline')))
    if bodyst[3] == 'approach' and (f % 4 == 0): events['steps'].append(f)
events['knocks'] = [16, 23, 30, t_tk1, t_rock, t_rock + 12, t_back + nb - 2, t_tk2]; events['twang'] = [t_fl - 2]
json.dump(dict(what='render log of cells/other-bodies scene', timeline=dict(app1=t_app1, takeoff1=t_tk1, rock=t_rock, back=t_back, approach_back=t_appb, stand=t_stand, app2=t_app2, takeoff2=t_tk2, flight=t_fl, entry=t_en, wide=t_wide, splash=t_splash, ring=RING),
               plank=dict(y=PLANK_Y, x=PLANK_X, thickness=PLANK_T, colour=list(stage.GREEN)), tip=ENG['tip'], close_scale=CLOSE_S, waiting={b: dict(sprite=v[0], x=v[1]) for b, v in WAIT.items()},
               marks=[dict(sprite=m[0], world=[round(float(m[1][0]), 1), round(float(m[1][1]), 1)], from_frame=m[3], what=m[4]) for m in marks], events=events, frames=log), open(os.path.join(HERE, 'cell3_restage.json'), 'w'), indent=0)
print('timeline', t_app1, t_tk1, t_rock, t_back, t_appb, t_stand, t_app2, t_tk2, t_fl, t_en, t_wide, 'splash', t_splash, 'ring', RING, 'plank', PLANK_Y, PLANK_X, 'QX0', QX0)

json.dump({str(k): CAMS[k] for k in sorted(CAMS)}, open(os.path.join(HERE, 'cams_c3.json'), 'w'))
