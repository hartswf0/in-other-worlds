"""Cell c2-show-of-hands: renders clip.mp4 (OPEN branch, the film) and records/shut.mp4 (SHUT branch, the control)
from one snapshot (same wall, same knocks, same code); only the gesture input stream differs.
Run: python3 capture.py && python3 build.py && python3 prove.py"""
import cv2, numpy as np, json, os, sys, subprocess, wave, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import matte as M, matte_close as MC, gate as G
CELL=os.path.join(HERE,'..'); REC=os.path.join(CELL,'records'); LAY=os.path.join(CELL,'layers')
CARD=os.path.join(CELL,'..','..'); SRCDIR=os.path.join(CARD,'sources','c2-show-of-hands')
os.makedirs(LAY,exist_ok=True); os.makedirs(REC,exist_ok=True)
W=H=960; FPS=24; SFPS=30000/1001
PAPER=(251,243,234); GREEN=(26,66,56)
WALL=(50,50,910,880)              # x0,y0,x1,y1 of the green flat (stand-in until build/wall.py exists; see amendments.md)
DOOR=(310,650)                    # the two cut lines: a panel 340 px wide (35% of the frame)
SCALE=2.5                         # row: 344 src px -> 860 px, the width of the wall
NA,NB,NC=129,46,89                # film frames per shot: arms down, close, arms up  (264 = 11 s)
N=NA+NB+NC
SRC_A=lambda k:261+int(round(k*1.25)); SRC_B=lambda j:423+int(round(j*1.25)); SRC_C=lambda j:488+int(round(j*1.25))
END_CUT=N-16                      # panel free by here; last 16 frames hold
cap=json.load(open(os.path.join(REC,'capture.json')))
HEADS=cap['heads']; T=G.threshold(len(HEADS))
def knocks():
    """scene-relative knock times (s). Read from the card's build/timeline.json if cell 1 has written it."""
    p=os.path.join(CARD,'build','timeline.json')
    if os.path.exists(p):
        try:
            tl=json.load(open(p)); found=[]
            def walk(o,key=''):
                if isinstance(o,dict):
                    for k,v in o.items(): walk(v,k)
                elif isinstance(o,list):
                    if 'knock' in key.lower() or 'impact' in key.lower() or 'blow' in key.lower():
                        for v in o:
                            if isinstance(v,(int,float)): found.append(float(v))
                            elif isinstance(v,dict):
                                for kk in ('t','time','time_s','film_s','film_t'):
                                    if kk in v: found.append(float(v[kk])); break
                    else:
                        for v in o: walk(v,key)
            walk(tl)
            ks=[t-14.0 for t in found if 14.0<=t<25.0]
            if ks: return sorted(ks),'build/timeline.json'
        except Exception as e: pass
    return [0.5,1.0,1.5,2.9,3.4,3.9,5.6,6.1],'stand-in (build/timeline.json did not exist when this cell was built)'
KN,KN_SRC=knocks()
rng=np.random.RandomState(4)
def fibre(h,w,amp,seed):
    r=np.random.RandomState(seed)
    a=r.randn(h,w).astype(np.float32); b=cv2.GaussianBlur(a,(0,0),1.2)*2+cv2.GaussianBlur(r.randn(h,w).astype(np.float32),(31,3),0)*4
    return b*amp
PAPER_TEX=np.clip(np.array(PAPER,np.float32)[None,None,:]+fibre(H,W,2.2,11)[:,:,None],0,255)
GREEN_TEX=np.clip(np.array(GREEN,np.float32)[None,None,:]+fibre(H,W,3.0,4)[:,:,None]*np.array([0.6,1.0,0.9],np.float32),0,255)
_w=np.random.RandomState(7).randn(H+40); WOB=np.convolve(_w,np.ones(25)/25,'same')*6   # hand-cut wobble of each slit
_w2=np.random.RandomState(8).randn(H+40); WOB2=np.convolve(_w2,np.ones(25)/25,'same')*6
def flex(k):
    a=0.0
    for t in KN:
        dt=k-t*FPS
        if 0<=dt<14: a+=np.exp(-dt/3.5)*np.cos(dt*0.9)
    return a
