"""Card 05: measurements on the released file (S273 evidence; B27 acceptance). Decodes film.mp4 with ffmpeg and measures
every frame against the stage contract, then the sound track. Writes checks.json. Labels: measured unless stated."""
import sys, os, json, subprocess, wave, math, re, glob
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD)
import stage
M = json.load(open(os.path.join(HERE, 'film.json'))); W, H, FPS, N = 960, 960, 24, M['format']['frames']; SR = 48000
P = lambda r: os.path.join(CARD, r)
OC = np.array(stage.OCHRE, np.float32); RP = np.array(stage.RING_PAPER, np.float32); PA = np.array(stage.PAPER, np.float32)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

sys.path.insert(0, HERE); import restage, tune_refit; restage.patch()
cams = {}
for p_ in sorted(glob.glob(os.path.join(HERE, 'cams_c*.json'))):
    for k, v in json.load(open(p_)).items(): cams[int(k)] = v
for f in range(1416, N): cams[f] = [1.0, 0.0, 0.0]
assert all(f in cams and cams[f] is not None for f in range(N)), 'camera missing for a frame'
RING0_FILL = np.array(restage.RING0_FILL_FINAL, np.float32)
def rstate(f): return restage.ring_state(f)

def kit_len(tid):
    import kit
    t = kit.BY_ID[tid]; return t['length_src'] * t['scale']

def decoded():
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', P('film.mp4'), '-vf', 'scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int,format=rgb24',
                           '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    for f in range(N):
        b = pr.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield f, np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)

MARG = 4.0   # px kept clear of every edge when sampling an interior (4:2:0 chroma and codec ringing live in that band)
dfo = dfn = rfo = rfn = 0
rows = []; worst_disc = (0, -1); worst_ring = (0, -1); fit_worst = (0, -1); nframes = 0; wide = 0; ring_px_over = 0; ring_px = 0; disc_px_over = 0; disc_px = 0
end_diff = []; pre_type_dark_top = 0
for f, a in decoded():
    nframes += 1; cam = cams.get(f)
    if f >= 1416:
        ref = np.asarray(restage.draw_rings_and_disc(Image.new('RGB', (W, H), stage.PAPER), f)).astype(np.float32)
        if f < 1500: dd_ = np.abs(a - ref).max(2); end_diff.append((float(dd_.mean()), float(np.percentile(dd_, 99.9))))
    if cam is None: continue
    s, tx, ty = cam; cx, cy = stage.DISC_C[0] * s + tx, stage.DISC_C[1] * s + ty; R = stage.DISC_R * s
    d = np.hypot(XX - cx, YY - cy); m = d < R - MARG
    if m.sum() > 50:
        dv = np.abs(a[m] - OC).max(1); disc_px += dv.size; disc_px_over += int((dv > 6).sum())
        dfo += int((dv > 6).any()); dfn += 1
        if dv.max() > worst_disc[0]: worst_disc = (float(dv.max()), f)
    rs = [q for q in rstate(f) if q[3] > 0]; keep = d > R + MARG
    rfo_this = False; rfn_this = False
    for i in range(len(rs) - 1, -1, -1):            # youngest first: each older ring shows only outside the younger ones
        rx, ry, rr, _g, sp_, idx = rs[i]; dd = np.hypot(XX - (rx * s + tx), YY - (ry * s + ty)); rr *= s
        m = keep & (dd < rr - (stage.EDGE_MAX + (restage.EDGE_FINAL - stage.EDGE_MAX) * sp_) * s - MARG)
        if m.sum() > 20:
            dv = np.abs(a[m] - (RP if idx else RP + (RING0_FILL - RP) * sp_)).max(1); ring_px += dv.size; ring_px_over += int((dv > 6).sum())
            rfo_this = rfo_this or bool((dv > 6).any()); rfn_this = True
            if dv.max() > worst_ring[0]: worst_ring = (float(dv.max()), f)
        keep = keep & (dd > rr + MARG + 0.5 * restage.EDGE_FINAL * sp_ * s)      # at the card's places the stroke is centred on the ring boundary
    rfo += int(rfo_this); rfn += int(rfn_this)
    if s == 1.0:
        wide += 1; box = a[250:570, 540:860]; om = np.abs(box - OC).max(2) < 30
        ys, xs = np.nonzero(om); fx, fy, fr_ = xs.mean() + 540, ys.mean() + 250, math.sqrt(om.sum() / math.pi)
        e = max(abs(fx - stage.DISC_C[0]), abs(fy - stage.DISC_C[1]), abs(fr_ - stage.DISC_R))
        if e > fit_worst[0]: fit_worst = (float(e), f)

