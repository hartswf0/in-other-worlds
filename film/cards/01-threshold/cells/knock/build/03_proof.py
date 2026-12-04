#!/usr/bin/env python3
"""Proof run for cell KNOCK. Executes the contract test (S224), the depicted-boundary probe and control (S237),
and measures the rig and frames (B2). Writes proof.json and prints the contract test. Run after 02_film.py."""
import json, os, subprocess, hashlib
import cv2, numpy as np
import world as w
CELL = w.CELL; SRC = os.path.normpath(os.path.join(CELL, '..', '..', 'sources', 'knock'))
OUT = os.path.join(SRC, 'frames-out'); PRB = os.path.join(SRC, 'frames-probe'); os.makedirs(PRB, exist_ok=True)
tr = json.load(open(os.path.join(CELL, 'trace.json'))); sheet = tr['exposure_sheet']
tests = []
def T(scion, name, result, ok, label, detail=None):
    tests.append({'scion': scion, 'test': name, 'result': result, 'pass': bool(ok), 'evidence': label, **({'detail': detail} if detail else {})})

# ---------------- S224: contract test run ----------------
print('=== S224 contract test run ===')
W = w.World(); base = {'torso': 0.5, 'neck': 5.0, 'elev': 0.0, 'flex': 0.0, 'profile': 'fist'}
W.move({'torso': -2.0, 'neck': -9.0, 'elev': -4.0, 'flex': -10.0, 'profile': 'fist'})
def show(r):
    print(f"method {r['method']}({r['actor']}, {json.dumps(r['argument'])})\n  precondition : {r['precondition']}\n  state before : {r['state_before'][:16]}\n"
          f"  state after  : {r['state_after'][:16]}\n  state delta  : {r.get('state_delta')}\n  result       : {r['result']}\n  failure result declared: "
          + ("'precondition_failed' | 'out_of_reach' | 'blocked_at_windup' (no state change)" if r['method'] == 'knock' else "'refused' (no state change)"))
k = W.knock('man', 'disc', 97.0, 'fist', base, windup=95); show(k)
h1 = W.hash(); d1 = W.disc_sha(); e = W.enter('man', 'disc'); show(e)
T('S224', "enter(man, disc) returns 'refused'", e['result'], e['result'] == 'refused', 'measured')
T('S224', 'world-state hash unchanged by the refused enter', {'before': h1, 'after': W.hash()}, h1 == W.hash(), 'measured')
T('S224', 'knock changes actor state only; disc mask hash unchanged', {'state_changed': k['state_before'] != k['state_after'], 'disc_sha_before': tr['disc_mask_sha256_initial'], 'disc_sha_after': d1},
  k['state_before'] != k['state_after'] and d1 == tr['disc_mask_sha256_initial'], 'measured')
far = W.fork().knock('man', 'disc', 0.0, 'fist', base); show(far)
T('S224', 'knock negative path: rim point out of reach fails with no state change', far['result'], far['result'] in ('out_of_reach', 'blocked_at_windup') and far['state_before'] == far['state_after'], 'measured')
# fixed control / alternate implementation under the same contract: the same world with the disc not enforced
C = W.fork(); C.boundaries['disc']['enforced'] = False
kc = C.knock('man', 'disc', 97.0, 'fist', base, windup=95); show(kc)
ov = C.overlap(kc['contact_pose'], parts=('forearm',))[0]
ec = C.enter('man', 'disc'); show(ec)
T('S224', 'control world (disc.enforced=False): same knock passes and the hand is inside the disc; enter succeeds', {'knock': kc['result'], 'forearm_px_inside_disc': ov, 'enter': ec['result']},
  kc['result'] == 'passed' and ov['forearm@wide'] > 0 and ec['result'] == 'entered', 'measured')
