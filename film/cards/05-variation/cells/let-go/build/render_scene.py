"""Render the scene (288 frames, global 312-599), run 1 twice (before and after the branch) and write trace/history."""
import os, sys, json, numpy as np, cv2
import engine as E
OUT = E.SRC + '/frames-scene'; os.makedirs(OUT, exist_ok=True)
S_NEW = float(json.load(open(os.path.join(E.HERE, '../sweep.json')))['chosen'])
r1 = E.make_revision('r1', 1.0)
def render_run1():
    hs = []
    for r in range(0, E.DEED + E.T1 + 40):
        g = 240 - (E.DEED + E.T1) + r                       # run 1's entry coincides with the stage's ring emission at global 240
        im, _ = E.render(r1, r, E.CAM_WIDE, g, att_f=r); hs.append(E.sha(im))
    return hs
h_before = render_run1()
r2 = E.make_revision('r2', S_NEW, parent='r1')
SHOTS = [(0, 36, 'wide', E.CAM_WIDE), (36, 96, 'close-mast-head', E.CAM_HEAD), (96, 180, 'wide', E.CAM_WIDE),
         (180, 252, 'close-disc', E.CAM_DISC), (252, 288, 'wide', E.CAM_WIDE)]
trace = []
for a, b, name, cam in SHOTS:
    for f in range(a, b):
        im, drawn = E.render(r2, f, cam, E.G0 + f, trail_static=[(r1, None)])
        cv2.imwrite(OUT + '/f%04d.png' % f, im[:, :, ::-1])
        trace.append(dict(scene_frame=f, global_frame=E.G0 + f, shot=name, cam=list(cam), body=drawn, rings=len(E.stage.ring_state(E.G0 + f)),
                          revision='r2', sha=E.sha(im)))
h_after = render_run1()
json.dump(dict(shots=[[a, b, n, list(c)] for a, b, n, c in SHOTS], frames=trace), open(os.path.join(E.HERE, '../trace.json'), 'w'))
def slim(rv):
    rv = json.loads(json.dumps(rv, default=float)); return rv
json.dump(dict(revisions=[slim(r1), slim(r2)], run1_hashes_before_branch=h_before, run1_hashes_after_branch=h_after,
               run1_identical=h_before == h_after), open(os.path.join(E.HERE, '../history.json'), 'w'), indent=0)
print('run1 identical after branch:', h_before == h_after, len(h_before), 'frames; scene frames', len(trace))
