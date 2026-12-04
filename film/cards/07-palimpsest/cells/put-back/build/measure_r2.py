#!/usr/bin/env python3
"""S198 r2: pale mark on the bare wheel vs the two cups. Run only after predictions-r2.json is frozen. Writes state/miss-r2.json."""
from common import *
import hashlib
S=[cv2.imread(f'{SRCD}/stab/{f:04d}.png',0).astype(np.float32) for f in range(490)]
bare=np.median(np.stack([S[f] for f in range(290,318,2)]),0); g=cv2.GaussianBlur(bare,(0,0),0.8)
geo=json.load(open(f'{CELL}/state/geometry.json')); wp=np.array(geo['wheel_polygon_source_px'],np.float32)
wm=np.zeros((240,320),np.uint8); cv2.fillPoly(wm,[wp.astype(np.int32)],1); wm=cv2.erode(wm,np.ones((9,9),np.uint8))
hi=np.percentile(g[wm>0],95); lo=np.median(g[wm>0]); mid=(hi+lo)/2
res={}
for d in (-5,0,5):
    m=((g>mid+d)&(wm>0)).astype(np.uint8); n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    k=1+np.argmax(st[1:,4]); res[d]=dict(centroid=cen[k].round(2).tolist(),area=int(st[k,4]),bbox=st[k,:4].tolist(),n_components_over_20px=int((st[1:,4]>20).sum()))
    if d==0: np.save(f'{SRCD}/mark_matte.npy',(lab==k))
raw=json.load(open(f'{CELL}/state/measure_raw.json'))['frames']
def win(name,a,b): return np.array([r['foot'] for r in raw[name] if a<=r['f']<=b])
A1=win('cup1',214,236); A2=win('cup2',352,374)
c1=np.median(A1,0); c2=np.median(A2,0); m=np.array(res[0]['centroid']); ms=np.array([res[d]['centroid'] for d in res])
mspread=float(np.linalg.norm(ms.max(0)-ms.min(0)))
s1=float(np.sqrt((A1.std(0)**2).sum()+mspread**2)); s2=float(np.sqrt((A2.std(0)**2).sum()+mspread**2))
e1=float(np.linalg.norm(c1-m)); e2=float(np.linalg.norm(c2-m)); d2=float(np.linalg.norm(c2-c1))
st=json.load(open(f'{CELL}/state/stabilisation.json'))
out=dict(prediction='predictions-r2.json',prediction_sha256=hashlib.sha256(open(f'{CELL}/predictions-r2.json','rb').read()).hexdigest(),
 mark=dict(grey_wheel_median=float(lo),grey_mark_p95=float(hi),midpoint=float(mid),by_threshold=res,centroid_spread_px=round(mspread,2)),
 note_foot_centre='foot centre here is (stem mid x, foot bottom edge y) as in r0 measure.py; the mark centroid is the middle of an oval about 12 px tall, so the y components are not the same kind of point: the foot bottom rests on the FRONT half of the mark. x is comparable directly.',
 c1=c1.round(2).tolist(),c2=c2.round(2).tolist(),n1=len(A1),n2=len(A2),std1=A1.std(0).round(2).tolist(),std2=A2.std(0).round(2).tolist(),
 e1_px=round(e1,2),e2_px=round(e2,2),e1_vec=(c1-m).round(2).tolist(),e2_vec=(c2-m).round(2).tolist(),sigma1=round(s1,2),sigma2=round(s2,2),
 d2_px_NOT_preregistered=round(d2,2),d2_vec=(c2-c1).round(2).tolist())
print(json.dumps(out,indent=1))
json.dump(out,open(f'{CELL}/state/miss-r2-raw.json','w'),indent=1)
