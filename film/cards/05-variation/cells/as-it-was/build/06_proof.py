"""Measure the proofs for B39, S003, S096 from trace.json, render_log.json and the decoded scene.mp4. Writes proof.json, strip.jpg, sheet.jpg, atlas.jpg."""
from common import *
import subprocess, hashlib, kit, stage
log = json.load(open(os.path.join(CELL, 'render_log.json'))); draws = log['draws']; shots = log['shots']; P = {}
DEC = os.path.join(SRC, 'frames-dec'); os.makedirs(DEC, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(CELL, 'scene.mp4'), os.path.join(DEC, '%04d.png')])
F = lambda f: cv2.imread(os.path.join(DEC, '%04d.png' % (f + 1)))[..., ::-1].astype(np.float32)
# ---- B39
atlas = kit.KIT['atlas']; bodies = [d for d in draws if d['kind'] == 'body']
err = [math.hypot(d['pivot_screen'][0] - (kit.BY_ID[d['trace_id']]['world'][0] * d['cam'][0] + d['cam'][1]), d['pivot_screen'][1] - (kit.BY_ID[d['trace_id']]['world'][1] * d['cam'][0] + d['cam'][2])) for d in draws if d['kind'] in ('body', 'outline')]
def pops(sel, key):
    seq = []; 
    for d in bodies:
        if sel(d) and (not seq or seq[-1][0] != d['trace_id']): seq.append((d['trace_id'], key(d)))
    return [abs(b[1] - a[1]) / a[1] for a, b in zip(seq, seq[1:])]
sc = lambda d: kit.BY_ID[d['trace_id']]['scale'] * d['cam'][0]
fl_scale = pops(lambda d: 60 <= d['frame'] < 200, sc) + pops(lambda d: d['frame'] >= 200, sc); fl_len = pops(lambda d: 60 <= d['frame'] < 200, lambda d: d['drawn_len']) + pops(lambda d: d['frame'] >= 200, lambda d: d['drawn_len'])
cl_scale = pops(lambda d: d['frame'] < 60, sc); cl_len = pops(lambda d: d['frame'] < 60, lambda d: d['drawn_len'])
P['B39'] = dict(
    orientation_states=dict(value={k: len(v) for k, v in atlas.items()}, threshold='>=5 states cut from real frames', result='pass' if len(atlas) >= 5 else 'fail', evidence='structurally verified'),
    pivot_on_trace_px=dict(value_max=round(max(err), 3), n=len(err), threshold=6.0, result='pass' if max(err) <= 6 else 'fail', evidence='measured (drawn pivot vs trace world position through the logged camera)'),
    scale_pop_flight=dict(scale_factor_max=round(max(fl_scale), 4), silhouette_length_max=round(max(fl_len), 4), silhouette_length_p95=round(float(np.percentile(fl_len, 95)), 4), threshold=0.08,
                          result='pass' if max(fl_len) <= 0.08 else ('scale factor passes; silhouette length exceeds 8 percent at %d of %d neighbour pairs' % (sum(1 for v in fl_len if v > 0.08), len(fl_len))), evidence='measured'),
    scale_pop_climb=dict(scale_factor_max=round(max(cl_scale), 4), silhouette_length_max=round(max(cl_len), 4), n_over=sum(1 for v in cl_len if v > 0.08), n=len(cl_len), threshold=0.08,
                         result='pass' if max(cl_len) <= 0.08 else 'fail on silhouette length (the climb matte changes shape frame to frame); scale factor constant', evidence='measured'),
    same_man=dict(value='see atlas.jpg', evidence='perceptually judged (maker, from the strip; needs the independent critic)'),
    warping=dict(value='uniform scale + horizontal flip only; no rotation, no mesh, no interpolation between drawings', evidence='structurally verified (kit._place is the only placement function)'))
# ---- S003
ids = set(kit.BY_ID) | set(a['id'] for a in kit.KIT['attendant']['frames'])
invented = [d for d in draws if d['trace_id'] not in ids]; byf = {}
for d in bodies: byf.setdefault(d['frame'], []).append(d['trace_id'])
missing = [f for f in range(312) if len(byf.get(f, [])) != 1]
changed = 0
for s in shots:
    if byf[s['frame']][0] != s['body']: changed += 1
sub = sorted(set(d['trace_id'] for d in bodies if 'substituted_from' in kit.BY_ID[d['trace_id']]))
P['S003'] = dict(entities_drawn=len(draws), bodies=len(bodies), outlines=sum(1 for d in draws if d['kind'] == 'outline'), attendant=sum(1 for d in draws if d['kind'] == 'attendant'),
                 invented=dict(value=len(invented), threshold=0, evidence='structurally verified'), missing=dict(value=len(missing), threshold=0, note='frames whose filled-body count is not exactly 1', evidence='structurally verified'),
                 changed=dict(value=changed, threshold=0, note='body drawn differs from the trace entry the shot list asked for; sprites, pivots, scales and positions are read from the trace at draw time', evidence='structurally verified'),
                 substituted=dict(value=len(sub), ids=[sub[0], sub[-1]] if sub else [], note='trace entries 477-503: source motion-blurred; position continues the path, drawing substituted from 476, almost wholly behind the disc. Declared in the trace, not counted as invented.', evidence='structurally verified'),
                 invention_ledger=['splash: HANDMADE seeded green jets (not in the source execution as drawn; keyed to trace event "enters")', 'ring 1: stage.py, keyed to global frame 240', 'flight path: handmade ballistic curve, not the measured camera-undone path',
                                   'mast shaft: one source section repeated downward'],
                 trace_sha256=hashlib.sha256(open(os.path.join(CELL, 'trace.json'), 'rb').read()).hexdigest())
