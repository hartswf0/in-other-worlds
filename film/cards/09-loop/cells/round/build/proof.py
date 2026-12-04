#!/usr/bin/env python3
"""Measurements for proof.md. Reads sources/round/run.json, state/line.json, clip.mp4. Writes proof_numbers.json."""
import os, sys, json, math, subprocess, glob
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import rig, perform, score
CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL)); SRC = os.path.join(CARD, 'sources', 'round')
run = json.load(open(os.path.join(SRC, 'run.json'))); poses = run['poses']; shots = run['shots']
line = [s for s in json.load(open(os.path.join(CARD, 'state', 'line.json'))) if s.get('cell') == 'round']
out = {}
def zof(f):
    for a, b, k in shots:
        if a <= f < b: return 0.75 if k == 'close' else 0.5
# ---- B23
live = [p for p in poses if not p['gone']]
d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
l0 = [d(p['P'], p['W']) for p in live]; l1 = [d(p['W'], p['G']) for p in live]; l2 = [d(p['G'], p['tip']) for p in live]
err_c = [d(p['tip'], p['target']) for p in live if p['contact']]; err_all = [d(p['tip'], p['target']) for p in live]
out['B23'] = dict(bone_len_range_px=dict(heel=[min(l0), max(l0)], hand=[min(l1), max(l1)], pencil=[min(l2), max(l2)]),
                  bone_len_max_dev_px=max(np.ptp(l0), np.ptp(l1), np.ptp(l2)),
                  tip_to_ik_target_px=dict(contact_frames_max=max(err_c), all_frames_max=max(err_all), frames_over_2px=[p['f'] for p in live if d(p['tip'], p['target']) > 2.0]),
                  workspace=rig.workspace_extent())
# ink under the point: every contact frame's last ink sample is where the rig's point is
by_f = {}
for s in line: by_f[s['frame']] = s
out['B23']['ink_vs_point_px_max'] = max(d((by_f[p['f']]['x'], by_f[p['f']]['y']), p['tip']) for p in live if p['contact'] and p['f'] in by_f)
pops = []
for e in run['events']:
    if 'transition' not in e: continue
    f = e['frame']
    for g in (f - 1,):                        # how far the first incoming frame departs from the outgoing motion carried on
        if g < 1 or g + 1 >= len(poses) or poses[g + 1]['gone'] or poses[g]['gone']: continue
        z = zof(g)
        for j in ('P', 'W', 'G', 'tip'):
            a, b, c = poses[g - 1][j], poses[g][j], poses[g + 1][j]
            pops.append((math.hypot(c[0] - 2 * b[0] + a[0], c[1] - 2 * b[1] + a[1]) * z, e['transition'], g, j))
pops.sort(reverse=True)
worst = {}
for v, t, g, j in pops: worst.setdefault(t, (v, g, j))
out['B23']['transition_pop'] = dict(definition='distance between each joint (heel plant, wrist, grip, point) on the first frame of the incoming clip and where the last per-frame motion of the outgoing clip would have carried it, in screen px at the shot scale',
                                    max_px=pops[0][0], worst_by_transition={t: dict(px=v, frame=g, joint=j) for t, (v, g, j) in worst.items()}, limit=6.0, passed=pops[0][0] <= 6.0)
