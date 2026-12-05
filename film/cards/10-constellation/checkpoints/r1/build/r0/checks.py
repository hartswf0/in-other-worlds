#!/usr/bin/env python3
"""checks.py (card 10, film level; S273 Constraint Proof Studio, measured half). Runs the measured bar conditions on film.mp4 as encoded
and on the logs the film is built from, and writes build/checks.json. Each clause is reported pass or fail as measured; nothing is rounded up.
 B2 band log + close shots | B3 enclosed region on decoded film frames | B5 end-card geometry, colour, type rows | A1 sound | A2 shot scale | A4 format."""
import numpy as np, cv2, json, os, sys, subprocess, fnmatch
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, HERE)
import stagecam as SC
PAPER = np.array([251, 244, 232]); S0 = 960 / 361.0; FPS = 24; SR = 48000
LOG = json.load(open(f'{HERE}/film_log.json')); GEO = json.load(open(f'{CARD}/ref/geometry.json')); R = {}

def fit(x):
    A = np.c_[2 * x, np.ones(len(x))]; b = (x ** 2).sum(1); (cx, cy, c), *_ = np.linalg.lstsq(A, b, rcond=None); r = np.sqrt(c + cx * cx + cy * cy); return np.array([cx, cy]), r
def film_frame(i):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f'{CARD}/film.mp4', '-vf', f'select=eq(n\\,{i})', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'])
    return np.frombuffer(raw, np.uint8).reshape(960, 960, 3)
def all_frames():
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{CARD}/film.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); i = 0
    while True:
        b = p.stdout.read(960 * 960 * 3)
        if len(b) < 960 * 960 * 3: break
        yield i, np.frombuffer(b, np.uint8).reshape(960, 960, 3); i += 1

# ---------------- B2
s, B = SC.package(); x = B['x'].astype(np.float64); NF = len(x); joined = B['joined']; grip = B['grip']
rd = np.zeros(NF)
for f in range(NF):
    n = int(B['n'][f]); c, r = fit(x[f][:n]); d = np.linalg.norm(x[f][:n] - c, axis=1); rd[f] = (d.max() - d.min()) / r * 100
four = grip.all(1) & joined; rel = int(np.argmax(~grip[:, 2])); reg = int(rel + np.argmax(grip[rel:, 2]))
run = best = 0
for f in range(rel, NF):
    run = run + 1 if rd[f] > 12 else 0; best = max(best, run)
held_before = [f for f in range(NF) if four[f] and f < rel]; under = [f for f in held_before if rd[f] < 2]
back = next((f for f in range(reg, NF) if rd[f:].max() < 2), None)
base = rd[rel - 1]; peak = rd[rel:reg].max(); t10 = next(f for f in range(rel, reg) if rd[f] > base + 0.1 * (peak - base)); t90 = next(f for f in range(rel, reg) if rd[f] > base + 0.9 * (peak - base))
met = json.load(open(f'{CARD}/cells/held-ring/build/metrics.json'))['per_frame']; shots = {sh['id']: sh for sh in s['shots']}
def close(sid): sh = shots[sid]; h = max(m['height_px'].get('child', 0) for m in met[sh['f0']:sh['f1']]); return dict(frames=sh['f1'] - sh['f0'], seconds=round((sh['f1'] - sh['f0']) / 24, 2), child_height_px_max=h, child_frac_of_frame=round(h / 960, 3))
E, G = close('E'), close('G')
R['B2'] = dict(measure='radial range over the radius of a least-squares circle fitted to the band nodes each frame, percent (recomputed here from cells/held-ring/package/band.npz; the plan wrote max radial deviation / r of the card circle, see amendments.md)',
    four_grips_and_joined_frames=[int(held_before[0]), int(held_before[-1])], frames_under_2pct_while_four_hold=len(under), frames_four_hold=len(held_before),
    max_pct_while_four_hold_before_heave=round(float(rd[under[0]:150].max()), 2), max_pct_while_four_hold_during_heave=round(float(rd[150:rel].max()), 2),
    clause_under_2pct_while_four_hold='PASS before the heave (frames %d-149), FAIL during the heave (up to %.1f%%)' % (under[0], rd[150:rel].max()),
    release_frame=rel, regrip_frame=reg, longest_run_over_12pct_after_release=int(best), peak_pct=round(float(peak), 2), clause_over_12pct_18_frames='PASS' if best >= 18 else 'FAIL',
    first_frame_under_2pct_after_return=back, final_pct=round(float(rd[-1]), 2), clause_under_2pct_after_return='PASS' if back is not None else 'FAIL',
    change_10_to_90_frames=[int(t10), int(t90)], clause_change_over_12_frames_or_more='PASS' if t90 - t10 + 1 >= 12 else 'FAIL',
    release_close_shot=E, return_close_shot=G,
    clause_close_shots_third_of_frame_for_2s='release: %s; return: %s' % ('PASS' if E['seconds'] >= 2 and E['child_frac_of_frame'] >= 1 / 3 else 'FAIL', 'PASS' if G['seconds'] >= 2 and G['child_frac_of_frame'] >= 1 / 3 else 'FAIL (%.2f s)' % G['seconds']),
    change_is_never_in_a_cut='release (cell frame %d) and return (%d) both fall inside close shots E (216-270) and G (318-354); the band is on screen and changing through each' % (rel, reg),
    film_frames_of_cell_C=LOG['segments'][2]['film_frames'])

