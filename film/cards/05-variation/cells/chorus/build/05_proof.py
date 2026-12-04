"""Tests named in plan.json for cell chorus -> proof.json. Labels: measured / structurally verified / perceptually judged / unknown."""
from draw import *
import importlib; ss = importlib.import_module('02_seed_search')
p = load_params(); corpus = load_corpus(); byid = {a['id']: a for a in corpus['assets']}; Fr = reunion_frame(p); R = {}
T = json.load(open(os.path.join(CELL, 'trace.json'))); tr = T['frames']; cov = json.load(open(os.path.join(SRC, 'coverage.json')))
ld = lambda n: json.load(open(os.path.join(SRC, 'trace_%s.json' % n)))
# ---------------- B6
rat = [np.mean([i['C'] for i in st['instances'] if i['group'] == 'A']) / np.mean([i['C'] for i in st['instances'] if i['group'] == 'B']) for st in tr if st['instances'] and st['tau'] > 0]
def spread(st): w = np.array([i['world'] for i in st['instances']] + [st['body']['world']]); return float(np.max(np.linalg.norm(w[:, None] - w[None], axis=2)))
sp = {st['frame']: spread(st) for st in tr if st['instances']}; found = min((f for f in sp if f > p['t0'] + 10), key=lambda f: sp[f])
det = ld('detuned'); spd = {st['frame']: spread(st) for st in det if st['instances']}
c = cov['main']['cov']; pk = int(np.argmax(c))
R['B6'] = dict(
  phase_ratio=dict(value_min=round(min(rat), 5), value_max=round(max(rat), 5), target=1.5, max_dev_percent=round(100 * max(abs(np.array(rat) / 1.5 - 1)), 4), threshold_percent=1.0, frames=len(rat), ok=bool(max(abs(np.array(rat) / 1.5 - 1)) < 0.01), label='measured (group-mean unwrapped phase A / B per frame, trace.json)'),
  reunion=dict(computed_frame=Fr, computed_global=G0 + Fr, found_frame=found, found_global=G0 + found, spread_px_at_found=round(sp[found], 3), spread_px_one_frame_before=round(sp[found - 1], 2), ok=abs(found - Fr) <= 1, label='measured (frame of minimum largest pairwise distance among all outlines and the body, trace.json)'),
  coverage=dict(unit='outline edge pixels in the wide measurement layer', at_launch_plus_2=c[p['t0'] + 2], peak=c[pk], peak_frame=pk, at_reunion=c[Fr], after_reunion=c[Fr + 1], curve_every_8=[c[f] for f in range(p['t0'], Fr + 2, 8)],
                ok=bool(c[p['t0'] + 2] < 0.5 * c[pk] and c[Fr] < 0.5 * c[pk]), label='measured'),
  locked_vs_detuned=dict(detuned_rate_B=2.07, spread_px_at_reunion_locked=round(sp[Fr], 3), spread_px_at_reunion_detuned=round(spd[Fr], 1), detuned_min_spread_px_after_launch=round(min(v for f, v in spd.items() if f > p['t0'] + 10), 1),
                         coverage_at_reunion_locked=c[Fr], coverage_at_reunion_detuned=cov['detuned']['cov'][Fr], strip='strip_locked_vs_detuned.jpg (top locked, bottom detuned; frames %s)' % [Fr - 20, Fr - 12, Fr - 6, Fr - 3, Fr, Fr + 4],
                         label='measured; strip perceptually judged from frames by the maker (not independent): in the detuned row a stray outline stands at the mast head from the fourth frame on, the locked row has none'))
vis = []
for st in tr[:Fr + 40:2]:
    cam = tuple(st['cam']); b = render_frame(st, corpus, byid, p, parts=('body',)); a = np.abs(b.astype(int) - np.array(stage.PAPER)).sum(2) > 24
    pre = render_frame(st, corpus, byid, p, parts=('outlines', 'mast', 'attendant', 'body')); fin = render_frame(st, corpus, byid, p, parts=('outlines', 'mast', 'attendant', 'body', 'stage'))
    keep = np.abs(pre.astype(int) - fin.astype(int)).sum(2) < 24; inframe = a.sum()
    vis.append((st['frame'], float((a & keep).sum()) / max(1, inframe), int(inframe)))
pre_r = [v for f, v, n in vis if f <= Fr and n > 0]; first_under = next((f for f, v, n in vis if v < 0.8), None)
R['B6']['filled_body_visible'] = dict(min_fraction_until_reunion=round(min(pre_r), 4), threshold=0.8, first_frame_under_0_8=first_under, entry_frame=p['splash_from'], ok=bool(min(pre_r) >= 0.8),
    label='measured on every second frame (body pixels not overwritten by rings or disc). Outlines are drawn under the body, so before the disc this holds by layer order; it falls under 0.8 only as the body goes behind the rings and disc')
