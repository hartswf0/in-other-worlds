"""Repair r1 additions to proof.json (run after build/proof.py): the per-column sole-to-ink gap measured on the rendered frames,
the rendered toe-tip drift of the planted foot, the r1 predictions against the runs, the snapshot check, frame-difference activity."""
import sys, os, json, hashlib, numpy as np, cv2
B = os.path.dirname(os.path.abspath(__file__)); C = os.path.dirname(B); sys.path.insert(0, C)
import band, hypotheses, play; from band import st
P = json.load(open(os.path.join(C, 'proof.json'))); L = json.load(open(os.path.join(C, 'scene_log.json')))['per_frame']; pr = json.load(open(os.path.join(C, 'predictions_r1.json')))
T = {k: json.load(open(os.path.join(C, 'traces', 'take_%s.json' % k))) for k in ('H1', 'H2', 'H3')}; F = T['H3']['frames']
g = [l for l in L if 'gap_lt6_frac' in l]
def summ(states, att=None):
    q = [l for l in g if l['state'] in states and (att is None or F[l['n']]['attempt'] == att)]
    return dict(frames=len(q), frac_of_sole_columns_with_gap_under_6px=dict(min=min(l['gap_lt6_frac'] for l in q), median=float(np.median([l['gap_lt6_frac'] for l in q]))), frames_meeting_70pct=sum(1 for l in q if l['gap_lt6_frac'] >= 0.7),
                median_gap_px_worst_frame=max(l['gap_median'] for l in q), p90_gap_px_worst_frame=max(l['gap_p90'] for l in q), worst_frames=[l['n'] for l in sorted(q, key=lambda l: l['gap_lt6_frac'])[:5]]) if q else None
gap = dict(method='for every screen column of the right shoe (alpha > 0.5 of the placed print), count the paper pixels (grey > 200) between the lowest shoe pixel and the first ink pixel (grey < 90) below it, on the rendered frame before the cuffs are laid; bar: under 6 px along at least 70 percent of the columns',
           step_bear_sink_release=summ(('bear', 'sink', 'release'), 0), step_touch=summ(('touch',), 0), step_sink_release_only=summ(('sink', 'release'), 0), toe_test_all_contact=summ(('touch', 'bear', 'sink', 'release'), 1),
           per_frame=[dict(n=l['n'], state=l['state'], frac=round(l['gap_lt6_frac'], 3), median=l['gap_median'], p90=l['gap_p90']) for l in g])