# ---- stage contract on decoded frames
dmax = rmax = dpng = rpng = 0; nd = 0
G = lambda f: cv2.imread(os.path.join(SRC, 'frames-out', '%04d.png' % f))[..., ::-1].astype(np.float32)
yy, xx = np.mgrid[0:960, 0:960]
for s in shots:
    f = s['frame']; im = F(f); ip = G(f); c = s['cam']; X, Y, R = stage.DISC_C[0] * c[0] + c[1], stage.DISC_C[1] * c[0] + c[2], stage.DISC_R * c[0]
    m = (xx - X) ** 2 + (yy - Y) ** 2 < (R - 4) ** 2
    if m.any(): dmax = max(dmax, float(np.abs(im[m] - np.array(stage.OCHRE)).max())); dpng = max(dpng, float(np.abs(ip[m] - np.array(stage.OCHRE)).max())); nd += 1
    for (cx, cy, r) in stage.ring_state(f):
        Xr, Yr, Rr = cx * c[0] + c[1], cy * c[0] + c[2], r * c[0]
        mr = ((xx - Xr) ** 2 + (yy - Yr) ** 2 < (Rr - stage.EDGE_MAX * c[0] - 4) ** 2) & ((xx - X) ** 2 + (yy - Y) ** 2 > (R + 4) ** 2)
        if mr.any(): rmax = max(rmax, float(np.abs(im[mr] - np.array(stage.RING_PAPER)).max())); rpng = max(rpng, float(np.abs(ip[mr] - np.array(stage.RING_PAPER)).max()))
hs = [hashlib.md5(open(os.path.join(SRC, 'frames-out', '%04d.png' % f), 'rb').read()).hexdigest() for f in range(312)]
P['stage'] = dict(disc_max_deviation_levels=dict(value=round(dmax, 1), value_rendered_png=round(dpng, 1), threshold=6, frames=nd, evidence='measured on decoded frames'), ring_interior_max_deviation_levels=dict(value=round(rmax, 1), value_rendered_png=round(rpng, 1), threshold=6, evidence='measured on decoded frames (visible crescent, 4 px inside the edge)'),
                  distinct_frames=dict(value=len(set(hs)), of=312, evidence='measured (hash of rendered frames)'), shot_scales=sorted(set(s['shot'] for s in shots)), ring_emitted_at=240, rings_in_cell=len(stage.ring_state(311)),
                  body_length_px=dict(close_climb=round(float(np.median([d['drawn_len'] for d in bodies if d['frame'] < 60])), 1), wide=[round(min(d['drawn_len'] for d in bodies if 60 <= d['frame'] < 200), 1), round(max(d['drawn_len'] for d in bodies if 60 <= d['frame'] < 200), 1)],
                                      close_disc=round(float(np.median([d['drawn_len'] for d in bodies if d['frame'] >= 200])), 1), evidence='measured (matte principal-axis length x scale)'),
                  type_on_screen='none drawn by this cell', format=subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames', '-of', 'csv=p=0', os.path.join(CELL, 'scene.mp4')], capture_output=True, text=True).stdout.split(),
                  bytes=os.path.getsize(os.path.join(CELL, 'scene.mp4')))
P['sound'] = json.load(open(os.path.join(CELL, 'sound_report.json')))
P['S096'] = dict(kernel='invariants.json: 7 events', invariants='invariants.json: retained relations with a test each and one declared deviation per later cell', independent_pass=dict(value='not run by the maker', evidence='unknown (belongs to the critic/reader over the five scenes\' strips)'))
json.dump(P, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1)
# ---- strips
def row(fs, size): return np.hstack([cv2.resize(F(f)[..., ::-1].astype(np.uint8), (size, size), interpolation=cv2.INTER_AREA) for f in fs])
fs = [6, 30, 54, 62, 100, 130, 160, 190, 204, 216, 228, 250]; cv2.imwrite(os.path.join(CELL, 'strip.jpg'), np.vstack([row(fs[:6], 320), row(fs[6:], 320)]), [1, 86])
fs = list(range(4, 312, 13))[:24]; cv2.imwrite(os.path.join(CELL, 'sheet.jpg'), np.vstack([row(fs[i:i + 6], 320) for i in range(0, 24, 6)]), [1, 84])
# atlas strip: three real frames per state, same scale, pivot centred
tiles = []
for st in ['upright', 'leaning', 'flat', 'head-down', 'entering']:
    idl = atlas[st]
    for tid in [idl[len(idl) // 6], idl[len(idl) // 2], idl[-1 - len(idl) // 6]]:
        img = kit.canvas()[:300, :300].copy(); t = kit.BY_ID[tid]; kit.draw_body(img, tid, (1.6 * 2.3 / t['scale'] if st != 'upright' else 1.6, 150 - t['world'][0] * (1.6 * 2.3 / t['scale'] if st != 'upright' else 1.6), 150 - t['world'][1] * (1.6 * 2.3 / t['scale'] if st != 'upright' else 1.6)))
        tiles.append(np.clip(img, 0, 255).astype(np.uint8)[..., ::-1])
cv2.imwrite(os.path.join(CELL, 'atlas.jpg'), np.vstack([np.hstack(tiles[:8]), np.hstack(tiles[8:] + [np.full((300, 300, 3), (232, 244, 251), np.uint8)])]), [1, 88])
print(json.dumps({k: P[k] for k in ('B39', 'S003', 'stage')}, indent=0)[:3500])
