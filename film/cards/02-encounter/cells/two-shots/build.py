#!/usr/bin/env python3
"""Cell 1 "two-shots", card 02 The Encounter, 0:00-0:11 (264 frames, 960x960, 24 fps).
Renders scene.mp4 (= clip.mp4), trace.json, proof.json, sheet.jpg and the S123 strips from
layers/ (made by build/cut.py from the archive frames) and sources/two-shots/*.wav.
Run:  python3 build/cut.py   (once; needs the archive cache)   then   python3 build.py
SCIONs run here: B29 (cut.py + checks), B31 (cut.py matte + checks), S127 (register), S123 (interval records + control order).
"""
import os, json, hashlib, subprocess, wave, shutil, sys
import numpy as np, cv2
from PIL import Image
CELL=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(CELL))
SRC=os.path.join(ROOT,'sources','two-shots'); LAY=os.path.join(CELL,'layers'); FR=os.path.join(SRC,'frames-scene')
CLIPS='/home/user/hartswf0/cineosis-lab/lab/clips'
PLAN=json.load(open(os.path.join(ROOT,'plan.json'))); SC=PLAN['stage_contract']
W=H=960; FPS=24; SR=48000
COL={k:np.array(v,np.float32) for k,v in SC['colours'].items()}
OC=SC['ochre_disc']; GC=SC['green_disc']; RO=OC['r']; RG=GC['r']
LJ=json.load(open(LAY+'/layers.json')); LM=LJ['layers']
SRC_FPS=LJ['source_fps']
MAN={'clip':'b51dad21-c55a-5eed-9e41-ddd50c11eba3','title':'THE PHOTOGRAPHER (1948)','t0':LJ['man_t0'],'film_start':614.247,
     'page':'https://www.movingimagearchive.com/sources/the-photographer?clip=b51dad21-c55a-5eed-9e41-ddd50c11eba3'}
BOY={'clip':'0f8a091e-f966-5adb-831a-d3ad8f0eea94','title':'Health: Your Posture (1953)','t0':LJ['boy_t0'],'film_start':347.28,
     'page':'https://www.movingimagearchive.com/sources/health-your-posture?clip=0f8a091e-f966-5adb-831a-d3ad8f0eea94'}
BED_G={'clip':'3f308fbb-c04f-53e9-974c-c55ad23a1adc','title':'A Place to Live (1948)','film_start':258.325,'film_end':265.265,
       'page':'https://www.movingimagearchive.com/sources/place-to-live-a-7f791137?clip=3f308fbb-c04f-53e9-974c-c55ad23a1adc'}
RIGHTS='Rights as listed by movingimagearchive.com (largely public domain); not independently verified'

# ---------------------------------------------------------------- layers
_cache={}
def layer(name,f):
    """-> (premultiplied luminance float32, alpha float32, bbox in source px). B31: premultiplied here, once."""
    k=f'{name}_{f:04d}'
    if k not in _cache:
        if k not in LM: _cache[k]=None
        else:
            im=np.array(Image.open(f'{LAY}/{name}/{k}.png')).astype(np.float32)
            a=im[...,1]/255.; _cache[k]=(im[...,0]*a,a,LM[k]['bbox'])
    return _cache[k]

def anchor(name,f):
    """foot anchor in source px: (median x of the lowest 12% of the matte, bottom y)."""
    Fp,a,(x0,y0,x1,y1)=layer(name,f); h=a.shape[0]
    ys,xs=np.nonzero(a[int(h*0.88):]>0.5)
    return x0+float(np.median(xs)), float(y1)

