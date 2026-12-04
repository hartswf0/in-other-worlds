#!/usr/bin/env python3
"""Measurements for proof.md. Run after build/render.py:  python3 build/measure.py  -> proof_numbers.json, sheet.jpg, pair_sheet.jpg"""
import os, sys, json, math, subprocess, wave, glob
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = CARD + '/sources/cross'; STATE = CARD + '/state'
sys.path.insert(0, HERE); sys.path.insert(0, CARD + '/cells/round/build')
import sim, score, render as R
SR = 48000; SPF = 2000; NF = 360
st = json.load(open(CELL + '/oscillator_state.json')); rows = st['rows']; ink = json.load(open(CELL + '/line_cross.json'))
GEO = json.load(open(CARD + '/ref/geometry.json')); out = {}

# ---------------- B6 ----------------
mask = cv2.imread(SRC + '/final_mask.png', 0); ys, xs = np.nonzero(mask > 127)
bb = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]; w, h = bb[2] - bb[0] + 1, bb[3] - bb[1] + 1
cx = st['cross']['at']; ref_fx = (GEO['crossing_card_px'][0] - GEO['mark_bbox_card_px']['x0']) / GEO['mark_bbox_card_px']['w']
ref_fy = (GEO['crossing_card_px'][1] - GEO['mark_bbox_card_px']['y0']) / GEO['mark_bbox_card_px']['h']
T0 = sim.target(0.0, False); Tpi = sim.target(math.pi, False)
free = [q for q in rows if q['contact']]
second = [q for q in rows if q['foot'] == 'second' and q['contact']]
dX = min(math.hypot(q['x'] - sim.Xp[0], q['y'] - sim.Xp[1]) for q in second)
out['B6'] = dict(frequency_ratio=sim.RATIO, phase_rad=sim.PHI, ring_ratio='1:1 (x = cx + R cos t, y = cy - R sin t)',
                 target_closure_error_px=float(np.hypot(*(Tpi - T0))), nib_closure_error_px=round(dX, 1),
                 note_closure='target closure: distance between the oscillator target at th_x=0 and th_x=pi (both X). nib closure: nearest the crossing pass of the sprung nib comes to X',
                 figure_bbox_sheet=bb, figure_w=w, figure_h=h, aspect=round(w / h, 3), ref_aspect=GEO['mark_bbox_card_px']['aspect'], aspect_err_pct=round(100 * (w / h / GEO['mark_bbox_card_px']['aspect'] - 1), 2),
                 crossing_sheet=[round(c, 1) for c in cx], crossing_frac=[round((cx[0] - bb[0]) / w, 3), round((cx[1] - bb[1]) / h, 3)], ref_crossing_frac=[round(ref_fx, 3), round(ref_fy, 3)],
                 crossing_err_pct_of_bbox=[round(100 * ((cx[0] - bb[0]) / w - ref_fx), 2), round(100 * ((cx[1] - bb[1]) / h - ref_fy), 2)],
                 handedness=dict(ring='anticlockwise on screen (cell 1: up from X, over the top to the left)', lobe_signed_area_sign=None))
pts = np.array([[q['x'], q['y']] for q in rows[:140]]); area = 0.5 * np.sum(pts[:-1, 0] * pts[1:, 1] - pts[1:, 0] * pts[:-1, 1])
out['B6']['handedness']['lobe_signed_area_sign'] = 'clockwise on screen' if area > 0 else 'anticlockwise on screen'

# ---------------- B41 ----------------
fr = [q for q in rows if q['contact'] and q['mode'] == 'free']
wd = np.array([q['width'] for q in fr]); sp = np.array([q['speed'] for q in fr])
lift = st['lifted_at']
def settle(key, L):
    a = np.array([abs(q[key]) * L for q in rows]); post = a[lift:]
    k = next((i for i in range(len(post)) if post[i:].max() < 1.0), None)
    sign = np.sign([q[key] for q in rows[lift:]]); zc = int(np.sum(sign[1:] * sign[:-1] < 0))
    return dict(link_length_px=L, peak_px_whole_scene=round(float(a.max()), 1), px_at_stop=round(float(a[lift]), 2), frames_to_under_1px_after_stop=k, zero_crossings_after_stop=zc, max_px_last_24_frames=round(float(a[-24:].max()), 4))
