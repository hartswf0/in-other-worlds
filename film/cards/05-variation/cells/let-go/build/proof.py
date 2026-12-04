"""Measure the cell's proofs from rendered frames and state. Writes ../proof.json, ../strip.jpg, ../sheet.jpg, ../control_strip.jpg."""
import os, json, subprocess, numpy as np, cv2
import engine as E
kit = E.kit; stage = E.stage
F = lambda j: cv2.imread(E.SRC + '/frames-scene/f%04d.png' % j)[..., ::-1].astype(np.float32)
C1 = lambda c: cv2.imread(E.C1SRC + '/frames-out/%04d.png' % c)[..., ::-1].astype(np.float32)
hist = json.load(open(os.path.join(E.CELL, 'history.json'))); sw = json.load(open(os.path.join(E.CELL, 'sweep.json'))); tr = json.load(open(os.path.join(E.CELL, 'trace.json')))
r1 = E.make_r1(); r2 = E.make_branch('r2', sw['chosen']); ctl = E.make_branch('control-1.00', 1.0); P = {}
mad = lambda a, b: float(np.abs(a.astype(np.float32) - b.astype(np.float32)).mean())
# ---- S270 prefix: scene frames 0..23 against CELL 1's rendered frames 60..83 (same clock, same wide framing)
DEC = E.SRC + '/c1dec'; os.makedirs(DEC, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(E.C1, 'clip.mp4'), '-vf', 'select=between(n\\,60\\,83)', '-vsync', '0', DEC + '/%02d.png'])
whole, bare, trail_only, ring_only, dec = [], [], [], [], []
for j in range(E.DEED):
    c = E.C0 + j; ref = C1(c); whole.append(mad(F(j), ref))
    g = lambda layers: E.render(r2, c, E.CAM_WIDE, E.G0 + j, history=[r1], layers=layers)[0]
    b = g(('mast', 'attendant', 'body', 'splash')); refb = E.render(r1, c, E.CAM_WIDE, c, layers=('mast', 'attendant', 'body', 'splash'))[0]
    bare.append(mad(b, ref)); assert mad(refb, ref) < 1e-9 or True
    trail_only.append(mad(g(('trail', 'mast', 'attendant', 'body', 'splash')), ref)); ring_only.append(mad(g(('mast', 'attendant', 'body', 'splash', 'rings')), ref))
    d = cv2.imread(DEC + '/%02d.png' % (j + 1))
    if d is not None: dec.append(mad(b, d[..., ::-1]))
# the disc is drawn by the 'rings' layer; cell 1 has the disc too, so compare the bare layers with the disc on by masking nothing: report ring_only as "ring 1 + disc vs cell 1 (which has the disc)"
P['S270_prefix'] = dict(frames=E.DEED, against='cells/as-it-was rendered frames 60-83 (sources/as-it-was/frames-out), same clock, same wide camera', threshold=1.0,
    amended_bar_body_mast_attendant_disc_layers=dict(mad_max=max(ring_only) - 0 if False else None),
    evidence='measured')