def wall_frame(k,L,close=False):
    """the green flat on paper at film frame k with cut length L (px). RGB float."""
    a=flex(k)
    if close:
        img=GREEN_TEX.copy()
    else:
        img=PAPER_TEX.copy(); x0,y0,x1,y1=WALL
        # slight shadow where the flat lies on the paper
        sh=np.zeros((H,W),np.float32); sh[y0+4:y1+5,x0+4:x1+5]=1; sh=cv2.GaussianBlur(sh,(0,0),3)
        img*= (1-0.10*sh)[:,:,None]
        img[y0:y1,x0:x1]=GREEN_TEX[y0:y1,x0:x1]
        if L>0:
            for xc,wob in ((DOOR[0],WOB),(DOOR[1],WOB2)):
                yend=min(y1,y0+int(L))
                for y in range(y0,yend):
                    taper=min(1.0,(y0+L-y)/18.0); half=2.6*taper
                    cx=xc+wob[y]
                    xa=int(round(cx-half)); xb=int(round(cx+half))+1
                    img[y,xa:xb]=PAPER_TEX[y,xa:xb]
                    img[y,xb:xb+2]*=0.72           # shadow under the cut edge
            if L>=y1-y0:      # panel free: it settles 6 px under its own weight, a paper hairline opens along its top
                pass
    if abs(a)>1e-3:
        # the blow: the flat bulges about the knock point and the paper catches the light there
        cx,cy=(480,430) if not close else (480,380)
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
        r2=((xx-cx)**2+(yy-cy)**2)/(260.0**2); bump=np.exp(-r2)
        amp=7.0*a
        mapx=xx-(xx-cx)*bump*amp/260.0; mapy=yy-(yy-cy)*bump*amp/260.0
        img=cv2.remap(img,mapx.astype(np.float32),mapy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        green_mask=(np.abs(img-np.array(GREEN,np.float32)).sum(2)<60).astype(np.float32)
        img+= (bump*green_mask*a*9.0)[:,:,None]*np.array([0.5,1.0,0.85],np.float32)
    return img
def settle(img,s):
    """after the panel is free it drops s px (0..6): redraw the panel strip shifted down, paper shows along the top."""
    if s<=0: return img
    x0,y0,x1,y1=WALL; a=DOOR[0]+4; b=DOOR[1]-3
    s=int(round(s)); out=img.copy()
    out[y0+s:y1,a:b]=img[y0:y1-s,a:b]; out[y0:y0+s,a:b]=PAPER_TEX[y0:y0+s,a:b]
    return out
def over(bg,fg_bgr,alpha,x,y):
    h,w=alpha.shape; X0=max(0,x); Y0=max(0,y); X1=min(W,x+w); Y1=min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    a=alpha[Y0-y:Y1-y,X0-x:X1-x,None]; f=fg_bgr[Y0-y:Y1-y,X0-x:X1-x,::-1].astype(np.float32)
    bg[Y0:Y1,X0:X1]=bg[Y0:Y1,X0:X1]*(1-a)+f*a
def row_layer(i):
    m,_=M.matte(i); im=M.rgb(i)
    w=int(round(im.shape[1]*SCALE)); h=int(round(im.shape[0]*SCALE))
    big=cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC)
    a=cv2.resize(m.astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR); a=np.clip((cv2.GaussianBlur(a,(0,0),1.3)-0.35)/0.3,0,1)
    return big,a
def close_layer(i):
    im,m=MC.matte(i)
    im=im[:,160:640]; m=m[:,160:640]
    big=cv2.resize(im,(960,960),interpolation=cv2.INTER_CUBIC)
    a=cv2.resize(m.astype(np.float32),(960,960),interpolation=cv2.INTER_LINEAR); a=np.clip((cv2.GaussianBlur(a,(0,0),1.5)-0.35)/0.3,0,1)
    return big,a
def save_layer(name,big,a):
    rgba=np.dstack([big,(a*255).astype(np.uint8)]); cv2.imwrite(os.path.join(LAY,name),cv2.resize(rgba,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA))
def stream(branch):
    """film-frame list of (shot, source frame)."""
    if branch=='OPEN':
        return [('A',SRC_A(k)) for k in range(NA)]+[('B',SRC_B(j)) for j in range(NB)]+[('C',SRC_C(j)) for j in range(NC)]
    return [('A',122+int(round(k*1.25))) for k in range(240)]       # SHUT: the arms-down take runs on, f122-f421
