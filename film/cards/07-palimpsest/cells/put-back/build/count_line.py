#!/usr/bin/env python3
"""S043 measurement: for every output frame, how many ring-1 line pixels are actually visible (dark) on screen."""
from common import *
log=json.load(open(f'{CELL}/state/render_log.json'))['frames']
R={'AB':np.load(f'{SRCD}/ringmask_AB.npy')>0.5,'C':np.load(f'{SRCD}/ringmask_C.npy')>0.5}
out=[]
for r in log:
    im=cv2.imread(f"{SRCD}/frames-out/{r['i']:04d}.png").astype(int); dark=(im.max(2)<70)
    m=R[r['win']]; vis=int((dark&m).sum()); out.append(dict(i=r['i'],tag=r['tag'],src=r['src'],line_px_total=int(m.sum()),line_px_visible=vis))
json.dump(out,open(f'{CELL}/state/line_visibility.json','w'))
import itertools
for tag,g in itertools.groupby(out,key=lambda r:r['tag']):
    g=list(g); print(tag,g[0]['i'],g[-1]['i'],'total',g[0]['line_px_total'],'visible:',[x['line_px_visible'] for x in g[::2]])