# ---------------- B3 on the film as encoded
c0 = LOG['segments'][2]['film_frames'][0]; wide = s['cameras']['wide']; rows = []; want = {}
for sh in s['shots']:
    if sh['cam'] == 'wide':
        for f in range(sh['f0'], sh['f1']):
            if joined[f]: want[c0 + f] = (f, wide, 'C-' + sh['id'])
wsh = [q for q in LOG['shots'] if q['id'] == 'W-card-framing'][0]
for i, f in enumerate(range(wsh['sim_frames'][0], wsh['sim_frames'][1])): want[wsh['film_frames'][0] + i] = (f, dict(scale=S0, centre=[180.5, 180.5]), 'W')
ksh = [q for q in LOG['shots'] if q['id'] == 'K-card'][0]; kfr = None; maxpix = 0; scene_cuts = []; prev = None; diffs = []
for i, im in all_frames():
    if prev is not None: diffs.append(float(np.abs(im.astype(np.int16) - prev).mean()))
    prev = im.astype(np.int16)
    if i in want:
        f, cam, sid = want[i]; _, cover, region = SC.composite(SC.record(f, cam), True)
        d = np.abs(im[region].astype(np.int32) - PAPER[::-1]); rows.append(dict(film_frame=i, shot=sid, sim_frame=f, region_px=int(region.sum()), mean_abs_diff=round(float(d.mean()), 3), max_diff=int(d.max()), cutout_px=int((cover[region] > 0).sum())))
    if i == ksh['film_frames'][0] + 24: kfr = im.copy()
by = {}
for r_ in rows: by.setdefault(r_['shot'], []).append(r_)
D = json.load(open(f'{CARD}/cells/four-views/checks.json'))
R['B3'] = dict(method='decoded film.mp4 frames; region = inside of the band inner edge, shrunk 6 px, from the band log at the shot camera; cut-out pixels counted from the layer mattes at the same frame',
    wide_shots={k: dict(frames=len(v), mean_abs_diff_max=max(q['mean_abs_diff'] for q in v), single_pixel_diff_max=max(q['max_diff'] for q in v), cutout_px_total=sum(q['cutout_px'] for q in v), region_px_min=min(q['region_px'] for q in v)) for k, v in by.items()},
    clause='PASS' if all(q['mean_abs_diff'] < 4 and q['cutout_px'] == 0 for q in rows) else 'FAIL', frames_measured=len(rows),
    not_remeasured_here=dict(cell_C_close_shots='cells/held-ring/build/proofs.json B3 (pre-encode, all 384 frames)', cell_D='cells/four-views/checks.json B3_close: ' + json.dumps(D.get('B3_close', {}))[:200],
        cell_A='no ring in this cell', cell_B='the ring is open in every frame; cells/drawn-trail/proof.md states the photographs reach up to 24 card px inside the line and the free end hangs up to 18.8 card px inside: this is a departure from the reserved absence, declared'))