MALL=LJ['man_frames']; BALL=LJ['boy_frames']
_trk={}
def track(name):
    """per source frame: body x (median x of the upper half of the matte, 3-tap median, made monotone: he never walks backwards),
    foot line y (bottom of the matte) and the leading-foot x (front-most pixel of the lowest 6% of the matte). Source px. Measured from the mattes."""
    if name in _trk: return _trk[name]
    fr=MALL if name=='man' else BALL; cx=[]; fy=[]; front=[]
    for f in fr:
        Fp,a,(x0,y0,x1,y1)=layer(name,f); h=a.shape[0]; m=a>0.5
        ys,xs=np.nonzero(m[:h//2]); c=x0+float(np.median(xs)); cx.append(c); fy.append(float(y1))
        ys,xs=np.nonzero(m[int(h*0.94):]); near=xs[np.abs(x0+xs-c)<50] if name=='man' else xs     # the man's tripod feet are not his feet
        front.append(x0+float((near if len(near) else xs).max()))
    cx=np.array(cx); med=np.array([np.median(cx[max(0,i-1):i+2]) for i in range(len(cx))]); cx=np.maximum.accumulate(med)
    fy=np.array(fy); fy=np.array([np.median(fy[max(0,i-2):i+3]) for i in range(len(fy))])
    _trk[name]={f:(float(cx[i]),float(fy[i]),front[i]) for i,f in enumerate(fr)}
    return _trk[name]
def footfalls(name,frs):
    """detected footfalls (structurally: the leading foot has swung forward at least 8 source px over two poses and then stops:
    the next pose moves it by 3 px or less). Returns indices into frs."""
    t=track(name); fx=[t[f][2] for f in frs]; out=[]
    for i in range(2,len(frs)-1):
        if fx[i]-fx[i-2]>=8 and fx[i+1]-fx[i]<=3 and (not out or i-out[-1]>=3): out.append(i)
    return out

def disc_mask(cx,cy,r,ss=3):
    y,x=np.mgrid[0:H*ss,0:W*ss].astype(np.float32); m=(((x+.5)/ss-cx)**2+((y+.5)/ss-cy)**2<=r*r).astype(np.float32)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)
_dm={}
def dmask(cx,cy,r):
    k=(round(cx,1),round(cy,1),round(r,1))
    if k not in _dm: _dm[k]=disc_mask(cx,cy,r)
    return _dm[k]

def place(canvas,figmask,name,f,scale,ox,oy,mirror,clip,head=None):
    """Composite one premultiplied grey layer. Stage x = ox + s*(src_x) (mirrored: ox - s*src_x). clip = own-disc mask."""
    L=layer(name,f)
    if L is None: return
    Fp,a,(x0,y0,x1,y1)=L
    if head is not None: Fp,a=head(Fp,a)
    if mirror: Fp=Fp[:,::-1]; a=a[:,::-1]
    w=max(1,int(round(a.shape[1]*scale))); h=max(1,int(round(a.shape[0]*scale)))
    Fs=cv2.resize(Fp,(w,h),interpolation=cv2.INTER_CUBIC); As=np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC),0,1)
    Fs=np.clip(Fs,0,255*As)                                  # premultiplied stays <= alpha
    X=int(round(ox-scale*x1)) if mirror else int(round(ox+scale*x0)); Y=int(round(oy+scale*y0))
    xa,ya=max(0,X),max(0,Y); xb,yb=min(W,X+w),min(H,Y+h)
    if xa>=xb or ya>=yb: return
    fs=Fs[ya-Y:yb-Y,xa-X:xb-X]; al=As[ya-Y:yb-Y,xa-X:xb-X]; c=clip[ya:yb,xa:xb]
    fs=fs*c; al=al*c
    canvas[ya:yb,xa:xb]=fs[...,None]+(1-al[...,None])*canvas[ya:yb,xa:xb]   # premultiplied over
    figmask[ya:yb,xa:xb]=np.maximum(figmask[ya:yb,xa:xb],al)