R['B6']['sound'] = json.load(open(os.path.join(CELL, 'sound.json')))
# ---------------- S102
D, Rm = ss.moments(p); z = ld('zero')
dense = [st for st in tr if p['env_peak'] - 0.15 <= st['tau'] <= p['env_peak']]; near = {}
for i in range(p['changed'] + 1, p['n_instances']):
    best = max(dense, key=lambda st: st['instances'][i]['c']); q = best['instances'][i]; w = np.array(q['world'])
    near[i] = dict(frame=best['frame'], c=q['c'], d_short=round(float(np.linalg.norm(w - q['short'])), 1), d_true=round(float(np.linalg.norm(w - q['true'])), 1))
nn = sum(1 for v in near.values() if v['d_short'] < v['d_true'])
st = tr[100]; h1 = hashlib.sha256(render_frame(st, corpus, byid, p).tobytes()).hexdigest()
R['S102'] = dict(
  declared=dict(grid='1 x 16 row of cells = instance index 0..15 (group A even, B odd); one draw per cell per launch', seed=p['field_seed'], field='amplitude(i) = i/15; displacement = amplitude * %g px * size * envelope in a drawn direction; rotation = amplitude * %g deg * size * sign * envelope; size in [%g,1]' % (p['D_max'], p['R_max'], p['mag_lo']),
                seed_sweep=json.load(open(os.path.join(CELL, 'score.json')))['seed_sweep']),
  reproduce=dict(frame=100, sha_first_render=tr[100]['sha'], sha_re_render=h1, identical=tr[100]['sha'] == h1, trace_identical_on_rerun=trace_sha(compute(p, corpus)) == T['trace_sha_without_frame_hashes'], label='measured'),
  variance_by_index=dict(displacement_second_moment_px2=[round(float(x), 2) for x in D], rotation_second_moment_deg2=[round(float(x), 2) for x in Rm], strictly_rising=bool(np.all(np.diff(D) > 0) and np.all(np.diff(Rm) > 0)),
                         label='measured over frames %d..%d of the realised field. The seed was chosen by a declared sweep so that this holds (211 of 400 seeds do); it is not a property of every seed' % (p['t0'], Fr)),
  later_instances_nearer_short_arc=dict(changed_instance=p['changed'], measured_at='each later instance at its furthest point down the arc inside the dense window before the release', per_instance=near, nearer_short=nn, of=len(near), threshold='>= 2/3', ok=bool(nn >= 2 * len(near) / 3.0), label='measured (trace.json)'),
  zero_amplitude_control=dict(max_abs_rot=max(abs(i['rot']) for s in z for i in s['instances']), max_abs_disp=max(abs(i['disp'][0]) + abs(i['disp'][1]) for s in z for i in s['instances']), max_pull=max(i['pull'] for s in z for i in s['instances']),
                              strip='strip_field_vs_zero.jpg (top field, bottom matched-seed zero amplitude)', trace='sources/chorus/trace_zero.json (git-ignored; rerun build to regenerate)', label='measured'))
