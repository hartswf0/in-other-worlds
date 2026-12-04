# stage the cut-outs on the bare sheet; write frames, layers, timeline, sheet-diff proof
import cv2,numpy as np,json,os,shutil
from common import *
M=json.load(open(os.path.join(CELL,'build','measured.json')))
ring=np.array(M['ring1_src'],np.float32); wheel=np.array(M['wheel_contour_src'],np.float32); foot=M['foot']
footm=cv2.imread(os.path.join(SRC,'foot_matte.png'),0)>0
FR=os.path.join(SRC,'frames-lift'); shutil.rmtree(FR,ignore_errors=True); os.makedirs(FR)
N=960
MED=(20.0,-40.0,280.0)                                   # x0,y0,width in source px (whole bench)
cw=51.0; CLOSE=(96.0,122.5,cw)   # foot 17 px wide = one third of the frame width; cup left, brush hand right
MCLOSE=(78.0,92.0,112.0)
S_CARD=248.0/foot['half_width']; rw=N/S_CARD; RINGV=(foot['cx']-rw/2,foot['cy']-rw/2,rw)  # card scale: ring radius 248 px
RING_FROM=256   # first source frame in which the lifted cup is clear of its place
# ---------------- timeline (screen frame -> source pose). B52 mechanics are tagged here.
T=[]
def add(k,win,shot,n,mech,dx=0.0,woman=True): 
    for i in range(n): T.append(dict(k=k,win=win,shot=shot,mech=mech if i==0 else 'hold' if mech!='slide' else 'slide-hold',dx=dx,woman=woman))
# shot 1 medium: set-down, on twos; holds at start, at release, at end
add(14,MED,1,6,'hold')
for k in range(16,80,2):
    add(k,MED,1,2,'substitute')
    if k==44: add(44,MED,1,6,'hold')
add(78,MED,1,84-len(T),'hold')
# shot 2 close: work, 36 poses on twos
for k in range(80,152,4): add(k,CLOSE,2,2,'substitute')      # 2a: foot one third of the frame, brush hand at right
for k in range(152,224,4): add(k,MCLOSE,2,2,'substitute')    # 2b: cut wider, bent head, brush and cup together
# shot 3 medium: lift, on twos, then hold, then the figure slides off the sheet, ring stays
for k in range(232,270,2): add(k,MED,3,2,'substitute')
add(268,MED,3,4,'hold')
for i in range(1,7): add(268,MED,3,2,'slide',dx=i*48.0)
add(268,MED,3,216-len(T),'empty',woman=False)
# shot 4 close on the ring alone
add(268,RINGV,4,264-len(T),'empty',woman=False)
assert len(T)==264
def warp(img,win,interp,dx=0.0):
    s=N/win[2]; A=np.float32([[s,0,(-win[0]+dx)*s+ (s-1)/2],[0,s,-win[1]*s+(s-1)/2]])
    return cv2.warpAffine(img,A,(N,N),flags=interp,borderMode=cv2.BORDER_CONSTANT,borderValue=0),s
def pts(c,win): s=N/win[2]; return np.round(((c+0.5-np.array(win[:2]))*s-0.5)*16).astype(np.int32)
def lines(win,with_ring):
    s=N/win[2]; t=5 if s<6 else (7 if s<12 else 9)
    m=np.zeros((N,N),np.uint8)
    cv2.polylines(m,[pts(wheel,win)],True,255,t,cv2.LINE_AA,shift=4)
    if with_ring: cv2.polylines(m,[pts(ring,win)],True,255,t,cv2.LINE_AA,shift=4)
    return m
def mattes(k):
    L=cv2.imread(os.path.join(SRC,'seg',f'{k:04d}.png'),0)
    w=(L==1); c=(L==2)
    if c.any():
        c=c|footm; c=cv2.morphologyEx(c.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,3),np.uint8))>0; w=w&~c
    return w,c
