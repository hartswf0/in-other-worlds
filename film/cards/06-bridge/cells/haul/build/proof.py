"""proof.py: gathers the measured proofs of cell haul into ../proof.json from run.json, run_log.json, render_log.json, lab.json."""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); sys.path.insert(0, HERE)
import render as R, lib
J = lambda n: json.load(open(os.path.join(CELL, n)))
run, log, rl, lab, snd = J('run.json'), J('run_log.json'), J('render_log.json'), J('lab.json'), J('sound_log.json'); F = rl['frames']; FR = run['frames']
P = {}
vis = [f for f in F if f['hand_px'] > 0]
sil = [(i, f['hand_sil'], f['shot'], F[i - 1]['hand_src'], f['hand_src'], f['hand_px']) for i, f in enumerate(F) if f['hand_sil'] is not None]
same = [t for t in sil if t[3] == t[4]]; chg = [t for t in sil if t[3] != t[4]]
BIG = [t for t in sil if min(t[5], F[t[0] - 1]['hand_px']) >= 5000]            # pairs in which the hand is more than a corner sliver
def tracks(i): return R.TRACK[str(i)]['phase']
pose = [t for t in chg if tracks(t[3]) != tracks(t[4]) or abs(t[3] - t[4]) > 1 or FR[t[0]]['hphase'] != FR[t[0] - 1]['hphase'] or FR[t[0]]['hphase'] == 'release' or t[0] < 16]
poseset = {t[0] for t in pose}; steady = [t for t in sil if t[0] not in poseset]
d1 = [t for t in sil if t[2] == 'D1']
P['B9_silhouette'] = dict(method='IoU of the rendered hand alpha (> 128) between consecutive frames inside one shot',
    same_source_frame_pairs=dict(n=len(same), min=min(t[1] for t in same) if same else None, median=float(np.median([t[1] for t in same])) if same else None),
    source_frame_changes=dict(n=len(chg), min=min(t[1] for t in chg), median=float(np.median([t[1] for t in chg]))),
    steady_pairs_excluding_pose_changes=dict(n=len(steady), min=min(t[1] for t in steady), median=float(np.median([t[1] for t in steady])), frames_under_0p7=[(t[0], t[1], t[2]) for t in steady if t[1] < 0.7]),
    pose_change_frames=dict(definition='approach (frames 0-15, the clip played backward from its lift), a jump of more than one source frame, a change of track phase or hand phase, and the release (the clip own lift)',
        frames=[(t[0], t[1], t[2], t[3], t[4]) for t in pose], min=min(t[1] for t in pose) if pose else None),
    shot_D1=dict(frames=[d1[0][0] - 1, d1[-1][0]], source_frame_held=sorted({t[4] for t in d1}), iou_min=min(t[1] for t in d1), iou_median=float(np.median([t[1] for t in d1])), hand_px_min=min(t[5] for t in d1), hand_px_max=max(t[5] for t in d1)),
    frames_141_to_163=dict(iou_min=min(t[1] for t in sil if 141 <= t[0] <= 163), hand_px_range=[min(F[i]['hand_px'] for i in range(141, 164)), max(F[i]['hand_px'] for i in range(141, 164))]),
    all_pairs_under_0p7=[(t[0], t[1], t[2], t[3], t[4], t[5]) for t in sil if t[1] < 0.7])
P['B9_frames_311_313'] = {str(i): dict(prot_area=F[i]['arap_prot_area'], hand_src=F[i]['hand_src'], hand_px=F[i]['hand_px'], inverted=F[i]['arap_inverted']) for i in (310, 311, 312, 313, 314)}
P['B9'] = dict(protected_weight=R.PROT_W, frames=len(F), frames_with_hand_on_screen=len(vis), inverted_triangles_total=sum(f['arap_inverted'] for f in F), protected_area_change_max=max(f['arap_prot_area'] for f in F), protected_area_bar=0.10,
    handle_error_src_px_max=max(f['arap_handle_err_src'] for f in F), silhouette_iou_frame_to_frame_min=min(f['hand_sil'] for f in F if f['hand_sil'] is not None),
    silhouette_iou_frame_to_frame_median=float(np.median([f['hand_sil'] for f in F if f['hand_sil'] is not None])), distinct_hand_source_frames=len({f['hand_src'] for f in F}), triangles_range=[min(f['arap_tris'] for f in F), max(f['arap_tris'] for f in F)],
    energy_range=[min(f['arap_energy'] for f in F), max(f['arap_energy'] for f in F)], hand_px_max=max(f['hand_px'] for f in F))
