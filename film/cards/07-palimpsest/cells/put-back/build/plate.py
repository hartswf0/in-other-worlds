#!/usr/bin/env python3
"""Stabilise the POTTERY frames on the fixed bench and build the empty-bench plate used for difference matting (B31)."""
from common import *
F=load_raw(); off,sc=bench_offsets(F); S=stabilise(F,off)
os.makedirs(f'{SRCD}/stab',exist_ok=True)
for f in range(490): cv2.imwrite(f'{SRCD}/stab/{f:04d}.png',S[f])
use=[f for f in range(0,490,2) if not 259<=f<=287]
st=np.stack([S[f] for f in use]).astype(np.float32)
B=np.percentile(st,10,axis=0)
bare=np.median(np.stack([S[f] for f in range(290,312,2)]).astype(np.float32),0)
B[105:185,60:160]=np.minimum(bare,np.percentile(np.stack([S[f] for f in range(288,316,2)]).astype(np.float32),50,axis=0))[105:185,60:160]
B=cv2.GaussianBlur(B,(0,0),0.6)
np.save(f'{SRCD}/plate.npy',B); cv2.imwrite(f'{SRCD}/plate.png',cv2.resize(B.astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC))
json.dump({'offsets':off.round(3).tolist(),'scores':sc.round(3).tolist(),'excluded_frames':'259-287 (camera reframes; not registrable to the bench)'},open(f'{CELL}/state/stabilisation.json','w'))
print('offset std',off.std(0),'n low score',(sc<0.93).sum())