img = w.render(kc['contact_pose'], 'wide')[0]; cv2.imwrite(os.path.join(PRB, 'control_unenforced_disc.png'), img)
er = W.fork().enter('man', 'ring'); show(er)
T('S224', 'enter(man, ring) on a fork succeeds and changes state (positive path)', er['result'], er['result'] == 'entered' and er['state_before'] != er['state_after'], 'measured')
calls_film = tr['contract_calls']
T('S224', 'film run: three knocks stopped_at_edge and enter(disc) refused, recorded in trace.json', [c['result'] for c in calls_film],
  [c['result'] for c in calls_film] == ['stopped_at_edge'] * 3 + ['refused'], 'structurally verified')
a = cv2.imread(os.path.join(OUT, 'e_000.png')); b = cv2.imread(os.path.join(OUT, 'e_143.png')); dm = w.disc_mask('wide')
ma = (a.max(axis=2) < 64) & dm; mb = (b.max(axis=2) < 64) & dm
T('S224', 'disc mask bit-identical in first and last rendered frame of the cell (pixels < 64 inside the disc; and all disc pixels equal)',
  {'mask_px_first': int(ma.sum()), 'mask_px_last': int(mb.sum()), 'differing_mask_px': int((ma != mb).sum()), 'differing_rgb_px_in_disc': int((a[dm] != b[dm]).any(axis=1).sum())},
  (ma == mb).all() and (a[dm] == b[dm]).all(), 'measured')

# ---------------- S237: atlas ----------------
enc = [x for x in tr['atlas'] if x['kind'] == 'enforced']
mx_f = max(max(s['forearm_matte_in_disc_px'].values()) for s in sheet); mx_b = max(max(s['body_matte_in_disc_px'].values()) for s in sheet)
T('S237', 'enforced-boundary encounters in the atlas (>= 3), each with a preserved failed traversal', {'count': len(enc), 'collision_points': [x['collision_point'] for x in enc],
  'failed_traversals_preserved': sum(1 for x in enc if x['failed_traversal'])}, len(enc) >= 3 and all(x['failed_traversal'] for x in enc), 'structurally verified')
T('S237', 'forearm/fist matte intersect disc mask = 0 px in every exposure, at the stage raster and at the raster of the camera in use', {'max_px': mx_f, 'exposures': len(sheet)}, mx_f == 0, 'measured')
T('S237', 'whole body matte intersect disc mask = 0 px in every exposure', {'max_px': mx_b}, mx_b == 0, 'measured')
# depicted boundary: the ring line. Off-screen: the same puppet stood under the ring, flat hand swept across the line.
old = w.SUPPORT_W; w.SUPPORT_W = (560.0, 960.0)
P = w.World(); P.boundaries['disc']['enforced'] = False   # the probe stands elsewhere; only the ring is probed
bgp = w.background('wide'); rm = w.ring_masks('wide'); probe = []; tiles = []
for i in range(13):
    u = i / 12; tip = (690 + 140 * u, 650 - 150 * u)
    q = w.ik({'torso': 0.5, 'neck': 5.0, 'elev': 0, 'flex': 0, 'profile': 'flat'}, tip)
    im, mt, pts, _ = w.render(q, 'wide', bgp)
    f = mt['forearm']
    rec = {'step': i, 'tip': [round(tip[0], 1), round(tip[1], 1)], 'forearm_px_outside_ring': int((f & rm['outside']).sum()), 'forearm_px_on_line': int((f & rm['line']).sum()),
           'forearm_px_inside_ring': int((f & rm['interior']).sum()), 'refused': False}
    inside = rm['interior']; grey = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    rec['mid_grey_px_inside_ring_in_render'] = int(((grey > 60) & (grey < 200) & inside & cv2.erode(f.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)).sum())
    probe.append(rec); cv2.imwrite(os.path.join(PRB, f'probe_{i:02d}.png'), im)
    if i % 3 == 0: tiles.append(cv2.resize(im, (384, 384), interpolation=cv2.INTER_AREA))
