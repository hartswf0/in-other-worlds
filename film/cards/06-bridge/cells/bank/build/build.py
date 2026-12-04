"""Cell A, the bank (card 06, The Bridge), 0-11 s. Rerunnable: python3 build/cut_feet.py && python3 build/build.py
Renders clip.mp4 (=scene.mp4), feet/, layers/, traces, placed-puppet records. No SAM 2: cv2.grabCut + closed-form edge matte."""
import sys, os, json, hashlib, subprocess, shutil, math
import numpy as np, cv2
from PIL import Image
CARD='/home/user/in-other-worlds/film/cards/06-bridge/'; CELL=CARD+'cells/bank/'; S=CARD+'sources/bank/'
sys.path.insert(0,CARD); import stage as st
CLIPS='/home/user/hartswf0/cineosis-lab/lab/clips/'
SHOES=CLIPS+'f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4'; LOG=CLIPS+'0f8a091e-f966-5adb-831a-d3ad8f0eea94.mp4'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
def shs(s): return hashlib.sha256(s.encode()).hexdigest()[:16]
N=264; NF=192; WIDE0=240; REACH_N=84; TRAIL=45                       # output frames (11 s); source frames in the shared feet set
SRC2W=st.SHOE_LEN/107.0             # right shoe body is 107 source px long -> SHOE_LEN world px
LOG0=1010; SRC_FPS=30000/1001
# ---------------------------------------------------------------- the shared feet set
raw=json.load(open(S+'chain_raw.json')); feet={'L':{},'R':{}}
for r in raw:
    if r['frame']<=NF: feet[r['shoe']][r['frame']]=r
OKW={'L':(90,128),'R':(98,114)}
for k in 'LR':
    os.makedirs(CELL+'feet/'+k,exist_ok=True)
    for f,r in feet[k].items():
        w=r['body_bbox'][2]-r['body_bbox'][0]; r['ok']=bool(OKW[k][0]<=w<=OKW[k][1])
        shutil.copyfile(S+'cut/%04d%s.png'%(f,k),CELL+'feet/%s/%04d.png'%(k,f))
def good(k,f):
    """nearest earlier (else later) source frame whose cut-out passed the width check; the hold is recorded."""
    for d in list(range(0,40)):
        for g in (f-d,f+d):
            if g in feet[k] and feet[k][g]['ok']: return g
    return f
REFX={k:float(np.median([r['body_bbox'][2] for r in feet[k].values() if r['ok']])) for k in 'LR'}
def recover_floor(frames):
    """S073 capture: floor height (source px) under each shoe = robust upper envelope of the lowest shoe pixel over planted frames
    (planted = lowest point still within 0.5 px over +-2 frames and sole line within 4 degrees of its median angle)."""
    out={}
    for k in 'LR':
        ys=[]
        for f in frames:
            r=feet[k].get(f) or allrec[k].get(f)
            if r is None or not planted(k,f): continue
            ys.append(r['low'][1])
        out[k]=float(np.median(ys)) if ys else None
    return out
allrec={'L':{},'R':{}}
for r in raw: allrec[r['shoe']][r['frame']]=r
def sole_ang(r): return math.degrees(math.atan2(r['sole_b'][1]-r['sole_a'][1],r['sole_b'][0]-r['sole_a'][0]))
MEDANG={k:float(np.median([sole_ang(r) for r in allrec[k].values()])) for k in 'LR'}
def still(k,f):
    """r0 rule: a still shoe (does not use the floor estimate)."""
    r=allrec[k].get(f)
    if r is None: return False
    w=r['body_bbox'][2]-r['body_bbox'][0]
    if not OKW[k][0]<=w<=OKW[k][1]: return False
    nb=[allrec[k][g]['low'][1] for g in range(f-2,f+3) if g in allrec[k]]
    return max(nb)-min(nb)<=0.5 and abs(sole_ang(r)-MEDANG[k])<=4
_HR={}
def heel_rel(k,f):
    """heel height: lowest mask pixel in the 15 heel-side columns of the shoe body minus the lowest pixel of the whole body (source px).
    A raised heel makes this less negative. Measured on the mask, not on the floor estimate."""
    if (k,f) not in _HR:
        r=allrec[k][f]; m=cv2.imread(S+'mask/%04d%s.png'%(f,k),0)>0; x0=r['body_bbox'][0]; yb=int(r['low'][1])
        m[:yb-(46 if k=='R' else 74)]=False; ys=np.nonzero(m[:,x0:x0+15].any(1))[0]; _HR[(k,f)]=float(ys.max()-yb)
    return _HR[(k,f)]
