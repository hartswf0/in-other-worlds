"""Measured proof for cell C. Run AFTER build/predict.py (predictions.json must exist and be older than this run) and build/render.py for H3, H1, H2.
Writes proof.json and bench/ (open-loop traces of intervention I1 on every hypothesis)."""
import sys, os, json, time, hashlib, math, numpy as np
B = os.path.dirname(os.path.abspath(__file__)); C = os.path.dirname(B); sys.path.insert(0, C)
import band, hypotheses, play; from band import st
pred = json.load(open(os.path.join(C, 'predictions.json'))); t_run = time.time(); assert pred['written_unix'] < t_run
X = 171.0; RAMP, HOLD, REL, FREE = 40, 80, 12, 100
def force(i): return band.FOOT_FORCE * (min(1, (i + 1) / RAMP) if i < RAMP + HOLD else max(0, 1 - (i - RAMP - HOLD + 1) / REL))
def intervene(w):
    rest_top, rest_bot = np.array(w.top()), np.array(w.bot()); y0 = w.y_at(X); tr = []; foot = y0 - 6.0; contact = False
    for i in range(RAMP + HOLD + REL + FREE):
        cmd = min(y0 - 6.0 + 0.42 * (i + 1), y0 + 30.0)
        if w.collides: w.step(X, force(i)); foot = w.y_at(X) if force(i) > 0 else min(cmd, w.y_at(X))
        else: w.step(X, force(i)); foot = cmd                       # H1 is handed the same load; nothing in it reads it
        tr.append(dict(i=i, force=round(force(i), 3), line_y=round(w.y_at(X), 4), line_disp=round(w.y_at(X) - y0, 4), foot_y=round(foot, 4), foot_below_line=round(foot - w.y_at(X), 4), min_gap=round(w.min_gap(), 3)))
    return rest_top, rest_bot, tr
ws = {'H1 picture': hypotheses.H1Picture(), 'H2 slack cord': hypotheses.H2SlackCord(), 'H3 band, tension 0': hypotheses.H3Band(0.0), 'H3 band, tension 1': hypotheses.H3Band(1.0)}
os.makedirs(os.path.join(C, 'bench'), exist_ok=True); res = {}; rests = {}
for k, w in ws.items():
    rt, rb, tr = intervene(w); rests[k] = (rt, rb); json.dump(tr, open(os.path.join(C, 'bench', k.replace(' ', '_').replace(',', '') + '.json'), 'w'))
    d = [q['line_disp'] for q in tr]; h = d[RAMP:RAMP + HOLD]
    res[k] = dict(line_disp_max=max(d), line_disp_end_of_hold=h[-1], change_last_20_hold_frames=round(max(h[-20:]) - min(h[-20:]), 4), rate_end_of_hold_px_per_frame=round(h[-1] - h[-2], 4),
                  foot_below_line_max=max(q['foot_below_line'] for q in tr), line_disp_final=d[-1], min_gap=min(q['min_gap'] for q in tr), max_single_frame_change=round(float(np.abs(np.diff(d)).max()), 4))
slack = (np.array(st.SLACK_TOP), np.array(st.SLACK_BOT))
rest_dev = {k: float(max(np.abs(rests[k][0] - slack[0]).max(), np.abs(rests[k][1] - slack[1]).max())) for k in list(ws)[:3]}
b1 = band.Band(1.0); card_rms = float(np.sqrt(np.mean(np.sum((np.array(b1.top()) - np.array(st.TOP)) ** 2, 1)) / 2 + np.mean(np.sum((np.array(b1.bot()) - np.array(st.BOT)) ** 2, 1)) / 2))
b0 = band.Band(0.0); r0 = np.array(b0.top())
for i in range(240): b0.step(None, 0)
drift0 = float(np.abs(np.array(b0.top()) - r0).max())
P = pred['predicted']; a = res
bench = dict(model_ids=list(ws), observed_phenomenon='two ink lines at rest in stage.SLACK between the banks', intervention=pred['intervention'],
 rest_max_dev_from_SLACK_world_px=rest_dev, rest_match_pass=bool(max(rest_dev.values()) < 0.5),
 records=[dict(model=k, predicted=P[k], actual=a[k], trace='bench/' + k.replace(' ', '_').replace(',', '') + '.json') for k in ws],
 discrepancy={
  'H1 picture': 'none: displacement %.4f, foot ends %.1f px below the line' % (a['H1 picture']['line_disp_max'], a['H1 picture']['foot_below_line_max']),
  'H2 slack cord': 'predicted more than 30 px and still falling faster than 0.1 px/frame; actual %.1f px at end of hold, rate %.3f px/frame' % (a['H2 slack cord']['line_disp_end_of_hold'], a['H2 slack cord']['rate_end_of_hold_px_per_frame']),
  'H3 band, tension 0': 'predicted about 14 (12 to 17); actual %.2f with the parameters now in band.py (EA0 250). With the parameters at prediction time (EA0 800) the first run gave 9.80: the hand estimate was 4.2 px too deep, EA0 was then lowered to reach the 12 px the scene needs. That is tuning after the fact and is recorded as such.' % a['H3 band, tension 0']['line_disp_end_of_hold'],
  'H3 band, tension 1': 'predicted about 3.4 (2.5 to 4.5); actual %.2f: the taut-string formula ignores the web load already on the line, which stiffens it. Prediction wrong by a factor of about 1.8.' % a['H3 band, tension 1']['line_disp_end_of_hold']},
 tests=dict(H1_line_disp_under_0p5=bool(a['H1 picture']['line_disp_max'] < 0.5), H1_foot_passes_below=bool(a['H1 picture']['foot_below_line_max'] > 5),
            H2_unbounded_in_window=bool(a['H2 slack cord']['rate_end_of_hold_px_per_frame'] > 0.1 and a['H2 slack cord']['change_last_20_hold_frames'] > 2.0),
            H3_bounded=bool(a['H3 band, tension 0']['change_last_20_hold_frames'] < 0.2 and a['H3 band, tension 1']['change_last_20_hold_frames'] < 0.2),
            H3_stiffness_rises=bool(a['H3 band, tension 1']['line_disp_end_of_hold'] < a['H3 band, tension 0']['line_disp_end_of_hold'] / 3),
            H2_vs_H3_after_release=dict(H2_final=a['H2 slack cord']['line_disp_final'], H3_final=a['H3 band, tension 0']['line_disp_final'])))
