#!/usr/bin/env python3
"""rebuild_shot.py (B54/S183 rebuild test). Re-renders every frame of one shot from build/band_log.npz, the cut-out files and the camera
recorded in build/frames.json, and compares each frame's hash with the hash recorded at build. Writes build/rebuild_check.json.
usage: rebuild_shot.py [shot id, default C4-let-go-and-return]"""
import sys, os, json, hashlib, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import film as F
sid = sys.argv[1] if len(sys.argv) > 1 else 'C4-let-go-and-return'
FR = json.load(open(f'{HERE}/frames.json')); B = np.load(f'{HERE}/band_log.npz')
import stage_c as S
L = dict(x=B['x'].astype(np.float64), n=B['n'], joined=B['joined'], child_peg=B['child_peg'].astype(np.float64), node={op: S.SLOTS[s] for s, op in S.DEFAULT_ORDER.items()},
         grip=[dict(zip(S.OPS, g)) for g in B['grip']], react=[{op: list(r) for op, r in zip(S.OPS, rr)} for rr in B['react']])
S.set_natural(L['node'])
fs = [f for f in FR if f['shot'] == sid]; ok = 0; bad = []
for r in fs:
    img, _ = F.compose(r['f'], L); h = hashlib.sha256(img.tobytes()).hexdigest()[:16]
    if h == r['sha16']: ok += 1
    else: bad.append(r['f'])
res = dict(shot=sid, frames=len(fs), hash_equal=ok, differing=bad[:20], note='float32 band log vs the float64 run can differ by a pixel; differing frames are listed, not hidden')
json.dump(res, open(f'{HERE}/rebuild_check.json', 'w'), indent=1); print(res)