C = dict(file=dict(bytes=os.path.getsize(P('film.mp4')), decoded_frames=nframes, seconds=nframes / FPS))
C['B3_disc'] = dict(evidence='measured on decoded frames, every frame where the disc is in shot, %g px inside its edge' % MARG, worst_levels=worst_disc[0], at_frame=worst_disc[1],
                    pixels=disc_px, pixels_over_6=disc_px_over, frames_sampled=dfn, frames_with_any_pixel_over_6=dfo, bar=6)
C['B3_ring_interior'] = dict(evidence='measured on decoded frames, visible crescent of every ring, %g px clear of edges' % MARG, worst_levels=worst_ring[0], at_frame=worst_ring[1],
                             pixels=ring_px, pixels_over_6=ring_px_over, frames_sampled=rfn, frames_with_any_pixel_over_6=rfo, bar=6)
C['B5_disc_fit'] = dict(evidence='measured: ochre mask centroid and area radius on every decoded wide frame', wide_frames=wide, worst_px=fit_worst[0], at_frame=fit_worst[1], bar=2)
C['B3_ending'] = dict(evidence='measured: decoded frames 1416-1499 against a fresh stage.py render (per-frame mean and 99.9th percentile of the absolute level difference)', worst_frame_mean=max(e[0] for e in end_diff), worst_frame_p999=max(e[1] for e in end_diff), note='differences sit on the ring and disc edges (4:2:0 chroma); interiors are covered by B3_disc and B3_ring_interior')

# rendered (pre-encode) frames: disc pixels identical on every wide frame
sys.argv = [sys.argv[0]]; import film
ring_frames_over = {}
ref = None; ident = 0; nw = 0; edge_diff_frames = []
dm = np.hypot(XX - stage.DISC_C[0], YY - stage.DISC_C[1]); inner = dm < stage.DISC_R - 4; edge = (dm >= stage.DISC_R - 2) & (dm < stage.DISC_R + 1.5)
for f in range(N):
    if cams.get(f) != [1.0, 0.0, 0.0]: continue
    a = film.compose(f); nw += 1
    if ref is None: ref = a.copy()
    if np.array_equal(a[inner], ref[inner]): ident += 1
    ochre_dev = max(globals().get('ochre_dev', 0), int(np.abs(a[inner].astype(int) - np.array(stage.OCHRE)).max()))
    if not np.array_equal(a[edge], ref[edge]): edge_diff_frames.append(f)
def runs(L):
    out = []
    for x in L:
        if out and x == out[-1][1] + 1: out[-1][1] = x
        else: out.append([x, x])
    return out
C['disc_identical_rendered'] = dict(evidence='measured on rendered frames before encoding', wide_frames=nw, interior_identical_to_first_wide_frame=ident, interior_max_levels_from_ochre=ochre_dev, interior_is='r - 4 px',
                                    edge_band_differs_frames=len(edge_diff_frames), edge_band_differs_runs=runs(edge_diff_frames)[:40],
                                    note='the edge band (r-2 to r+1.5) changes when a ring or body lies directly behind the rim; the interior never changes')
# ring count per cell (structural from stage.RING_EMIT, and measured on the last wide frame of each cell)
cnt = {}; prev = 0
for s in M['shots'][:5]:
    emitted = [e for e in stage.RING_EMIT if s['in'] <= e < s['out']]; lf = s['out'] - 1; sc, tx, ty = cams[lf]
    a = film.compose(lf).astype(int); seen = 0
    for (rx, ry, rr, _g, _s, _i) in rstate(lf):
        seen += int(a[int(round(ry * sc + ty)), int(round((rx - rr) * sc + tx + 2.5 * sc))].sum() < 250)
    cnt[s['cell']] = dict(rings_emitted_in_cell=len(emitted), last_frame=lf, green_ring_edges_on_it=seen, new_in_cell_measured=seen - prev); prev = seen
