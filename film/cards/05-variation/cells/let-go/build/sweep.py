"""S218: sweep the one bounded parameter (horizontal push-off speed scale) 1.00 -> 0.50 (plan range), everything else matched.
The baseline rule is the ballistic model fitted to cell 1's trace (engine.fit_model). Writes ../sweep.json."""
import json, os, numpy as np, cv2
import engine as E
kit = E.kit; stage = E.stage
att = np.zeros((960, 960), np.uint8)
for i in range(80):
    img = kit.canvas(); kit.draw_attendant(img, i); att |= (np.abs(img - np.array(stage.PAPER)).sum(2) > 30).astype(np.uint8)
dist_att = cv2.distanceTransform(1 - att, cv2.DIST_L2, 5)
# independent run-1 landing: cell 1's trace entry drawn when the body is at the disc centre (held out of the fit)
c_land = E.DEED_C + int(round(E.T_CROSS)); tr_land = kit.BY_K[E.run1_k(c_land)]['world']
heldout = [(c, kit.BY_K[E.run1_k(c)]['world']) for c in range(200, 244)]
ho = [float(np.hypot(*(E.pos(1.0, c - E.DEED_C) - np.array(w)))) for c, w in heldout]
rows = []
def measure(s):
    rv = E.make_branch('s%.2f' % s, s); clear = 1e9; gap = 1e9; ov = 0
    for t in range(rv['t_end'] + 1):
        tr = kit.BY_ID[kit.BY_K[rv['flight'][t]]['id']]; p = E.pos(s, t)
        r, x0, y0, _ = kit._place(None, kit.sprite(tr['sprite']), tr['pivot_px'], p, tr['scale'], E.CAM_WIDE, tr['mirrored'])
        ys, xs = np.nonzero(r[..., 3] > 127); X = xs + x0; Y = ys + y0
        clear = min(clear, float(np.hypot(X - stage.DISC_C[0], Y - stage.DISC_C[1]).min() - stage.DISC_R))
        ok = (X >= 0) & (X < 960) & (Y >= 0) & (Y < 960)
        if ok.any(): d = dist_att[Y[ok], X[ok]]; gap = min(gap, float(d.min())); ov = max(ov, int((d == 0).sum()))
    land = rv['landing']
    return dict(id=rv['id'], scale=s, seed=None, landing_x=round(land['x'], 2), landing_dx_from_cell1_trace_px=round(land['x'] - tr_land[0], 2), in_disc=land['in_disc'], splash=land['in_disc'],
                rings_emitted=len(rv['ring_emit_global']) - 1, rings_at_global_600=len([g for g in rv['ring_emit_global'] if g <= 600]),
                min_body_clearance_from_disc_edge_px=None if land['in_disc'] else round(clear, 1), min_gap_to_attendant_px=round(gap, 1), max_overlap_with_attendant_px=ov,
                poses_used=len(set(rv['flight'])), decode_cost=round(rv['decode']['cost'], 2))
for i in range(11): rows.append(measure(round(1.0 - 0.05 * i, 2)))
flip = next(r for r in rows if not r['in_disc']); bar = next(r for r in rows if not r['in_disc'] and r['min_body_clearance_from_disc_edge_px'] >= 40)
chosen = bar; note = 'the bar value is used'
if bar['max_overlap_with_attendant_px'] > 0:
    note = 'the bar value %.2f puts the falling body through the attendant (cell 1 stands him left of the disc, which the plan did not know); the next values are taken until the body clears him' % bar['scale']
    cand = [r for r in rows if r['scale'] < bar['scale'] and r['max_overlap_with_attendant_px'] == 0]
    s = rows[-1]['scale']
    while not cand and s > 0.3: s = round(s - 0.05, 2); rows.append(measure(s)); cand = [r for r in rows[-1:] if r['max_overlap_with_attendant_px'] == 0]
    chosen = cand[0]
for r in rows:
    r['status'] = 'control' if r['scale'] == 1.0 else 'noise: outcome unchanged (rejected, kept)' if r['in_disc'] else 'chosen deviation' if r is chosen else \
        'flip, margin under 40 px (rejected, kept)' if r['scale'] > bar['scale'] else 'meets the 40 px bar but overlaps the attendant (rejected, kept)' if r['max_overlap_with_attendant_px'] > 0 and r['scale'] > chosen['scale'] else 'past the chosen value (not needed, kept)'
    if r['scale'] < 0.5: r['status'] += '; outside the plan range 1.00-0.50, see amendments.md'
json.dump(dict(parameter='horizontal push-off speed scale', baseline_rule=dict(E.M, form='x=x0+s*vx*t; y=y0+vy0*t+g/2*t^2; t=frames since the deed',
               fitted_to='cells/as-it-was/trace.json world positions as drawn in cell-1 frames %d-%d (least squares)' % (E.FIT_C[0], E.FIT_C[-1])),
               heldout_check=dict(frames=[200, 243], model_vs_trace_px_max=round(max(ho), 2), model_vs_trace_px_mean=round(float(np.mean(ho)), 2)),
               run1_landing_from_trace=dict(cell_frame=c_land, world=tr_land), control_landing_error_px=round(float(np.hypot(*(E.pos(1.0, E.T_CROSS) - np.array(tr_land)))), 2),
               rows=rows, first_flip=flip['scale'], bar_value=bar['scale'], chosen=chosen['scale'], selection_note=note), open(os.path.join(E.CELL, 'sweep.json'), 'w'), indent=1)
for r in rows: print(r['scale'], r['landing_x'], r['landing_dx_from_cell1_trace_px'], r['in_disc'], r['rings_at_global_600'], r['min_body_clearance_from_disc_edge_px'], r['min_gap_to_attendant_px'], r['max_overlap_with_attendant_px'], r['status'])
print('heldout', max(ho), 'chosen', chosen['scale'], note)
