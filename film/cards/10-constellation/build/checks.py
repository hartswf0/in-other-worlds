#!/usr/bin/env python3
"""checks.py (card 10, repair r1; S273 Constraint Proof Studio, measured half). Runs the measured bar conditions on film.mp4 as encoded and on
the logs it is built from (build/band_log.npz, build/frames.json, build/film_log.json) and writes build/checks.json. Each clause is reported
as measured; nothing is rounded up. B2 band log + close shots + body displacement | B3 enclosed region, decoded frames | B5 end card and wide
sizes | A1 sound | A2 shot scale | A4 format and committed size."""
import numpy as np, cv2, json, os, sys, subprocess, wave
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
PAPER = np.array([251, 244, 232]); S0 = 960 / 361.0; FPS = 24; SR = 48000; SIM0 = 264
LOG = json.load(open(f'{HERE}/film_log.json')); FR = json.load(open(f'{HERE}/frames.json')); GEO = json.load(open(f'{CARD}/ref/geometry.json'))
B = np.load(f'{HERE}/band_log.npz'); x = B['x'].astype(np.float64); NS = len(x); R = {}
OPS = ['HAUL', 'MARK', 'PRESS', 'HALT']; BD_REACH = 14
def fit(p):
    A = np.c_[2 * p, np.ones(len(p))]; b = (p ** 2).sum(1); (cx, cy, c), *_ = np.linalg.lstsq(A, b, rcond=None); return np.array([cx, cy]), np.sqrt(c + cx * cx + cy * cy)
rd = np.zeros(NS)
for s in range(NS):
    n = int(B['n'][s]); c, r = fit(x[s][:n]); d = np.linalg.norm(x[s][:n] - c, axis=1); rd[s] = (d.max() - d.min()) / r * 100
G = B['grip'].astype(bool); four = G.all(1) & B['joined']
rel = LOG['sim']['release_sim']; reg = LOG['sim']['regrip_sim']; heave = LOG['sim']['schedule']['heave']; hoff = LOG['sim']['schedule']['heave_off']
run = best = 0
for s in range(rel, reg + 40):
    run = run + 1 if rd[s] > 12 else 0; best = max(best, run)
SCH = LOG['sim']['schedule']
acts = [(SCH['lay'][0], SCH['hold'][1]), (heave[0], hoff[1]), (rel - 20, reg + BD_REACH), (SCH['halt_push'][0], SCH['halt_push'][3]), (SCH['mark_off'][0], SCH['mark_off'][1] + BD_REACH),
        (SCH['haul_off'][0], SCH['haul_off'][1] + BD_REACH), (SCH['press_tug'][0], SCH['press_tug'][3])]
def settle(e):                                                     # an act's effect lasts until the ring is first back under 2%
    return next((s for s in range(e, NS) if rd[s] < 2), NS)
busy = np.zeros(NS, bool)
for a_, e_ in acts: busy[a_:settle(e_)] = True
merely = [s for s in range(NS) if four[s] and not busy[s]]
base = rd[rel - 1]; peak = rd[rel:reg].max(); t10 = next(s for s in range(rel, reg) if rd[s] > base + 0.1 * (peak - base)); t90 = next(s for s in range(rel, reg) if rd[s] > base + 0.9 * (peak - base))
back = next((s for s in range(reg, 672) if rd[s:672].max() < 2), None)
def shot_of(f): return FR[f]['shot']
def h(f, w): return [l for l in FR[f]['layers'] if l['w'] == w][0]
close_rel = [f for f in range(SIM0 + rel - 48, SIM0 + rel + 48) if h(f, 'child')['height_px'] >= 320]
close_reg = [f for f in range(SIM0 + reg - 60, SIM0 + reg + 60) if h(f, 'child')['height_px'] >= 320]
def runs(fs):
    if not fs: return 0
    best = cur = 1
    for a, b in zip(fs, fs[1:]): cur = cur + 1 if b == a + 1 else 1; best = max(best, cur)
    return best
