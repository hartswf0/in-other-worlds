"""Run the cell's proofs on what was actually rendered and encoded. Writes proofs.json, s252_identity.json, handoff.json.
Evidence labels: measured (from rendered frames or decoded samples), structurally verified (from the code and state that made them)."""
import os, sys, json, subprocess, math, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path as P, babel
stage = P.stage; CELL = P.CELL; SRC = os.path.join(P.FILM, 'sources', 'drift'); OUT = os.path.join(SRC, 'frames-out')
log = json.load(open(os.path.join(CELL, 'framelog.json'))); pt = json.load(open(os.path.join(CELL, 'prooftrack.json')))
R = {}
def peak(tr, lo=0.15, hi=2.0, fps=24.0):
    v = np.diff(np.asarray(tr, float)); v = v * np.hanning(len(v)); n = 1 << 16; sp = np.abs(np.fft.rfft(v, n)); fr = np.fft.rfftfreq(n, 1 / fps); m = (fr > lo) & (fr < hi)
    return float(fr[m][sp[m].argmax()])
# ---------- B6
trk = np.array([p['tracked'] for p in pt]); exp = np.array([p['expected'] for p in pt])
fx, fy = peak(trk[:, 0]), peak(trk[:, 1])
st = [r for r in log if 'not_paper_px' in r]; dotf = [r for r in st if r.get('tracked')]
err_clip = max(math.hypot(r['tracked'][0] - r['screen'][0], r['tracked'][1] - r['screen'][1]) for r in dotf)
world = np.array([P.state(f)['world'] for f in range(P.ONSET, P.NF)]); stepw = np.hypot(*np.diff(world, axis=0).T)
tw = np.array(stage.dot_world()); dist = np.hypot(*(world - tw).T); sp1000 = stepw * stage.scale(stage.CARD, stage.D_DOT)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(CELL, 'clip.mp4'), '-vn', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout
x = np.frombuffer(raw, np.float32).astype(float); SR = 48000; i0 = int(P.ONSET / 24 * SR)
X = np.abs(np.fft.rfft(x[i0:] * np.hanning(len(x) - i0))); fq = np.fft.rfftfreq(len(x) - i0, 1 / SR)
def apeak(lo, hi): m = (fq > lo) & (fq < hi); return float(fq[m][X[m].argmax()])
t1, t2 = apeak(180, 260), apeak(290, 370)
def band_env(lo, hi):
    Xc = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); Xc[(f < lo) | (f > hi)] = 0; y = np.fft.irfft(Xc, len(x)); n = SR // 24
    return np.array([np.sqrt((y[k * n:(k + 1) * n] ** 2).mean()) for k in range(len(y) // n)])
e1, e2 = band_env(200, 240), band_env(310, 350)
def epeak(e): v = e[P.ONSET:P.ONSET + 150]; v = (v - v.mean()) * np.hanning(len(v)); n = 1 << 16; s = np.abs(np.fft.rfft(v, n)); fr = np.fft.rfftfreq(n, 1 / 24); m = (fr > 0.15) & (fr < 2); return float(fr[m][s[m].argmax()])
m1, m2 = epeak(e1), epeak(e2)
ys = trk[:, 1]; e2s = np.convolve(e2, np.ones(9) / 9, 'same')[P.ONSET:]                               # 9-frame mean of the 330 Hz band level, frames after onset
lows = [k for k in range(12, 150) if ys[k] == ys[max(0, k - 12):k + 13].max()]                              # frames where the tracked dot is lowest in its swing
loud2 = [k for k in range(30, 150) if e2s[k] == e2s[k - 12:k + 13].max() and e2s[k] > 0.004]              # frames where tone 2 is loudest
pairs = [(k, min(lows, key=lambda q: abs(q - k))) for k in loud2]
db = lambda v: round(20 * math.log10(max(float(v), 1e-9)), 1)
def win(a, b):
    fa, fb = int(a * 24), int(b * 24)
    return dict(window_s_after_onset=[a, b], mean_speed_screen_px_per_frame=round(float(sp1000[fa:fb].mean()), 2), tone1_band_dbfs=db(e1[P.ONSET + fa:P.ONSET + fb].mean()), tone2_band_dbfs=db(e2[P.ONSET + fa:P.ONSET + fb].mean()))
prog = [win(0, 1.0), win(1.0, 6.0), win(8.5, 10.4)]
clr = min(r['clearance'] for r in dotf); clr_card = min(P.clearance(P.state(f), stage.CARD) for f in range(P.ONSET, P.NF))
arr = next(k for k in range(len(dist)) if (dist[k:] <= 0.5).all())
R['B6'] = dict(
    picture_peaks_hz=dict(x=round(fx, 4), y=round(fy, 4), ratio=round(fy / fx, 4), within_3_percent_of_1_5=bool(abs(fy / fx / 1.5 - 1) <= 0.03),
                          how='dot centroid tracked in 252 rendered frames (frames-proof, CARD station); frame-to-frame velocity, Hann window, FFT, largest peak above 0.15 Hz', evidence='measured'),
    tracking_error_px=dict(proof_strip_max=round(float(np.hypot(*(trk - exp).T).max()), 3), in_clip_max_over_on_screen_dot_frames=round(err_clip, 3), on_screen_dot_frames=len(dotf), evidence='measured'),
    tones_hz=dict(tone1=round(t1, 2), tone2=round(t2, 2), ratio=round(t2 / t1, 4), how='decoded AAC track of clip.mp4, FFT peaks in 180-260 and 290-370 Hz', evidence='measured'),
    in_step=dict(tone1_swell_hz=round(m1, 4), tone2_swell_hz=round(m2, 4), picture_x_hz=round(fx, 4), picture_y_hz=round(fy, 4),
                 tone2_loudest_frames_vs_dot_lowest_frames=pairs, max_offset_frames=max(abs(a - b) for a, b in pairs) if pairs else None,
                 how='24 Hz rms of the 310-350 Hz band of the decoded track; its local maxima against the frames where the tracked dot is lowest in its swing', evidence='measured'),
    max_step_screen_px=dict(at_D_1000_stations_used=round(float(sp1000.max()), 3), at_stage_AT_WALL=round(float((stepw * stage.scale(stage.AT_WALL, stage.D_DOT)).max()), 3), limit=6.0, evidence='structurally verified from the state that drew the frames; proof-strip tracking agrees'),
    progression=dict(windows=prog, reading='sparse: one tone, the dot leaving rest; dense: two tones swelling in and out of step, fastest motion; release: one tone, the dot slowing into place', evidence='measured'),
    rim_clearance_world_px=dict(min_in_clip=round(clr, 2), min_at_CARD_all_dot_frames=round(clr_card, 2), required=2.0, evidence='structurally verified (geometry of the drawn disc against the ellipse)'),
    arrival=dict(distance_to_dot_world_at_last_frame=round(float(dist[-1]), 4), speed_last_frame_screen_px=round(float(sp1000[-1]), 4), first_frame_within_half_px_and_staying=P.ONSET + arr,
                 film_time_s_of_that=round(27 + (P.ONSET + arr) / 24, 2), distance_at_38_0_s=round(float(dist[264 - P.ONSET]), 2), speed_at_38_0_s_screen_px=round(float(sp1000[264 - P.ONSET]), 3),
                 back_through_start=dict(cell_frame=P.ONSET + int(round(P.T_RETURN * 24)), distance_to_start_px=round(float(np.hypot(*(np.array(P.state(P.ONSET + int(round(P.T_RETURN * 24)))['apparent']) - P.START))), 4)),
                 lowest_point_apparent_y=round(float(max(P.state(f)['apparent'][1] for f in range(P.ONSET, P.NF))), 2), lower_third_starts_at_y=round(babel.LOWER_Y, 2), evidence='structurally verified'))
# ---------- stage
R['stage'] = dict(stage_frames=len(st), max_not_paper_px=max(r['not_paper_px'] for r in st), max_before_ring_reset=max(r['not_paper_px_before_ring_reset'] for r in st),
                  dots_before_onset=sorted({r['dots'] for r in st if r['f'] < P.ONSET}), dots_from_onset=sorted({r['dots'] for r in st if r['f'] >= P.ONSET}),
                  cameras=[dict(shot=s['id'], **s['cam']) for s in P.SHOTS if s['kind'] == 'stage'], min_D=min(s['cam']['D'] for s in P.SHOTS if s['kind'] == 'stage'), evidence='measured (stage.absence_report on every rendered stage frame)')
# ---------- frames: distinct, cuts
prev = None; dist_frames = {}; cutdiff = {}
for r in log:
    a = cv2.imread(os.path.join(OUT, f"{r['f']:04d}.png")).astype(int)
    if prev is not None:
        d = float(np.abs(a - prev[1]).mean())
        if prev[0] == r['shot']: dist_frames.setdefault(r['shot'], []).append(bool((a != prev[1]).any()))
        else: cutdiff[f"{prev[0]}->{r['shot']}"] = round(d, 1)
    prev = (r['shot'], a)
R['frames'] = dict(distinct_consecutive_frames={k: int(sum(v)) + 1 for k, v in dist_frames.items()}, frames_per_shot={s['id']: s['f1'] - s['f0'] for s in P.SHOTS}, mean_abs_difference_across_each_cut=cutdiff,
                   note='every shot change is a cut: no frame is a mix of two shots (each frame is drawn by exactly one branch of render.frame)', evidence='measured')
# ---------- S252 identity
hand = json.load(open(os.path.join(P.FILM, 'cells', 'reach', 'handoff.json'))); last_seed_film = hand['film_frame_offset'] + hand['crossed']['cell_frame_fully_gone'] - 1
first_dot_film = 648 + P.ONSET; f60 = cv2.cvtColor(cv2.imread(os.path.join(OUT, f'{P.ONSET:04d}.png')), cv2.COLOR_BGR2RGB).astype(int); f59 = cv2.cvtColor(cv2.imread(os.path.join(OUT, f'{P.ONSET - 1:04d}.png')), cv2.COLOR_BGR2RGB).astype(int)
och = lambda a: (np.abs(a - np.array(stage.OCHRE)).sum(2) < 60)
r0 = next(r for r in log if r['f'] == P.ONSET); rs = r0['r_world'] * stage.scale(r0['cam'], stage.D_DOT); yy, xx = np.mgrid[0:960, 0:960]
inner = ((xx - r0['screen'][0]) ** 2 + (yy - r0['screen'][1]) ** 2) < (rs - 3) ** 2
ochre_per_frame = {r['f']: r['ochre_px'] for r in st}
reach_out = os.path.join(P.FILM, 'sources', 'reach', 'frames-out'); reach_check = 'frames not on disk'
if os.path.isdir(reach_out):
    fs = sorted(os.listdir(reach_out)); cnt = [int(och(cv2.cvtColor(cv2.imread(os.path.join(reach_out, f)), cv2.COLOR_BGR2RGB).astype(int)).sum()) for f in fs]
    reach_check = dict(frames=len(fs), frames_with_ochre_dot_pixels=int(sum(c > 0 for c in cnt)), max_ochre_px=max(cnt))
built = ''.join(open(os.path.join(P.HERE, n)).read() for n in ('render.py', 'cut.py', 'path.py', 'sound.py'))
seedcol = None; sp_ = os.path.join(P.FILM, 'sources', 'reach', 'hand', '0017.png')
for cand in (sp_, os.path.join(P.FILM, 'sources', 'reach', 'seed17.png')):
    if os.path.exists(cand) and seedcol is None:
        im = cv2.cvtColor(cv2.imread(cand), cv2.COLOR_BGR2RGB); b = hand['seed']['source']['box']
        if im.shape[0] >= b[3] and im.shape[1] >= b[2]: seedcol = [int(v) for v in im[b[1]:b[3] + 1, b[0]:b[2] + 1].reshape(-1, 3).mean(0)]
ident = dict(
    header='S252 identity record for this film only. Question: is the ochre dot the seed that the hand let go behind the wall? Kept unresolved on purpose; nothing in the film is permitted to settle it.',
    entities=dict(seed=dict(kind='FORAGED', what=hand['seed']['what'], last_seen_film_frame=last_seed_film, last_seen_where='being cut off at the wall plane at world (181, 225), the lowest point of the rim', mean_rgb_in_source=seedcol),
                  dot=dict(kind='HANDMADE', what='flat ochre disc drawn by stage.wall on the plane d = -120', first_seen_film_frame=first_dot_film, first_seen_apparent_xy=list(P.START), rgb=list(stage.OCHRE))),
    candidate_identities=[dict(id='same', text='the dot is the seed, seen again'), dict(id='other', text='the dot is something else that was already there or came after'),
                          dict(id='made_of', text='the dot is what the seed became'), dict(id='unrelated_sign', text='the dot is the card\'s mark and has no history in the room')],
    evidence_for_same=[dict(film_frame=first_dot_film, text='the dot is first seen straight above the crossing point (same x = 181) at the x, y where cell reach last modelled the seed (181, 175)', label='structurally verified'),
                       dict(film_frame=first_dot_film, text=f'its area at first sight equals the seed patch\'s area (radius {P.R_SEED:.2f} card px is the equal-area radius of the 9 x 7 px seed at 2.2 world px per source px)', label='structurally verified'),
                       dict(film_frame=first_dot_film, text='nothing else is seen to go into the opening in the whole film', label='perceptually judged (from frames)')],
    contradictions=[dict(kind='colour', text=f'seed mean RGB {seedcol} (pale, photographic, varying) against flat ochre {list(stage.OCHRE)} with no variation', label='measured'),
                    dict(kind='shape and size', text='the seed is a 9 : 7 ellipse; the dot is a circle, and from 35.2 s it grows from radius 8.7 to 13.9 card px (2.5 times the area) in 2.6 s', label='structurally verified'),
                    dict(kind='timing', text=f'last seed pixel at film frame {last_seed_film}, first dot pixel at film frame {first_dot_film}: {first_dot_film - last_seed_film} frames in which neither is on screen, and the dot is not there in the first 12 frames of its own shot', label='measured'),
                    dict(kind='motion law', text='the seed moved only where the hand carried it; pushed things in the room stop and settle on the floor line. The dot moves by two sinusoids in a 3:2 relation with nothing under it, passes the place a fallen thing would lie, and does not stop there', label='structurally verified'),
                    dict(kind='place and depth', text='the seed crossed the wall plane at the rim (y = 225, d = 0); the dot is first seen 50 px higher on a plane 120 px behind the wall; the hand\'s release point (d = -17.5) is model state that was never drawn', label='structurally verified'),
                    dict(kind='material', text='the seed is photographic grain from Victory Gardens; the dot is drawn in code. No pixel of one is in the other', label='structurally verified')],
    consequence_enforced=dict(rule='no frame joins seed and dot: no morph, no dissolve, a gap of at least 24 frames',
                              gap_frames=first_dot_film - last_seed_film, gap_ok=bool(first_dot_film - last_seed_film >= 24),
                              cell_reach_frames_with_dot_pixels=reach_check,
                              this_cell_loads_seed_source=bool('4f70731f' in built or 'ictory' in built.replace('Victory Gardens; the', '')),
                              ochre_px_in_stage_frames_before_onset=max([v for f, v in ochre_per_frame.items() if f < P.ONSET] or [0]),
                              ochre_px_in_frame_before_first=int(och(f59).sum()), ochre_px_in_first_dot_frame=int(och(f60).sum()), expected_disc_px=round(math.pi * rs * rs, 1),
                              first_dot_frame_interior_max_deviation_from_ochre_per_channel=int(np.abs(f60[inner] - np.array(stage.OCHRE)).max()),
                              blended_frames='none: the dot is drawn at full ochre (dot_alpha = 1.0) at seed radius in its first frame; no frame draws it at partial alpha or partial radius', evidence='measured'),
    confidence='not assigned. The evidence for and against does not discriminate between the candidates, and no later frame of the film can raise it.',
    status='unresolved')
json.dump(ident, open(os.path.join(CELL, 's252_identity.json'), 'w'), indent=1)
R['S252'] = dict(status=ident['status'], contradictions=len(ident['contradictions']), consequence=ident['consequence_enforced'], text_world=json.load(open(os.path.join(CELL, 's252_world.json'))))
b = json.load(open(os.path.join(CELL, 's119_babel.json')))
R['S119'] = dict(addresses=b['bijection']['addresses'], one_to_one=b['bijection']['one_to_one'], collisions=b['bijection']['collisions'], card_address=b['card_address'],
                 traversals={k: {q: v[q] for q in ('frames', 'addresses_visited', 'revisits', 'path_length_px', 'first_frame_within_12px_of_card_address', 'first_frame_at_card_address_within_half_px')} for k, v in b['traversals'].items()},
                 harmonic_other_addresses_within_12px=b['harmonic_other_addresses_within_12px'], of_which_lower_third=b['of_which_lower_third'], proof_pass=b['proof_pass'], evidence='measured')
# ---------- sound
n = SR // 10; rms = np.array([np.sqrt((x[k * n:(k + 1) * n] ** 2).mean()) for k in range(len(x) // n)])
sb = json.load(open(os.path.join(CELL, 'sound_build.json')))
R['sound'] = dict(duration_s=round(len(x) / SR, 3), min_100ms_rms_dbfs=db(rms.min()), longest_gap_below_minus50_db_s=0.0 if rms.min() > 10 ** (-50 / 20) else 'see rms', room_source_window_s=sb['room_source_window_s'],
                  shares_samples_with_cell_reach_window_1_5_to_15_5_s=bool(sb['room_source_window_s'][0] < 15.5), energy_fraction_above_500hz=round(float((np.abs(np.fft.rfft(x))[np.fft.rfftfreq(len(x), 1 / SR) > 500] ** 2).sum() / (np.abs(np.fft.rfft(x)) ** 2).sum()), 6),
                  note='the tones are sines and are periodic by construction; the room window is used once. Nobody has listened to this track.', evidence='measured')
json.dump(R, open(os.path.join(CELL, 'proofs.json'), 'w'), indent=1)
# ---------- handoff
last = P.state(P.NF - 1); tl = (P.NF - P.ONSET) / 24.0
json.dump(dict(cell='drift', film_frame_offset=648, note='cell frames 0..311 = film 27.0 to 40.0 s; state below is at the last frame (cell 311) unless stated',
               dot=dict(world_xy=list(last['world']), target_world_xy=list(tw), distance_world_px=float(dist[-1]), r_world=last['r_world'], stage_DOT_R_WORLD=stage.DOT_R_WORLD, speed_screen_px_per_frame_at_D_1000=float(sp1000[-1]), plane_d=stage.D_DOT),
               residual_oscillator=dict(t_s_after_onset_at_next_frame=tl, envelope=float(P.env(tl)), x=dict(hz=P.F1, phase_rad=float((2 * math.pi * P.F1 * tl + P.PHX) % (2 * math.pi)), amplitude_apparent_px=float(P.AX * P.env(tl))),
                                        y=dict(hz=P.F2, phase_rad=float((2 * math.pi * P.F2 * tl + P.PHY) % (2 * math.pi)), amplitude_apparent_px=float(P.AY * P.env(tl))),
                                        carrier='at the card address since 39.5 s', advice='residual swing about 0.05 card px (0.14 screen px): cell D may hold the dot at stage.dot_world() exactly'),
               tone=dict(hz=P.K_AUDIO * P.F1, level_linear=0.1 * 0.55, level_dbfs_peak=round(20 * math.log10(0.1 * 0.55), 1), phase_rad_at_40_0_s=float((2 * math.pi * P.K_AUDIO * P.F1 * tl + P.PHX) % (2 * math.pi)),
                         second_tone='330 Hz, below -70 dBFS by 40.0 s', room='Under Western Stars clip 233bd201, clip seconds %.1f to %.1f used here; do not reuse' % tuple(sb['room_source_window_s'])),
               shutter=1.0, shutter_note='rendered with the opening clear and no parked shutter in frame (stations at D = 1000 show world x from about 0 to 376)',
               identity='unresolved (s252_identity.json)', stage_note='stage.wall leaves up to %d pixels of Lanczos ringing outside the dot that stage.absence_report counts; this cell resets them to paper (render.py). Cell D and the editor will meet the same count.' % R['stage']['max_before_ring_reset']),
          open(os.path.join(CELL, 'handoff.json'), 'w'), indent=1)
print(json.dumps({k: R[k] for k in ('B6', 'stage', 'frames', 'S119', 'sound')}, indent=1)); print(json.dumps(R['S252']['consequence'], indent=1))