acc = [(math.hypot(poses[g+1][j][0]-2*poses[g][j][0]+poses[g-1][j][0], poses[g+1][j][1]-2*poses[g][j][1]+poses[g-1][j][1])*zof(g), g, j, poses[g]['clip']) for g in range(1, len(poses)-1) if not poses[g+1]['gone'] for j in ('P','W','G','tip')]
acc.sort(reverse=True)
out['B23']['largest_in_clip_acceleration'] = dict(px=acc[0][0], frame=acc[0][1], joint=acc[0][2], clip=acc[0][3], note='authored motion inside a clip (the hand swinging to its next plant), not a transition pop; reported so it can be disputed')
out['B23']['clips'] = sorted(set(p['clip'] for p in poses)); out['B23']['transitions'] = [e for e in run['events'] if 'transition' in e]
st = run['stats']
out['B23']['hand_width_px_close'] = dict(min=min(s['hand_w'] for s in st if s['shot'] == 'close' and s['hand_w']), median=float(np.median([s['hand_w'] for s in st if s['shot'] == 'close' and s['hand_w']])))
out['B23']['hand_width_px_wide'] = float(np.median([s['hand_w'] for s in st if s['shot'] == 'wide' and s['hand_w']]))
# ---- S020
out['S020'] = dict(ranges=score.check_ranges(line))
fdir = os.path.join(SRC, 'frames-main')
dec = os.path.join(SRC, 'decoded'); os.makedirs(dec, exist_ok=True)
for p in glob.glob(os.path.join(dec, '*.png')): os.remove(p)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(CELL, 'clip.mp4'), '-start_number', '0', os.path.join(dec, '%04d.png')], check=True)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(CELL, 'clip.mp4'), '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout
aud = np.frombuffer(raw, np.float32).astype(np.float64); mix = np.load(os.path.join(SRC, 'mix.npy'))
strokes = {}
for s in line: strokes.setdefault(s['stroke'], s)
first = sorted(strokes.values(), key=lambda s: s['i'])
cues = [('point meets paper (first ink)', first[0]), ('line resumes after the first re-plant', first[1]), ('drag into the dot begins', first[-1])]
res = []
for name, s in cues:
    a, _ = score.sample_range(s); f = s['frame']
    w = 6000; L = 4800
    ref = mix[max(0, a - w):a + w]
    best = None
    for lag in range(-L, L + 1, 1):
        lo = max(0, a - w) + lag
        if lo < 0 or lo + len(ref) > len(aud): continue
        c = float(np.dot(ref, aud[lo:lo + len(ref)]))
        if best is None or c > best[0]: best = (c, lag)
    # picture: which decoded frame is closest to the rendered cue frame
    r = cv2.imread(os.path.join(fdir, '%04d.png' % f)).astype(np.float32)
    mse = {g: float(((cv2.imread(os.path.join(dec, '%04d.png' % g)).astype(np.float32) - r) ** 2).mean()) for g in range(max(0, f - 3), min(264, f + 4))}
    gbest = min(mse, key=mse.get)
    res.append(dict(cue=name, ink_index=s['i'], frame=f, audio_sample=a, audio_lag_samples=best[1], picture_frame_found=gbest, picture_lag_frames=gbest - f,
                    image_to_sound_offset_frames=(best[1] / 2000.0) - (gbest - f)))
out['S020']['offsets_after_encode'] = res
out['S020']['max_abs_offset_frames'] = max(abs(r['image_to_sound_offset_frames']) for r in res)
probe = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,duration,sample_rate:format=size,duration', '-of', 'json', os.path.join(CELL, 'clip.mp4')], capture_output=True, text=True).stdout
out['delivery'] = json.loads(probe)
# sound continuity: longest stretch below -50 dBFS (50 ms windows)
win = 2400; rms = np.array([np.sqrt((aud[i:i + win] ** 2).mean()) for i in range(0, len(aud) - win, win)])
db = 20 * np.log10(np.maximum(rms, 1e-9)); runlen = 0; worst_run = 0
for v in db:
    runlen = runlen + 1 if v < -50 else 0; worst_run = max(worst_run, runlen)
out['sound'] = dict(longest_below_minus50dBFS_s=worst_run * win / 48000.0, rms_db_min=float(db.min()), rms_db_median=float(np.median(db)), rms_db_max=float(db.max()))
# tone breaks at lifts: tone stem energy in contact vs lifted frames
import wave
w = wave.open(os.path.join(SRC, 'toneA.wav')); tA = np.frombuffer(w.readframes(w.getnframes()), '<i2') / 32767.0
cf = set(s['frame'] for s in line)
e_c = np.mean([np.sqrt((tA[f * 2000:(f + 1) * 2000] ** 2).mean()) for f in range(264) if f in cf])
lifted = [p['f'] for p in poses if p['clip'] == 'lift_replant' and p['f'] not in cf and (p['f'] - 1) not in cf]
e_l = np.mean([np.sqrt((tA[f * 2000:(f + 1) * 2000] ** 2).mean()) for f in lifted]) if lifted else None
out['S020']['tone_rms_contact_vs_lifted'] = [float(e_c), None if e_l is None else float(e_l)]
w = wave.open(os.path.join(SRC, 'toneB.wav')); tB = np.frombuffer(w.readframes(w.getnframes()), '<i2') / 32767.0
envA = np.array([np.sqrt((tA[f * 2000:(f + 1) * 2000] ** 2).mean()) for f in range(264)]); envB = np.array([np.sqrt((tB[f * 2000:(f + 1) * 2000] ** 2).mean()) for f in range(264)])
out['S020']['mapping_A_vs_B'] = dict(envelope_correlation=float(np.corrcoef(envA, envB)[0, 1]),
                                     note='same score, two mappings: A pitch from oscillator phase and level from width; B pulse rate from heading and pulse width from line width')
