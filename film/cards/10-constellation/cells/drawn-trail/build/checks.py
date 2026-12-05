"""B18 style contract checks (build/style_contract.json), measured on rendered layers: the ink-only layer and the hand alpha of the
same frames that are in clip.mp4. r1: every 3rd frame plus every event frame and frame 128."""
import numpy as np, cv2, json, os, math
from stage import *
import render
C=json.load(open(os.path.join(HERE,'style_contract.json')))
st,info=run('acw'); rows=[]; AX=np.array(render.track['axis'])
for s in st:
    f=s['f']; view=render.shot(f)
    if f%3 and not s['ev'] and f!=128: continue
    M=render.cam_for(f,st); k=float(np.linalg.norm(M[:,0]))
    img,ink,ha=render.render_frame(s,'acw',M,layers=True)
    paper=np.array(PAPER[::-1],np.float32); mask=(np.abs(ink.astype(np.float32)-paper).sum(2)>300).astype(np.uint8)
    row=dict(f=f,view=view,mode=s['mode'],px_per_card=round(k,3))
    if mask.sum()>50:
        dt=cv2.distanceTransform(mask,cv2.DIST_L2,5)
        # line weight: integrate the ink coverage across the line (along its normal, bilinear, 0.1 px steps) at points along the stroke,
        # away from both ends and the frame border. Coverage = how far the pixel is from paper toward ink, 0..1.
        cov=((paper-ink.astype(np.float32)).sum(2)/float((paper-np.array(INK[::-1],np.float32)).sum())).astype(np.float32)
        pts=stroke_points(s,'acw'); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))])
        d=np.gradient(pts,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-12; nrm=np.stack([-d[:,1],d[:,0]],1)
        ws=[]
        for i in range(3,len(pts)-3,3):
            if L[i]<5 or L[-1]-L[i]<5: continue
            c=M[:,:2]@pts[i]+M[:,2]
            if not (30<c[0]<930 and 30<c[1]<930): continue
            t=np.arange(-2.5*k,2.5*k,0.1); xy=c[None,:]+t[:,None]*nrm[i][None,:]
            v=cv2.remap(cov,xy[:,0].astype(np.float32)[None,:],xy[:,1].astype(np.float32)[None,:],cv2.INTER_LINEAR); ws.append(float(v.sum()*0.1))
        if len(ws)>3: row.update(width_px=round(float(np.median(ws)),2),width_card=round(float(np.median(ws))/k,3),width_card_min=round(min(ws)/k,3),width_card_max=round(max(ws)/k,3))
        core=dt>max(1.5,0.3*k)
        if core.sum()>10: row['ink_rgb']=[int(round(v)) for v in ink[core].reshape(-1,3).mean(0)[::-1]]
    if s['gripping'] and ha is not None and ha.max()>0:
        # marker tip re-detected from the composited hand alpha (extreme point along the arm axis as it lies on screen)
        Rr=M[:,:2]@Rm(s['beta']); ax=Rr@AX; ax/=np.linalg.norm(ax); Y,X=np.nonzero(ha>128); pr=X*ax[0]+Y*ax[1]; kk=np.argsort(pr)[-max(6,len(pr)//400):]
        tip=np.array([X[kk].mean(),Y[kk].mean()]); Yi,Xi=np.nonzero(mask)
        tipL=M[:,:2]@s['P']+M[:,2]
        if len(Xi) and 0<=tipL[0]<960 and 0<=tipL[1]<960:
            d=np.hypot(Xi-tip[0],Yi-tip[1]); row['ink_to_tip_px']=round(float(d.min()),2)
            near=np.hypot(Xi-tipL[0],Yi-tipL[1])<8*k; ahead=0.0
            pts=stroke_points(s,'acw'); dirs=[pts[-1]-pts[-2]]
            if s['mode'] in('draw','strain'):
                a=np.radians(phi_of(s['th_tip'],'acw')); dirs.append(np.array([-np.sin(a),-np.cos(a)]))
            for dw in dirs:                      # ink beyond the logged tip: along the band's own end, and along the ring in the direction of travel
                ts=M[:,:2]@dw; ts/=np.linalg.norm(ts)
                if near.any(): ahead=max(ahead,float(((Xi-tipL[0])*ts[0]+(Yi-tipL[1])*ts[1])[near].max()))
            row['ink_ahead_px']=round(max(0.0,ahead),2); row['tip_detect_vs_log_px']=round(float(np.hypot(*(tip-tipL))),2)
    rows.append(row)
wc=[r['width_card'] for r in rows if 'width_card' in r]+[r['width_card_min'] for r in rows if 'width_card' in r]+[r['width_card_max'] for r in rows if 'width_card' in r]; it=[r['ink_to_tip_px'] for r in rows if 'ink_to_tip_px' in r]; ah=[r['ink_ahead_px'] for r in rows if 'ink_ahead_px' in r]
cols=np.array([r['ink_rgb'] for r in rows if 'ink_rgb' in r])
# whip: largest one-frame move of the free end after each slip (card px)
ends=np.array([s['end'] for s in st]); step=np.linalg.norm(np.diff(ends,axis=0),axis=1)
whip={str(sf):round(float(step[sf:sf+12].max()),2) for sf in info['slips']}
res=dict(contract=C,samples=len(rows),
  line_weight_card_px=dict(n=len(wc),min=min(wc),max=max(wc),median=float(np.median(wc)),spread_pct=round(100*(max(wc)-min(wc))/float(np.median(wc)),2),ok=bool(100*(max(wc)-min(wc))/float(np.median(wc))<=C['line_weight_tolerance_pct'])),
  ink_end_to_tip_px=dict(n=len(it),max=max(it),median=float(np.median(it)),ok=bool(max(it)<=C['ink_end_to_tip_max_px'])),
  ink_ahead_of_tip_px=dict(n=len(ah),max=max(ah),ok=bool(max(ah)<=C['ink_ahead_of_tip_max_px'])),
  frame_128=[r for r in rows if r['f']==128][0],
  ink_rgb_core=dict(min=cols.min(0).tolist(),max=cols.max(0).tolist(),ok=bool(np.abs(cols-np.array(INK)).max()<=2)),
  free_end_max_step_card_px_after_slip=whip,rows=rows)
import hashlib,glob
hs=[hashlib.md5(open(p,'rb').read()).hexdigest() for p in sorted(glob.glob(os.path.join(render.FR,'f_*.png')))]
res['frames']=len(hs); res['distinct_frames']=len(set(hs))
json.dump(res,open(os.path.join(CELL,'checks.json'),'w'),indent=0)
print({k:v for k,v in res.items() if k not in('rows','contract')})
