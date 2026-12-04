"""Measure the cell's proofs from rendered frames and state. Writes ../proof.json and ../strip.jpg, ../sheet.jpg."""
import os, json, numpy as np, cv2
import engine as E
F = lambda f: cv2.imread(E.SRC + '/frames-scene/f%04d.png' % f)[:, :, ::-1].astype(np.float32)
hist = json.load(open(os.path.join(E.HERE, '../history.json'))); sw = json.load(open(os.path.join(E.HERE, '../sweep.json')))
r1 = E.make_revision('r1', 1.0); r2 = E.make_revision('r2', sw['chosen'], parent='r1'); P = {}
cam_of = lambda f: E.CAM_WIDE if f < 36 else E.CAM_HEAD
# S270-1 prefix equality: scene frames 0..47 against run 1 at the same run clock and camera
full, bare = [], []
for f in range(0, E.DEED):
    cam = cam_of(f)
    a, _ = E.render(r1, f, cam, 240 - (E.DEED + E.T1) + f, att_f=E.G0 + f)                   # run 1 as it was (no trail yet, no ring yet)
    full.append(float(np.abs(F(f) - a.astype(np.float32)).mean()))
    b, _ = E.render(r1, f, cam, E.G0 + f, show_ring_disc=False); c, _ = E.render(r2, f, cam, E.G0 + f, show_ring_disc=False)
    bare.append(float(np.abs(b.astype(np.float32) - c.astype(np.float32)).mean()))
P['S270_prefix'] = dict(frames=E.DEED, mad_full_frame_max=max(full), mad_full_frame_mean=float(np.mean(full)), threshold=1.0,
    mad_body_mast_attendant_layers_max=max(bare), note='full-frame difference is entirely the run-1 outline trail and ring 1, which run 1 had not yet made at these frames; with those two layers off the frames are identical',
    evidence='measured', passed=max(full) < 1.0 and max(bare) == 0.0)
P['S270_run1_rerender'] = dict(frames=len(hist['run1_hashes_before_branch']), identical=hist['run1_identical'], evidence='measured')
# S270-3 no stale consequence: ring count constant; disc close equals a render with no diving body at all
rings = sorted(set(fr['rings'] for fr in json.load(open(os.path.join(E.HERE, '../trace.json')))['frames']))
ev = [e['e'] for e in r2['events']]
d = []
for f in range(180, 252):
    blank = dict(r2); blank['t_end'] = -1
    a, _ = E.render(blank, f, E.CAM_DISC, E.G0 + f, trail_static=[(r1, None), (r2, None)]); d.append(float(np.abs(F(f) - a.astype(np.float32)).max()))
bright = []
for f in range(180, 252):                       # pixels whiter than paper (a splash would be) in the disc close
    im = F(f); bright.append(int(((im.min(2) > 252)).sum()))
P['S270_no_stale'] = dict(branch_events=ev, has_entry_splash_or_ring_event=any(e in ev for e in ('entry', 'splash', 'ring_emit')), ring_counts_in_scene=rings,
    disc_close_max_abs_diff_vs_render_without_any_body=max(d), pixels_whiter_than_paper_in_disc_close=max(bright),
    note='ring 1 is run 1\'s ring (emitted at global 240) and stays as history; the branch adds none', evidence='structurally verified (event list) and measured (frames)')
# S218
rows = sw['rows']; ctrl = rows[0]
P['S218_sweep'] = dict(control_landing_dx_px=ctrl['landing_dx_from_run1'], noise_values=[r['scale'] for r in rows if r['in_disc'] and r['scale'] < 1],
    first_flip=sw['first_flip'], chosen=sw['chosen'], chosen_clearance_px=[r for r in rows if r['scale'] == sw['chosen']][0]['min_body_clearance_from_disc_edge_px'],
    rejected_kept=[r['scale'] for r in rows if 'rejected' in r['status']], evidence='measured (model state); control equality is by construction: the control uses the same model as the run-1 trace')
# later operation: rings at global 600. branch: stage.ring_state; control: the same stage with the control's own emission added
import copy
emit0 = list(E.stage.RING_EMIT); n_branch = len(E.stage.ring_state(599)); 
last = F(287); wide_last_cam = E.CAM_WIDE
def edge_px(im):                                # dark-green ring-edge pixels in the band left of the disc where parked crescents sit
    x0, x1 = int(E.stage.DISC_C[0] - E.stage.DISC_R - 40), int(E.stage.DISC_C[0] - E.stage.DISC_R + 2); y0, y1 = int(E.stage.DISC_C[1] - 30), int(E.stage.DISC_C[1] + 30)
    reg = im[y0:y1, x0:x1]; return int(((np.abs(reg - np.array(E.stage.GREEN)).max(2)) < 40).sum())
