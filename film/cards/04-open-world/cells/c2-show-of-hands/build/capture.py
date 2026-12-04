"""B22 capture: raised arms as gesture input. Runs the one matte pipeline over every wide source frame,
finds head ids from the arms-down segment, counts heads with a raised-arm blob above the head line.
Writes ../records/capture.json. Timebase: source frames (29.97 fps) of clip 07a81b62."""
import cv2, numpy as np, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matte as M
HERE=os.path.dirname(os.path.abspath(__file__)); REC=os.path.join(HERE,'..','records'); os.makedirs(REC,exist_ok=True)
MARGIN=8; MIN_AREA=60; CAL=(122,260)
def envelope():
    # CALIBRATION uses only source frames f122-f260 (arms down, NOT used in the film or in the false-trigger test).
    # head line = the highest the full matte ever reaches per column in calibration; head positions from the median silhouette.
    acc=None; n=0; hi=None
    for i in range(CAL[0],CAL[1]+1,3):
        m,d=M.matte(i); d=d.astype(np.float32); acc=d if acc is None else acc+d; n+=1
        t=np.where(m.any(0),np.argmax(m,0),m.shape[0]).astype(np.float32)
        hi=t if hi is None else np.minimum(hi,t)
    occ=acc/n>0.5
    med=np.argmax(occ,0).astype(np.float32)
    sm=np.convolve(np.pad(med,4,mode='edge'),np.ones(9)/9,'valid')
    hi=-cv2.dilate((-hi).reshape(1,-1),np.ones((1,9),np.float32)).ravel()   # widen by 4 px sideways (head sway)
    return hi, sm
def heads(sm):
    # a head = local minimum of the smoothed top line (a silhouette peak), at least 22 px from the next, 5 px prominent
    out=[]
    for x in range(8,len(sm)-8):
        w=sm[max(0,x-12):x+13]
        if sm[x]==w.min() and (w.max()-sm[x])>=3 and (not out or x-out[-1]>=18): out.append(x)
    return out
def count(i,top,hx):
    m,_=M.matte(i)
    H,W=m.shape
    yy=np.arange(H)[:,None]
    above=(m>0)&(yy<(top[None,:]-MARGIN))
    n,lab,st,cen=cv2.connectedComponentsWithStats(above.astype(np.uint8),connectivity=8)
    raised={}
    for k in range(1,n):
        if st[k,cv2.CC_STAT_AREA]<MIN_AREA: continue
        ys,xs=np.where(lab==k)
        base=xs[ys>=np.percentile(ys,80)].mean()
        h=int(np.argmin([abs(base-x) for x in hx]))
        raised.setdefault(h,0); raised[h]+=int(st[k,cv2.CC_STAT_AREA])
    return sorted(raised), above
if __name__=='__main__':
    top,sm=envelope(); hx=heads(sm)
    frames={}
    for i in list(range(M.DOWN[0],M.DOWN[1]+1))+list(range(M.UP[0],M.UP[1]+1)):
        r,_=count(i,top,hx); frames[i]=r
    out={'clip':'07a81b62-169a-5b38-9d37-28979c87bbc3','timebase':'source frame index, 30000/1001 fps','crop_xyxy':[M.X0,M.Y0,M.X1,M.Y1],
         'head_line_top_y_per_column':[float(v) for v in top],'calibration_frames':list(CAL),'margin_px':MARGIN,'min_blob_area_px':MIN_AREA,
         'heads':[{'id':'H%02d'%k,'x_crop':int(x),'x_src':int(x+M.X0)} for k,x in enumerate(hx)],
         'frames':{str(i):['H%02d'%h for h in r] for i,r in frames.items()}}
    json.dump(out,open(os.path.join(REC,'capture.json'),'w'))
    c=lambda a,b:[len(frames[i]) for i in range(a,b+1)]
    d=c(261,M.DOWN[1]); u=c(*M.UP)
    print('heads',len(hx),hx); print([int(v) for v in sm[::8]]); print('down max',max(d),'nonzero frames',sum(1 for v in d if v),'of',len(d))
    print('up',u)