# pitch at the first and last ring samples (mapping A)
ring_s = [s for s in line if s['speed'] > 0.5]
f0 = perform.PENCIL['tone_f0']; pit = lambda s: f0 * 2 ** (2.0 * (1 - math.cos(s['osc'])) / 2 / 12)
out['S020']['pitch_hz'] = dict(start=pit(line[0]), far_side=max(pit(s) for s in line), end=pit(line[-1]))
# ---- B3 absence, from the closing wide shot
cut = shots[-1][0]
ink = score.render_ink(line, (perform.C[0] + 150.0, perform.C[1], 0.5), 960)
paper = (np.abs(ink.astype(int) - np.array(score.PAPER[::-1])).sum(2) < 30).astype(np.uint8)
n, lab = cv2.connectedComponents(paper)
border = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
comps = [(int((lab == k).sum()), k) for k in range(1, n) if k not in border]
comps.sort(reverse=True); interior = lab == comps[0][1]
rows = []
for f in range(cut, 264):
    im = cv2.imread(os.path.join(fdir, '%04d.png' % f)); hp = os.path.join(fdir, 'hm_%04d.npy' % f)
    hm = np.load(hp) if os.path.exists(hp) else np.zeros((960, 960), bool)
    pf = float((np.abs(im.astype(int) - np.array(score.PAPER[::-1])).sum(2) < 30)[interior].mean())
    rows.append(dict(f=f, photographic_px_inside=int((hm & interior).sum()), paper_fraction=pf))
out['B3'] = dict(closing_wide_frames=[cut, 263], enclosed_regions=len(comps), interior_px=comps[0][0], other_enclosed_px=[c[0] for c in comps[1:]],
                 max_photographic_px_inside=max(r['photographic_px_inside'] for r in rows), min_paper_fraction=min(r['paper_fraction'] for r in rows),
                 hand_gone_from=next((p['f'] for p in poses if p['gone']), None), frames_line_and_paper_only=sum(1 for p in poses if p['gone']), frames_with_no_hand_pixel_at_end=next(i for i, s_ in enumerate(reversed(run['stats'])) if s_['hand_px'] > 0),
                 frames_with_photographic_px_inside=[r for r in rows if r['photographic_px_inside'] > 0])
# ---- B4: distinct frames, mattes
prev = None; diffs = []
for f in range(264):
    g = cv2.imread(os.path.join(fdir, '%04d.png' % f), 0).astype(np.float32)
    if prev is not None: diffs.append(float(np.abs(g - prev).mean()))
    prev = g
gone = out['B3']['hand_gone_from']
out['B4'] = dict(distinct_source_mattes_used=len(set((1 + (f % 230) if (f % 230) < 116 else 231 - (f % 230)) for f in range(gone))),
                 identical_consecutive_frames_before_hand_gone=sum(1 for i, v in enumerate(diffs) if v < 1e-6 and i + 1 < gone),
                 min_frame_diff_before_hand_gone=min(diffs[:gone - 1]))
# widths
ws = [s['width'] for s in line]
out['line'] = dict(samples=len(line), width_min=min(ws), width_max=max(ws), ratio=max(ws) / min(ws), strokes=len(strokes))
json.dump(out, open(os.path.join(CELL, 'proof_numbers.json'), 'w'), indent=1)
print(json.dumps(out, indent=1)[:6000])