def counts_of(st):
    return [ (len(cap['frames'][str(i)]) if s!='B' else None) for s,i in st]
def audio(st,path):
    w=wave.open(os.path.join(SRCDIR,'hall.wav')); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    out=[]; k=0
    while k<len(st):
        j=k
        while j+1<len(st) and st[j+1][0]==st[k][0]: j+=1
        n=int(round((j-k+1)/FPS*sr)); s0=int(st[k][1]/SFPS*sr); seg=x[s0:s0+n].copy()
        if len(seg)<n: seg=np.pad(seg,(0,n-len(seg)))
        f=int(0.004*sr); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)   # 4 ms to stop clicks at the hard cut
        out.append(seg); k=j+1
    a=np.concatenate(out); a*=0.5/max(1e-6,np.abs(a).max())
    r=np.random.RandomState(3)
    for t in KN:                       # hand-made dull knock from outside: 58 Hz body + low-passed thump
        n=int(0.35*sr); tt=np.arange(n)/sr
        th=np.sin(2*np.pi*58*tt*(1+0.3*np.exp(-tt/0.02)))*np.exp(-tt/0.06)*0.42
        nz=np.convolve(r.randn(n),np.ones(90)/90,'same')*np.exp(-tt/0.03)*0.8
        s0=int(t*sr)
        if s0+n<=len(a): a[s0:s0+n]+=th+nz
    a=np.clip(a,-1,1); ww=wave.open(path,'w'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((a*32767).astype(np.int16).tobytes()); ww.close()
def render(branch,out,crf=20):
    st=stream(branch); cnt=counts_of(st); kt=G.trigger(cnt,T)
    total=WALL[3]-WALL[1]
    L,gain=G.cut_lengths(cnt,T,kt,total,END_CUT if branch=='OPEN' else len(st)-1)
    wav=os.path.join(SRCDIR,'scene_%s.wav'%branch); audio(st,wav)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-i',wav,
        '-c:v','libx264','-pix_fmt','yuv420p','-crf',str(crf),'-preset','slow','-c:a','aac','-b:a','112k','-shortest',out],stdin=subprocess.PIPE)
    free_at=next((k for k,v in enumerate(L) if v>=total),None)
    for k,(s,i) in enumerate(st):
        if s=='B':
            img=wall_frame(k,0,close=True); big,a=close_layer(i); over(img,big,a,0,0)
            if branch=='OPEN' and (k-NA)%6==0: save_layer('close_f%04d.png'%i,big,a)
        else:
            img=wall_frame(k,L[k])
            if free_at is not None and k>free_at: img=settle(img,6*(1-np.exp(-(k-free_at)/2.5)))
            big,a=row_layer(i); over(img,big,a,WALL[0],H-big.shape[0])
            if branch=='OPEN' and k%8==0: save_layer('row_f%04d.png'%i,big,a)
        p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    return st,cnt,kt,L,gain,free_at
if __name__=='__main__':
    st,cnt,kt,L,gain,free_at=render('OPEN',os.path.join(CELL,'clip.mp4'))
    st2,cnt2,kt2,L2,_,_=render('SHUT',os.path.join(REC,'shut.mp4'),crf=30)
    run={'T':T,'hold':G.HOLD,'knocks_scene_s':KN,'knock_source':KN_SRC,'wall':WALL,'door':DOOR,
         'OPEN':{'stream':st,'counts':cnt,'trigger_film_frame':kt,'trigger_source_frame':st[kt][1] if kt is not None else None,'cut_px':[round(v,2) for v in L],'gain_px_per_vote':gain,'panel_free_frame':free_at},
         'SHUT':{'stream':st2,'counts':cnt2,'trigger_film_frame':kt2,'cut_px':[round(v,2) for v in L2]}}
    json.dump(run,open(os.path.join(REC,'run.json'),'w'))
    print('T',T,'trigger',kt,'src',st[kt][1] if kt is not None else None,'free',free_at,'gain',gain,'SHUT trigger',kt2, 'knocks',KN_SRC)