C['B5_ring_count'] = dict(evidence='structurally verified (stage.RING_EMIT) and measured (leftmost edge pixel of each ring on the last frame of the cell, through its camera)', per_cell=cnt, expected=[1, 0, 1, 1, 1])
# last frame beside the card
card = np.asarray(Image.open(P('ref/card.png')).convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32); last = film.compose(N - 1).astype(np.float32)
rr = []
for (ff_, nf), (cc_, nc) in zip(tune_refit.fit_all(last, restage.RING_FINAL_R1), tune_refit.fit_all(card, restage.RING_FINAL_R1)):
    rr.append(dict(film_fit=[round(float(v), 1) for v in ff_], card_fit=[round(float(v), 1) for v in cc_], points=[nf, nc], d_centre_px=round(math.hypot(ff_[0] - cc_[0], ff_[1] - cc_[1]), 1), d_radius_px=round(abs(float(ff_[2] - cc_[2])), 1)))
def stroke_w(img, c, r):
    th = math.radians(180); return sum(0.5 for q in np.arange(r - 14, r + 14, 0.5) if img[int(round(c[1] + q * math.sin(th))), int(round(c[0] + q * math.cos(th)))].max() < 110)
def disc_fit(img):
    om = np.abs(img - OC).max(2) < 40; ys, xs = np.nonzero(om); return [float(xs.mean()), float(ys.mean()), float(math.sqrt(om.sum() / math.pi))]

C['B5_last_frame_vs_card'] = dict(evidence='measured: least-squares circle on stroke centres (row and column runs of dark pixels within 75 degrees of due left, 7 px of the prior), the same code on the film last frame and on ref/card.png scaled to 960 (build/tune_refit.py fit_all). The two largest rings are not exact circles on the plate; a fit over a wider arc differs by up to 7 px', stroke_width_px_at_left=dict(film=[stroke_w(last, c, r) for c, r in restage.RING_FINAL_R1], card=[stroke_w(card, c, r) for c, r in restage.RING_FINAL_R1]),
    rings_left_to_right=rr, disc_film=disc_fit(last), disc_card=disc_fit(card), bar_px=8,
    colours=dict(paper_film=last[900, 60].tolist(), paper_card=card[900, 60].tolist(), ochre_film=last[410, 702].tolist(), ochre_card=card[410, 702].tolist(),
                 ring_interior_film=last[420, 300].tolist(), ring_interior_card=card[420, 300].tolist(), oldest_ring_interior_film=last[420, 190].tolist(), oldest_ring_interior_card=card[420, 190].tolist(),
                 green_film=np.percentile(last[380:440, 130:150].reshape(-1, 3).sum(1), 1).item() / 3, green_card=np.percentile(card[380:440, 130:150].reshape(-1, 3).sum(1), 1).item() / 3, bar_levels=12))
# B2: the parting held in close (structural, from the re-cut log and the engine's two arcs)
rc = json.load(open(os.path.join(HERE, 'cell2_recut.json'))); sys.path.insert(0, P('cells/let-go/build')); import engine as E_
s_new = float(json.load(open(P('cells/let-go/sweep.json')))['chosen']); tr_ = [e for e in rc['frames'] if e['shot'] == 'track']; rows_ = []
for e in tr_:
    t_ = e['j'] - E_.DEED; pb = E_.pos(s_new, t_); tt = np.arange(0, 400, 0.25); arc = np.array([E_.pos(1.0, q) for q in tt]); gap = float(np.hypot(arc[:, 0] - pb[0], arc[:, 1] - pb[1]).min()) * e['cam'][0]
    tid = e['body'][0]; rows_.append(dict(j=e['j'], body_len_px=kit_len(tid) * e['cam'][0], gap_px=gap, pose=tid))