# ---- S001: the three takes of the scripted player
takes = {}
for k in ('H1', 'H2', 'H3'):
    t = json.load(open(os.path.join(C, 'traces', 'take_%s.json' % k))); f = t['frames']; y0 = f[0]['line_y']; seq = []
    for q in f:
        if not seq or seq[-1][0] != q['state']: seq.append([q['state'], q['n']])
    takes[k] = dict(world=t['world'], shown_in_film=t['shown_in_film'], snapshot_sha=t['snapshot_sha'], input_trace_sha=hashlib.sha256(json.dumps(t['input_trace']).encode()).hexdigest()[:16], states=seq,
                    line_disp_max=round(max(q['line_y'] - y0 for q in f), 3), line_disp_final=round(f[-1]['line_y'] - y0, 3), cause=f[-1]['cause'], trace='traces/take_%s.json' % k, frames=len(f))
s001 = dict(takes=takes, same_snapshot=len(set(v['snapshot_sha'] for v in takes.values())) == 1, same_input_trace=len(set(v['input_trace_sha'] for v in takes.values())) == 1,
            rules='ALL INVENTED: H1, H2 and H3 are three rule sets written for this film. None is recovered from the footage, which shows a man standing on a studio floor and contains no line, cord or band.',
            recovered_from_footage=['silhouettes of two shoes and one trouser cuff (cut-outs)', 'nothing about support, weight or contact'])
# ---- B33: the film take
T = json.load(open(os.path.join(C, 'traces', 'take_H3.json')))['frames']; L = json.load(open(os.path.join(C, 'scene_log.json')))['per_frame']; y0 = T[0]['line_y']
def cross(q, leg): h, k, a = q['hip'], q[leg + '_knee'], q[leg + '_ankle']; return (a[0] - h[0]) * (k[1] - h[1]) - (a[1] - h[1]) * (k[0] - h[0])
knee_sign = dict(R=[min(cross(q, 'R') for q in T), max(cross(q, 'R') for q in T)], L=[min(cross(q, 'L') for q in T), max(cross(q, 'L') for q in T)])
knee_ahead = dict(R=min(q['R_knee'][0] - (q['hip'][0] + q['R_ankle'][0]) / 2 for q in T), L=min(q['L_knee'][0] - (q['hip'][0] + q['L_ankle'][0]) / 2 for q in T))
lock = [i for i, q in enumerate(T) if q['L_locked'] and play.T_L1 <= q['n'] < play.T_WIDE and q['n'] >= 40]
piv = np.array([L[i]['L_pivot_px'] for i in lock]); tip = np.array([L[i]['L_toe_tip_px'] for i in lock if L[i]['L_rot_ok']]) if False else None
flat_lock = [i for i in lock if T[i]['L_rot'] < 0.5]; tipf = np.array([L[i]['L_toe_tip_px'] for i in flat_lock])
contact = [q for q in T if q['state'] in ('touch', 'bear', 'sink', 'release')]; first = contact[0]['n']
disp = np.array([q['line_y'] - y0 for q in T]); total = float(disp.max()); steps = np.abs(np.diff(disp))
k8 = st.S0 * 8.0
states = []
for q in T:
    if not states or states[-1]['state'] != q['state']: states.append(dict(state=q['state'], from_frame=q['n'], load=q['load'], pull=q['pull'], line_disp=round(q['line_y'] - y0, 3)))