lock = [l for l in L if F[l['n']]['L_locked'] and play.T_L1 <= l['n'] < play.T_WIDE and l['n'] >= 40 and F[l['n']]['L_rot'] < 0.5 and l['L_toe_tip_px']]
tip = np.array([l['L_toe_tip_px'] for l in lock])
planted = dict(flat_locked_frames_in_close=len(lock), rendered_toe_tip_range_px=[int(v) for v in np.ptp(tip, axis=0)], distinct_prints=len(set(l['fL'] for l in lock)), bar_px=1.5, method='rightmost and lowest pixel of the placed left-shoe alpha (> 0.5), whole pixels', passed=bool(np.ptp(tip, axis=0).max() <= 1.5))
h3 = [q for q in F if q['attempt'] == 0]; rel = next(q for q in h3 if q['state'] == 'release'); t1 = play.play(hypotheses.H3Band(1.0)); json.dump(dict(world='H3 band, tension 1', shown_in_film=False, frames=[{k: v for k, v in q.items() if k not in ('top', 'bot')} for q in t1]), open(os.path.join(C, 'traces', 'take_H3_tension1.json'), 'w'))
y0 = F[0]['line_y']; after = [abs(q['line_y'] - y0) for q in F if rel['n'] + 14 <= q['n'] < rel['n'] + 74]
h2rel = next(q['n'] for q in T['H2']['frames'] if q['state'] == 'release')
r1 = dict(predictions_written_utc=pr['written_utc'], band_py_sha256_before_collider=pr['band_py_sha256_before_collider'], band_py_sha256_now=hashlib.sha256(open(os.path.join(C, 'band.py'), 'rb').read()).hexdigest(), predicted=pr['predicted'],
          actual={'H1 picture': dict(line_disp_max=max(q['line_y'] - y0 for q in T['H1']['frames']), states=sorted(set(q['state'] for q in T['H1']['frames']))),
                  'H2 slack cord': dict(release_frame=h2rel, line_left_low_px=T['H2']['frames'][-1]['line_y'] - T['H2']['frames'][0]['line_y']),
                  'H3 band, tension 0': dict(release_frame=rel['n'], ramp_frame_at_abort=rel['n'] - 3 - next(q['n'] for q in h3 if q['state'] == 'bear'), ankle_sink_max=max(q['sink'] for q in h3), pitch_at_release_deg=rel['R_rot'], cause=rel['cause'],
                                             contact_frac_min_bear_sink_release=gap['step_bear_sink_release']['frac_of_sole_columns_with_gap_under_6px']['min'], line_max_abs_disp_60_frames_after_release_end=max(after[-20:]), first_frame_within_0p5=next((q['n'] for q in F if q['n'] > rel['n'] and all(abs(p['line_y'] - y0) < 0.5 for p in F[q['n']:232])), None)),
                  'H3 band, tension 1': dict(states=sorted(set(q['state'] for q in t1)), ankle_sink_max=max(q['sink'] for q in t1), trace='traces/take_H3_tension1.json')},
          tuning_statement='EA0 250 and the 12.5 px abort threshold were set by hand in r0, after the first predictions, so that the step fails. r1 changed no band parameter after these predictions were written; the collider constants (SOLE_K 3000 then 1500, SOLE_C added, touch placed one frame early) were changed once after the first collider run blew up numerically (bounce, then divergence at frame 174). That first run was printed to the console and not saved.')
snap = json.load(open(os.path.join(C, 'traces', 'snapshot.json')))
s001 = dict(snapshot_file='traces/snapshot.json', snapshot_sha256=hashlib.sha256(open(os.path.join(C, 'traces', 'snapshot.json'), 'rb').read()).hexdigest(), restored_before_each_take=True, frame0_top_identical=bool(all(T[k]['frames'][0]['top'] == T['H3']['frames'][0]['top'] for k in T)),
            attempt_1_input_identical=bool(all(T[k]['input_trace']['attempt_1'][:206] == T['H3']['input_trace']['attempt_1'][:206] for k in T)), attempt_2_curve_identical=bool(all(T[k]['input_trace']['attempt_2_relative'] == T['H3']['input_trace']['attempt_2_relative'] for k in T)),
            attempt_2_started_at={k: T[k]['input_trace']['attempt_2_started_at'] for k in T}, note='the second attempt (toe test) begins when the foot is home again, which depends on the world; its commanded curve is the same in each')
fr = [cv2.imread(os.path.join(C, 'frames-proof', '%04d.jpg' % n)).astype(np.int16) for n in range(len(F))]; d = [float(np.abs(fr[i] - fr[i - 1]).mean()) for i in range(1, len(fr))]
act = dict(mean_abs_frame_difference=dict(close_min=min(d[40:play.T_WIDE - 1]), wide_min=min(d[play.T_WIDE:]), wide_median=float(np.median(d[play.T_WIDE:]))), frames_below_0p05=sum(1 for v in d if v < 0.05), frames_below_0p05_list=[i + 1 for i, v in enumerate(d) if v < 0.05][:80], wide_shot_frames=len(F) - play.T_WIDE)
P['r1'] = dict(sole_contact=gap, planted_foot_rendered=planted, S212_r1=r1, S001_snapshot=s001, activity=act); json.dump(P, open(os.path.join(C, 'proof.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in gap.items() if k not in ('per_frame', 'method')}, indent=0)); print(json.dumps(planted)); print(json.dumps(r1['actual'], indent=0)); print(json.dumps(s001)); print(json.dumps(act))