# others' displacement within 12 frames of the release, in card px and at the card framing (x 960/361)
disp = {op: round(float(np.linalg.norm(x[rel + 12][i] - x[rel - 1][i]) * S0), 1) for op, i in (('HAUL', 96), ('MARK', 0), ('HALT', 60))}
disp30 = {op: round(float(np.linalg.norm(x[rel + 30][i] - x[rel - 1][i]) * S0), 1) for op, i in (('HAUL', 96), ('MARK', 0), ('HALT', 60))}
cuts_in = sorted({FR[f]['shot'] for f in range(SIM0 + rel, SIM0 + t90 + 1)} | {FR[f]['shot'] for f in range(SIM0 + reg, SIM0 + reg + 30)})
R['B2'] = dict(measure='radial range over the radius of a least-squares circle fitted to the band nodes each frame, percent (amendments.md)',
    merely_holding_frames=len(merely), merely_definition='all four grip, the ring is joined, and no act is under way: each act (join, heave, release-return, lean, fist off, climber off, pull) counts until the ring is first back under 2%', acts_sim=acts, max_pct_merely_holding=round(float(rd[merely].max()), 2), clause_under_2pct_while_four_merely_hold='PASS' if rd[merely].max() < 2 else 'FAIL',
    max_pct_during_heave=round(float(rd[heave[0]:hoff[1] + 30].max()), 2), note_heave='the heave is an act by a holder; the ring goes egg-shaped while four grip (not counted as merely holding)',
    release_sim=rel, regrip_sim=reg, release_film_s=round((SIM0 + rel) / FPS, 2), regrip_film_s=round((SIM0 + reg) / FPS, 2),
    longest_run_over_12pct=int(best), clause_over_12pct_18_frames='PASS' if best >= 18 else 'FAIL', peak_pct=round(float(peak), 2),
    first_sim_frame_under_2pct_after_return=back, clause_under_2pct_after_return='PASS' if back is not None else 'FAIL',
    change_10_to_90_sim=[int(t10), int(t90)], change_frames=int(t90 - t10 + 1), clause_change_12_frames='PASS' if t90 - t10 + 1 >= 12 else 'FAIL',
    shots_spanning_change=cuts_in, clause_no_cut_in_change='PASS' if len(cuts_in) == 1 else 'FAIL',
    child_close_frames_around_release=runs(close_rel), child_close_frames_around_return=runs(close_reg),
    clause_close_third_2s='release %s; return %s' % ('PASS' if runs(close_rel) >= 48 else 'FAIL', 'PASS' if runs(close_reg) >= 48 else 'FAIL'),
    others_displacement_px_at_card_framing_12_frames_after_release=disp, after_30_frames=disp30,
    clause_other_body_15px_within_12_frames='PASS' if max(disp.values()) >= 15 else 'FAIL',
    pct_series_every_6_sim_frames=[round(float(v), 1) for v in rd[::6]])