r_off = sim.run(links=False)
out['B41'] = dict(width_max=round(float(wd.max()), 1), width_min=round(float(wd.min()), 1), max_over_min=round(float(wd.max() / wd.min()), 2),
                  corr_width_speed=round(float(np.corrcoef(wd, sp)[0, 1]), 3), n=len(fr), stop_frame_local=lift, stop_frame_film=lift + 600,
                  cuff=settle('cuff', 150 * R.KB), hem=settle('hem', 240 * R.KB),
                  links_off=dict(clip='control_links_off.mp4 (film frames 825-917, silent)', cuff_max=max(abs(q['cuff']) for q in r_off['rows']), hem_max=max(abs(q['hem']) for q in r_off['rows']),
                                 nib_path_identical=bool(all(abs(a['x'] - b['x']) < 1e-9 for a, b in zip(rows, r_off['rows'])))))

# ---------------- S266 ----------------
no = json.load(open(SRC + '/switch_off_state.json'))
fc = st['f_change']
same_before = all(abs(a['x'] - b['x']) < 1e-9 and abs(a['y'] - b['y']) < 1e-9 for a, b in zip(rows[:fc], no['rows'][:fc]))
div = [math.hypot(a['x'] - b['x'], a['y'] - b['y']) for a, b in zip(rows, no['rows'])]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CELL + '/clip.mp4', '-ac', '1', '-ar', '48000', SRC + '/cross_dec.wav'], check=True)
wv = wave.open(SRC + '/cross_dec.wav'); dec = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32) / 32768
hp = np.diff(dec, prepend=0); hop = 200; en = np.array([np.sqrt((hp[i:i + 400] ** 2).mean()) for i in range(0, len(hp) - 400, hop)])
def onset(fr_):
    c = int(fr_ * SPF / hop); a = max(12, c - int(5 * SPF / hop)); b = min(len(en) - 1, c + int(8 * SPF / hop))
    rise = en[a:b] - np.array([en[max(0, j - 10):j].mean() for j in range(a, b)])
    return (a + int(np.argmax(rise > 0.5 * rise.max()))) * hop / SPF
push = []
for p_ in st['params']['pushes']:
    if not rows[p_]['contact']: continue
    body = next(f for f in range(p_, p_ + 6) if rows[f]['env'] - rows[f - 1]['env'] > 0.05) if p_ > 0 else p_
    o = onset(p_); push.append(dict(push_frame_film=p_ + 600, body_pulse_frame_film=body + 600, sound_onset_frame_film=round(o + 600, 2), offset_frames=round(o - body, 2)))
out['S266'] = dict(pair='same score, same state, switch at the second arrival off vs on', identical_before_switch=bool(same_before), switch_frame_film=fc + 600,
                   on=dict(events=[e for e in st['events'] if e['f'] >= fc]), off=dict(events=[e for e in no['events'] if e['f'] >= fc - 1]),
                   path_divergence_px={'+6': round(div[fc + 6], 1), '+12': round(div[fc + 12], 1), '+30': round(div[min(359, fc + 30)], 1)},
                   first_arrival=dict(events=[e for e in st['events'] if e['f'] < fc]),
                   pushes=push, max_abs_push_offset_frames=max(abs(p_['offset_frames']) for p_ in push),
                   captured_frames=sum(1 for q in rows if q['mode'] == 'captured'), lamp_at_capture=rows[st['capture']['f']]['lamp'], lamp_min=min(q['lamp'] for q in rows), lamp_end=rows[-1]['lamp'])