def head_tilt(deg):
    """HANDMADE hinge (the only non-archival pose change): the top 14.5% of the boy matte turns about the neck."""
    def f(Fp,a):
        if deg==0: return Fp,a
        h,w=a.shape; hh=int(h*0.145); cols=np.nonzero(a[hh-2:hh+1].max(0)>0.5)[0]
        px=float(cols.mean()) if len(cols) else w/2; pad=48
        Fpp=np.pad(Fp,((pad,0),(pad,pad))); ap=np.pad(a,((pad,0),(pad,pad)))
        hm=np.zeros_like(ap); hm[:hh+pad+3]=1; bm=np.ones_like(ap); bm[:hh+pad-2]=0   # 5 rows of overlap at the neck: no wedge
        M=cv2.getRotationMatrix2D((px+pad,hh+pad),deg,1.0)
        Fh=cv2.warpAffine(Fpp*hm,M,(ap.shape[1],ap.shape[0]),flags=cv2.INTER_LINEAR); ah=cv2.warpAffine(ap*hm,M,(ap.shape[1],ap.shape[0]),flags=cv2.INTER_LINEAR)
        Fo=Fpp*bm; ao=ap*bm
        Fo=Fh+(1-ah)*Fo; ao=ah+(1-ah)*ao
        return Fo[pad:,pad:-pad],ao[pad:,pad:-pad]   # crop back (tilt overhang beyond 48 px would be lost)
    return f