FIT=[f for f in range(1,302) if (f-1)//30%2==0]      # 30-frame blocks, alternate blocks held out
HELD=[f for f in range(1,302) if (f-1)//30%2==1]
def domain(blocks):
    """REPAIR r1. The flat-foot domain, learned from the given blocks only: the range of heel height and of contact x seen on still frames there."""
    return {k:dict(heel=[min(heel_rel(k,f) for f in blocks if still(k,f)),max(heel_rel(k,f) for f in blocks if still(k,f))],
                   lowx=[min(allrec[k][f]['low'][0] for f in blocks if still(k,f)),max(allrec[k][f]['low'][0] for f in blocks if still(k,f))]) for k in 'LR'}
DOM=domain(FIT)
def planted(k,f,dom=None):
    """still, AND heel height and contact x inside the range seen in the fit blocks (excludes heel-raised stills and stands outside the observed floor patch)."""
    dom=dom or DOM
    if not still(k,f): return False
    d=dom[k]; return d['heel'][0]<=heel_rel(k,f)<=d['heel'][1] and d['lowx'][0]<=allrec[k][f]['low'][0]<=d['lowx'][1]
FLOOR=recover_floor(FIT)
# ---------------------------------------------------------------- shots
SHOT1=dict(cx=st.GC[0],cy=st.GC[1],zoom=3.29)        # MID: the green disc at full screen height
SHOT2=dict(cx=128.0,cy=120.0,zoom=4.0)               # the walk
SHOT3=dict(cx=155.5,cy=115.0,zoom=6.5)               # CLOSE at the cut edge
def shot_of(n): return SHOT1 if n<72 else SHOT2 if n<126 else SHOT3 if n<WIDE0 else st.WIDE
# ---------------------------------------------------------------- S073: contact layer and the reach
FLOOR_Y=st.FLOOR_Y; EDGE_X=st.CHORD_X
def support(x,edge):
    """the walkable floor at world x. RECOVERED: a floor at FLOOR_Y (the capture has no end to it). ADDED: the bank edge at CHORD_X."""
    if edge and x>EDGE_X: return None
    return FLOOR_Y
def sole_contact(toe_x,sole_y,edge):
    for x in np.arange(toe_x-st.SHOE_LEN,toe_x+0.01,1.0):
        s=support(x,edge)
        if s is not None and sole_y>=s-1e-6: return True
    return False
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
X_HOME=153.5; X_OUT=178.0; V0=0.42; VMAX=1.3; LIMIT=12.0; T_BACK=53
def pitch_of(y):
    """commanded pitch as a function of sole height only (the same law in both runs): toe up while above floor level, toe down as it sinks below it."""
    d=y-FLOOR_Y
    return -9.0*min(1,-d/2.46) if d<0 else 30.0*ease(d/9.0)
def reach(edge):
    """one reach trace (REACH_N frames from output frame 156). The same commanded motion in both runs; only the collider differs."""
    tr=[]; x=X_HOME; y=FLOOR_Y; contact=True; state='carry'; v=V0; age=None; tl=0
    for t in range(REACH_N):
        wob=0.0; dx=0.0
        if state=='carry':
            u=ease((t+1)/16); x=X_HOME+(X_OUT-X_HOME)*u; y=FLOOR_Y-3.2*math.sin(math.pi*min(1,(t+1)/16)*0.72); contact=False
            if t==15: state='lower'; v=V0
        elif state=='lower':
            y+=v; v=min(VMAX,v*1.18)                      # the leg keeps going down, faster, until something stops it
            if sole_contact(x,y,edge): y=support(x,False); contact=True; state='stand'; age=0
            elif y>=FLOOR_Y+LIMIT: y=FLOOR_Y+LIMIT; state='hang'; tl=t      # LIMIT: the leg is at full stretch (authored)
        elif state in('hang','stand'):
            if state=='hang': wob=4.0*math.sin((t-tl)*0.62); dx=1.3*math.sin((t-tl)*0.41); y=FLOOR_Y+LIMIT-0.7*abs(math.sin((t-tl)*0.31))
            if t>=T_BACK-1: state='back'; t0=t; x0,y0=x+dx,y
        elif state=='back':
            x=x0+(X_HOME-x0)*ease((t-t0-5)/11); y=y0+(FLOOR_Y-2.5-y0)*ease((t-t0)/8); contact=False      # up first, then back: the heel clears the corner
            if t-t0>=16: state='set'
        elif state=='set':
            y+=V0
            if sole_contact(x,y,edge): y=FLOOR_Y; contact=True; state='home'; age=0
        if contact and age is not None and state in('stand','home'): age+=1
        rot=pitch_of(y)+wob if state in('carry','lower','hang','stand') else (pitch_of(y) if state=='back' and y>FLOOR_Y else -8.0*ease((t-t0-8)/8) if state=='back' else -8.0 if state=='set' else 0.0)
        tr.append(dict(t=t,frame=156+t,toe_x=round(x+dx,3),sole_y=round(y,3),rot=round(rot,3),contact=bool(contact),state=state,
                       age=(age if contact and state in('stand','home') else None),depth=round(max(0.0,y-FLOOR_Y),3)))
    return tr
TR_EDGE=reach(True); TR_NOEDGE=reach(False)
# ---------------------------------------------------------------- choreography
LOFF=-13.5; LDY=0.0                                   # trailing leg: one stride behind
def squash(age):
    """CONTACT CUE (handmade): a planted shoe settles. Vertical compression about the sole for 8 frames after a computed contact; None (in the air) gives none."""
    if age is None or age>8: return 1.0,1.0
    q=0.11*math.exp(-age/2.6)*math.cos(age*0.9); return 1.0+0.4*q,1.0-q
def choreo(TR=None):
    TR=TR or TR_EDGE; R0=111.0; STEP=8.5; out=[]; rx=R0; lx=R0+LOFF; ageR=ageL=None
    for n in range(N):
        d=dict(n=n,Rx=X_HOME,Ry=FLOOR_Y,Lx=X_HOME+LOFF,Ly=FLOOR_Y+LDY,Rrot=0.0,Lrot=0.0,land=None,Rcontact=True,Lcontact=True,Rage=None,Lage=None)
        if n<72: d=None
        elif n<152:
            i=(n-72)//8; u=((n-72)%8+1)/8.0; k=i//2
            if i%2==0:
                rx=R0+STEP*(k+ease(u)); lx=R0+STEP*k+LOFF; d.update(Ry=FLOOR_Y-2.6*math.sin(math.pi*u),Rrot=-9*math.sin(math.pi*u)*(1 if u<0.6 else 0.6)); d['Rcontact']=u>=1
                d['Lrot']=7*ease(u*1.3)*(1-ease((u-0.75)*4))      # the standing heel peels as the body passes over it
                if u>=1: ageR=0
            else:
                rx=R0+STEP*(k+1); lx=R0+STEP*(k+ease(u))+LOFF; d.update(Ly=FLOOR_Y+LDY-2.6*math.sin(math.pi*u),Lrot=-9*math.sin(math.pi*u)*(1 if u<0.6 else 0.6)); d['Lcontact']=u>=1
                d['Rrot']=0.0
                if u>=1: ageL=0
            d.update(Rx=rx,Lx=lx)
            if u>=1: d['land']='R' if i%2==0 else 'L'
        elif 156<=n<156+REACH_N:
            t=TR[n-156]; d.update(Rx=t['toe_x'],Ry=t['sole_y'],Rcontact=t['contact'],Rrot=t['rot'],Rage=t['age'])
            d['Lrot']=11.0*ease(t['depth']/LIMIT)                 # weight transfer follows the sinking foot: the bank heel lifts
            prev=TR[n-157] if n>156 else None
            if prev and t['contact'] and not prev['contact']: d['land']='R'
            if prev and prev['depth']>0 and t['depth']==0: d['land2']='Lheel'; ageL=0      # weight goes back on the heel
        if d is not None:
            if d['Rage'] is None and ageR is not None and d['Rcontact']: d['Rage']=ageR
            if ageL is not None and d['Lcontact']: d['Lage']=ageL
            if ageR is not None: ageR+=1
            if ageL is not None: ageL+=1
            f=n-71; d['fR_asked']=f; d['fL_asked']=f+TRAIL; d['fR']=good('R',f); d['fL']=good('R',min(NF,f+TRAIL) if f+TRAIL<=NF else f+TRAIL-NF)
        out.append(d)
    return out
CH=choreo(); CH_NOEDGE=choreo(TR_NOEDGE)
# ---------------------------------------------------------------- drawing
_cache={}
def sprite(k,f):
    if (k,f) not in _cache:
        im=cv2.imread(CELL+'feet/%s/%04d.png'%(k,f),-1).astype(np.float32)
        im[:,:,:3]*=im[:,:,3:]/255.0; _cache[(k,f)]=im
    return _cache[(k,f)]
def affine(k,f,toe_x,sole_y,rot_deg,shot,sq=(1.0,1.0)):
    """source px -> screen px: translate so (REFX, recovered floor) sits at (toe_x, sole_y), uniform scale, settle squash about the sole, pitch about the toe or heel."""
    r=feet[k][f]; s=SRC2W*st.S0*shot['zoom']; th=math.radians(rot_deg); c,sn=math.cos(th),math.sin(th)
    piv=np.array([REFX[k]-(0 if rot_deg>=0 else 107),FLOOR[k]])       # pitch down about the toe line, pitch up about the heel
    P=np.array(st.cam((toe_x-(0 if rot_deg>=0 else st.SHOE_LEN),sole_y),**shot))
    A=s*np.array([[c,-sn],[sn,c]])@np.diag(sq); x0,y0=r['crop'][0],r['crop'][1]
    b=P-A@(piv-np.array([x0,y0]))
    return np.hstack([A,b[:,None]])
# ---- the trouser print (same source frame and polygon as cell D's cloth, top edge cut as an arc): one hand-set polygon, no grabCut
CL_FRAME=131; CL_ANK=np.array([171.5,138.0])
CL_POLY=np.array([(146,14)]+[(146+52*u,14-11*math.sin(math.pi*u)) for u in np.linspace(0.08,0.92,12)]+[(198,14),(198,96),(197,139),(145,139),(144,100)],float)
def cloth_print():
    im=cv2.imread(S+'shoes/%04d.png'%CL_FRAME); m=np.zeros((240*4,320*4),np.uint8); cv2.fillPoly(m,[np.round(CL_POLY*4).astype(np.int32)],255)
    a=cv2.resize(m,(320,240),interpolation=cv2.INTER_AREA); rgba=np.dstack([im,a]); rgba[a==0]=0
    cv2.imwrite(CELL+'layers/cloth_mask.png',a); cv2.imwrite(CELL+'layers/cloth_print.png',rgba); return rgba
_cl=None
def cloth():
    global _cl
    if _cl is None:
        os.makedirs(CELL+'layers',exist_ok=True); im=cloth_print().astype(np.float32); im[:,:,:3]*=im[:,:,3:]/255.0; _cl=im
    return _cl
def cloth_affine(Mshoe,k,f,lean_deg,shot):
    """the cloth hangs from the ankle of its shoe: ankle = where the shoe's own affine puts source point CL_ANK; the leg leans by lean_deg."""
    r=feet[k][f]; ank=Mshoe@np.array([CL_ANK[0]-r['crop'][0],CL_ANK[1]-r['crop'][1],1.0])
    s=SRC2W*st.S0*shot['zoom']; th=math.radians(lean_deg); c,sn=math.cos(th),math.sin(th); A=s*np.array([[c,-sn],[sn,c]])
    return np.hstack([A,(ank-A@CL_ANK)[:,None]])
BORDER_W=0.42                                        # world px: the paper margin left round each print by the scissors (handmade)
def warp(im,M): return cv2.warpAffine(im,M,(st.W,st.H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def put_leg(canvas,k,f,M,Mc,shot):
    ws=warp(sprite(k,f),M); wc=warp(cloth(),Mc)
    a_s=np.clip(ws[:,:,3]/255.0,0,1); a_c=np.clip(wc[:,:,3]/255.0,0,1); u=np.maximum(a_s,a_c)
    rad=max(1,int(round(BORDER_W*st.S0*shot['zoom']))); ker=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rad+1,2*rad+1))
    bd=cv2.dilate(u,ker)[:,:,None]; paper=np.array(st.PAPER[::-1],np.float32)
    canvas[:]=paper*bd+canvas*(1-bd)                                   # paper margin
    canvas[:]=np.clip(ws[:,:,:3],0,255)+canvas*(1-a_s[:,:,None])       # shoe
    canvas[:]=np.clip(wc[:,:,:3],0,255)+canvas*(1-a_c[:,:,None])       # trouser hem over the ankle
    return bd[:,:,0]
PRINT_XY=((st.W-640)//2,(st.H-480)//2)
def log_index(n): return LOG0+int(round(n*SRC_FPS/st.FPS))
BASES={}
def base(shot):
    key=json.dumps(shot,sort_keys=True)
    if key not in BASES: BASES[key]=np.asarray(st.base(shot=shot,lines=False))[:,:,::-1].astype(np.float32)
    return BASES[key].copy()
def lean(d,k):
    """leg lean in degrees: the top of the leg is drawn toward the hip, which sits between the two ankles (and a little ahead)."""
    hip=(d['Rx']+d['Lx'])/2-st.SHOE_LEN*0.75+1.0; ax=d[k+'x']-st.SHOE_LEN*0.75
    return math.degrees(math.atan2(hip-ax,40.0))+0.5*d[k+'rot']
def frame(n,variant=None,want_alpha=False):
    shot=shot_of(n); c=base(shot); placed=[]
    if n<72:
        src=cv2.imread(S+'log/%04d.png'%log_index(n)); x,y=PRINT_XY; c[y:y+480,x:x+640]=src      # unscaled, unmodified print
        return c.astype(np.uint8),placed
    d=dict((variant or CH)[n]); al=np.zeros((st.H,st.W),np.float32)
    for k in 'LR':                                     # both legs use the right-shoe cut-outs (the left set is flagged; see proof.md)
        f=d['f'+k]; sq=squash(d[k+'age']); M=affine('R',f,d[k+'x'],d[k+'y'],d[k+'rot'],shot,sq); ln=lean(d,k); Mc=cloth_affine(M,'R',f,ln,shot)
        al=np.maximum(al,put_leg(c,'R',f,M,Mc,shot))
        placed.append(dict(n=n,leg=k,shoe='R',src_frame=f,asked=d['f%s_asked'%k],cut_sha=feet['R'][f]['cut_sha'],squash=[round(v,4) for v in sq],lean_deg=round(ln,3),
                           M=[[round(float(v),4) for v in row] for row in M],M_cloth=[[round(float(v),4) for v in row] for row in Mc],cloth_frame=CL_FRAME))
    out=np.clip(c+0.5,0,255).astype(np.uint8)
    return (out,placed,al) if want_alpha else (out,placed)
# ---------------------------------------------------------------- sound
RATE=st.FPS/SRC_FPS                                   # 0.8008: the picture runs the shoe frames at this speed
def audio():
    sr=44100
    def dec(src,ss,t,out,af=None):
        subprocess.run(['ffmpeg','-v','error','-y','-ss','%.4f'%ss,'-i',src,'-t','%.4f'%t,'-vn','-ac','2']+(['-af',af] if af else [])+['-ar',str(sr),'-f','s16le',out],check=True)
        return np.fromfile(out,np.int16).reshape(-1,2).astype(np.float32)/32768
    a=dec(LOG,LOG0/SRC_FPS,3.0,S+'a_log.raw')[:3*sr]
    # shoes sound resampled to the picture rate: source second t is placed at output second 3 + t/RATE, as source frame 1+29.97t is shown at output frame 72+24t/RATE... (pitch falls with it; no time-stretch algorithm)
    b0=dec(SHOES,0.0,8.0*RATE+0.1,S+'a_shoes.raw'); ti=np.arange(8*sr)*RATE                   # numpy linear resample: output sample i reads source sample i*RATE
    b=np.stack([np.interp(ti,np.arange(len(b0)),b0[:,c]) for c in (0,1)],1).astype(np.float32)
    mix=np.zeros((11*sr,2),np.float32); mix[:len(a)]=a; mix[3*sr:3*sr+len(b)]+=b
    rng=np.random.default_rng(6); lands=[(d['n'],1.0) for d in CH if d and d['land']]+[(d['n'],0.6) for d in CH if d and d.get('land2')]
    for n,g in lands:                                         # HANDMADE footfall: 70 ms low-passed noise burst + 90 Hz thump
        L=int(0.09*sr); t=np.arange(L)/sr; nz=rng.standard_normal(L); nz=np.convolve(nz,np.ones(40)/40,'same')
        th=(0.5*np.sin(2*np.pi*90*t)*np.exp(-t*45)+1.6*nz*np.exp(-t*70))*0.22*g; i=int(n/st.FPS*sr); mix[i:i+L]+=th[:,None][:len(mix)-i]
    mix=np.clip(mix,-1,1); (mix*32767).astype(np.int16).tofile(S+'mix.raw'); return [n for n,g in lands]
# ---------------------------------------------------------------- main
if __name__=='__main__':
    os.makedirs(CELL+'frames-proof',exist_ok=True); os.makedirs(CELL+'layers',exist_ok=True)
    lands=audio()
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','960x960','-r','24','-i','-',
        '-f','s16le','-ar','44100','-ac','2','-i',S+'mix.raw','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p',
        '-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',CELL+'clip.mp4'],stdin=subprocess.PIPE)
    placed=[]
    for n in range(N):
        im,p=frame(n); placed+=p; ff.stdin.write(im.tobytes()); cv2.imwrite(CELL+'frames-proof/%04d.jpg'%n,im,[cv2.IMWRITE_JPEG_QUALITY,90])
    ff.stdin.close(); ff.wait(); shutil.copyfile(CELL+'clip.mp4',CELL+'scene.mp4')
    # control frames (not in the film): the same reach with the edge collider removed
    os.makedirs(CELL+'frames-proof/control-noedge',exist_ok=True)
    for n in range(156,156+REACH_N,2): cv2.imwrite(CELL+'frames-proof/control-noedge/%04d.jpg'%n,frame(n,CH_NOEDGE)[0],[cv2.IMWRITE_JPEG_QUALITY,90])
    # clearance of every leg pixel (paper margin included) right of the bank edge from the reserved neck (below the card's top line)
    T=np.array(st.TOP); clr=[]
    for n in range(126,WIDE0):
        _,_,al=frame(n,want_alpha=True); shot=shot_of(n); ys,xs=np.nonzero(al>0.02)
        wx=(xs-st.W/2)/(st.S0*shot['zoom'])+shot['cx']; wy=(ys-st.H/2)/(st.S0*shot['zoom'])+shot['cy']; sel=wx>st.CHORD_X
        if sel.any(): clr.append(dict(n=n,min_clearance_world_px=round(float((np.interp(wx[sel],T[:,0],T[:,1])-wy[sel]).min()),3)))
    json.dump(clr,open(CELL+'clearance.json','w'))
    for p in placed: p['placed_sha']=shs(json.dumps(p,sort_keys=True))
    json.dump(dict(edge=TR_EDGE,noedge=TR_NOEDGE),open(CELL+'reach_traces.json','w'),indent=0)
    json.dump(dict(placed=placed,choreo=[d for d in CH if d],lands=lands,shots=dict(SHOT1=SHOT1,SHOT2=SHOT2,SHOT3=SHOT3,WIDE=st.WIDE),
        cuts_at_frames=[72,126,WIDE0],log_frames=[log_index(n) for n in range(72)],print_xy=PRINT_XY),open(CELL+'placed.json','w'))
    fj=dict(note='Shared feet set, card 06. RGBA cut-outs (shoe bodies; the trouser is one separate print, layers/cloth_print.png, see proof.md) from clip f97abd9f frames 1..%d (1-based, 29.97 fps). '
        'Coordinates are source px of the 320x240 frame; crop=[x0,y0,x1,y1] is where the PNG sits in the frame. ok=false: cut-out failed the width check (shadow or leg merged), do not use.'%NF,
        src2world=SRC2W,ref_x=REFX,flat_foot_domain=DOM,cloth=dict(path='layers/cloth_print.png',frame=CL_FRAME,ankle_src=CL_ANK.tolist(),polygon=CL_POLY.round(2).tolist()),border_world_px=BORDER_W,floor_y_src=FLOOR,shoe_len_src=107,frames={k:{str(f):{q:r[q] for q in ('crop','low','sole_a','sole_b','sole_mid','ankle','body_bbox','ok','frame_sha','mask_sha','matte_sha','cut_sha')} for f,r in sorted(feet[k].items())} for k in 'LR'})
    json.dump(fj,open(CELL+'feet/feet.json','w'))
    print('done; lands',lands,'floor',FLOOR,'dom',DOM,'distinct R frames',len({p['src_frame'] for p in placed}),'min clearance',min(c['min_clearance_world_px'] for c in clr))