# ---------------- S020 ----------------
stems = np.load(SRC + '/stems.npz'); nibs = json.load(open(STATE + '/nibs.json')); nibs['skate'] = sim.NIB
L = [s for s in json.load(open(STATE + '/line.json')) if s.get('cell') == 'round']
nring = (max(s['frame'] for s in L) + 1) * SPF; ring_tone = score.render_tone(L, nring, nibs)
loc = [dict(s, frame=s['frame'] - 600, i=i) for i, s in enumerate(ink)]; my_tone = score.render_tone(loc, NF * SPF, nibs)
def pitch_track(x, lo, hi):
    f = []
    for a in range(0, len(x) - 8192, 4096):
        seg = x[a:a + 8192]
        if np.sqrt((seg ** 2).mean()) < 1e-3: continue
        S = np.abs(np.fft.rfft(seg * np.hanning(8192), 32768)); fr_ = np.fft.rfftfreq(32768, 1 / SR); m = (fr_ > lo) & (fr_ < hi)
        f.append(float(fr_[m][np.argmax(S[m])]))
    return np.array(f)
pr = pitch_track(ring_tone, 180, 330); pm = pitch_track(my_tone, 360, 660)
def pitch_by_osc(x, samples, lo, hi):
    res = []
    for sm in samples[::3]:
        a, b = score.sample_range(sm); c = (a + b) // 2
        if c < 4096 or c + 4096 > len(x): continue
        seg = x[c - 4096:c + 4096]
        if np.sqrt((seg ** 2).mean()) < 1e-3: continue
        S = np.abs(np.fft.rfft(seg * np.hanning(8192), 65536)); fr_ = np.fft.rfftfreq(65536, 1 / SR); m = (fr_ > lo) & (fr_ < hi)
        res.append((sm.get('osc', 0.0) % (2 * math.pi), float(fr_[m][np.argmax(S[m])])))
    return np.array(sorted(res))
ro = pitch_by_osc(ring_tone, L, 180, 330); mo = pitch_by_osc(my_tone, loc, 360, 660)
matched = mo[:, 1] / np.interp(mo[:, 0], ro[:, 0], ro[:, 1])
first_ink = min(s['frame'] for s in loc); nz = np.nonzero(np.abs(my_tone) > 1e-6)[0]
out['S020'] = dict(compiler='cells/round/build/score.py render_tone (mapping A), unmodified, imported', ring_tone_median_hz=round(float(np.median(pr)), 2), loop2_tone_median_hz=round(float(np.median(pm)), 2),
                   ratio_of_medians_unmatched=round(float(np.median(pm) / np.median(pr)), 4), ratio_matched_oscillator_phase_median=round(float(np.median(matched)), 4), ratio_matched_p10_p90=[round(float(np.percentile(matched, 10)), 4), round(float(np.percentile(matched, 90)), 4)], n_matched=len(matched), ring_range_hz=[round(float(pr.min()), 1), round(float(pr.max()), 1)], loop2_range_hz=[round(float(pm.min()), 1), round(float(pm.max()), 1)],
                   measured_on='tone stems rendered by the compiler from state/line.json (ring) and line_cross.json (second loop), before the mix',
                   first_ink_frame=first_ink, first_tone_sample=int(nz[0]) if len(nz) else None, offset_frames=round(nz[0] / SPF - first_ink, 4) if len(nz) else None,
                   ranges=score.check_ranges(loc))