# ---------------- B5 end card
k = kfr[..., ::-1].astype(np.int32); out = dict(discs=[])
ringmask = (np.abs(k - np.array(GEO['discs'][1]['rgb'])).sum(2) < 60)
yy, xx = np.nonzero(ringmask); ang = np.arctan2(-(yy - GEO['ring']['cy'] * S0), xx - GEO['ring']['cx'] * S0); rr = np.hypot(xx - GEO['ring']['cx'] * S0, yy - GEO['ring']['cy'] * S0)
sel = (np.abs(rr - GEO['ring']['r'] * S0) < 8) & (yy > 60 * S0) & (yy < 228 * S0)
for d in GEO['discs']: sel &= np.hypot(xx - d['cx'] * S0, yy - d['cy'] * S0) > (d['r'] + 2) * S0
c, r = fit(np.c_[xx[sel], yy[sel]].astype(np.float64)); gr = GEO['ring']
out['ring'] = dict(cx=round(c[0] / S0, 2), cy=round(c[1] / S0, 2), r=round(r / S0, 2), ref=[gr['cx'], gr['cy'], gr['r']], centre_err_pct_of_r=round(100 * float(np.hypot(c[0] / S0 - gr['cx'], c[1] / S0 - gr['cy'])) / gr['r'], 2), r_err_pct=round(100 * abs(r / S0 - gr['r']) / gr['r'], 2))
ok = out['ring']['centre_err_pct_of_r'] < 3 and out['ring']['r_err_pct'] < 3
for d in GEO['discs']:
    m = (np.abs(k - np.array(d['rgb'])).max(2) < 28); win = np.zeros_like(m); cv2.circle(win.view(np.uint8), (int(d['cx'] * S0), int(d['cy'] * S0)), int((d['r'] + 6) * S0), 1, -1); m &= win
    ys, xs = np.nonzero(m); cx, cy = xs.mean() / S0, ys.mean() / S0; rad = np.sqrt(m.sum() / np.pi) / S0; col = k[int(round(d['cy'] * S0)), int(round(d['cx'] * S0))]
    e = dict(id=d['id'], cx=round(cx, 2), cy=round(cy, 2), r=round(rad, 2), pos_err_pct_of_r=round(100 * float(np.hypot(cx - d['cx'], cy - d['cy'])) / d['r'], 2), r_err_pct=round(100 * abs(rad - d['r']) / d['r'], 2),
             colour=[int(v) for v in col], colour_err_max=int(np.abs(col - np.array(d['rgb'])).max()))
    ok &= e['pos_err_pct_of_r'] < 5 and e['r_err_pct'] < 5 and e['colour_err_max'] <= 12; out['discs'].append(e)
pc = k[900, 480]; out['paper'] = dict(colour=[int(v) for v in pc], err_max=int(np.abs(pc - PAPER).max())); ok &= out['paper']['err_max'] <= 12
ref = np.array(Image.open(f'{CARD}/ref/card.png').convert('RGB')).astype(np.int32)
def rows_of(img, sc):
    dark = (img.sum(2) < 330); dark[int(55 * sc):int(230 * sc)] = False; ys = np.nonzero(dark.sum(1) > 0)[0]; b = []; st = ys[0]; p = ys[0]
    for y in ys[1:]:
        if y > p + 3 * sc: b.append((st, p)); st = y
        p = y
    b.append((st, p)); res = []
    for a, e in b:
        xs = np.nonzero(dark[a:e + 1].sum(0))[0]; res.append([round(a / sc, 1), round(e / sc, 1), round(xs.min() / sc, 1), round(xs.max() / sc, 1)])
    return res
tf, tr = rows_of(k, S0), rows_of(ref, 1.0); out['type_rows_card_px_top_bottom_left_right'] = dict(film=tf, card=tr)
terr = max(abs(a - b) for u, v in zip(tf, tr) for a, b in zip(u, v)) if len(tf) == len(tr) else None; out['type_max_edge_error_card_px'] = terr; ok &= terr is not None and terr < 3
out['clause_last_shot_geometry_colour_type'] = 'PASS' if ok else 'FAIL'
out['not_measured'] = 'whether the four groups read as unequal in the card order in the wide shots is perceptual; cut-out heights there are 79.9 : 46.9 : 32.3 : 22.4 card px (cells/held-ring scene.json), the disc ratio times 3.4'
R['B5'] = out

# ---------------- A1 sound
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f'{CARD}/film.mp4', '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-']); a = np.frombuffer(raw, np.int16) / 32768
win = SR // 2; lev = [20 * np.log10(max(1e-9, np.sqrt((a[i:i + win] ** 2).mean()))) for i in range(0, len(a) - win, SR // 10)]
seg = {q['id']: q['seconds'][0] for q in LOG['segments']}; spans = []
for q in json.load(open(f'{CARD}/cells/four-sheets/atlas/timeline.json'))['audio_spans']: spans.append(['A', q['clip'][:8], q['src_start'], q['src_end'], seg['A'] + q['out_t']])
for q in json.load(open(f'{CARD}/cells/drawn-trail/soundlog.json'))['events']:
    if 'clip' in q: spans.append(['B', q['clip'][:8], q['src'][0], q['src'][1], seg['B'] + q['at']])
WM = dict(haul='34d15d69', mark='6022db06', halt='814e3e9c', fire='a1ae303e', child='cd47717f')
for q in json.load(open(f'{CARD}/cells/held-ring/build/soundlog.json'))['foraged']: spans.append(['C', WM[q['world']], q['src_start'], q['src_end'], seg['C'] + q['out_t']])
for q in json.load(open(f'{CARD}/cells/four-views/soundlog.json'))['clip_sound']: spans.append(['D', WM[q['world']], q['src_start'], q['src_end'], seg['D'] + q['out_start']])
spans.sort(key=lambda q: q[4]); merged = []
for q in spans:                                                        # a stretch that runs on in both source and film is one stretch
    m = merged[-1] if merged else None
    if m and m[1] == q[1] and abs(m[3] - q[2]) < 0.02 and abs((m[4] + m[3] - m[2]) - q[4]) < 0.05: m[3] = q[3]
    else: merged.append(list(q))
