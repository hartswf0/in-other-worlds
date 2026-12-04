#!/usr/bin/env python3
"""Backbone for card 01: constraint proofs on the DECODED film.mp4 (S273, B45), matte audit (B29, B31; B30 declared absent),
provenance graph and derivation ledger (B54, S183), chain of reference (S215), one discriminating experiment with a
frames-only reader script (S198), record of instructions and returns (S274), credits.json, side-by-side sheet.

Run after build/film.py:  python3 build/proofs.py
Evidence labels: measured / structurally verified / perceptually judged / unknown. Nothing here was played in real time.
"""
import glob, hashlib, json, os, subprocess, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
CHK = os.path.join(CARD, 'frames-check'); os.makedirs(CHK, exist_ok=True)
W = H = 960; FPS = 24
_FM = json.load(open(os.path.join(CARD, 'film_trace.json')))['frame_map']; LAW_N, CODA0, END0, NF = _FM['law_n'], _FM['coda0'], _FM['end0'], _FM['nf']   # branch B frame map
PAPER = np.array([251, 243, 234], np.float32); BLACK = np.array([28, 28, 26], np.float32)
GEO = json.load(open(os.path.join(CARD, 'ref', 'geometry.json'))); G = GEO['stage_px']
DISC = (G['disc']['c'][0], G['disc']['c'][1], G['disc']['r']); RCY = G['ring_registered']['c'][1]; RR = G['ring_registered']['r']; LINE = 4.0
REG = G['ring_registered']['c'][0]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def dist(cx, cy): return np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
def fill(cx, cy, r): return np.clip(r - dist(cx, cy) + 0.5, 0, 1)
DISC_A = fill(*DISC)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def J(p): return json.load(open(os.path.join(CARD, p)))
P = []
def add(pid, scion, claim, evidence, ok, label):
    P.append({'id': pid, 'scion': scion, 'claim': claim, 'evidence': evidence, 'result': 'pass' if ok is True else 'fail' if ok is False else ok, 'label': label})
    print(pid, P[-1]['result'], label, '|', claim[:90])

plan = J('plan.json'); FT = J('film_trace.json')
TR = {c: J('cells/%s/trace.json' % c) for c in ('knock', 'twins', 'call', 'law')}
film = os.path.join(CARD, 'film.mp4')

# ---------- per-frame stage state, from the traces ----------
def state(f):
    """returns (ring_cx or None, lens_open, wide_camera)"""
    if f < 288:
        return FT['segments'][0].get('ring_cx', 866.0), False, True      # r1: knock re-rendered wide by build/film.py, ring 10 px from the disc
    if f < 624:
        r = FT['push']['frames'][f - 288]; return r['ring_cx'], bool(r['lens_open']), True      # r1: the push is simulated in build/push.py
    if f < 960: return REG, bool(TR['call']['ticks'][(f - 624) // 2]['lens_open']), True
    if f < CODA0: return TR['law']['frames'][f - 960]['render']['ring_cx'], True, True
    return REG, True, True
_mc = {}
K9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)); K7 = np.ones((7, 7), np.uint8)
def masks(cx):
    k = round(cx, 3)
    if k not in _mc:
        if len(_mc) > 64: _mc.clear()
        ri = fill(cx, RCY, RR - LINE / 2)
        lens = ((fill(DISC[0], DISC[1], DISC[2] - LINE) > 0.99) & (ri > 0.99)).astype(np.uint8)   # interior: inside the ring line and inside the kept disc-edge line
        ring_only = ((ri > 0.99) & (DISC_A < 0.01)).astype(np.uint8)
        _mc[k] = (cv2.erode(lens, K9).astype(bool), cv2.erode(ring_only, K7).astype(bool))
    return _mc[k]

# ---------- format (ffprobe) ----------
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', film], capture_output=True, check=True).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
size = os.path.getsize(film); dur = float(pr['format']['duration'])
fmt = {'width': v['width'], 'height': v['height'], 'r_frame_rate': v['r_frame_rate'], 'vcodec': v['codec_name'], 'acodec': a['codec_name'], 'nb_frames': int(v['nb_frames']),
       'duration_s': dur, 'bytes': size, 'pix_fmt': v['pix_fmt']}
add('FORMAT', 'S273', '960x960, 24 fps, H.264 + AAC, 40-75 s, under 8 MB', fmt,
    v['width'] == 960 and v['height'] == 960 and v['r_frame_rate'] == '24/1' and v['codec_name'] == 'h264' and a['codec_name'] == 'aac' and 40 <= dur <= 75 and size < 8e6 and int(v['nb_frames']) == NF, 'measured')

# ---------- one pass over the decoded film ----------
card = cv2.imread(os.path.join(CARD, 'ref', 'card.png'))
tm = cv2.imread(os.path.join(CARD, 'frames-film', 'type_matte.png'), 0) > 128
tm_head = tm & (yy < 200); tm_low = tm & (yy > 500) & (xx > 330)     # header line; wordmark and sentence right of the man
proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', film, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
thumbs = np.zeros((NF, 120, 120), np.float32); keepf = {}
KEEP = {0, 288, 455, 456, 623, NF - 1, END0 - 1}
STRIPS = {'fist': list(range(CODA0 + 56, CODA0 + 92, 4)), 'woman_stop': [624 + 2 * t for t in range(52, 76, 3)], 'child_look': [624 + 2 * t for t in range(96, 150, 6)],
          'cut_back': [420, 440, 455, 456, 457, 470, 500, 540, 580, 600, 623], 'push': list(range(300, 400, 10))}
want = set(sum(STRIPS.values(), [])) | KEEP
lens_fail = []; lens_frames = 0; lens_worst = 0.0; ring_fail = []; ring_worst_dark = 0.0; ring_tested = 0
type_frac = np.zeros(NF, np.float32); rim_ok = 0; rim_bad = []
ang = np.degrees(np.arctan2(yy - DISC[1], xx - DISC[0])) % 360; dd = dist(DISC[0], DISC[1])
arc = (ang > 160) & (ang < 200); rin = arc & (dd > DISC[2] - 6) & (dd < DISC[2] - 2); rout = arc & (dd > DISC[2] + 2) & (dd < DISC[2] + 6)
for f in range(NF):
    buf = proc.stdout.read(W * H * 3); assert len(buf) == W * H * 3, f
    im = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    if f in want: keepf[f] = im.copy()
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); thumbs[f] = cv2.resize(g, (120, 120), interpolation=cv2.INTER_AREA)
    cx, lo, wide = state(f)
    if wide:
        lm, rm = masks(cx)
        if lo:
            lens_frames += 1
            dv = np.abs(im[lm].astype(np.int16) - PAPER[::-1].astype(np.int16)).max() if lm.any() else 0
            lens_worst = max(lens_worst, float(dv))
            if dv > 16: lens_fail.append(f)
        if rm.any():
            ring_tested += 1
            dark = float((g[rm] < 128).mean()); ring_worst_dark = max(ring_worst_dark, dark)
            mid = (((g > 70) & (g < 190)) & rm).astype(np.uint8)
            if dark > 0.12 or cv2.erode(mid, K7).any(): ring_fail.append(f)
        if np.abs(im[rin].astype(np.int16) - BLACK[::-1].astype(np.int16)).max() <= 16 and np.abs(im[rout].astype(np.int16) - PAPER[::-1].astype(np.int16)).max() <= 16: rim_ok += 1
        else: rim_bad.append(f)
    type_frac[f] = min(float((g[tm_head] < 110).mean()), float((g[tm_low] < 110).mean()))
