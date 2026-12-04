"""S218: sweep the one bounded parameter (horizontal push-off speed scale) 1.00 -> 0.50, everything else matched."""
import json, os, numpy as np, cv2
import engine as E
rows = []; r1 = E.make_revision('r1', 1.0); ref_land = r1['landing']['x']
for i in range(11):
    s = round(1.0 - 0.05 * i, 2); rv = E.make_revision('s%.2f' % s, s, parent='r1')
    # clearance: nearest body-matte pixel to the disc edge over the whole flight (only meaningful when he misses)
    clear = 1e9
    for t in range(rv['t_end'] + 1):
        k = rv['flight'][t]; p = E.pos(s, t); a = E.pose_img(k)[:, :, 3] > 128; ys, xs = np.nonzero(a); c = E.pose_meta(k)['c']
        wx = p[0] + E.KB * (xs - c[0]); wy = p[1] + E.KB * (ys - c[1])
        d = np.hypot(wx - E.stage.DISC_C[0], wy - E.stage.DISC_C[1]).min() - E.stage.DISC_R; clear = min(clear, float(d))
    rows.append(dict(id=rv['id'], scale=s, seed=None, landing_x=rv['landing']['x'], landing_dx_from_run1=rv['landing']['x'] - ref_land,
                     in_disc=rv['landing']['in_disc'], splash=rv['landing']['in_disc'], rings_emitted=rv['ring_count_after'],
                     rings_at_global_600=1 + rv['ring_count_after'], min_body_clearance_from_disc_edge_px=None if rv['landing']['in_disc'] else round(clear, 1),
                     poses_used=len(set(rv['flight'])), decode_cost=rv['decode']['cost']))
flip = next(r for r in rows if not r['in_disc']); chosen = next(r for r in rows if not r['in_disc'] and r['min_body_clearance_from_disc_edge_px'] >= 40)
for r in rows:
    r['status'] = 'control' if r['scale'] == 1.0 else 'noise: outcome unchanged (rejected, kept)' if r['in_disc'] else \
        'chosen deviation' if r is chosen else 'flip, margin under 40 px (rejected, kept)' if r['scale'] > chosen['scale'] else 'past the chosen value (not needed, kept)'
json.dump(dict(parameter='horizontal push-off speed scale', baseline_rule=dict(P0=list(map(float, E.P0)), vx=E.VX1, vy0=E.VY0, g=E.GRAV, T1=E.T1),
               rows=rows, first_flip=flip['scale'], chosen=chosen['scale']), open(os.path.join(E.HERE, '../sweep.json'), 'w'), indent=1)
for r in rows: print(r['scale'], round(r['landing_x'], 1), r['in_disc'], r['rings_at_global_600'], r['min_body_clearance_from_disc_edge_px'], r['poses_used'], r['status'])
