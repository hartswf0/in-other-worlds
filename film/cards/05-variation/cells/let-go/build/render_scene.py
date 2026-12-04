"""Render the scene (288 frames, global 312-599). Run 1 is re-rendered before and after the branch and hashed against cell 1's own
rendered frames. Writes ../trace.json, ../history.json and frames under sources/let-go/."""
import os, json, numpy as np, cv2
import engine as E
OUT = E.SRC + '/frames-scene'; CTL = E.SRC + '/frames-control'
for d in (OUT, CTL): os.makedirs(d, exist_ok=True)
sw = json.load(open(os.path.join(E.CELL, 'sweep.json'))); S_NEW = float(sw['chosen'])
r1 = E.make_r1()
def cam1(c): return E.CAM_WIDE if c < 200 else E.CAM_DISC
def render_run1(): return [E.sha(E.render(r1, c, cam1(c), c)[0]) for c in range(E.C0, 312)]
def cell1_hashes(): return [E.sha(cv2.imread(E.C1SRC + '/frames-out/%04d.png' % c)[..., ::-1]) for c in range(E.C0, 312)]
h_before = render_run1()
r2 = E.make_branch('r2', S_NEW); ctl = E.make_branch('control-1.00', 1.0)
SHOTS = [(0, 24, 'wide', E.CAM_WIDE), (24, 72, 'close-mast-head', E.CAM_HEAD), (72, 168, 'wide', E.CAM_WIDE), (168, 240, 'close-disc', E.CAM_DISC), (240, 288, 'wide', E.CAM_WIDE)]
trace = []
for a, b, name, cam in SHOTS:
    for j in range(a, b):
        c = E.C0 + j; im, drawn = E.render(r2, c, cam, E.G0 + j, history=[r1])
        cv2.imwrite(OUT + '/f%04d.png' % j, im[..., ::-1])
        emits = sorted(set(r1['ring_emit_global'] + r2['ring_emit_global']))
        trace.append(dict(scene_frame=j, global_frame=E.G0 + j, cell1_clock=c, shot=name, cam=list(cam), body=drawn, rings=sum(1 for g in emits if g <= E.G0 + j - (E.G0 + j) % 2), revision='r2', sha=E.sha(im)))
for j in list(range(0, 288, 8)) + [287]:                       # the control branch (s = 1.00) as a real render, wide, same clock
    im, _ = E.render(ctl, E.C0 + j, E.CAM_WIDE, E.G0 + j, history=[r1]); cv2.imwrite(CTL + '/f%04d.png' % j, im[..., ::-1])
h_after = render_run1(); h_c1 = cell1_hashes()
json.dump(dict(shots=[[a, b, n, list(c)] for a, b, n, c in SHOTS], note='scene frame j shows cell-1 clock 60+j throughout; cuts change the camera only, never the clock', frames=trace), open(os.path.join(E.CELL, 'trace.json'), 'w'))
slim = lambda rv: json.loads(json.dumps(rv, default=float))
ledger = dict(deed_slot=r2['deed_slot'], old=dict(horizontal_push_speed_scale=1.0, vx_px_per_frame=E.M['vx']), new=r2['deed'],
    recomputed=[dict(dep='arc', old='cell 1 trace path', new='fitted model with vx scaled: x=%.2f+%.4f*t' % (E.M['x0'], S_NEW * E.M['vx'])),
                dict(dep='pose schedule', old='trace entries 300..503 in order', new='B38 decode, %d poses' % len(set(r2['flight']))),
                dict(dep='landing', old=sw['run1_landing_from_trace'], new=r2['landing']),
                dict(dep='events', old=[e['e'] for e in r1['events']], new=[e['e'] for e in r2['events']]),
                dict(dep='outline trail', old='%d outlines on the trace path' % len(r1['trail']), new='%d outlines on the new arc' % len(r2['trail'])),
                dict(dep='ring emission list (global frames)', old_if_repeated=ctl['ring_emit_global'], new=r2['ring_emit_global'], frozen_stage_schedule_up_to_600=[g for g in E.STAGE_EMIT if g <= 600])],
    unchanged=['mast', 'attendant and his clock', 'disc', 'ring 1 (run 1\'s own, global 240)', 'run-1 outline trail', 'fall (vy0, g)'])
json.dump(dict(revisions=[slim(r1), slim(r2), slim(ctl)], branch_ledger=ledger, run1_hashes_before_branch=h_before, run1_identical_after_branch=h_before == h_after,
               run1_equals_cell1_rendered_frames=h_before == h_c1, run1_frames=len(h_before)), open(os.path.join(E.CELL, 'history.json'), 'w'), indent=0)
print('run1 identical after branch:', h_before == h_after, '| equals cell 1 frames-out:', h_before == h_c1, len(h_before), 'frames; scene', len(trace))