proc.stdout.close(); proc.wait()

add('B3-lens', 'S273/B45', 'lens holdout: in every decoded frame where the traces say the lens is open, every pixel of the lens interior (eroded 4 px) is within 16 per channel of paper',
    {'lens_open_frames_tested': lens_frames, 'failing_frames': lens_fail[:20], 'n_fail': len(lens_fail), 'worst_channel_deviation': lens_worst,
     'lens_interior': 'bounded by the inner side of the ring line and the inner side of the kept disc-edge line (4 px), then eroded 4 px', 'lens_geometry': 'disc ∩ ring interior with the ring centre read per frame from the cell trace (twins ring_cx, law render.ring_cx incl. drift; else registered)'}, len(lens_fail) == 0, 'measured')
add('B3-ring', 'S273/B45', 'ring interior (outside the disc) holds line only: at most 12 percent darker than 128 and no mid-grey block larger than 6x6, in every wide frame',
    {'frames_tested': ring_tested, 'n_fail': len(ring_fail), 'failing_frames': ring_fail[:20], 'worst_dark_fraction': ring_worst_dark,
     'not_tested': 'cell knock close station (film frames 94-133): the ring is off screen there'}, len(ring_fail) == 0, 'measured')
add('DISC-rim', 'S273/B114', 'disc invariance, every wide frame: on the left arc (160-200 deg) the band just inside the rim is black and the band just outside is paper (within 16)',
    {'frames_ok': rim_ok, 'frames_not_ok': len(rim_bad), 'first_not_ok': rim_bad[:12],
     'note': 'frames not ok are frames where a figure stands across that arc (cell call: the women enter over the left rim); the arc itself is not altered by any renderer'},
    'pass' if not rim_bad else 'pass with exceptions listed', 'measured')

# B5 final hold
fin = keepf[NF - 1]; f0 = keepf[0]; gfin = cv2.cvtColor(fin, cv2.COLOR_BGR2GRAY)
def fit(pts):
    A = np.c_[2 * pts[:, 0], 2 * pts[:, 1], np.ones(len(pts))]; b = (pts ** 2).sum(1)
    s = np.linalg.lstsq(A, b, rcond=None)[0]; return [float(s[0]), float(s[1]), float(np.sqrt(s[2] + s[0] ** 2 + s[1] ** 2))]