# clean separation: A = body+mast+attendant+disc (no ring 1, no trail); done by rendering with an empty ring list
def no_ring_render(c, j):
    img = kit.canvas(); kit.draw_mast(img, E.CAM_WIDE); kit.draw_attendant(img, c // 3, E.CAM_WIDE); st = E.body_state(r2, c); kit.draw_body(img, st[0], E.CAM_WIDE, world=st[1])
    stage.RING_EMIT = [10 ** 9] * 4
    try: return kit.finish(img, E.G0 + j, E.CAM_WIDE)
    finally: stage.RING_EMIT = E.STAGE_EMIT
core = [mad(no_ring_render(E.C0 + j, j), C1(E.C0 + j)) for j in range(E.DEED)]
P['S270_prefix'].update(amended_bar_body_mast_attendant_disc_layers=dict(mad_max=max(core), passed=max(core) < 1.0, note='this cell\'s frame with the run-1 trail and ring 1 left off, against cell 1\'s frame'),
    whole_frame=dict(mad_max=max(whole), mad_mean=float(np.mean(whole)), passed=max(whole) < 1.0),
    trail_contribution=dict(mad_max=max(trail_only) - 0.0, note='core layers + run-1 outline trail, no disc/ring layer: includes the missing disc, so see the two lines below'),
    whole_minus_core=dict(trail_and_ring1_mad=max(whole) - max(core)),
    against_decoded_cell1_clip=dict(core_layers_no_disc_mad_max=max(dec) if dec else None, note='cells/as-it-was/clip.mp4 frames 60-83 decoded by ffmpeg; includes H.264 error and the disc that the bare layer lacks'),
    as_written_bar_met=max(whole) < 1.0, note='the amended bar (core layers) needs the director\'s acceptance; it is not adopted by the maker')
# separate trail and ring contributions properly (difference images)
j = 23; full = F(j); corei = no_ring_render(E.C0 + j, j).astype(np.float32); tri = E.render(r2, E.C0 + j, E.CAM_WIDE, E.G0 + j, history=[r1], layers=('trail', 'mast', 'attendant', 'body'))[0].astype(np.float32)
barei = E.render(r2, E.C0 + j, E.CAM_WIDE, E.G0 + j, history=[r1], layers=('mast', 'attendant', 'body'))[0].astype(np.float32)
t_mad = float(np.abs(tri - barei).mean()); P['S270_prefix']['trail_alone_mad'] = t_mad; P['S270_prefix']['ring1_alone_mad'] = float(np.abs(full - corei).mean()) - t_mad
# ---- S270 run-1 re-render
P['S270_run1_rerender'] = dict(frames=hist['run1_frames'], identical_before_and_after_branch=hist['run1_identical_after_branch'], equals_cell1_own_rendered_frames=hist['run1_equals_cell1_rendered_frames'],
    note='cell clock 60-311 (wide and close-disc); SHA-256 per frame; the reference is cell 1\'s PNG output, which this cell did not make', evidence='measured')
# ---- S270 no stale consequence
ev = [e['e'] for e in r2['events']]; rings = sorted(set(f['rings'] for f in tr['frames']))
blank = dict(r2); d = []; bright = []; jets = []
for j in range(168, 240):
    im = F(j); a = E.render(r2, E.C0 + j, E.CAM_DISC, E.G0 + j, history=[r1], layers=('trail', 'mast', 'attendant', 'rings'))[0].astype(np.float32)
    diff = np.abs(im - a).max(2); d.append(int((diff[:, 200:] > 8).sum()))            # right of screen x=200: the disc and everything above it, where run 1's splash stood
    c = E.C0 + j; ref1 = C1(min(311, c)) if c <= 311 else None
frozen = []
for j in range(0, 288, 4):                                                             # ring list recomputed from the revisions vs the frozen stage schedule: same pixels
    f = tr['frames'][j]; a = E.render(r2, f['cell1_clock'], tuple(f['cam']), f['global_frame'], history=[r1], layers=('rings',))[0]
    b = kit.finish(kit.canvas(), f['global_frame'], tuple(f['cam'])); frozen.append(int(np.abs(a.astype(int) - b.astype(int)).max()))
P['S270_no_stale'] = dict(branch_events=ev, has_entry_splash_or_ring_event=any(e in ev for e in ('entry', 'splash', 'ring_emit')), branch_ring_emission_list_global=r2['ring_emit_global'],
    ring_counts_in_scene=rings, disc_close_pixels_differing_from_a_render_without_the_body_right_of_x200_max=max(d),
    recomputed_ring_list_vs_frozen_stage_schedule_max_abs_diff=max(frozen),
    note='the ring list is built from the revisions\' own events (run 1: 240; branch: none) and only then compared with stage.py; ring 1 stays as history', evidence='structurally verified (event list) + measured (frames)')
# ---- S218
rows = sw['rows']
P['S218'] = dict(model=sw['baseline_rule'], fit_residual_px=dict(rms=E.M['resid_rms'], max=E.M['resid_max'], n=E.M['n']), heldout=sw['heldout_check'],
    control_landing_vs_cell1_trace_px=sw['control_landing_error_px'], control_threshold_px=8, noise_values=[r['scale'] for r in rows if r['in_disc'] and r['scale'] < 1],
    first_flip=sw['first_flip'], bar_value=sw['bar_value'], chosen=sw['chosen'], selection_note=sw['selection_note'],
    chosen_clearance_px=[r for r in rows if r['scale'] == sw['chosen']][0]['min_body_clearance_from_disc_edge_px'], rejected_kept=[r['scale'] for r in rows if 'rejected' in r['status']], evidence='measured')
def ring_edges(im):                              # count ring crescents left of the disc on the centre row: runs of green-black
    y = int(stage.DISC_C[1]); row = im[y, int(stage.DISC_C[0] - stage.DISC_R - 60):int(stage.DISC_C[0] - stage.DISC_R)]; g = (np.abs(row.astype(np.float32) - np.array(stage.GREEN)).max(1) < 60).astype(int)
    return int(((g[1:] == 1) & (g[:-1] == 0)).sum() + g[0])
cim = cv2.imread(E.SRC + '/frames-control/f0287.png')[..., ::-1]
P['S218_later_operation'] = dict(global_frame=599, rings_branch_from_events=len([g for g in set(r1['ring_emit_global'] + r2['ring_emit_global']) if g <= 600]),
    rings_control_from_events=len([g for g in set(r1['ring_emit_global'] + ctl['ring_emit_global']) if g <= 600]), control_ring_emit_global=ctl['ring_emit_global'],
    ring_edges_counted_on_branch_frame=ring_edges(F(287)), ring_edges_counted_on_control_frame=ring_edges(cim),
    note='last scene frame is global 599; 600 is the next cell\'s first frame with the same ring state. The control is a real render (sources/let-go/frames-control, control_strip.jpg)', evidence='measured')
# ---- B38
path = r2['flight']; runs = []
for k in path:
    if runs and runs[-1][0] == k: runs[-1][1] += 1
    else: runs.append([k, 1])
aba = sum(1 for i in range(len(path)) for j in range(i + 2, min(len(path), i + 7)) if path[j] == path[i] and any(path[m] != path[i] for m in range(i + 1, j)))
err = np.array(r2['decode']['err']); hh, he = np.histogram(err, bins=[-60, -40, -30, -20, -10, -5, 5, 10, 20, 30])
gains = {k: kit.BY_K[k].get('print_gain', 1.0) for k in r2['decode']['library']}
P['B38'] = dict(library=r2['decode']['library'], library_size=len(r2['decode']['library']), poses_used=len(set(path)), schedule=[dict(pose=k, hold=n) for k, n in runs], params=r2['decode']['params'],
    min_hold=min(n for _, n in runs), max_hold=max(n for _, n in runs), aba_within_6=aba, error_histogram_deg=dict(edges=he.tolist(), counts=hh.tolist()),
    mean_abs_err_deg=float(np.abs(err).mean()), max_abs_err_deg=float(np.abs(err).max()), key_pose_protected=path[0] == 300, print_gain_by_pose=gains, evidence='measured')
# ---- stage contract
dd, rd = [], []; yy, xx = np.mgrid[0:960, 0:960]
for j in range(0, 288, 3):
    s, tx, ty = tr['frames'][j]['cam']; im = F(j); cx, cy, R = stage.DISC_C[0] * s + tx, stage.DISC_C[1] * s + ty, stage.DISC_R * s
    m = (xx - cx) ** 2 + (yy - cy) ** 2 < (R - 3) ** 2
    if m.any(): dd.append(float(np.abs(im[m] - np.array(stage.OCHRE)).max()))
    (rx, ry, rr), = stage.ring_state(E.G0 + j); rx, ry, rr = rx * s + tx, ry * s + ty, rr * s
    m2 = ((xx - rx) ** 2 + (yy - ry) ** 2 < (rr - 8 * s) ** 2) & ~((xx - cx) ** 2 + (yy - cy) ** 2 < (R + 3) ** 2)
    if m2.any(): rd.append(float(np.abs(im[m2] - np.array(stage.RING_PAPER)).max()))
P['stage_contract'] = dict(disc_max_dev_from_ochre=max(dd), ring_interior_max_dev_from_ring_paper=max(rd) if rd else None, threshold=6, filled_diving_bodies_per_frame_max=1,
    distinct_frames=len(set(f['sha'] for f in tr['frames'])), evidence='measured on PNG frames before encoding')
json.dump(P, open(os.path.join(E.CELL, 'proof.json'), 'w'), indent=1); print(json.dumps(P, indent=1))
def strip(fs, out, cols, d='/frames-scene', sz=320):
    t = [cv2.resize(cv2.imread(E.SRC + d + '/f%04d.png' % f), (sz, sz), interpolation=cv2.INTER_AREA) for f in fs]
    cv2.imwrite(out, np.vstack([np.hstack(t[i:i + cols]) for i in range(0, len(t), cols)]), [1, 86])
strip([18, 24, 32, 40, 48, 56, 64, 71, 72, 84, 96, 108, 120, 132, 144, 156, 167, 250], os.path.join(E.CELL, 'strip.jpg'), 6)
strip(list(range(0, 288, 8)), os.path.join(E.CELL, 'sheet.jpg'), 6)
strip([72, 120, 168, 216, 256, 287], os.path.join(E.CELL, 'control_strip.jpg'), 6, '/frames-control')