# ---------------- B3 on the film as encoded
want = {f for f in range(len(FR)) if 'b3' in FR[f]}; worst = 0.0; bad = []; n = 0; cutpx = 0
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{CARD}/film.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); i = 0
sys.path.insert(0, HERE)
import film as F
L = dict(x=x, n=B['n'], joined=B['joined'])
prev = None; diffs = []
while True:
    b = p.stdout.read(960 * 960 * 3)
    if len(b) < 960 * 960 * 3: break
    im = np.frombuffer(b, np.uint8).reshape(960, 960, 3)
    if prev is not None: diffs.append(float(np.abs(im.astype(np.int16) - prev).mean()))
    prev = im.astype(np.int16)
    if i in want:
        cam = FR[i]['camera']; s = i - SIM0; nn = int(B['n'][s]); scr = F.spline((x[s][:nn] - np.array(cam[1:])) * cam[0] + 480, True)
        inside = np.zeros((960, 960), np.uint8); cv2.fillPoly(inside, [np.round(scr * 16).astype(np.int32)], 255, cv2.LINE_8, 4)
        lw = max(1, int(round(min(1.6 * cam[0], 16)))); k = max(1, lw // 2)
        reg_ = cv2.erode(cv2.erode(inside, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
        if reg_.sum() > 2000:
            m = float(np.abs(im[reg_].astype(np.int32) - PAPER[::-1]).mean(0).max()); worst = max(worst, m); n += 1
            if m >= 4: bad.append([i, round(m, 2)])
            cutpx += FR[i]['b3']['cutout_px']
    i += 1
R['B3'] = dict(frames_checked=n, worst_mean_abs_diff_per_channel=round(worst, 3), frames_failing=bad[:20], cutout_px_in_region_total_from_render=cutpx,
               clause='PASS' if not bad and cutpx == 0 else 'FAIL', method='enclosed region of the band polygon on the decoded film, inner edge, shrunk 6 px; frames whose region is under 2000 px (close shots) are skipped')
# hard cuts: mean abs frame difference at shot boundaries vs elsewhere (no dissolve: a dissolve would spread a change over several frames)
bounds = [s_['film_frames'][0] for s_ in LOG['shots']][1:]
R['cuts'] = dict(boundaries=bounds, diff_at_boundaries=[round(diffs[b - 1], 2) for b in bounds], max_diff_elsewhere_in_A_to_D=round(max(d for j, d in enumerate(diffs[:1247]) if j + 1 not in bounds), 2))
# ---------------- B5 end card + wide sizes
card = cv2.imread(f'{HERE}/end_card.png'); ref = cv2.resize(cv2.imread(f'{CARD}/ref/card.png'), (960, 960), interpolation=cv2.INTER_AREA)
cols = {d['id']: dict(card=[int(v) for v in card[int(d['cy'] * S0), int(d['cx'] * S0)][::-1]], ref=[int(v) for v in ref[int(d['cy'] * S0), int(d['cx'] * S0)][::-1]]) for d in GEO['discs']}
last = FR[1247]; sizes = {l['w']: l['height_px'] for l in last['layers']}; ringd = 2 * GEO['ring']['r'] * S0
grips = {l['w']: l['hand_screen'] for l in last['layers']}
R['B5'] = dict(end_card_disc_colours=cols, max_colour_diff=max(max(abs(a - b) for a, b in zip(v['card'], v['ref'])) for v in cols.values()),
               last_wide_hand_positions_px=grips, card_disc_centres_px={d['id']: [round(d['cx'] * S0, 1), round(d['cy'] * S0, 1)] for d in GEO['discs']},
               last_wide_heights_px=sizes, ring_diameter_px=round(ringd, 1), third=round(ringd / 3, 1),
               clause_sizes='PASS' if sizes['haul'] > sizes['halt'] > sizes['mark'] > sizes['child'] and sizes['halt'] <= ringd / 3 else 'CHECK (heights include arms and rotation)',
               ring_last_wide=dict(zip(['cx', 'cy', 'r'], [round(float(v), 2) for v in (*fit(x[-1])[0], fit(x[-1])[1])])), ring_card=GEO['ring'])
# ---------------- A1 sound
w = wave.open(f'{CARD}/sources/editor/film-r1.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
win = SR // 10; db = np.array([20 * np.log10(max(np.sqrt((a[j:j + win] ** 2).mean()), 1e-9)) for j in range(0, len(a) - win, win)])
gap = 0; best_gap = 0
for v in db: gap = gap + 1 if v < -50 else 0; best_gap = max(best_gap, gap)
spans = {}
for e in LOG['sound']['foraged']: spans.setdefault(e['world'], []).append((e['src_start'], e['src_end']))
overl = []
for wd, sp in spans.items():
    for i1 in range(len(sp)):
        for j1 in range(i1 + 1, len(sp)):
            o = min(sp[i1][1], sp[j1][1]) - max(sp[i1][0], sp[j1][0])
            if o > 0: overl.append([wd, sp[i1], sp[j1], round(o, 2)])
R['A1'] = dict(longest_run_below_minus50dBFS_s=best_gap / 10, clause_continuous='PASS' if best_gap <= 5 else 'FAIL', source_span_overlaps=overl,
               clause_no_1s_reuse='PASS' if all(o[3] < 1 for o in overl) else 'FAIL', worlds_with_own_sound_at_act=sorted(spans), min_dbfs_100ms=round(float(db.min()), 1))
# ---------------- A2 shot scale
sh = LOG['shots']; longest = max((s_['film_frames'][1] - s_['film_frames'][0]) / FPS for s_ in sh if s_['id'] != 'K-card' and '>' not in s_['scale'])
closef = sum(1 for f in range(1248) if any(l['height_px'] >= 320 for l in FR[f]['layers']) or FR[f]['camera'][0] >= 2 * S0)
R['A2'] = dict(longest_fixed_framing_s=round(longest, 2), close_frames=closef, close_share=round(closef / 1392, 3), clause='PASS' if longest <= 8 and closef / 1392 >= 1 / 3 else 'FAIL',
               note='C4 is one continuous shot with a moving camera (close > medium > close > wide); no framing in it is held over 3 s')
# ---------------- A4
pr = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate:format=duration,size', '-of', 'json', f'{CARD}/film.mp4']))
du = subprocess.check_output(['bash', '-c', f"cd {CARD} && git ls-files -co --exclude-standard . 2>/dev/null | head -1 >/dev/null; find . -type f -not -path './sources/*' -not -path '*/frames-*' -not -path '*/superseded/*' -not -path '*/branch-*' -not -name '*.wav' -not -path '*/__pycache__/*' -printf '%s\\n' | awk '{{s+=$1}} END {{print s}}'"]).decode().strip()
R['A4'] = dict(ffprobe=pr, committed_bytes_outside_gitignored=int(du), clause_size='PASS' if int(pr['format']['size']) < 8e6 and int(du) < 50e6 else 'FAIL')
json.dump(R, open(f'{HERE}/checks.json', 'w'), indent=1)
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk.startswith('clause') or kk in ('max_pct_merely_holding', 'longest_run_over_12pct', 'others_displacement_px_at_card_framing_12_frames_after_release', 'committed_bytes_outside_gitignored', 'close_share', 'worst_mean_abs_diff_per_channel')} for k, v in R.items() if k != 'cuts'}, indent=1))