close = [l for l in L if 40 <= l['n'] < play.T_WIDE]; stepfr = [l for l in L if first <= l['n'] <= contact[-1]['n']]
b33 = dict(planted_foot=dict(locked_frames=len(lock), pivot_drift_px=float(np.ptp(piv, axis=0).max()), evidence_pivot='structurally verified (the toe pivot of the placement matrix)',
                             rendered_toe_tip_drift_px_when_flat=[int(v) for v in np.ptp(tipf, axis=0)] if len(tipf) else None, flat_frames=len(flat_lock), evidence_tip='measured on the rendered alpha; includes the change of source print (9 distinct left prints)'),
           knee=dict(cross_sign_range=knee_sign, knee_x_ahead_of_hip_ankle_midpoint_min=knee_ahead, pass_every_frame=bool(knee_sign['R'][0] > 0 and knee_sign['L'][0] > 0) or bool(knee_sign['R'][1] < 0 and knee_sign['L'][1] < 0)),
           reach_residual=dict(at_contact_world_px=contact[0]['R_res'], max_in_contact_world_px=max(q['R_res'] for q in contact), max_in_contact_screen_px=max(q['R_res'] for q in contact) * k8, max_any_frame_world_px=max(q['R_res'] for q in T), max_L_world_px=max(q['L_res'] for q in T)),
           line=dict(first_contact_frame=first, max_abs_disp_before_contact=float(np.abs(disp[:first]).max()), total_sink_world_px=total, max_single_frame_change=float(steps.max()), max_single_frame_change_frac=float(steps.max() / total), at_frame=int(steps.argmax()) + 1,
                     sink_frames=[int(np.argmax(disp > 0.2)), int(disp.argmax())], final_disp=float(disp[-1]), settled_within_0p5_from_frame=int(len(disp) - np.argmax(np.abs(disp[::-1]) > 0.5)), bottom_line_max_move=float(max(np.abs(np.array(q['bot']) - np.array(T[0]['bot'])).max() for q in T)), min_gap_world_px=min(q['min_gap'] for q in T)),
           contact_states=states, heel_lift=dict(L_rot_max_deg=max(q['L_rot'] for q in T), at_frame=int(np.argmax([q['L_rot'] for q in T])), L_rot_at_first_contact=contact[0]['L_rot']), hip_drop_max=max(q['hip'][1] for q in T) - play.HIP_Y0,
           shoe=dict(bbox_width_px_min_in_close=min(l['R_shoe_w_px'] for l in close), bbox_width_px_min_during_step=min(l['R_shoe_w_px'] for l in stepfr), bbox_width_px_at_rest=max(l['R_shoe_w_px'] for l in close), length_along_sole_px=st.SHOE_LEN * k8),
           recoil_on_screen_s=(next(q['n'] for q in T if q['state'] == 'home') - next(q['n'] for q in T if q['state'] == 'release')) / 24.0,
           interior=dict(frozen_mask_bad_frac_max=max(l.get('interior_bad_frac', 0) for l in L), frozen_mask_excl_discs_max=max(l.get('interior_bad_frac_excl_discs', 0) for l in L), frames_over_0p5pct_excl_discs=sum(1 for l in L if l.get('interior_bad_frac_excl_discs', 0) > 0.005),
                         note='every flagged pixel in the close shot is the ink of the top line itself where it runs steep (the frozen mask is inset 1.2 px vertically, the ink is 1 px either side measured across the line); see proof.md'),
           distinct_source_prints=dict(R=len(set(l['fR'] for l in L)), L=len(set(l['fL'] for l in L))))
out = dict(cell='step', written_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), predictions_written_utc=pred['written_utc'], seconds_between_prediction_and_this_run=round(t_run - pred['written_unix'], 1),
           band=dict(params=dict(G=band.G, EA0=band.EA0, EA1=band.EA1, H1=band.H1, DAMP=band.DAMP, SUB=band.SUB, FOOT_FORCE=band.FOOT_FORCE), tension0_rest_drift_240_frames=drift0, tension1_rms_to_CARD=card_rms, band_py_sha256=hashlib.sha256(open(os.path.join(C, 'band.py'), 'rb').read()).hexdigest(), band_py_sha256_at_prediction=pred['band_py_sha256']),
           S260_S212=bench, S001=s001, B33=b33)
json.dump(out, open(os.path.join(C, 'proof.json'), 'w'), indent=1)
print(json.dumps(dict(tests=bench['tests'], rest=rest_dev, actual=a, takes={k: (v['states'], v['line_disp_max'], v['line_disp_final']) for k, v in takes.items()}, b33={k: b33[k] for k in ('planted_foot', 'knee', 'reach_residual', 'line', 'heel_lift', 'shoe', 'recoil_on_screen_s', 'interior', 'distinct_source_prints', 'hip_drop_max')}), indent=0)[:6000])