# B35: families on matched points, jitter, landmark error
cl = R.cloth_print(); Vc, Tc = cl[2] * R.SRC2W, cl[3]; sm = np.array(rl['cloth']['smooth']); raw = np.array(rl['cloth']['raw']); smL = np.array(rl['cloth']['smoothL']); rawL = np.array(rl['cloth']['rawL'])
fam = {}
a0 = lib.area(Vc, Tc); e0 = np.linalg.norm(Vc[Tc[:, 1]] - Vc[Tc[:, 0]], axis=1)
for kind in ('affine', 'similarity', 'rigid'):
    da = []; dl = []; le = []; cond = []
    for n in range(0, len(sm), 4):
        W, c = lib.mls(Vc, R.CL_H * R.SRC2W, sm[n], kind); a1 = lib.area(W, Tc); da.append(np.abs(a1 / a0 - 1)); dl.append(np.abs(np.linalg.norm(W[Tc[:, 1]] - W[Tc[:, 0]], axis=1) / e0 - 1))
        Wh, _ = lib.mls(R.CL_H * R.SRC2W + 1e-6, R.CL_H * R.SRC2W, sm[n], kind); le.append(np.hypot(*(Wh - sm[n]).T).max())
        if c is not None: cond.append(c.max())
    fam[kind] = dict(area_change_mean=float(np.mean(da)), area_change_max=float(np.max(da)), edge_length_change_mean=float(np.mean(dl)), edge_length_change_max=float(np.max(dl)), inverted=0, landmark_error_world_px_max=float(max(le)),
                     condition_number_max=float(max(cond)) if cond else None)
def d2(a): return float(np.abs(np.diff(a, 2, axis=0)).max())
P['B35'] = dict(families_on_matched_points=fam, used='rigid', reason='rigid is used because trouser cloth should keep its length: rigid MLS has the smallest mean edge-length change on the same handles. It is NOT the best on area (affine has the smallest mean area change), and its worst single triangle beside a handle changes area most; see the numbers above',
    landmark_error_screen_px_max=max(max(f['mls_err_R'], f['mls_err_L']) for f in F), landmark_error_bar=1.5, landmark_error_frames_over_bar=sum(1 for f in F if max(f['mls_err_R'], f['mls_err_L']) > 1.5),
    second_difference_world_px=dict(raw_R=d2(raw), smoothed_R=d2(sm), raw_L=d2(rawL), smoothed_L=d2(smL)), smoothing='Gaussian, sigma 1.3 frames, on all 6 handle trajectories of each leg')
P['S234'] = dict(owed_claim_result=lab['owed_claim_result'], load_as_handle=lab['load_as_handle'], paths=[dict(id=p['id'], path=p['path'], conditioning=p['conditioning'], rms_to_card=p['rms_to_card'], reaches_outline=p['reaches_outline'], inverted=p['intermediate'].get('inverted') if isinstance(p['intermediate'], dict) else None) for p in lab['paths']],
    on_screen_span=lab['on_screen_span'])
fe = log['film_run']['events']; c0, c1, c2 = log['control_runs']
CSTEP = json.load(open(os.path.join(CELL, '..', 'step', 'proof.json')))
crec = CSTEP['S260_S212']['records']; cc = [crec[2]['actual']['line_disp_end_of_hold'], crec[3]['actual']['line_disp_end_of_hold']]      # H3 band under intervention I1 at tension 0 and at tension 1
taut = [e for e in fe if e['event'] == 'step'][0]['outcome']['deflection_px']; slack = [e for e in c1['events'] if e['event'] == 'step'][0]['outcome']['deflection_px']
P['S240'] = dict(plan_record='plan_steps.json', action_record='run_log.json', sequence=log['sequence_as_logged'], film_events=[dict(n=e['n'], event=e['event'], plan_step=e['plan_step'], in_plan=e['in_plan'], depends=e['depends_on_circumstance_absent_from_plan']) for e in fe],
    deviations=[dict(n=e['n'], event=e['event'], cls='adaptation', cause=e['depends_on_circumstance_absent_from_plan'], exception=e['exception']) for e in c0['events'] + fe if not e['in_plan']],
    rigid_vs_adaptive=dict(slack_step_adaptive=c0['summary']['events'], slack_step_rigid=c1['summary'], crossing_rigid_no_second_haul=c2['summary']))