def alpha(m,win,dx=0.0):
    a,s=warp(m.astype(np.float32),win,cv2.INTER_CUBIC,dx)
    a=cv2.GaussianBlur(a,(0,0),max(0.8,s*0.45))
    return np.clip((a-0.5)*max(2.0,s*0.9)/1.0+0.5,0,1)   # hard cut edge, about one screen px of antialias
paper=np.array(PAPER,np.float32); black=np.array(BLACK,np.float32)
viol=0; stats=[]; cache={}
for f,t in enumerate(T):
    key=(t['k'],t['win'],t['dx'],t['woman'])
    if key not in cache:
        cache.clear()
        img=np.tile(paper,(N,N,1)); occ=np.zeros((N,N),bool)
        k=t['k']; ring_on = (t['shot']>=3 and k>=RING_FROM)
        if t['woman']:
            g=gray(k); G,s=warp(g,t['win'],cv2.INTER_LANCZOS4,t['dx'])
            w,c=mattes(k)
            for m in (c,w):
                if m.any():
                    a=alpha(m,t['win'],t['dx']); img=img*(1-a[...,None])+G[...,None].astype(np.float32)*a[...,None]; occ|=a>0
        lm=lines(t['win'],ring_on); a=(lm/255.0)[...,None]; img=img*(1-a)+black*a
        out=np.clip(np.round(img),0,255).astype(np.uint8)
        # S126 / B3 diff: every pixel outside cut-out mattes and lines must equal the paper colour exactly
        free=~occ&(lm==0); bad=int((out[free]!=np.array(PAPER,np.uint8)).any(1).sum())
        cache[key]=(out,bad,int(free.sum()),ring_on)
    out,bad,nfree,ring_on=cache[key]; viol+=bad
    stats.append(dict(frame=f,shot=t['shot'],src_frame=t['k'],mechanic=t['mech'],slide_dx_src_px=t['dx'],figure=t['woman'],ring1=ring_on,window_src=[round(v,2) for v in t['win']],sheet_free_px=nfree,non_paper_px=bad))
    cv2.imwrite(os.path.join(FR,f'{f:04d}.png'),out[...,::-1])
json.dump(dict(frames=stats,total_non_paper_px_on_bare_sheet=viol,ring_from_src_frame=RING_FROM,card_scale_factor=S_CARD,
   distinct_poses_by_shot={s:len({x['src_frame'] for x in stats if x['shot']==s}) for s in (1,2,3,4)}),open(os.path.join(CELL,'build','timeline.json'),'w'),indent=0)
print('non-paper px on bare sheet:',viol, 'S_CARD',S_CARD)
# ---------------- reusable layers (source resolution, RGBA) for every pose used
LD=os.path.join(CELL,'layers'); shutil.rmtree(LD,ignore_errors=True); os.makedirs(LD)
from PIL import Image
for k in sorted({t['k'] for t in T if t['woman']}):
    g=gray(k); w,c=mattes(k)
    Image.fromarray(np.dstack([g,(w*255).astype(np.uint8)]),'LA').save(os.path.join(LD,f'woman_{k:04d}.png'),optimize=True)
    if c.any(): Image.fromarray(np.dstack([g,(c*255).astype(np.uint8)]),'LA').save(os.path.join(LD,f'cup_{k:04d}.png'),optimize=True)
for nm,c,cl in (('wheel_contour',wheel,True),('ring1',ring,True)):
    m=np.zeros((240*8,320*8,4),np.uint8); cv2.polylines(m,[np.round((c+0.5)*8*16).astype(np.int32)],True,(BLACK[2],BLACK[1],BLACK[0],255),3,cv2.LINE_AA,shift=4)
    cv2.imwrite(os.path.join(LD,nm+'_line_x8.png'),m)
json.dump(dict(coords='source px of clip 163bcd54 (320x240), pixel centres',wheel_contour=M['wheel_contour_src'],ring1=M['ring1_src'],foot=foot,cup_rest_contour=M['cup_rest_contour_src']),open(os.path.join(LD,'contours.json'),'w'))
