#!/usr/bin/env python3
"""S198: silent, textless cause strips, one per cell, cut from the assembled pre-encode frames (frames-film/). Output frames-cause/<cell>.jpg."""
import os, json, cv2, numpy as np
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); edl = json.load(open(os.path.join(CARD, 'build', 'edl.json'))); S = {s['id']: s for s in edl['segments']}
out = os.path.join(CARD, 'frames-cause'); os.makedirs(out, exist_ok=True)
def strip(name, first, n, step, cols=12, sz=160):
    fr = [first + i * step for i in range(n)]
    ims = [cv2.resize(cv2.imread(os.path.join(CARD, 'frames-film', '%05d.png' % f)), (sz, sz), interpolation=cv2.INTER_AREA) for f in fr]
    rows = [np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]
    cv2.imwrite(os.path.join(out, name + '.jpg'), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85]); return dict(cell=name, film_frames=[fr[0], fr[-1]], step=step)
log = [strip('house', S['H4']['film_frames'][0], 60, 1, cols=10),   # her room: fifth press, sixth press finds paper in the set
       strip('put', S['P2']['film_frames'][0] + 70, 36, 1),           # hesitation, release at cell tick 82, fall, strike
       strip('refuse', S['R.B']['film_frames'][0] + 40, 48, 2),       # run B: set on rim, press, ram, slip, roll off
       strip('turn', S['T.wide']['film_frames'][0] + 112, 48, 1),     # hard crank start, cut to CLOSE at tick 130, over the top
       strip('look-in', S['L.C']['film_frames'][0] + 32, 36, 2)]      # hand caps the lens, cut to the end card
json.dump(log, open(os.path.join(CARD, 'proof', 'cause_strips.json'), 'w'), indent=1)