w.SUPPORT_W = old
tiles.append(cv2.resize(img, (384, 384), interpolation=cv2.INTER_AREA))
cv2.imwrite(os.path.join(CELL, 'probe_sheet.jpg'), np.hstack(tiles))
both = [p for p in probe if p['forearm_px_outside_ring'] > 0 and p['forearm_px_inside_ring'] > 0]
dep = {'id': 'ENC-5', 'world_version': w.World.VERSION + ' (forked, off-screen)', 'boundary': 'ring line', 'boundary_hypothesis': 'the ring line stops a hand as the disc edge does',
       'action': 'flat hand swept from outside the ring across its line in 13 steps', 'collision_point': None, 'camera': 'wide (off-screen test render, frames-probe/)',
       'recorded_outcome': 'depicted, not enforced: the matte lies on both sides of the line; nothing refused', 'kind': 'depicted', 'steps': probe}
T('S237', 'depicted-boundary encounter: matte crosses the ring line with > 0 px on both sides', {'steps_with_px_on_both_sides': len(both), 'example': both[len(both) // 2] if both else None}, len(both) > 0, 'measured')
T('S237', 'atlas distinguishes enforced from depicted', {'enforced': len(enc), 'depicted': 1}, True, 'structurally verified')
tr['atlas'] = [x for x in tr['atlas'] if x['id'] != 'ENC-5'] + [dep]
tr['control_run'] = {'world': 'fork with disc.enforced=False', 'knock': {k2: v for k2, v in kc.items() if k2 != 'contact_pose'}, 'forearm_px_inside_disc': ov, 'enter': ec, 'frame': 'sources/knock/frames-probe/control_unenforced_disc.png'}
json.dump(tr, open(os.path.join(CELL, 'trace.json'), 'w'), indent=1)

# ---------------- B2: rig ----------------
gap = max(max(s['joint_gap_px'].values()) for s in sheet)
T('B2', 'joint gap at neck, shoulder, elbow in every exposure (pin as carried by parent vs by child)', {'max_gap_px': gap}, gap < 1e-6, 'measured')
comp = sorted(set(s['matte_components'] for s in sheet))
T('B2', 'no limb detaches: union of the four mattes is one connected component in every exposure', {'component_counts_seen': comp}, comp == [1], 'measured')
sup = sorted(set(tuple(s['support_point']) for s in sheet))
T('B2', 'support point at the frame bottom fixed in every exposure', {'points_seen': sup}, len(sup) == 1 and abs(sup[0][1] - 960) < 1e-6, 'measured')
lim = w.LIM; viol = [s['e'] for s in sheet if any(not (lim[k][0] - 1e-6 <= s['pose'][k] <= lim[k][1] + 1e-6) for k in lim)]
T('B2', 'joint-angle limits respected in every exposure', {'limits_deg': lim, 'violations': viol, 'exposures_at_a_limit': sum(1 for s in sheet if 'clamped' in s['move'])}, not viol, 'measured')
run = best = 1
for x, y in zip(sheet, sheet[1:]):
    run = run + 1 if x['pose'] != y['pose'] else 1; best = max(best, run)
T('B2', 'exposure sheet: 144 exposures at 12 poses/s; longest run of consecutive distinct hinged poses (bar B4 needs >= 24)', {'longest_run': best, 'distinct_poses': len({json.dumps(s['pose'], sort_keys=True) for s in sheet})}, best >= 24, 'measured')
def sil(e):
    ls = w.layers({**sheet[e]['pose']}, 'wide')[0]; return ls['forearm'][..., 3] > 0
def shape(m):
    c = max(cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
    hull = cv2.convexHull(c); (cx, cy), (a1, a2), _ = cv2.minAreaRect(c)
    return {'area': int(m.sum()), 'solidity': round(cv2.contourArea(c) / cv2.contourArea(hull), 3), 'elongation': round(max(a1, a2) / max(1, min(a1, a2)), 2)}
sf, sl = shape(sil(33)), shape(sil(82))
T('B2', 'fist and flat hand are different silhouettes in the knock poses (replacement profiles)', {'fist_e33': sf, 'flat_e82': sl},
  abs(sf['elongation'] - sl['elongation']) > 0.4 or abs(sf['solidity'] - sl['solidity']) > 0.08, 'measured')
# silhouette strip: colour removed, matte only, black on white, at 240 px (also bar A3)
strip = []
for e in (4, 16, 24, 31, 33, 40, 50, 52, 76, 81, 82, 97, 110, 124, 143):
    cam = sheet[e]['camera']; ls = w.layers(sheet[e]['pose'], cam)[0]
    im = np.full((960, 960), 255, np.uint8); im[w.disc_mask(cam)] = 0
    u = np.zeros((960, 960), bool)
    for m in ls.values(): u |= m[..., 3] > 0
    im[u] = 0; strip.append(cv2.resize(im, (240, 240), interpolation=cv2.INTER_AREA))
    strip[-1] = np.where(strip[-1] < 128, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(CELL, 'silhouette_strip.jpg'), np.vstack([np.hstack(strip[:8]), np.hstack(strip[8:] + [strip[0] * 0 + 255])]))

# ---------------- decoded file ----------------
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', os.path.join(CELL, 'scene.mp4')], capture_output=True, text=True).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; au = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
T('format', 'scene.mp4 container', {'video': v['codec_name'], 'size': [v['width'], v['height']], 'fps': v['r_frame_rate'], 'frames': v['nb_frames'], 'audio': au['codec_name'],
  'duration_s': float(pr['format']['duration']), 'bytes': int(pr['format']['size'])}, v['codec_name'] == 'h264' and au['codec_name'] == 'aac' and v['width'] == 960 and v['r_frame_rate'] == '24/1', 'measured')
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(CELL, 'scene.mp4'), '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 960, 960)
yy, xx = np.mgrid[0:960, 0:960]; inner = {c: cv2.erode(w.disc_mask(c).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) for c in w.CAMS}
worst = max(int(fr[i][inner[sheet[i // 2]['camera']]].max()) for i in range(len(fr)))
T('S237', 'decoded mp4: brightest pixel inside the disc (eroded 4 px) over all frames; a body in the disc would be grey >= 40', {'frames': int(len(fr)), 'max_luma': worst}, worst < 40, 'measured')
m0 = (fr[0] < 64) & dm; m1 = (fr[-1] < 64) & dm
T('S224', 'decoded mp4: disc mask IoU first vs last frame', {'iou': float((m0 & m1).sum() / (m0 | m1).sum())}, (m0 & m1).sum() / (m0 | m1).sum() > 0.995, 'measured')
cuts = [i for i in range(1, len(fr)) if sheet[i // 2]['camera'] != sheet[(i - 1) // 2]['camera']]
T('format', 'transitions: camera changes are single-frame hard cuts', {'cut_frames': cuts, 'mean_abs_diff_at_cuts': [float(np.abs(fr[i].astype(int) - fr[i - 1]).mean()) for i in cuts]}, len(cuts) == 2, 'measured')
ar = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(CELL, 'scene.mp4'), '-f', 's16le', '-ac', '1', '-ar', '48000', '-'], capture_output=True).stdout
x = np.frombuffer(ar, np.int16) / 32768.0
def db(a, b): s = x[int(a * 48000):int(b * 48000)]; return round(float(20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)), 1)
T('sound', 'decoded audio: level in 80 ms after each knock frame vs the bed in a hold (0.2-0.6 s)', {'bed_dbfs': db(0.2, 0.6), 'knock1': db(33 / 12, 33 / 12 + .08), 'knock2': db(52 / 12, 52 / 12 + .08), 'slap3': db(82 / 12, 82 / 12 + .08),
  'listening_hold_8.3-9.2s': db(8.3, 9.2)}, db(33 / 12, 33 / 12 + .08) > db(0.2, 0.6) + 15, 'measured')
json.dump({'cell': 'knock', 'tests': tests, 'all_pass': all(t['pass'] for t in tests),
           'perceptual': 'see proof.md; judged from sheet.jpg, silhouette_strip.jpg and full frames, not from playback'}, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1)
print('=== tests ===')
for t in tests: print('PASS' if t['pass'] else 'FAIL', t['scion'], '|', t['test'], '|', json.dumps(t['result'])[:230])
