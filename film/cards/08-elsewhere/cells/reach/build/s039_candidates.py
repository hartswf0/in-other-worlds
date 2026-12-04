"""S039 Occluded Object Foundry, the part beyond refusal: for each cut-out class, the OBSERVED surface and a set of
CANDIDATE extents for what the source never showed, kept as numbers with their assumption and a scale / collision test
against the stage. Several candidates per object, none chosen, none drawn, no mesh built (no 3D tool is installed)."""
import json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..')); sys.path.insert(0, CARD)
import stage
sys.argv = sys.argv[:1]; sys.path.insert(0, HERE); import render as R, cut2
recs = json.load(open(f'{CELL}/layers/s039_records.json'))
head_src = float(np.mean([2 * cut2.ell(i)[3] for i in range(24, 150)])); head_w = head_src * R.T_M; top = R.T_Y
vis = [r['visible_surface_px'] for r in recs['toddler']]
tod = dict(object='toddler', observed=dict(frames=len(recs['toddler']), visible_surface_px_min_max=[min(vis), max(vis)], top_world_y=round(top, 1), source_edge_world_y=round(R.T_BOTTOM, 1),
              head_height_world_px=round(head_w, 1), evidence='measured from masks and the hand-set head ellipses'),
    unseen='legs and feet below the source frame edge; the far arm and far side of the body',
    candidates=[dict(id=f'stature-{k}-heads', assumes=f'a toddler is {k} head heights tall (proportion rule, not from the source)', stature_world_px=round(k * head_w, 1), feet_world_y=round(top + k * head_w, 1),
                     missing_below_source_edge_world_px=round(top + k * head_w - R.T_BOTTOM, 1),
                     test_against_stage=dict(floor_y=stage.FLOOR_Y, feet_below_floor_line_by=round(top + k * head_w - stage.FLOOR_Y, 1), collides_with_floor_line=bool(top + k * head_w > stage.FLOOR_Y),
                                             taller_than_wall_square_168=bool(k * head_w > 168)), status='inferred, unverified') for k in (4.0, 4.5, 5.0)],
    chosen=None, drawn=[], verdict='every candidate puts his feet far below stage.FLOOR_Y: the standee cannot be completed on this stage at this size; the truncation is kept below the film frame')
ha = [r for r in recs['hand'] if 16 <= r['source_frame'] <= 57]; arm_src = float(np.mean([r['bbox'][3] - r['bbox'][1] for r in ha]))
hand = dict(object='hand and forearm', observed=dict(frames=len(ha), mean_visible_length_source_px=round(arm_src, 1), mean_visible_length_world_px=round(arm_src * R.HM, 1), evidence='measured from masks'),
    unseen='upper arm, shoulder and body beyond the source frame top edge; the palm side of the hand',
    candidates=[dict(id=f'upper-arm-{k}', assumes=f'upper arm is {k} x the visible forearm-and-hand length (proportion rule)', extra_length_world_px=round(k * arm_src * R.HM, 1),
                     depth_of_shoulder_on_the_plane=min(R.D_NEAR, round(R.K * (arm_src * R.HM * (1 + k)) / R.ROOT, 1)),
                     test_against_stage=dict(shoulder_nearer_than_camera=True, inside_D_AT_WALL=False), status='inferred, unverified') for k in (0.8, 1.0, 1.2)],
    chosen=None, drawn=[], verdict='the arm runs out of the film frame behind the pan in every frame shown; nothing beyond the source edge is drawn')
pan = dict(object='pan', observed=dict(frames=len(recs['pan']), rim_width_source_px=2 * cut2.PAN_E[2], rim_width_world_px=round(2 * cut2.PAN_E[2] * R.P_M, 1), evidence='hand-set ellipse and masks'),
    unseen='the far outside wall, the underside, the handle (left out of the matte), seeds under the top layer',
    candidates=[dict(id='depth-of-pan-' + n, assumes=a, status='inferred, unverified') for n, a in (('shallow', 'height is a third of the rim width'), ('deep', 'height is two thirds of the rim width'))],
    chosen=None, drawn=[], verdict='the pan is cut by the film frame at the bottom in every frame shown')
h = json.load(open(f'{CELL}/handoff.json'))
json.dump(dict(scion='S039', not_built='no mesh, no unseen-view render, no held-out-view test: no 3D reconstruction tool is installed and the source gives one view', objects=[tod, hand, pan],
               seed_past_the_wall=dict(observed_until=h['crossed'], candidates=h['candidate_fates'], chosen=h['chosen'], drawn=h['drawn'])), open(f'{CELL}/s039_candidates.json', 'w'), indent=1)
print(json.dumps(tod['candidates'], indent=0)[:900])