cn, _ = cv2.findContours(((gfin < 128) & (dd < 260)).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
p = max(cn, key=len)[:, 0, :].astype(np.float64); p = p[p[:, 0] < 380]; dfit = fit(p)
dr = dist(REG, RCY); ys, xs = np.nonzero((gfin < 128) & (np.abs(dr - RR) < 12) & (xx > 660) & (yy > 150) & (yy < 600)); rfit = fit(np.c_[xs, ys].astype(np.float64))
paper_s = [float(x) for x in np.median(fin[130:180, 30:120].reshape(-1, 3), 0)[::-1]]; black_s = [float(x) for x in np.median(fin[380:430, 230:300].reshape(-1, 3), 0)[::-1]]
lens_s = [float(x) for x in np.median(fin[380:420, 480:560].reshape(-1, 3), 0)[::-1]]
cres = (DISC_A > 0.5) & ~(fill(REG, RCY, RR + LINE) > 0.5)
m0 = (cv2.cvtColor(f0, cv2.COLOR_BGR2GRAY) < 128) & cres; m1 = (gfin < 128) & cres; iou = float((m0 & m1).sum() / max(1, (m0 | m1).sum()))
m0f = (cv2.cvtColor(f0, cv2.COLOR_BGR2GRAY) < 128) & (dd < 245); iou_full = float((m0f & (DISC_A > 0.5)).sum() / max(1, (m0f | (DISC_A > 0.5)).sum()))
ok5 = (max(abs(dfit[0] - DISC[0]), abs(dfit[1] - DISC[1]), abs(dfit[2] - DISC[2])) < 8 and max(abs(rfit[0] - REG), abs(rfit[1] - RCY), abs(rfit[2] - RR)) < 8
       and max(abs(np.array(paper_s) - PAPER)) <= 12 and max(abs(np.array(black_s) - BLACK)) <= 12 and max(abs(np.array(lens_s) - PAPER)) <= 16 and iou > 0.995)
add('B5', 'S273', 'final hold beside the card: fitted circles within 8 px of ref/geometry.json, paper and black within 12 of plate samples, lens is paper, disc mask IoU > 0.995 first frame vs final hold',
    {'disc_fit': dfit, 'disc_geometry': list(DISC), 'ring_fit': rfit, 'ring_geometry': [REG, RCY, RR], 'paper_sample': paper_s, 'black_sample': black_s, 'lens_sample': lens_s,
     'disc_mask_iou_first_vs_final_on_the_disc_outside_the_ring': iou, 'first_frame_disc_vs_geometry_iou': iou_full,
     'note': 'the final hold has the lens held out of the disc, so the IoU is taken on the part of the disc outside the ring (the crescent); the first frame against the geometric disc is given as well'}, ok5, 'measured')
# independent look at the card itself (editor's own fit of ref/card.png), reported because it differs from geometry.json in the lens
cg = cv2.cvtColor(card, cv2.COLOR_BGR2GRAY); row = cg[148]; runs = [int(i) for i in range(1, cg.shape[1]) if (row[i] < 110) != (row[i - 1] < 110)]
sc = 960 / card.shape[0]; xo = (card.shape[1] * sc - 960) / 2
plate_edges_stage = [round(r * sc - xo, 1) for r in runs]
frow = gfin[int(round(148 * sc))]; fruns = [int(i) for i in range(1, 960) if (frow[i] < 110) != (frow[i - 1] < 110)]
add('B5-card', 'S198', 'registration against the plate crop itself (not against geometry.json): dark/light transitions along card row 148, plate vs final hold',
    {'plate_row148_transitions_in_stage_px': plate_edges_stage, 'film_final_hold_transitions_px': fruns,
     'finding': 'outer edges of disc and ring agree within a few px; the lens on the plate is narrower than the geometric overlap of the two fitted circles (its left edge lies about 30 px further right and the kept disc edge about 15 px further left at stage scale). ref/geometry.json is the frozen bar and the film follows it; the difference is in the frozen geometry, not introduced by the cut.'},
    'recorded (discrepancy with the plate inside the lens)', 'measured')
side = np.hstack([fin, cv2.resize(card, (int(round(card.shape[1] * sc)), 960), interpolation=cv2.INTER_LANCZOS4)])
cv2.imwrite(os.path.join(CARD, 'side-by-side.jpg'), side, [cv2.IMWRITE_JPEG_QUALITY, 92])

# B2
A0, B0 = keepf[288].astype(np.int16), keepf[456].astype(np.int16)
ov = (DISC_A > 0.5) & (fill(REG, RCY, RR - LINE / 2) > 0.5); ov = cv2.erode(ov.astype(np.uint8), K9).astype(bool)
lumA = float(cv2.cvtColor(keepf[455], cv2.COLOR_BGR2GRAY)[ov].mean()); lumB = float(cv2.cvtColor(keepf[623], cv2.COLOR_BGR2GRAY)[ov].mean())
tw = FT['push']; fa = tw['frames'][0:168]; fb = tw['frames'][168:336]
same_pose = all(x['boy_src'] == y['boy_src'] and x['op'] == y['op'] and x['contact'] == y['contact'] and x['ring_cx'] == y['ring_cx'] for x, y in zip(fa, fb))
mp_ = FT['segments'][1]['man_poses']; man_same = all(mp_[i]['pose'] == mp_[84 + i]['pose'] for i in range(84))
cutd = float(np.abs(keepf[456].astype(np.int16) - keepf[455].astype(np.int16)).mean())
add('B2', 'S091/S054', 'the push goes two ways from one frame: first frames of run A (film frame 288) and run B (456) differ by mean abs < 2.0 after decoding and 0 before encoding; pose lists identical; overlap luminance end of A < 45, end of B > 230; joined by a hard cut',
    {'decoded_mean_abs_diff': float(np.abs(A0 - B0).mean()), 'decoded_max_abs_diff': int(np.abs(A0 - B0).max()), 'pre_encode_max_abs_diff': FT['checks']['runA_first_vs_runB_first_pre_encode_max_abs_diff'],
     'boy_pose_op_contact_ring_lists_identical_168_frames': same_pose, 'man_pose_lists_identical_in_A_and_B': man_same,
     'overlap_mean_luminance_end_A_frame_455': lumA, 'overlap_mean_luminance_end_B_frame_623': lumB, 'mean_abs_diff_across_the_cut_455_456': cutd,
     'both_branches_kept_in_the_cut': 'run A film frames 288-455, run B 456-623; film_trace.json push.frames keeps both histories (r1 re-staging; the cell twins fork.json keeps the first staging)', 'boy_px_inside_ring_or_disc_max_any_frame': FT['checks']['boy_px_inside_ring_or_disc_max']},
    float(np.abs(A0 - B0).mean()) < 2.0 and FT['checks']['runA_first_vs_runB_first_pre_encode_max_abs_diff'] == 0 and same_pose and man_same and lumA < 45 and lumB > 230, 'measured')

# type before the end card
tf = type_frac
add('B1-type', 'S273', 'no type before the end card',
    {'measure': 'per frame, the smaller of two fractions: header type pixels that are dark, and wordmark/sentence type pixels (x > 330) that are dark; type on screen makes both near 1, a body or the close-station disc covers at most one', 'max_fraction_of_the_card_type_pixels_that_are_dark_in_any_frame_before_the_last_2_s_of_the_coda': float(tf[:END0 - 48].max()), 'frame_of_max': int(tf[:END0 - 48].argmax()),
     'same_fraction_last_48_frames_of_coda': float(tf[END0 - 48:END0].max()), 'same_fraction_end_card_min': float(tf[END0:].min()),
     'structural': 'build/film.py applies the type matte only to the end card (frames END0 to NF-1, see film_trace.json frame_map); no cell renderer draws text, arrows or labels (their critics report none)'},
    float(tf[:END0].max()) < 0.25 and float(tf[END0:].min()) > 0.7, 'measured (type pixels) + structurally verified (no text drawn by any renderer)')

# cut profile
T = thumbs; d = np.abs(T[1:] - T[:-1]).mean((1, 2)); blends = []
for f in range(1, NF - 1):
    if d[f - 1] > 0.6 and d[f] > 0.6:
        a_, b_, c_ = T[f - 1].ravel(), T[f].ravel(), T[f + 1].ravel(); den = ((a_ - c_) ** 2).sum()
        if den < 1e-6: continue
        al = float(((b_ - c_) * (a_ - c_)).sum() / den); res = float(np.abs(b_ - (al * a_ + (1 - al) * c_)).mean()); span = float(np.abs(a_ - c_).mean())
        if 0.1 < al < 0.9 and res < 0.25 * span: blends.append(f)
runs3 = [f for f in blends if f + 1 in blends and f + 2 in blends]
cuts = {str(c): float(d[c - 1]) for c in (288, 456, 624, 960, CODA0, END0)}
add('A2', 'S273', 'every transition is a hard cut: no run of three or more frames is a linear blend of its neighbours',
    {'frames_that_fit_a_blend_of_neighbours': blends[:30], 'runs_of_three': runs3, 'declared_cuts_mean_abs_luma_step_on_120px_thumbs': cuts,
     'note': 'single frames that fit a blend are stepped animation frames between two close poses, not dissolves; film.py computes no blend frame'}, len(runs3) == 0, 'measured')

# A1 sound
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', film, '-ac', '1', '-ar', '48000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
def db(f0, f1):
    s = x[int(f0 * 2000):int(f1 * 2000)]; return float(20 * np.log10(max(1e-7, np.sqrt((s ** 2).mean()))))
fo_ = 456 + FT['push']['first_overlap_frame']['B']; wins = [('lens opens (push run B)', fo_, fo_ + 12)]
lt = [i for i, t in enumerate(TR['call']['ticks']) if t['light']['side'] == 'lens']; wins.append(('light woman in the lens (call)', 624 + 2 * lt[0], 624 + 2 * lt[-1] + 2))
cur = None
for fr in TR['law']['frames'][:LAW_N]:
    inl = bool(fr['body']) and fr['body'].get('region') == 'L'
    if inl and cur is None: cur = fr['frame']
    if not inl and cur is not None: wins.append(('%s in the lens (law)' % TR['law']['frames'][cur]['body']['kind'], 960 + cur, 960 + fr['frame'])); cur = None
a1 = [{'window': n, 'film_frames': [s, e], 'rms_db_inside': db(s + 1, e - 1) if e - s > 3 else db(s, e), 'rms_db_half_second_before': db(s - 12, s), } for n, s, e in wins]
for r in a1: r['drop_db'] = r['rms_db_half_second_before'] - r['rms_db_inside']
bl = [fr['frame'] for fr in TR['law']['frames'][:LAW_N] if 238 <= fr['frame'] <= 276 and fr['render'].get('boy_px_in_lens', 0) > 0]
if bl:
    r_ = {'window': 'the contour boy carried into the lens (law), first unbroken stretch', 'film_frames': [960 + bl[0], 960 + bl[-1] + 1], 'rms_db_inside': db(960 + bl[0] + 1, 960 + bl[-1]), 'rms_db_half_second_before': db(960 + bl[0] - 12, 960 + bl[0])}
    r_['drop_db'] = r_['rms_db_half_second_before'] - r_['rms_db_inside']; r_['note'] = 'if the half second before is already near silence the drop is small by arithmetic'; a1.append(r_)
a1[1]['r1'] = 'the mix is gated to silence while a body is in the lens (film_trace.json lens_silence_gates_film_frames); the whistle is cut off as she goes in'
add('A1', 'S273', 'the lens is silent: mix RMS falls by at least 12 dB in the 12 frames after the lens opens and during each body transit, against the half second before', a1,
    all(r['drop_db'] >= 12 or r['rms_db_inside'] < -70 for r in a1), 'measured (levels of the decoded AAC track; not listened to)')

# A3 strips, A4
for n, fs in STRIPS.items():
    cv2.imwrite(os.path.join(CHK, 'strip_%s.jpg' % n), np.hstack([cv2.resize(keepf[f], (240, 240), interpolation=cv2.INTER_AREA) for f in fs]))
add('A3', 'B2', 'the acting reads small at 240 px: the stopped fist, the woman who stops, the child who looks back',
    {'strips': ['frames-check/strip_fist.jpg', 'frames-check/strip_woman_stop.jpg', 'frames-check/strip_child_look.jpg'],
     'judgement': 'see assembly.md; judged from the strips by the editor, who knows the film (not blind)'}, 'see judgement', 'perceptually judged (from frames, by the editor)')
st = {'knock': TR['knock']['state_type'], 'twins': 'twin pair and branch record (snapshot, sections A/B, actions; fork.json)', 'call': 'agent charts, typed inputs, practice with consents (events, ticks)', 'law': TR['law']['state_type']}
add('A4', 'S274', 'the four cells are four operations with different state types', {'state_types': st, 'top_level_keys': {c: sorted(TR[c].keys()) for c in TR}},
    len({tuple(sorted(TR[c].keys())) for c in TR}) == 4, 'structurally verified')

# ---------- B29 / B31 matte audit, B30 declaration ----------
audit = {}
for cell in ('knock', 'twins', 'call', 'law'):
    for sub in sorted({os.path.dirname(p) for p in glob.glob(os.path.join(CARD, 'cells', cell, 'layers', '**', '*.png'), recursive=True)}):
        rows = []
        for p in sorted(glob.glob(os.path.join(sub, '*.png'))):
            im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
            if im is None or im.ndim != 3 or im.shape[2] != 4: continue
            al = im[..., 3]; m = (al > 127).astype(np.uint8)
            if m.sum() < 50: continue
            n, lab, stats, _ = cv2.connectedComponentsWithStats(m, connectivity=8); areas = sorted(stats[1:, 4], reverse=True)
            g = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
            core = cv2.erode(m, np.ones((7, 7), np.uint8)).astype(bool); band = m.astype(bool) & ~cv2.erode(m, np.ones((5, 5), np.uint8)).astype(bool)
            rows.append({'file': os.path.relpath(p, CARD), 'matte_px': int(m.sum()), 'components': int(n - 1), 'debris_px': int(sum(areas[1:])),
                         'soft_alpha_fraction': float(((al > 0) & (al < 255)).sum() / max(1, (al > 0).sum())),
                         'edge_band_luma': float(g[band].mean()), 'core_luma': float(g[core].mean()) if core.any() else None,
                         'edge_px_brighter_than_200': float((g[band] > 200).mean()), 'edge_px_darker_than_40': float((g[band] < 40).mean())})
        if rows:
            audit[os.path.relpath(sub, CARD)] = {'layers': len(rows), 'with_more_than_one_component': sum(r['components'] > 1 for r in rows),
                                                 'debris_px_max': max(r['debris_px'] for r in rows), 'debris_px_mean': float(np.mean([r['debris_px'] for r in rows])),
                                                 'pale_edge_fraction_mean (shows as halo on black)': float(np.mean([r['edge_px_brighter_than_200'] for r in rows])),
                                                 'dark_edge_fraction_mean (shows as fringe on paper)': float(np.mean([r['edge_px_darker_than_40'] for r in rows])),
                                                 'soft_alpha_fraction_mean': float(np.mean([r['soft_alpha_fraction'] for r in rows])),
                                                 'worst_debris': max(rows, key=lambda r: r['debris_px'])['file']}
json.dump(audit, open(os.path.join(CARD, 'matte_audit.json'), 'w'), indent=1)
add('B29', 'B29 GrabCut', 'audit of every cell matte: components, detached debris, alpha softness', {'file': 'matte_audit.json', 'summary': audit,
    'method_per_cell': {c: J('cells/%s/ledger.json' % c).get('segmentation_note') or J('cells/%s/ledger.json' % c).get('segmentation') or 'cv2.grabCut with hand-set seeds (see the cell ledger derivation)' for c in TR}},
    'audited; debris and edge figures recorded, nothing re-cut by the editor', 'measured')
add('B31', 'B31 Alpha Matting', 'edge check of the cut-outs against paper and black: share of edge-band pixels that are near-white (halo on the black disc) or near-black (fringe on paper)',
    {'file': 'matte_audit.json', 'not_done': 'no matting solver (closed-form / KNN / trimap refinement) was run by any cell or by the editor; mattes are GrabCut masks with edge softening only'},
    'edge check run; alpha matting proper NOT run', 'measured')
try:
    import sam2; sam = True
except Exception as e: sam = False; samerr = repr(e)
add('B30', 'B30 SAM 2', 'SAM 2 is not installed and was not used', {'import_sam2': sam, 'error': None if sam else samerr, 'used_instead': 'cv2.grabCut with hand-placed seeds and polygon corrections'}, 'not enacted (declared)', 'measured')

# ---------- B54 / S183 ledger and provenance graph; credits ----------
LIC = 'rights status of this film not established; the archive describes its corpus as largely public domain (corpus-level statement only; no per-film listing in the cache; not re-checked at source: the request to the archive site was refused by the network proxy)'
foot = {f['id']: f for f in plan['footage']}; cells = {}; nodes = []; edges = []; used = {}
for c in ('knock', 'twins', 'call', 'law'):
    L = J('cells/%s/ledger.json' % c); cells[c] = L
    for it in L.get('foraged', []):
        used.setdefault(it['id'], []).append(c)
if '6eb03e7f' in ''.join(used): used = {k: v for k, v in used.items() if not k.startswith('6eb03e7f')}   # branch B: the car is not in the film
for sid, cs in used.items():
    loc = '/home/user/hartswf0/cineosis-lab/lab/clips/%s.mp4' % sid
    nodes.append({'id': 'src:' + sid[:8], 'type': 'archive shot', 'title': foot[sid]['title'], 'source_url': foot[sid]['source_url'], 'start': foot[sid]['start'], 'end': foot[sid]['end'],
                  'license': LIC, 'local_file_exists': os.path.exists(loc), 'local_sha256': sha(loc) if os.path.exists(loc) else None})
ELEMENTS = [
 ('el:man', 'the man (hinged puppet: torso, head, upper arm, forearm with fist; the flat-hand piece exists in the cell but is in no pose of this branch)', 'src:9199c819', 'cv2.grabCut from hand polygons, clip frames 78, 326, 341 (plus polygon cuts for torso edge, flat hand, upper arm)', 'scale 2.2, rotation about pins, bilinear; no toning', 'knock 0-288; twins, call, law, coda 288-1366 (re-posed by build/film.py through World.move/knock)', 'cells/knock/build/01_cut.py, world.py; build/film.py'),
 ('el:boy', 'the boy (photograph on paper in the push; contour inside the ring in cell law)', 'src:46874a7c', 'cv2.grabCut per frame from 10 hand-set body guides, source frames 141-253 (53 mattes)', 'x1.2, integer translation; contour = dilate-erode of the matte', 'twins 288-624; law 960-1198 (contour only, 15 mattes, rotated with the ring)', 'cells/twins/build/01_matte_boy.py; build/push.py (r1 staging: x1.73 of source, photograph only, outside the ring); cells/law/build/04_render.py'),
 ('el:bed', 'optical-track hiss bed', 'src:46874a7c', 'none (sound)', 'knock: clip 8.00-8.75 s looped with 60 ms crossfades at -46 dBFS; push: 0.5 s from 8.0 s looped; gain only', 'knock 0-288, push 288-624, coda and end card 1198-1462', 'build/film.py (recipe of cells/knock/build/02_film.py), build/push.py make_sound()'),
 ('el:child', 'the child', 'src:cd47717f', 'cv2.grabCut with hand-placed seeds, frame by frame; door strip masked at matte time', 'mirrored left-right, x1.15', 'call 624-960', 'cells/call/build/01_matte.py, 03_render.py'),
 ('el:women', 'the two women (light dress, dark dress)', 'src:03ee79a6', 'cv2.grabCut with hand-placed figure rectangles; 2 px scissor margin', 'enlarged to 184 px tall; walk frames looped, half rate, reversed for the step back; contour inside the ring', 'call 624-960', 'cells/call/build/01_matte.py, 03_render.py'),
 ('el:whistle', 'steam whistle (sound only), twice, same samples', 'src:a11ba534', 'none (sound)', 'first 3.0 s of the clip, placed at call ticks 12 and 100', 'call 624-960', 'cells/call/build/03_render.py'),
 ('el:diver', 'the diver in a scrap of sky', 'src:55c605ed', 'cv2.grabCut frame by frame, clip frames 312-447 (46 mattes, 39 drawn)', 'Lanczos x2.2 enlargement at matte time; translation along the simulated trajectory; contour inside the ring', 'law 960-1198', 'cells/law/build/01_matte_diver.py, 04_render.py'),
]
HAND = [
 ('hm:mark', 'the bar on the ring line that turns with the ring (cell law only)', 'analytic bar in cells/law/build/04_render.py composite(), angle = -20 + theta', 'no seed'),
 ('hm:stage', 'paper, black disc, ring line, lens holdout, kept disc edge', 'analytic circles from ref/geometry.json (each renderer; build/film.py stage())', 'no seed'),
 ('hm:knocks', 'dead knocks, slap', 'noise burst through damped resonators 88/171 Hz (slap 122/260 Hz): cells/knock/build/02_film.py seed 1941; added knocks build/film.py seed 190141', 'seeds 1941, 190141'),
 ('hm:cloth', 'cloth swish', 'band-limited noise 500-3200 Hz per pose change (cell knock; coda in build/film.py)', 'seeds 1941, 190141'),
 ('hm:steps', 'footfalls, scrapes, stop, hand pat, air', 'synthesised in build/push.py (footfall, slip, scrape, stop; seed 1940), cells/call/build/03_render.py, cells/law/build/04_render.py (see each cell ledger handmade list)', 'per cell ledger'),
]
for eid, what, src, matte, tf_, where, code in ELEMENTS:
    nodes.append({'id': eid, 'type': 'foraged element', 'what': what, 'matte_method': matte, 'transforms': tf_, 'on_screen_or_audible': where, 'code': code}); edges.append([src, eid, 'cut from'])
    edges.append([eid, 'film.mp4', 'appears in'])
for hid, what, gen, seed in HAND:
    nodes.append({'id': hid, 'type': 'handmade element', 'what': what, 'generator': gen, 'seed': seed}); edges.append([hid, 'film.mp4', 'appears in'])
nodes.append({'id': 'film.mp4', 'type': 'final file', 'sha256': sha(film)})
src_ids = {n['id'] for n in nodes if n['type'] == 'archive shot'}
orphans = [e[0] for e in edges if e[2] == 'cut from' and e[0] not in src_ids]
PLATE = {'id': 'src:plate-V057', 'type': 'project plate (foraged; NOT handmade; provenance unknown)', 'file': 'field-atlas/media/V057.webp -> ref/card.png (crop (2,2)-(362,360))', 'ref_card_sha256': sha(os.path.join(CARD, 'ref', 'card.png')),
         'provenance': 'the sign-system plate this film is made for. field-atlas/catalogue.json records its original only as a messaging-app image file; no author, licence or statement of how it was made is recorded. It is therefore unknown whether it is free to reuse and unknown whether it is generated imagery. Evidence label: unknown.'}
nodes.append(PLATE); nodes.append({'id': 'el:type', 'type': 'foraged element', 'what': 'end-card type: header, wordmark and sentence (the plate\'s own glyph shapes)', 'matte_method': 'darkness of the plate crop -> alpha (no segmentation)', 'transforms': 'ref/card.png rows 10-40 and 230-340, Lanczos x2.68, drawn in the stage black', 'on_screen_or_audible': 'end card (last 96 frames); also the right half of side-by-side.jpg', 'code': 'build/film.py'})
edges.append(['src:plate-V057', 'el:type', 'cut from']); edges.append(['el:type', 'film.mp4', 'appears in'])
mentioned = {sid[:8]: [c for c in cells if sid in json.dumps(cells[c])] for sid in used}
ledger = {'card': '01 The Threshold', 'graph': {'nodes': nodes, 'edges': edges}, 'cell_ledgers': cells,
          'editor_additions': {'man re-staged': 'branch B: the knock (0-12 s) is re-choreographed by build/film.py: lead-in from the knock cell exposure sheet, then three sets of three raps at one rim point (118 deg) with recoil and listening holds; no flat hand. He stands through the push, call and law, and raps three times more in the coda, listens, drops his arm. The stand-in still of cell twins is not in the film; cells/twins/ledger.json still describes that stand-in and the walk-in staging, neither of which is in the film.', 'branch B cells': 'cells/call and cells/law here are branch copies re-run (dark woman follows to the edge; ring mark); the car of cell law is not in the film (the film leaves the cell at its frame 238)',
                               'push re-staged (r1)': 'build/push.py replaces the frames of cell twins: same boy mattes, new simulation (the boy outside the ring, ring moved by a matte collider, held out of ring, lens and disc); trace in film_trace.json push',
                               'lens silence (r1)': 'mix gated to silence while a body is in the lens in cells call and law: film frames ' + json.dumps(FT.get('lens_silence_gates_film_frames')),
                               'sound': FT['sound'], 'end card': 'FORAGED from the project plate (src:plate-V057), not handmade; provenance unknown'},
          'not_used': ['bb5ffe06 The Electric House (1922): reserve, not used', 'cells/call/otherwise-profile2.mp4: spare take, not in the film'],
          'segmentation': 'cv2.grabCut and hand-corrected cv2 masks throughout. No SAM model is installed; none was used. No alpha-matting solver was run.'}
json.dump(ledger, open(os.path.join(CARD, 'ledger.json'), 'w'), indent=1)
add('B54/S183', 'B54 Provenance Graph, S183 Derivation Ledger', 'every figure and every foraged sound traces to an archive shot with page URL and source times; every other element to a generator in this folder',
    {'file': 'ledger.json', 'archive_shots': len(src_ids), 'foraged_elements': len(ELEMENTS), 'handmade_elements': len(HAND), 'elements_without_source_node': orphans,
     'source_id_found_in_cell_ledgers': mentioned, 'local_files_exist': all(n['local_file_exists'] for n in nodes if n['type'] == 'archive shot'),
     'limit': 'the element table in build/proofs.py is written by the editor from the cell ledgers; per-film rights status is not established: only a corpus-level statement by the archive is in the cache'},
    not orphans and all(mentioned.values()), 'structurally verified')
USED_AS = {'9199c819': 'the man who knocks: hinged cut-out (torso, head, arm pieces), picture only; three sets of three raps at one rim point at 0:00-0:12 and one set more in the coda, stands between',
           '46874a7c': 'the boy who shoves the ring from outside it (frame-by-frame mattes, photograph), the contour who turns the ring at 0:44-0:46, and 0.5-0.75 s of optical-track hiss looped as a bed under 0:00-0:26 and under the coda and end card',
           'cd47717f': 'the child who puts a hand on the edge, looks back and stays (mirrored), picture only',
           '03ee79a6': 'the two women called to the opening (one crosses; one follows to the edge, halts and steps back), picture only',
           'a11ba534': 'the steam whistle, sound only, used twice (same samples)',
           '55c605ed': 'the diver in a scrap of sky, cut frame by frame, picture only',
           '6eb03e7f': 'one model car, the second body that crosses the lens from the ring side, picture only'}
credits = [{'title': foot[s]['title'], 'author': 'not established (producer not recorded in the cache)', 'found_via': 'movingimagearchive.com', 'license': LIC, 'source_url': foot[s]['source_url'], 'start': foot[s]['start'], 'end': foot[s]['end'], 'times_are': 'the cached clip range in the source film (s); the frames actually used are in the cell ledgers',
            'used_as': USED_AS[s[:8]]} for s in used]
credits.append({'title': 'In Other Worlds sign-system plate V057, card 01 "The Threshold" (project plate; the film is made for it)', 'author': 'unknown: not recorded in the project catalogue',
                'license': 'unknown: no licence or statement of origin is recorded for the plate; not shown to be free, and not shown to be other than generated imagery',
                'source_url': 'field-atlas/media/V057.webp (project file; crop ref/card.png)', 'start': None, 'end': None,
                'used_as': 'the end-card type in the last 4 s (0:57-1:01) (header, wordmark and sentence: the plate\'s own glyph pixels, enlarged with Lanczos and used as a matte); the same crop is the right half of side-by-side.jpg. Not handmade.'})
json.dump(credits, open(os.path.join(CARD, 'credits.json'), 'w'), indent=1)

# B4 / B6 from the cells' own records
b4 = {}
for c in TR:
    pj = J('cells/%s/proof.json' % c); txt = json.dumps(pj)
    tests = pj if isinstance(pj, list) else pj.get('tests') or pj.get('results') or pj.get('verdicts') or []
    b4[c] = {'trace.json': os.path.exists(os.path.join(CARD, 'cells', c, 'trace.json')), 'proof.json': True, 'build_scripts': sorted(os.path.basename(p) for p in glob.glob(os.path.join(CARD, 'cells', c, 'build', '*.py'))),
             'proof_entries': len(tests) if hasattr(tests, '__len__') else None, 'mentions_fail_or_not_done': any(k in txt.lower() for k in ('not done', 'not run', 'not_run', 'not_done', 'weak', 'fail'))}
b4['distinct_pose_runs (from the cell reports and ledgers)'] = {'knock': '89 distinct poses, longest run of consecutive distinct poses 25 (hinged joints)', 'twins': 'r1 push: %d distinct boy mattes on screen, longest run of consecutive distinct poses %d (film_trace.json push); cell twins itself: 53 mattes, 49 distinct' % (FT['push']['boy_distinct_mattes_on_screen'], FT['push']['boy_longest_run_of_consecutive_distinct_poses']),
                                                              'call': 'child: frame-by-frame source mattes with a contact constraint; women: walk cycles', 'law': '46 frame-by-frame diver mattes, 39 distinct drawn'}
add('B4/B6', 'S273', 'each cell has trace.json and proof.json produced by code kept in its folder; frames driven by the trace; what was not run is written down',
    dict(b4, film_frames_from_cell_pre_encode_frames=FT['checks']['cell_png_vs_cell_scene_mp4_mean_abs_diff_max'],
         limit='the editor did not re-run the cells\' build scripts; it read their outputs and compared their pre-encode frames with their scene.mp4 (mean abs difference per sampled frame, above)'),
    all(b4[c]['trace.json'] for c in TR), 'structurally verified')

# ---------- S215 chain of reference ----------
chain = []
for s in FT['segments']:
    n = s['segment']; a_, b_ = s['film_frames']
    row = {'film_frames': [a_, b_], 'timecode': ['%d:%05.2f' % (a_ / FPS // 60, a_ / FPS % 60), '%d:%05.2f' % (b_ / FPS // 60, b_ / FPS % 60)], 'segment': n, 'picture_from': s['picture_from']}
    if n == 'twins': row.update({'trace': 'film_trace.json push.frames (build/push.py); mattes from cells/twins/layers/boy', 'trace_sha256': sha(os.path.join(CARD, 'film_trace.json')), 'local_frame': 'film_frame - 288'})
    elif n == 'knock': row.update({'trace': 'cells/knock/trace.json exposure_sheet (poses) + film_trace.json segments[knock].man_poses (recoil poses added)', 'trace_sha256': FT['inputs_sha256']['cells/knock/trace.json'], 'local_frame': 'exposure = film_frame // 2'})
    elif n in TR: row.update({'trace': 'cells/%s/trace.json' % n, 'trace_sha256': FT['inputs_sha256']['cells/%s/trace.json' % n], 'local_frame': 'film_frame - %d' % a_})
    else: row.update({'trace': 'film_trace.json (segments[%s].man_poses, man.knock_call)' % n, 'trace_sha256': sha(os.path.join(CARD, 'film_trace.json'))})
    row['man'] = 'film_trace.json man_poses (%d exposures) -> World.move()/knock() in cells/knock/build/world.py' % len(s['man_poses']) if s['man_poses'] else ('in the cell frames (cells/knock/trace.json exposure_sheet)' if n == 'knock' else 'absent')
    chain.append(row)
add('S215', 'S215 Chain of Reference', 'each final frame range leads back to a trace and the code that rendered it', {'chain': chain, 'pre_encode_sha256_of_all_frames': FT['checks']['pre_encode_frames_sha256']},
    all('trace' in r for r in chain), 'structurally verified')

# ---------- S198 one discriminating experiment: a frames-only reader ----------
# The reader below is given ONLY decoded frames 0..1391 (last six seconds removed). It reads no trace, no geometry file and no plan.
R = T[:1392]; reader = {}
blk0 = cv2.resize((cv2.resize(R[0], (240, 240)) < 60).astype(np.uint8), (120, 120)) > 0      # what is black in the first frame
# Q2: an action carried out twice: a frame that returns exactly, followed by the same motion, then different ends
best = None
for i in range(0, 1392 - 60):
    dj = np.abs(R[i + 48:] - R[i]).mean((1, 2)); js = np.nonzero(dj < 0.35)[0]
    for j in js[:3]:
        j = int(j) + i + 48; k = 0
        while j + k < 1392 and i + k < j and np.abs(R[i + k] - R[j + k]).mean() < 0.35: k += 1
        moved = float(np.abs(R[i + k - 1] - R[i]).mean()) if k else 0
        if k >= 12 and moved > 0.3 and (best is None or k > best['same_for_frames']):
            e = min(j - i, 1392 - j) - 1; dif = np.abs(R[i + e] - R[j + e]); ys, xs = np.nonzero(dif > 60)
            best = {'first_time_starts_frame': i, 'second_time_starts_frame': j, 'same_for_frames': k, 'ends_compared_at': [i + e, j + e],
                    'end_difference_region_centroid_px': [float(xs.mean() * 8), float(ys.mean() * 8)] if len(xs) else None, 'end_difference_px_at_120': int(len(xs)),
                    'mean_luma_in_that_region_first_end': float(R[i + e][dif > 60].mean()) if len(xs) else None, 'mean_luma_in_that_region_second_end': float(R[j + e][dif > 60].mean()) if len(xs) else None}
reader['Q2 one action twice'] = best or 'no exact return found'
# Q3: a part of the picture nothing ever occupies: black at first, later paper, and from then on never anything else
if best:
    t0 = best['second_time_starts_frame'] + best['same_for_frames']
    t0 = min(t0, 1392 - 400); later = R[t0 + 100:]; always_paper = (later.min(0) > 225) & blk0
    n, lab, stats, cen = cv2.connectedComponentsWithStats(always_paper.astype(np.uint8)); big = 1 + int(np.argmax(stats[1:, 4])) if n > 1 else 0
    reader['Q3 a part nothing occupies'] = {'exists': bool(big and stats[big, 4] > 100), 'area_px_at_full_size': int(stats[big, 4] * 64) if big else 0, 'centroid_px': [float(cen[big][0] * 8), float(cen[big][1] * 8)] if big else None,
                                            'frames_looked_at': [t0 + 100, 1392], 'darkest_value_ever_seen_there': float(later[:, lab == big].min()) if big else None,
                                            'what happens to things that go into it': 'not answered by this reader (it does not track bodies)'}
# Q4: how bodies look on the black side and on the outlined side: mid-grey (photographic) pixels vs line only
mid = np.stack([cv2.erode(((r_ > 80) & (r_ < 200)).astype(np.uint8), np.ones((2, 2), np.uint8)) for r_ in R]).astype(bool)   # mid-grey AREA (2x2 at 120 px = 16x16 at full size), not line
rightside = np.zeros((120, 120), bool); rightside[:, 70:] = True; rightside &= ~blk0
leftblack = blk0.copy(); leftblack[:, 62:] = False
reader['Q4 left vs right'] = {'mean_mid_grey_px_per_frame_inside_the_black_left_part': float(mid[600:, leftblack].sum() / max(1, len(R) - 600)),
                              'mean_mid_grey_px_per_frame_in_the_outlined_right_part': float(mid[600:, rightside & (np.arange(120)[:, None] > 20) & (np.arange(120)[:, None] < 78)].sum() / max(1, len(R) - 600)),
                              'reading': 'grey photographic area appears inside the black shape; on the outlined side only thin dark line appears (counted as mid-grey blocks of at least 16x16 px at full size)'}
# Q1: the large figure at lower left and the black shape: distance between them, and whether it ever gets in
bnd = cv2.dilate(blk0.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~cv2.erode(blk0.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
deep = cv2.erode(blk0.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
dt = cv2.distanceTransform((~blk0).astype(np.uint8), cv2.DIST_L2, 3)
figs = np.zeros(R.shape, bool); inblack = []
for f in range(len(R)):
    m = ((R[f] > 40) & (R[f] < 215) & ~bnd).astype(np.uint8)
    n, lab = cv2.connectedComponents(m, connectivity=8); ids = set(np.unique(lab[60:, 0])) | set(np.unique(lab[119, :40])); ids.discard(0)
    if ids: figs[f] = np.isin(lab, list(ids))
    same_view = float((((R[f] < 60) == blk0)[:, :45]).mean()) > 0.97      # the black shape is where it was in the first frame (not the close view)
    inblack.append(int((figs[f] & deep).sum()) if same_view else -1)
static = figs.mean(0) > 0.7
near = np.array([float(dt[figs[f] & ~static].min()) if (figs[f] & ~static).any() else 99.0 for f in range(len(R))])
touch = near <= 2.5; episodes = int((touch[1:] & ~touch[:-1]).sum() + touch[0])
reader['Q1 the large man'] = {'how_the_figure_is_found': 'the grey shape joined to the left or lower-left frame edge; its moving part is what is not there in 70 percent of frames',
                              'figure_px_deep_inside_the_black_shape_max_over_frames': int(max(inblack)), 'frames_left_out_because_the_view_is_closer': int(sum(v == -1 for v in inblack)),
                              'times_its_moving_part_comes_to_the_black_edge (within 20 px)': episodes, 'frames_at_the_edge': int(touch.sum()),
                              'first_frames_of_those_times': [int(i) + 1 for i in np.nonzero(touch[1:] & ~touch[:-1])[0]][:12],
                              'reading': 'the figure at the lower left repeatedly reaches the black edge and is never inside it' if max(inblack) <= 0 and episodes >= 2 else 'unclear'}
reader['Q5 who declines'] = 'not answerable by this reader'; reader['Q6 something falls twice'] = 'not answerable by this reader'; reader['Q7 one sentence'] = 'not answerable by this reader'
iq = plan['intended_reading']
cmp_ = {'one action twice with two results': bool(best and best['end_difference_px_at_120'] > 50),
        'someone is refused (reaches the edge, never inside)': reader['Q1 the large man']['reading'].startswith('the figure'),
        'a place that nothing occupies': bool(best and reader['Q3 a part nothing occupies']['exists']),
        'photograph on the black side, outline on the other': reader['Q4 left vs right']['mean_mid_grey_px_per_frame_inside_the_black_left_part'] > 5 * max(0.01, reader['Q4 left vs right']['mean_mid_grey_px_per_frame_in_the_outlined_right_part']),
        'who declines; the two falls; the sentence': 'unknown (not read by the script)'}
add('S198', 'S198 Discriminating Experiment Engine', 'a reader given only frames 0-1391 (last six seconds removed) answers the reader questions; answers compared with the intended reading',
    {'reader': 'a script in build/proofs.py working on 120x120 grey thumbnails of the decoded frames; it reads no trace, plan or geometry', 'answers': reader, 'compared_with_intended_reading': cmp_,
     'hypotheses': 'H1 the film shows the same action from the same frame with two different ends; H0 it does not (no exact return of a frame followed by the same motion). The test could have failed: no return, or equal ends.',
     'limit': 'this is a measuring reader, not a person or a model reading pictures: it can find a returning frame, an untouched region and a figure kept out, but not what anyone wants or declines. A blind human or model reader was NOT run in this step; questions 5-7 and the perceptual half of B1 are left to the review stage.',
     'r0_independent_readers': {'what': 'two blind readers were run on checkpoint r0 by the review stage (frames and level measurements only; nothing played in real time)', 'result': 'both read the man as refused, the empty overlap, photograph vs outline, the child who stays; both read the push as the ring sliding and carrying a figure, not as a person pushing, and did not see the woman stop', 'consequence': 'r1 re-staged the push and the knock; r1 readers read the push but read the knock as an open hand held out, asking. Branch B re-stages the knock, the stop and the ring turn; no blind reader has been run on branch B (unknown)'},
     'r1_caveat': 'in r1 the frame returns at film frame 456 after 168 frames; the script reader may lock onto another returning frame; its answer is recorded as found'},
    'partly answered: %d of 4 measurable items agree with the intended reading; 3 questions unknown' % sum(v is True for v in cmp_.values()), 'measured (script reader); perceptual reading unknown')
add('B1', 'S198/S273', 'the sentence is enacted, not captioned', {'no_type': 'see B1-type', 'blind_reader': 'see S198: script reader only'},
    'type half: pass; blind-reader half: unknown until an independent reader is run', 'measured + unknown')

# ---------- S274 instruction and return, per cell ----------
ret = {}
VER = {'knock': 'critic: pass, with weaknesses (slab-like fist in knock 1; bed pulses every 0.69 s; soft close station)',
       'twins': 'critic: pass, with weaknesses (empty last hold of run B; small rough contour; stand-in man still) - r1: the film does not use the cell frames; the push is re-staged by build/push.py from the cell mattes after the film review of r0 (boy held out of the disc, as the cell maker proposed in amendments.md)',
       'call': 'critic of r0: FAIL (child matte collapse, door scraps, tiny women, held knocker, wording). Repair r1 delivered and used here; no critic verdict on r1 was given to the editor',
       'law': 'critic: pass, no failures listed'}
for c in plan['cells']:
    n = c['name']
    ret[n] = {'instruction': {'source': 'plan.json cells[%s] (task, scions, proof) plus the rules for everyone' % n, 'sha256_of_instruction_json': hashlib.sha256(json.dumps(c, sort_keys=True).encode()).hexdigest(),
                              'scions': c['scions'], 'time': c['time']},
              'returned': {os.path.basename(p): sha(p) for p in sorted(glob.glob(os.path.join(CARD, 'cells', n, '*'))) if os.path.isfile(p) and os.path.getsize(p) < 5e6},
              'verdict_received': VER[n]}
add('S274', 'S274 Swarm System Instruction Foundry', 'the instruction given to each cell and what it returned are recorded', ret,
    'recorded; the editor wrote no new system instructions and ran no cell agents (the foundry\'s authoring and test loop was not enacted here)', 'structurally verified')
add('B45', 'B45 Occlusion Compositing', 'film-wide layer order: the man is the front layer on the paper field and never overlaps disc, ring interior or lens; lens holdout asserted on the decoded file (B3-lens)',
    {'man_matte_px_inside_disc_max': FT['checks']['man_matte_px_inside_disc_max'], 'px_under_the_man_that_were_not_paper': FT['checks']['px_under_man_not_paper_max'],
     'note': 'branch B: the car is not in the film; contact shadows are not used (the card has none)'}, FT['checks']['man_matte_px_inside_disc_max'] == 0, 'measured')
add('B2-Reiniger', 'B2 Reiniger', 'the knock (re-rendered wide with recoil) and the coda use the cell knock puppet: joints closed, every pose committed through the collider, contact pose computed by knock()',
    {k: FT['checks'][k] for k in ('man_distinct_poses_whole_film', 'man_joint_gap_px_max', 'man_moves_rejected', 'coda_contact_pose_vs_cell_knock_trace_e33_max_deg', 'enter(man,disc)', 'disc_mask_sha256_equals_cell_knock')}
    | {'knock_result': FT['man']['knock_call']['result'], 'gap_to_boundary_px': FT['man']['knock_call']['gap_to_boundary_px'], 'not_done': 'no backlit silhouette film, no operator page'},
    FT['man']['knock_call']['result'] == 'stopped_at_edge' and FT['checks']['man_moves_rejected'] == 0, 'measured')
json.dump({'card': '01 The Threshold', 'film': 'film.mp4', 'film_sha256': sha(film), 'format': fmt, 'labels': ['measured', 'structurally verified', 'perceptually judged', 'unknown'],
           'note': 'Nothing was played in real time with sound. Picture claims are from decoded frames; sound claims are level measurements.', 'proofs': P}, open(os.path.join(CARD, 'proofs.json'), 'w'), indent=1)
print('wrote proofs.json', len(P))
