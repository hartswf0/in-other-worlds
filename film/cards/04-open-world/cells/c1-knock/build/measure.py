"""Measure the blows from the footage: hand speed (Farneback optical flow on the matted arm/hand, source px per
source frame) and contact frames (the frame at which the hand's speed collapses after a swing peak).
-> build/blows.json (source-frame measurements). Evidence: measured."""
import cv2, numpy as np, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.abspath(os.path.join(HERE,'../../../sources/c1-knock'))
F0,F1=62,385
HAND_MARKED=[100,105,110,115]
LAST_USED_U=251   # r1: the source begins to dissolve at about u 244; the cell shows no man after u 243 and takes no blow after u 251
ROI=(slice(90,290),slice(405,500))   # where the arm and hand work, source px
def unique_frames(f0=55,f1=385):
    """The 29.97 fps file is 24 fps film with every fifth frame repeated. Drop the repeats (frame difference
    far below its neighbours) so that one unique source frame = one film frame at 24 fps: no retiming."""
    d=[]; prev=None
    for i in range(f0-1,f1+1):
        g=cv2.cvtColor(cv2.imread(f'{SRC}/src/f{i:04d}.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)
        d.append(0 if prev is None else float(np.abs(g-prev).mean())); prev=g
    d=np.array(d[1:]); med=np.median(d)
    return [f0+k for k in range(len(d)) if d[k]>0.45*med]
def run():
    U=unique_frames(); prev=None; sp=[]; cen=[]
    for i in U:
        g=cv2.cvtColor(cv2.imread(f'{SRC}/src/f{i:04d}.png'),cv2.COLOR_BGR2GRAY)
        a=cv2.imread(f'{SRC}/matte/a{i:04d}.png',0)
        if prev is not None:
            fl=cv2.calcOpticalFlowFarneback(prev,g,None,0.5,3,21,3,5,1.1,0)
            mag=np.hypot(fl[...,0],fl[...,1])[ROI]; m=(a[ROI]>128)|(pa[ROI]>128)
            sp.append(float(np.percentile(mag[m],90)) if m.sum()>150 else 0.0)
        else: sp.append(0.0)
        ys,xs=np.nonzero(a[ROI]>128)
        # hand point: top of the matted arm in the ROI (cuff/hand end)
        if len(xs)>150:
            top=ys<=np.percentile(ys,12); cen.append([round(float(xs[top].mean())+405,1),round(float(ys[top].mean())+90,1),int(len(xs))])
        else: cen.append(None)
        prev=g; pa=a
    sp=np.array(sp); blows=[]
    for k in range(1,len(sp)-1):
        # a blow: a local peak of hand speed (>=6 px/frame) whose next frame is slower: the hand has met the door.
        if sp[k]>=6.0 and sp[k]>=sp[k-1] and sp[k]>sp[k+1] and cen[k+1] is not None:
            # refuse arm transits (raising or dropping the arm): the matted hand/forearm area in the ROI must be steady
            ar=[c[2] if c is not None else 0 for c in cen[max(0,k-2):k+4]]
            if min(ar)<2800 or (max(ar)-min(ar))>0.45*max(ar): continue
            if blows and (k+1)-blows[-1]['contact_u']<3:
                if sp[k]>blows[-1]['hand_speed_px_per_frame']: blows.pop()
                else: continue
            blows.append({'contact_u':k+1,'contact_src_frame':U[k+1],'hand_speed_px_per_frame':round(float(sp[k]),2),'hand_src_px':cen[k+1]})
    # r1: hand-marked contacts. Between u 97 and 128 he raps with a small fist movement whose skin is the door's grey;
    # the flow detector finds nothing there. Contacts were marked by eye from a dense full-rate strip of the fist
    # (the frame where the blurred fist turns sharp), at the same 5-frame rhythm as the measured burst at u 16-31.
    # They carry no measured speed: the detector's threshold (6.0) is used as a nominal value.
    for u in HAND_MARKED:
        if all(abs(b['contact_u']-u)>2 for b in blows):
            blows.append({'contact_u':u,'contact_src_frame':U[u],'hand_speed_px_per_frame':6.0,'hand_src_px':[430.0,258.0,0],'hand_marked':True,'evidence':'perceptually judged (from frames); speed nominal, not measured'})
    blows.sort(key=lambda b:b['contact_u'])
    return U,sp,blows,cen
if __name__=='__main__':
    U,sp,blows,cen=run()
    json.dump({'clip':'9199c819','note':'u = index of unique source frame = film frame within the cell (24 fps)','unique_src_frames':U,'roi_src_px':[405,90,500,290],
               'method':'Farneback flow between consecutive unique frames, 90th percentile magnitude on matte pixels in the arm/hand ROI; blow = local speed peak >= 6 px/frame, contact = the following frame; peaks during arm transits (matted hand/forearm area in the ROI under 2800 px or changing by more than 45% across 6 frames) are refused. Frame blending in the source limits this to about +-1 frame.',
               'hand_series':cen,'speed_series':[round(float(x),2) for x in sp],'blows':[b for b in blows if b['contact_u']<=LAST_USED_U],'blows_not_used':[b for b in blows if b['contact_u']>LAST_USED_U],'last_used_u':LAST_USED_U,'evidence':'measured'},open(f'{HERE}/blows.json','w'),indent=1)
    print(len(U),len(blows),[(b['contact_u'],b['hand_speed_px_per_frame'],b.get('hand_marked',False)) for b in blows])
    print(' '.join(str(c[2]//100) if c else '.' for c in [None]*0+json.load(open(f'{HERE}/blows.json'))['hand_series']))