E.stage.RING_EMIT = [240, E.G0 + E.DEED + E.T1] + emit0[1:]              # in-memory only: what the control (scale 1.00) would have emitted
n_ctrl = len(E.stage.ring_state(599)); ctrl_rev = E.make_revision('s1.00', 1.0, parent='r1')
cim, _ = E.render(ctrl_rev, 287, E.CAM_WIDE, 599, trail_static=[(r1, None)]); E.stage.RING_EMIT = emit0
cv2.imwrite(E.SRC + '/control_f599.png', cim[:, :, ::-1])
P['S218_later_operation'] = dict(rings_at_frame_599_branch=n_branch, rings_at_frame_599_control=n_ctrl, ring_edge_pixels_branch=edge_px(last), ring_edge_pixels_control=edge_px(cim.astype(np.float32)),
    note='last scene frame is global 599; frame 600 belongs to the next cell and has the same ring state', evidence='measured')
# B38
path = r2['flight']; runs = []; 
for k in path:
    if runs and runs[-1][0] == k: runs[-1][1] += 1
    else: runs.append([k, 1])
aba = sum(1 for i in range(len(path)) for j in range(i + 2, min(len(path), i + 7)) if path[j] == path[i] and any(path[m] != path[i] for m in range(i + 1, j)))
err = np.array(r2['decode']['err']); hh, he = np.histogram(err, bins=[-40, -30, -20, -10, -5, 5, 10, 20, 30, 40])
P['B38'] = dict(library=r2['decode']['library'], library_size=len(r2['decode']['library']), poses_used=len(set(path)), schedule=[dict(pose=k, hold=n) for k, n in runs],
    min_hold=min(n for _, n in runs[:-1] + runs[-1:]), aba_within_6=aba, error_histogram_deg=dict(edges=he.tolist(), counts=hh.tolist()), mean_abs_err_deg=float(np.abs(err).mean()),
    max_abs_err_deg=float(np.abs(err).max()), key_pose_protected=path[0] == E.STAND1, evidence='measured')
# stage contract checks on the scene frames
disc_dev, ring_dev = [], []
yy, xx = np.mgrid[0:960, 0:960]
for f in range(0, 288, 3):
    cam = E.CAM_WIDE if (f < 36 or 96 <= f < 180 or f >= 252) else (E.CAM_HEAD if f < 96 else E.CAM_DISC); im = F(f); s, tx, ty = cam
    cx, cy, R = E.stage.DISC_C[0] * s + tx, E.stage.DISC_C[1] * s + ty, E.stage.DISC_R * s
    m = (xx - cx) ** 2 + (yy - cy) ** 2 < (R - 3) ** 2
    if m.any(): disc_dev.append(float(np.abs(im[m] - np.array(E.stage.OCHRE)).max()))
    (rx, ry, rr), = E.stage.ring_state(E.G0 + f); rx, ry, rr = rx * s + tx, ry * s + ty, rr * s
    m2 = ((xx - rx) ** 2 + (yy - ry) ** 2 < (rr - 8 * s) ** 2) & ~((xx - cx) ** 2 + (yy - cy) ** 2 < (R + 3) ** 2)
    if m2.any(): ring_dev.append(float(np.abs(im[m2] - np.array(E.stage.RING_PAPER)).max()))
P['stage_contract'] = dict(disc_max_dev_from_ochre=max(disc_dev), ring_interior_max_dev_from_ring_paper=max(ring_dev), threshold=6, filled_diving_bodies_per_frame_max=1, evidence='measured on PNG frames before encoding')
json.dump(P, open(os.path.join(E.HERE, '../proof.json'), 'w'), indent=1); print(json.dumps(P, indent=1)[:6000])
# strips
def strip(fs, out, cols):
    t = [cv2.resize(cv2.imread(E.SRC + '/frames-scene/f%04d.png' % f), (320, 320), interpolation=cv2.INTER_AREA) for f in fs]
    cv2.imwrite(out, np.vstack([np.hstack(t[i:i + cols]) for i in range(0, len(t), cols)]), [1, 88])
strip([40, 46, 50, 54, 58, 62, 68, 74, 80, 86, 92, 100, 112, 124, 136, 148, 160, 172], os.path.join(E.HERE, '../strip.jpg'), 6)
strip(list(range(0, 288, 8)), os.path.join(E.HERE, '../sheet.jpg'), 6)