# ---------------------------------------------------------------- the edit (S127 register rows + S123 shots)
MW=[f for f in MALL if f<=120]; MB=[f for f in MALL if f>=124]; BW=BALL
NPUSH=5                    # B2: push poses before he stops
SHOTS=[
 dict(id='A1',world='ochre',n=60,man=MW[0:30],motif='walks right, camera and tripod on his shoulder'),
 dict(id='B1',world='green',n=48,boy=BW[0:24],motif='pushes the mower left'),
 dict(id='A2',world='ochre',n=36,man=MB[2:20],motif='sets the tripod down, bends to the camera'),
 dict(id='B2',world='green',n=24,boy=BW[BW.index(156):BW.index(156)+NPUSH],motif='stops, lifts his head'),
 dict(id='W',world='both',n=96,motif='both worlds come in from the edges and touch at one point'),
]
ORDER=['A1','B1','A2','B2','W']; CONTROL=['A1','A2','B1','B2','W']
SM=2.62; SB=2.25          # close-shot scales (source px -> stage px)
SMW=1.56; SBW=1.55       # wide-shot scales
CLOSE=(480.0,480.0,524.0) # close disc: centre, radius ("nearly fills the frame")
OY=float(OC['registered_c'][1]); GY=float(GC['registered_c'][1])
MID=(OC['registered_c'][0]+GC['registered_c'][0])/2; DX=float(np.sqrt(SC['tangent_centre_distance']**2-(OY-GY)**2))
OX1=MID-DX/2; GX1=MID+DX/2
# wide shot: 41 poses each (frames 0-80); the pose that lands on frame 80 is the impact. r1: the worlds are carried by the source's own travel.
NW=41; IMPACT=2*(NW-1)
WM=MALL[len(MALL)-NW:]; WB=BW[:NW]
def wide_x(k):
    """disc centres at wide frame k: each disc sits a fixed offset from its inhabitant's body, and the body is at the source's own
    (scaled) position; so a disc moves exactly when, and as far as, its inhabitant's body advances. Final pose = tangent."""
    p=min(k//2,NW-1); tm=track('man'); tb=track('boy')
    ox=OX1-SMW*(tm[WM[-1]][0]-tm[WM[p]][0]); gx=GX1+SBW*(tb[WB[-1]][0]-tb[WB[p]][0])
    return round(ox,1),round(gx,1),p
OX0=wide_x(0)[0]; GX0=wide_x(0)[1]
LOOK=[0,20,40,40]          # degrees, HANDMADE head hinge after he stops (B2)

WMF=[]; WBF=[]
def lum(c): return float(0.299*c[0]+0.587*c[1]+0.114*c[2])

def render_shot(sh,k,trace_row):
    """frame k of shot sh -> (rgb float image, figure-alpha mask)."""
    img=np.zeros((H,W,3),np.float32)+COL['paper']; fig=np.zeros((H,W),np.float32); acts=[]
    if sh['id'] in('A1','A2'):
        m=dmask(*CLOSE); img=img*(1-m[...,None])+COL['ochre']*m[...,None]
        p=min(k//2,len(sh['man'])-1); f=sh['man'][p]
        ox,oy=(150.0,-40.0) if sh['id']=='A1' else (130.0,-150.0)
        place(img,fig,'man',f,SM,ox,oy,False,m)
        if k%2==0 and k//2<len(sh['man']): acts.append({'who':'man','act':'step' if sh['id']=='A1' else 'sets down / bends','src_frame':f})
        trace_row.update(ochre_c=[CLOSE[0],CLOSE[1]],ochre_r=CLOSE[2],green_c=None,man_src=f,boy_src=None)
    elif sh['id'] in('B1','B2'):
        m=dmask(*CLOSE); img=img*(1-m[...,None])+COL['green']*m[...,None]
        p=min(k//2,len(sh['boy'])-1); f=sh['boy'][p]; deg=0
        if sh['id']=='B2':
            q=k//2-len(sh['boy'])             # after he stops: one held pose, then the head comes up over three poses, then held
            deg=LOOK[max(0,min(3,q))] if q>=0 else 0
            if k%2==0 and 1<=q<=2: acts.append({'who':'boy','act':'lifts his head (hinged head, handmade)','deg':deg})
            if k==2*len(sh['boy']): acts.append({'who':'boy','act':'stops'})
        # r1: no stage travel is added. The cut-out sits at its source position (mirrored, scaled): the planted foot stays where the source planted it.
        ox,oy=(1232.0,-8.0) if sh['id']=='B1' else (1345.0,-75.0)
        place(img,fig,'mower',f,SB,ox,oy,True,m)
        place(img,fig,'boy',f,SB,ox,oy,True,m,head=head_tilt(deg) if deg else None)
        if k%2==0 and k//2<len(sh['boy']): acts.append({'who':'boy','act':'push step','src_frame':f})
        trace_row.update(ochre_c=None,green_c=[CLOSE[0],CLOSE[1]],green_r=CLOSE[2],man_src=None,boy_src=f,head_deg=deg)
    else:
        ox,gx,p=wide_x(k); pox,pgx,_=wide_x(k-1) if k>0 else (ox,gx,0)
        mo=dmask(ox,OY,RO); mg=dmask(gx,GY,RG)
        img=img*(1-mo[...,None])+COL['ochre']*mo[...,None]; img=img*(1-mg[...,None])+COL['green']*mg[...,None]
        f=WM[p]; fb=WB[p]; tm=track('man'); tb=track('boy')
        jolt=5 if k in(IMPACT,IMPACT+1) else 0           # recoil on the impact frame, 2 frames, then back
        # figures at their source x (scaled); feet on a level line (the source ground slopes; declared)
        place(img,fig,'man',f,SMW,OX1-12-SMW*tm[WM[-1]][0]-jolt,OY+172-SMW*tm[f][1],False,mo)
        obx=GX1+48+SBW*tb[WB[-1]][0]+jolt; oby=GY+172-SBW*tb[fb][1]
        place(img,fig,'mower',fb,SBW,obx,oby,True,mg); place(img,fig,'boy',fb,SBW,obx,oby,True,mg)
        if k%2==0 and k<=IMPACT:
            if ox!=pox or k==0: acts.append({'who':'man','act':'step' if f<=120 else 'step (setting the tripod down)','moves':'ochre disc','dx':round(ox-pox,1),'src_frame':f,'footfall':p in WMF})
            if gx!=pgx or k==0: acts.append({'who':'boy','act':'push step','moves':'green disc','dx':round(gx-pgx,1),'src_frame':fb,'footfall':p in WBF})
        if k==IMPACT: acts.append({'who':'boy','act':'IMPACT: the green disc touches the ochre disc at one point'})
        d=float(np.hypot(gx-ox,GY-OY))
        trace_row.update(ochre_c=[round(ox,2),OY],ochre_r=RO,green_c=[round(gx,2),GY],green_r=RG,centre_distance=round(d,2),
                         overlap_px=int(((mo>0.5)&(mg>0.5)).sum()),man_src=f,boy_src=fb)
        trace_row['overlap_state']='NONE (discs apart)' if d>RO+RG+0.5 else 'TANGENT (one point, zero area)'
    trace_row['acts']=acts
    return img,fig

# ---------------------------------------------------------------- sound
def rd(path):
    w=wave.open(path); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768.; assert w.getframerate()==SR; return x
def need_wavs():
    for cid in (MAN['clip'],BED_G['clip']):
        p=f'{SRC}/a_{cid[:8]}.wav'
        if not os.path.exists(p): subprocess.run(['ffmpeg','-v','error','-y','-i',f'{CLIPS}/{cid}.mp4','-ac','1','-ar',str(SR),p],check=True)
def norm(x,db):
    r=np.sqrt(np.mean(x**2))+1e-9; return x*(10**(db/20)/r)
def thump(f0=70,dur=0.16,seed=0):
    t=np.arange(int(dur*SR))/SR; rng=np.random.default_rng(seed)
    return (np.sin(2*np.pi*f0*t*(1-0.9*t))*np.exp(-t*28)+0.25*rng.standard_normal(len(t))*np.exp(-t*90))*0.5
def clatter(dur=0.075,seed=0):
    rng=np.random.default_rng(seed); t=np.arange(int(dur*SR))/SR; n=rng.standard_normal(len(t))
    n=np.convolve(n,np.ones(4)/4,'same')-np.convolve(n,np.ones(40)/40,'same')
    gate=(np.sin(2*np.pi*55*t)>0.2).astype(np.float32)        # reel blades: a 55 Hz gated rattle
    return n*gate*np.exp(-t*30)*0.45
def add(buf,x,at):
    at=int(at); n=min(len(x),len(buf)-at)
    if n>0: buf[at:at+n]+=x[:n]

def make_sound(order,starts):
    need_wavs(); N=sum(next(s for s in SHOTS if s['id']==i)['n'] for i in order)*SR//FPS
    bo=norm(rd(f'{SRC}/a_{MAN["clip"][:8]}.wav')[int(MAN['t0']*SR):int((MAN['t0']+11.5)*SR)],-21)
    e=np.sqrt(np.convolve(bo**2,np.ones(SR//4)/(SR//4),'same'))+1e-4; bo=norm(bo/(e/e.mean())**0.7,-21)   # r1: the quiet track is levelled (0.25 s RMS, exponent 0.7) so no half second drops out
    bo=np.clip(bo,-0.7,0.7)
    bg=rd(f'{SRC}/a_{BED_G["clip"][:8]}.wav'); bg=norm(bg[:len(bg)//2*2],-23); bg=np.tile(bg,3)
    so=np.zeros(N,np.float32); sg=np.zeros(N,np.float32); cues=[]
    ramp=48
    for sid in order:
        sh=next(s for s in SHOTS if s['id']==sid); a=starts[sid]*SR//FPS; b=a+sh['n']*SR//FPS
        env=np.ones(b-a,np.float32); env[:ramp]=np.linspace(0,1,ramp); env[-ramp:]=np.linspace(1,0,ramp)
        if sh['world'] in('ochre','both'):
            so[a:b]+=bo[a:b]*env; cues.append({'cue':f'bed_ochre@{sid}','stem':'ochre','row':'SND-O-BED','film_frames':[starts[sid],starts[sid]+sh['n']],'bed_s':[round(a/SR,3),round(b/SR,3)]})
        if sh['world'] in('green','both'):
            sg[a:b]+=bg[a:b]*env; cues.append({'cue':f'bed_green@{sid}','stem':'green','row':'SND-G-BED','film_frames':[starts[sid],starts[sid]+sh['n']],'bed_s':[round(a/SR,3),round(b/SR,3)]})
        f0=starts[sid]
        if sid=='A1':
            for j,i in enumerate(footfalls('man',sh['man'])): add(so,thump(seed=j),(f0+2*i)*SR/FPS); cues.append({'cue':'man footfall (detected)','stem':'ochre','row':'SND-O-STEP','film_frame':f0+2*i})
        if sid=='A2':
            add(so,thump(120,0.1,9)*1.3,(f0+14)*SR/FPS); cues.append({'cue':'tripod set down','stem':'ochre','row':'SND-O-STEP','film_frame':f0+14})
        if sid=='B1':
            for j,k in enumerate(range(0,48,2)): add(sg,clatter(seed=j),(f0+k)*SR/FPS)
            cues.append({'cue':'mower reel, one rattle per pose','stem':'green','row':'SND-G-MOW','film_frames':[f0,f0+48]})
        if sid=='B2':
            for j,k in enumerate(range(0,2*NPUSH,2)): add(sg,clatter(seed=40+j),(f0+k)*SR/FPS)
            cues.append({'cue':'mower reel, stops when he stops','stem':'green','row':'SND-G-MOW','film_frames':[f0,f0+2*NPUSH]})
        if sid=='W':
            for j,i in enumerate(WMF): add(so,thump(seed=20+j),(f0+2*i)*SR/FPS); cues.append({'cue':'man footfall (detected) in the wide shot','stem':'ochre','row':'SND-O-STEP','film_frame':f0+2*i})
            for j,k in enumerate(range(0,IMPACT,2)): add(sg,clatter(seed=60+j),(f0+k)*SR/FPS)
            for j,i in enumerate(WBF): add(sg,thump(95,0.12,30+j)*0.8,(f0+2*i)*SR/FPS); cues.append({'cue':'boy footfall (detected) in the wide shot','stem':'green','row':'SND-G-MOW','film_frame':f0+2*i})
            cues.append({'cue':'mower reel while the boy pushes, one rattle per pose','stem':'green','row':'SND-G-MOW','film_frames':[f0,f0+IMPACT]})
            add(so,thump(55,0.3,77)*1.6,(f0+IMPACT)*SR/FPS); add(sg,thump(95,0.22,78)*1.4,(f0+IMPACT)*SR/FPS)
            cues.append({'cue':'impact, in both stems on the same frame','stem':'both','row':'SND-IMPACT','film_frame':f0+IMPACT})
    return so,sg,cues
GAIN=1.0
def wwav(p,x):
    w=wave.open(p,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()

# ---------------------------------------------------------------- render
def render(order,tag):
    out=os.path.join(SRC,f'frames-{tag}'); shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
    starts={}; t=0; trace=[]; frames=[]; holdout=0
    for sid in order:
        sh=next(s for s in SHOTS if s['id']==sid); starts[sid]=t
        for k in range(sh['n']):
            row={'frame':t,'t':round(t/FPS,4),'shot':sid,'k':k}
            img,fig=render_shot(sh,k,row)
            if sid=='W':   # holdout rule: nothing inside O∩G (zero area in this cell, checked anyway)
                lens=(dmask(row['ochre_c'][0],OY,RO)>0.5)&(dmask(row['green_c'][0],GY,RG)>0.5); holdout+=int((fig[lens]>0).sum())
            row['figure_px']=int((fig>0.5).sum()); trace.append(row)
            cv2.imwrite(f'{out}/{t:04d}.png',cv2.cvtColor(np.clip(img+.5,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR)); t+=1
    so,sg,cues=make_sound(order,starts)
    wwav(f'{SRC}/stem_ochre_{tag}.wav',so); wwav(f'{SRC}/stem_green_{tag}.wav',sg); pk=float(np.abs(so+sg).max()); g=min(1.0,GAIN*10**(-3/20)/pk); so=so*g; sg=sg*g   # r1: peak of the mix held at -3 dBFS (x GAIN if the decoded AAC still overshoots)
    mix=so+sg; wwav(f'{SRC}/mix_{tag}.wav',mix)
    return out,starts,trace,cues,(so,sg,mix),holdout

def encode(frames,wav,out):
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',frames+'/%04d.png','-i',wav,'-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow',
                    '-g','24','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out],check=True)

def strip(frames,starts,order,out,label_gap=6):
    """S123 contact strip: 5 frames around each cut (3 before, 3 after) + 6 evenly through, 2 rows; no labels (type-free)."""
    cuts=[starts[s] for s in order[1:]]; tiles=[]
    for c in cuts:
        row=[cv2.imread(f'{frames}/{c+o:04d}.png') for o in(-12,-6,-1,0,5,11)]
        tiles.append(np.hstack([cv2.resize(r,(240,240),interpolation=cv2.INTER_AREA) for r in row]))
    cv2.imwrite(out,np.vstack(tiles),[cv2.IMWRITE_JPEG_QUALITY,84])

def sha(p): return hashlib.sha1(open(p,'rb').read()).hexdigest()

def flow_x(frames,a,b):
    """mean Farneback x-flow over moving figure pixels between consecutive pose frames of a shot (measured)."""
    vals=[]
    for t in range(a,b-2,2):
        A=cv2.imread(f'{frames}/{t:04d}.png',0); B=cv2.imread(f'{frames}/{t+2:04d}.png',0)
        if (A!=B).sum()<50: continue
        fl=cv2.calcOpticalFlowFarneback(A,B,None,0.5,4,31,3,7,1.5,0); mag=np.hypot(fl[...,0],fl[...,1]); m=mag>1.0
        if m.sum()>200: vals.append(float(fl[...,0][m].mean()))
    return (float(np.mean(vals)) if vals else 0.0), len(vals)

def main():
    global WMF,WBF; WMF=footfalls('man',WM); WBF=footfalls('boy',WB)
    frames,starts,trace,cues,(so,sg,mix),holdout=render(ORDER,'scene')
    global GAIN
    for attempt in range(6):       # r1: the decoded AAC peak must be at or below -1 dBFS (measured on the decoded file, not the wav)
        encode(frames,f'{SRC}/mix_scene.wav',CELL+'/scene.mp4')
        raw=subprocess.run(['ffmpeg','-v','error','-i',CELL+'/scene.mp4','-f','f32le','-ac','1','-'],capture_output=True).stdout
        pk=float(20*np.log10(np.abs(np.frombuffer(raw,np.float32)).max()+1e-9))
        if pk<=-1.0: break
        g=10**((-1.5-pk)/20); so,sg,mix=so*g,sg*g,mix*g
        wwav(f'{SRC}/stem_ochre_scene.wav',so); wwav(f'{SRC}/stem_green_scene.wav',sg); wwav(f'{SRC}/mix_scene.wav',mix)
    globals()['DECODED_PEAK_DBFS']=round(pk,2)
    shutil.copyfile(CELL+'/scene.mp4',CELL+'/clip.mp4')
    cframes,cstarts,ctrace,ccues,_,_=render(CONTROL,'control')
    encode(cframes,f'{SRC}/mix_control.wav',SRC+'/control_A1A2B1B2.mp4')
    strip(frames,starts,ORDER,CELL+'/strip_alternating.jpg'); strip(cframes,cstarts,CONTROL,CELL+'/strip_control.jpg')
    # sheet: 24 frames
    idx=[0,20,40,59,60,76,92,107,108,120,132,143,144,150,154,158,162,167,168,190,212,234,248,263]
    tl=[cv2.resize(cv2.imread(f'{frames}/{i:04d}.png'),(320,320),interpolation=cv2.INTER_AREA) for i in idx]
    cv2.imwrite(CELL+'/sheet.jpg',np.vstack([np.hstack(tl[r*6:r*6+6]) for r in range(4)]),[cv2.IMWRITE_JPEG_QUALITY,85])
    json.dump({'cell':'two-shots','fps':FPS,'frames':len(trace),'order':ORDER,'shot_starts':starts,
               'last_row_for_cell_2':{k:trace[-1][k] for k in('ochre_c','green_c','centre_distance','overlap_state','man_src','boy_src')},
               'rows':trace},open(CELL+'/trace.json','w'))
    sys.path.insert(0,os.path.join(CELL,'build')); import proofs; proofs.run(sys.modules[__name__],frames,starts,trace,cues,cframes,cstarts,(so,sg,mix),holdout)

if __name__=='__main__': main()