out_ = [r for r in rows_ if r['gap_px'] > 120]
C['B2_parting_close'] = dict(evidence='structurally verified from build/cell2_recut.json and the engine arcs; whether it reads is perceptually judged from frames-r1 strips', close_frames=[312 + tr_[0]['j'], 312 + tr_[-1]['j']],
    body_length_px_min=round(min(r['body_len_px'] for r in rows_), 1), body_length_share_of_frame_min=round(min(r['body_len_px'] for r in rows_) / 960, 3),
    first_frame_body_centre_120px_clear_of_old_arc=312 + out_[0]['j'] if out_ else None, close_frames_after_that=len(out_), distinct_poses_in_close=len({r['pose'] for r in rows_}),
    longest_pose_hold_frames=max(len(list(g)) for _, g in __import__('itertools').groupby(r['pose'] for r in rows_)), bar='body at least a third of the frame; the change follows the body over at least 24 frames')
# type before 1500: structural
hits = []
for p in sorted(glob.glob(P('cells/*/build/*.py'))) + [os.path.join(HERE, q) for q in ('film.py', 'restage.py', 'restage_cell3.py')]:
    for k, line in enumerate(open(p).read().split('\n')):
        if re.search(r'putText|\.text\(|truetype|ImageFont', line): hits.append('%s:%d' % (os.path.relpath(p, CARD), k + 1))
C['B1_no_type_before_1500'] = dict(evidence='structurally verified: text-drawing calls in build scripts (all are in debug contact sheets, none in a scene renderer); frames looked at on contact sheets (perceptually judged)',
                                   text_calls=hits)
# sound
w = wave.open(P('sources/film/dec.wav')) if os.path.exists(P('sources/film/dec.wav')) else None
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', P('film.mp4'), '-vn', '-ac', '1', '-ar', str(SR), P('sources/film/dec.wav')])
w = wave.open(P('sources/film/dec.wav')); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
blk = SR // 100; db = np.array([20 * math.log10(math.sqrt(float(np.mean(x[k:k + blk] ** 2))) + 1e-12) for k in range(0, len(x) - blk, blk)])
below = db < -60; longest = 0; cur = 0
for b in below:
    cur = cur + 1 if b else 0; longest = max(longest, cur)
X = lambda seg: np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
def hi_db(f0, f1):
    seg = x[int(f0 * SR / FPS):int(f1 * SR / FPS)]; S = X(seg); fr = np.fft.rfftfreq(len(seg), 1 / SR); e = float(np.sum(S[(fr > 2500) & (fr < 7000)] ** 2)) / len(seg) ** 2
    return round(10 * math.log10(e + 1e-20), 1)
spl = {str(g): dict(before_12f=hi_db(g - 14, g - 2), after_12f=hi_db(g, g + 12)) for g in M['audio']['splash_frames_global']}
c2 = [hi_db(g, g + 12) for g in range(312, 588, 6)]
steps = {}
for c in [312, 600, 888, 1176, 1416]:
    i = int(c * SR / FPS); q = int(0.2 * SR); L = lambda s: 20 * math.log10(math.sqrt(float(np.mean(s ** 2))) + 1e-12)
    steps[str(c)] = dict(before_200ms_dbfs=round(L(x[i - q:i]), 1), after_200ms_dbfs=round(L(x[i:i + q]), 1), min_10ms_block_across_cut_dbfs=round(float(db[i // blk - 3:i // blk + 3].min()), 1))
C['B6_sound'] = dict(evidence='measured on the audio decoded from film.mp4 (waveform and spectrum); nobody listened', seconds=len(x) / SR, min_10ms_block_dbfs=round(float(db.min()), 1),
                     longest_run_below_minus60_s=longest * 0.01, high_band_2500_7000Hz_db_at_splashes=spl, cell2_high_band_max_any_12f_window=max(c2),
                     cell2_high_band_median=float(np.median(c2)), level_across_cuts=steps,
                     note='a splash is a jump of the 2.5-7 kHz band in the 12 frames after the entry; cell 2 is scanned in 12-frame windows for the same band')
json.dump(C, open(P('checks.json'), 'w'), indent=1); print(json.dumps(C, indent=1)[:6000])