win = int(0.5 * SR); out['sound'] = dict(min_half_second_dbfs=round(float(min(20 * np.log10(np.sqrt((dec[i:i + win] ** 2).mean()) + 1e-9) for i in range(0, len(dec) - win, win // 4))), 1))

# ---------------- absences, scale, cycles ----------------
meas = json.load(open(CELL + '/frame_measures.json'))
close = [m for m in meas if m['shot'] == 'close' and (m['boot1'] or m['boot2'])]
ring = np.array([[s['x'], s['y']] for s in L]) / 3
ringpoly = np.zeros((960, 960), np.uint8); cv2.fillPoly(ringpoly, [np.round(ring).astype(np.int32)], 1)
lobe = np.array([[q['x'], q['y']] for q in rows[:st['capture']['f']]]) / 3
lobepoly = np.zeros((960, 960), np.uint8); cv2.fillPoly(lobepoly, [np.round(np.vstack([[sim.Xp / 3], lobe])).astype(np.int32)], 1)
worst = dict(ring=0, lobe=0); paper = []
for m in meas:
    if m['shot'] != 'wide': continue
    cov = cv2.imread(f"{SRC}/frames-cross/cover_{m['f']:04d}.png", 0) > 127
    img = cv2.imread(f"{SRC}/frames-cross/{m['f']:04d}.png").astype(np.float32) / max(m['lamp'], 1e-3)
    ispaper = np.abs(img - R.PAPER).max(2) < 40
    worst['ring'] = max(worst['ring'], int((cov & (ringpoly > 0)).sum()))
    if m['f'] >= st['capture']['f']:
        worst['lobe'] = max(worst['lobe'], int((cov & (lobepoly > 0)).sum()))
        er = cv2.erode(lobepoly, np.ones((31, 31), np.uint8)) > 0; paper.append(float(ispaper[er].mean()))
    er = cv2.erode(ringpoly, np.ones((41, 41), np.uint8)) > 0; paper.append(float(ispaper[er].mean()))
frs = sorted(glob.glob(SRC + '/frames-cross/[0-9]*.png')); small = [cv2.resize(cv2.imread(f, 0), (96, 96)).astype(np.float32) for f in frs]
dup = sum(1 for i in range(1, len(small)) if np.abs(small[i] - small[i - 1]).mean() < 0.15)
rep = 0
for i in range(len(small)):
    for j in range(i + 2, min(len(small), i + 60)):
        if shot_same := (meas[i]['shot'] == meas[j]['shot']) and np.abs(small[i] - small[j]).mean() < 0.15: rep += 1
out['frames'] = dict(close_body_width_px_min=min(m['body_width_px'] for m in close), close_body_width_px_median=int(np.median([m['body_width_px'] for m in close])), third_of_frame=320,
                     close_frames_with_body=len(close), photographic_px_inside_ring_worst_wide_frame=worst['ring'], photographic_px_inside_right_lobe_worst_wide_frame_after_closure=worst['lobe'],
                     interior_paper_fraction_min=round(min(paper), 4), consecutive_duplicate_frames=dup, repeated_frames_within_60=rep,
                     distinct_mattes=dict(skate=len(R.SK), cuff=len(R.CU), boot2=len(R.B2), hem=len(R.HM)), shots=st['shots'])
json.dump(out, open(CELL + '/proof_numbers.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float)[:6000])

# ---------------- sheets ----------------
def tile(paths, labels, cols, sz=240):
    ims = []
    for p_, l in zip(paths, labels):
        im = cv2.resize(cv2.imread(p_), (sz, sz), interpolation=cv2.INTER_AREA); cv2.putText(im, str(l), (4, 14), 0, 0.42, (0, 0, 255), 1); ims.append(im)
    while len(ims) % cols: ims.append(np.full_like(ims[0], 255))
    return np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)])
idx = list(range(0, 360, 6))
cv2.imwrite(CELL + '/sheet.jpg', tile([f'{SRC}/frames-cross/{i:04d}.png' for i in idx], [600 + i for i in idx], 10, 192), [cv2.IMWRITE_JPEG_QUALITY, 80])
c1 = st['events'][0]['f']
a = [f'{SRC}/frames-cross/{i:04d}.png' for i in range(c1 - 4, c1 + 44, 4)]       # first arrival in the film (foot unchanged)
b = [f'{SRC}/frames-cross/{i:04d}.png' for i in range(fc - 12, fc + 36, 4)]       # second arrival in the film (change of foot)
c = [f'{SRC}/frames-switch-off/{i:04d}.png' for i in range(fc - 12, fc + 36, 4)]  # same arrival, same state, switch off (control, not in the film)
cv2.imwrite(CELL + '/pair_sheet.jpg', np.vstack([tile(a, ['']*12, 12, 160), tile(b, ['']*12, 12, 160), tile(c, ['']*12, 12, 160)]), [cv2.IMWRITE_JPEG_QUALITY, 80])