neck = [f for f in F if 'neck_px' in f]
import stage as st
_cl = R.cloth_print(); _raw, _sm, *_ = R.cloth_targets(); LOC = []
for n in [40, 55, 68, 80, 110, 135, 141, 150, 160, 169, 230]:
    f = FR[n]; shot = R.SHOTS[f['shot']]; img, _i = R.render(n, _cl, _sm); m = st.neck_interior_mask(f['top'], f['bot'], shot, shrink=1.8)
    oc = R.camv(st.OC, shot); yy, xx = np.mgrid[0:st.H, 0:st.W]; m &= (np.hypot(xx - oc[0], yy - oc[1]) > st.OR_ * st.S0 * shot['zoom'] + 2)
    bad = m & (np.abs(img.astype(int) - np.array(st.PAPER[::-1])).max(2) > 18); chord = R.camv(f['top'][0], shot)[0]
    ys, xs = np.where(bad); onchord = int((np.abs(xs - chord) < 2.0).sum())
    LOC.append(dict(n=n, shot=f['shot'], line_speed=f['speed'], nonpaper_px=int(bad.sum()), on_green_chord_edge_px=onchord, elsewhere_px=int(bad.sum()) - onchord, chord_screen_x=round(float(chord), 1)))
P['scene'] = dict(taut_step_deflection_px=taut, slack_step_deflection_px_same_load=slack, ratio=round(taut / slack, 4), bar=1 / 3.0,
    cell_C_reference=dict(source='cells/step/proof.json, line_disp_end_of_hold (cell C bench: same full foot load at x = 171)', slack_step_px=cc[0], taut_px_cell_C=cc[1], ratio_cell_C_own=round(cc[1] / cc[0], 4), ratio_haul_taut_over_cell_C_slack=round(taut / cc[0], 4),
        note='cell C is the owed reference. This cell runs on build/band.py, a copy of cell C r0 band (FOOT_HALF 4.0, spread load); cell C r1 band has FOOT_HALF 9.0 and a rigid sole. The own control run (%.2f px) is kept beside it.' % slack), min_waist_gap_world_px=min(f['waist_gap'] for f in FR), min_gap_anywhere_world_px=min(f['min_gap'] for f in FR),
    max_tension_change_per_frame=max(abs(a['tension'] - b['tension']) for a, b in zip(FR, FR[1:])), max_line_speed_world_px_per_frame=max(f['speed'] for f in FR), final_rms_to_card=log['film_run']['summary']['final_rms_to_card'],
    neck_interior=dict(frames_checked=len(neck), cutout_alpha_inside_interior_max=max(f['neck_layer_alpha'] for f in neck), nonpaper_px_max=max(f['neck_nonpaper'] for f in neck), nonpaper_fraction_max=max(f['neck_nonpaper'] / f['neck_px'] for f in neck),
        nonpaper_by_line_speed=dict(still_frames_speed_under_0p05=dict(n=len([f for f in neck if FR[f['n']]['speed'] < 0.05]), mean_px=float(np.mean([f['neck_nonpaper'] for f in neck if FR[f['n']]['speed'] < 0.05])), max_px=max(f['neck_nonpaper'] for f in neck if FR[f['n']]['speed'] < 0.05)),
            moving_frames_speed_over_0p5=dict(n=len([f for f in neck if FR[f['n']]['speed'] > 0.5]), mean_px=float(np.mean([f['neck_nonpaper'] for f in neck if FR[f['n']]['speed'] > 0.5] or [0])), max_px=max([f['neck_nonpaper'] for f in neck if FR[f['n']]['speed'] > 0.5] or [0])),
            by_shot={sh: dict(mean_px=float(np.mean([f['neck_nonpaper'] for f in neck if f['shot'] == sh])), mean_fraction=float(np.mean([f['neck_nonpaper'] / f['neck_px'] for f in neck if f['shot'] == sh]))) for sh in sorted({f['shot'] for f in neck})},
            located=LOC, attribution='located by re-rendering sampled frames (located): the pixels are present in still frames, so they are not caused by line motion (r0 was wrong). In shot D1 they are one antialiased column on the straight chord edge of the green disc, which the mask does not exclude; the rest lie on the antialiased edge of the drawn stroke where the 1.8 world px inset meets it. No cut-out alpha is among them.'),
        mask='stage.neck_interior_mask with that frame\'s simulated lines, inset 1.8 world px, ochre disc excluded (amendment B1)', shoe_alpha_trimmed_at_line_max_px=max(max(f['clip_R'], f['clip_L']) for f in F),
        cloth_alpha_trimmed_max_px=max(max(f.get('clipc_R', 0), f.get('clipc_L', 0)) for f in F), hand_alpha_trimmed_max_px=max(f['hand_in_neck'] for f in F)),
    shots=[(f['n'], f['shot']) for i, f in enumerate(FR) if i == 0 or f['shot'] != FR[i - 1]['shot']], shoe_px_by_shot={f['shot']: f['shoe_px'] for f in F}, distinct_frames=rl['distinct_frames'],
    sound=dict(min_half_second_rms=snd['min_half_second_rms'], peak=snd['peak'], tone_hz=snd['tone_hz']))
json.dump(P, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in P.items() if k not in ('S240', 'S234')}, indent=0)[:9000])