# image-based reconstruction of the print: recover each cell's rotation and displacement from the picture
pose = c1_at(0.5, corpus); al = asset_alpha(pose); cell = 230; pr = np.full((4 * cell, 4 * cell, 3), stage.PAPER, np.float32); rec = []
for i in range(16):
    d = draws(i, 0, p); a = amp(i, p); rot = d['rot'] * a * p['R_max']; dx, dy = math.cos(d['ang']) * d['mag'] * a * p['D_max'], math.sin(d['ang']) * d['mag'] * a * p['D_max']
    cx, cy = (i % 4) * cell + cell / 2.0, (i // 4) * cell + cell / 2.0; inst = dict(asset=pose['id'], c=0.5, rot=rot, world=[cx + dx, cy + dy], vel=[1, 0.3], width=1.0)
    draw_instance(pr, inst, corpus, byid, (1.0, 0.0, 0.0))
    w, x0, y0, piv = warp_alpha(al, pose['pivot'], inst['world'], kit.KIT['stage_px_per_src_px'] / 4.0, rot, (1.0, 0.0, 0.0)); ys, xs = np.nonzero(w > 0.5); c_ = np.array([xs.mean() + x0, ys.mean() + y0]); dd = np.stack([xs, ys], 1) - [xs.mean(), ys.mean()]
    ev, v = np.linalg.eigh(np.cov(dd.T)); ax = math.degrees(math.atan2(v[1, 1], v[0, 1])) % 180
    rec.append(dict(i=i, declared_rot=round(rot, 2), measured_rot=round(((ax - pose['axis_deg'] + 90) % 180) - 90, 2), declared_disp=[round(dx, 2), round(dy, 2)], measured_disp=[round(c_[0] - cx, 2), round(c_[1] - cy, 2)]))
cv2.imwrite(os.path.join(CELL, 'layers', 'schotter_print.png'), np.clip(pr, 0, 255).astype(np.uint8)[..., ::-1])
R['S102']['print_image_vs_program'] = dict(print='layers/schotter_print.png (4 x 4, index reading order, one pose, envelope 1, launch 0)', max_rot_error_deg=round(max(abs(r['declared_rot'] - r['measured_rot']) for r in rec), 2),
    max_disp_error_px=round(max(max(abs(r['declared_disp'][0] - r['measured_disp'][0]), abs(r['declared_disp'][1] - r['measured_disp'][1])) for r in rec), 2), cells=rec,
    label='measured from the warped matte of each cell (centroid and principal axis), against the declared draw. Not a reconstruction of Nees\'s Schotter; no claim about the historical listing')
# ---------------- S129
t2 = ld('seed2'); m1 = np.unpackbits(np.load(os.path.join(SRC, 'masks_main.npz'))['m']); m2 = np.unpackbits(np.load(os.path.join(SRC, 'masks_seed2.npz'))['m'])
from collections import Counter
def counts(t): return {r: dict(Counter(i['source'] for s in t for i in s['instances'] if i['region'] == r)) for r, _, _ in REGIONS}
dsc = lambda s: render_frame(s, corpus, byid, p)[int(stage.DISC_C[1] - 60):int(stage.DISC_C[1] + 60), int(stage.DISC_C[0] - 60):int(stage.DISC_C[0] + 60)].tobytes()
R['S129'] = dict(
  corpus=dict(version=corpus['version'], assets=len(corpus['assets']), by_source=dict(Counter(a['source'] for a in corpus['assets'])), file='corpus.json (id, cell, path, sha1, clip, src frame, phase, orientation, axis, length, pivot)'),
  rule='phase bin (12) -> named region -> source by sha1(seed|instance|launch|bin) against the region weights -> nearest asset in phase (build/score.py select)', regions=corpus['regions'],
  replay=dict(trace_sha=T['trace_sha_without_frame_hashes'], rerun_sha=trace_sha(compute(p, corpus)), identical=trace_sha(compute(p, corpus)) == T['trace_sha_without_frame_hashes'], label='measured'),
  two_seeds=dict(seeds=[p['select_seed'], p['select_seed'] + 1], placements=sum(len(s['instances']) for s in tr), placements_with_different_asset=sum(1 for a, b in zip(tr, t2) for x, y in zip(a['instances'], b['instances']) if x['asset'] != y['asset']),
                 outline_pixels_differing_fraction=round(float((m1 != m2).sum()) / float((m1 | m2).sum()), 4), definition='XOR of the two outline-edge masks over all frames / their union (wide measurement layer)',
                 invariant=dict(reunion_frame=[Fr, Fr], filled_bodies_per_frame=[1, 1], disc_pixels_identical_frames_40_150=bool(dsc(tr[40]) == dsc(t2[40]) and dsc(tr[150]) == dsc(t2[150])),
                                body_path_identical=all(a['body'] == b['body'] for a, b in zip(tr, t2)), positions_identical=all(x['world'] == y['world'] for a, b in zip(tr, t2) for x, y in zip(a['instances'], b['instances']))),
                 used_in_film=p['select_seed'], label='measured; filled count is structural (one draw_body call per frame)'),
  sources_by_region_main=counts(tr), sources_by_region_seed2=counts(t2))
# ---------------- stage / film bar
fr = lambda f: cv2.imread(os.path.join(SRC, 'frames-out', '%04d.png' % f))[..., ::-1].astype(int)
wide = [st['frame'] for st in tr if st['shot'] == 'wide']; yy, xx = np.mgrid[0:960, 0:960]; dm = (xx - stage.DISC_C[0]) ** 2 + (yy - stage.DISC_C[1]) ** 2 < (stage.DISC_R - 3) ** 2
R['stage'] = dict(disc_max_dev_from_ochre_wide=int(max(np.abs(fr(f)[dm] - np.array(stage.OCHRE)).max() for f in wide[::4])), threshold=6, rings_before_after=[tr[0]['rings'], tr[-1]['rings']], ring_emit_local=p['ring'], ring_emit_global=G0 + p['ring'],
                  shots=p['shots'], distinct_frames=len(set(s['sha'] for s in tr)), frames=len(tr), label='measured on decoded frames-out PNGs (before H.264)')
json.dump(R, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1)
def brief(o, d=0):
    for k, v in o.items():
        if isinstance(v, dict) and d < 1: print(' ' * d + k); brief(v, d + 1)
        else: print(' ' * d + k, str(v)[:330])
brief(R)