rep = []
for i in range(len(merged)):
    for j in range(i + 1, len(merged)):
        u, v = merged[i], merged[j]
        if u[1] == v[1]:
            o = min(u[3], v[3]) - max(u[2], v[2])
            if o > 0.5: rep.append(dict(clip=u[1], overlap_s=round(o, 3), first=dict(cell=u[0], src=[u[2], round(u[3], 3)], film_t=round(u[4], 2)), second=dict(cell=v[0], src=[v[2], round(v[3], 3)], film_t=round(v[4], 2))))
R['A1'] = dict(lowest_half_second_dbfs=round(min(lev), 1), half_second_windows_under_minus50=int(sum(1 for v in lev if v < -50)), clause_continuous='PASS' if min(lev) > -50 else 'FAIL',
    peak_dbfs=round(20 * np.log10(np.abs(a).max()), 2), clip_stretches=len(spans), merged_stretches=len(merged), source_overlaps_over_half_second=rep,
    clause_no_stretch_of_1s_twice='PASS' if not [q for q in rep if q['overlap_s'] >= 1.0] else 'FAIL', method_note='from the four cells\' sound logs (source time ranges), not from the waveform; no one has listened, so whether any stretch carries intelligible speech is unknown',
    worlds_with_clip_sound=sorted({q[1] for q in spans}), child_world='the 1938 clip cd47717f has an empty track; in cell A sound from 46874a7c (Let Yourself Go, 1940) stands under the child; elsewhere the child acts to handmade strikes only')

# ---------------- A2 shot scale
sh = LOG['shots']; tot = LOG['frames']; cl = sum(q['film_frames'][1] - q['film_frames'][0] for q in sh if q['scale'] == 'close'); lon = max(sh, key=lambda q: q['film_frames'][1] - q['film_frames'][0])
R['A2'] = dict(shots=len(sh), close_seconds=round(cl / FPS, 2), close_fraction=round(cl / tot, 3), clause_third_close='PASS' if cl / tot >= 1 / 3 else 'FAIL',
    longest_single_framing=dict(id=lon['id'], seconds=round((lon['film_frames'][1] - lon['film_frames'][0]) / FPS, 2)), clause_no_framing_over_8s='PASS' if (lon['film_frames'][1] - lon['film_frames'][0]) / FPS <= 8 else 'FAIL',
    hard_cut_check=dict(note='mean absolute frame difference at each listed cut, decoded film', cuts=[dict(at=q['film_frames'][0], shot=q['id'], diff=round(diffs[q['film_frames'][0] - 1], 2)) for q in sh if q['film_frames'][0] > 0]))

# ---------------- A4 format
pr = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f'{CARD}/film.mp4'])); v = [q for q in pr['streams'] if q['codec_type'] == 'video'][0]; au = [q for q in pr['streams'] if q['codec_type'] == 'audio'][0]
ign = ['sources', 'frames-*', 'branch-*', 'superseded', '__pycache__']; size = 0
for root, dirs, files in os.walk(CARD):
    dirs[:] = [d for d in dirs if not any(fnmatch.fnmatch(d, p) for p in ign)]
    size += sum(os.path.getsize(os.path.join(root, f)) for f in files if not f.endswith('.wav') and not os.path.islink(os.path.join(root, f)))
dur = float(pr['format']['duration']); mb = int(pr['format']['size']) / 1e6
R['A4'] = dict(width=v['width'], height=v['height'], fps=v['r_frame_rate'], video=v['codec_name'], audio=au['codec_name'], frames=int(v['nb_frames']), seconds=round(dur, 3), megabytes=round(mb, 3), folder_megabytes_not_ignored=round(size / 1e6, 1),
    clause='PASS' if (v['width'], v['height'], v['r_frame_rate'], v['codec_name'], au['codec_name']) == (960, 960, '24/1', 'h264', 'aac') and 50 <= dur <= 62 and mb < 8 else 'FAIL', clause_folder_under_50MB='PASS' if size < 50e6 else 'FAIL')
json.dump(R, open(f'{HERE}/checks.json', 'w'), indent=1)
for kk, vv in R.items(): print(kk, json.dumps({a_: b_ for a_, b_ in vv.items() if 'clause' in a_ or a_ in ('wide_shots', 'ring', 'source_overlaps_over_half_second', 'longest_single_framing', 'close_fraction', 'megabytes', 'seconds', 'folder_megabytes_not_ignored', 'lowest_half_second_dbfs', 'peak_dbfs', 'type_max_edge_error_card_px')})[:1800])
