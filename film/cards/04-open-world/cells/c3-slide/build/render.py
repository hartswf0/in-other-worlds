"""Render cell c3-slide from a performance stream. Nothing here tracks anything: the stream is the performance.
r1 (repair): cameras med/wide/plan/med2, mattes from matte2.py, request read from cells 1 and 2.
usage: python3 render.py [--stream ../streams/push1.json] [--mode measured|ease] [--edl film|wide] [--out clip.mp4] [--silent]"""
import cv2,numpy as np,json,os,sys,subprocess,argparse,wave
from common import *
import wall as W, palace, openwork
ap=argparse.ArgumentParser(); ap.add_argument('--stream',default=os.path.join(CELL,'streams','push1.json'))
ap.add_argument('--mode',default='measured'); ap.add_argument('--edl',default='film'); ap.add_argument('--out',default=os.path.join(CELL,'clip.mp4'))
ap.add_argument('--silent',action='store_true'); ap.add_argument('--name',default='film'); A=ap.parse_args()
S=json.load(open(A.stream)); FR={f['src_frame']:f for f in S['frames']}
REST=S['rest_edge_src_px']; TMAX=S['track_stop_travel_src_px']; FIRST=S['first_moving_frame']
LAST=134                                # last source frame shown: both hands on the edge (after 134 his hands slip off it)
FA=70
TSTOP=TMAX                              # the real stop (f139); the film ends at 93% of the track
order=[f['src_frame'] for f in S['frames'] if FA<=f['src_frame']<=LAST]     # the stream decides which frames exist
TEND=FR[LAST]['travel_src_px'] if LAST in FR else max(FR[f]['travel_src_px'] for f in order)
def travel(f):
    if A.mode=='ease': return openwork.ease(FIRST,LAST,f,TEND)
    return FR[f]['travel_src_px']
# ---------- cameras: (k, x'0, y0) : screen = ((319-x_src) - x'0)*k , (y_src - y0)*k.  k is INV-scale: the boy and the panel share it.
YB=204.0                                # frame bottom in source rows: his socks (the shoes are black on a black floor and cannot be cut)
def cam(k,x0): return (k,x0,YB-960.0/k)
CAM_MED=cam(4.4,0.0); CAM_WIDE=cam(3.8,-34.5); CAM_MED2=cam(4.8,-28.0)
K=CAM_WIDE[0]
MATTE=os.path.join(SRC,'matte')
def boy(f):
    """mirrored source frame, body matte, hands+forearms matte (3x), from build/matte2.py"""
    img=cv2.imread(src(f))[:,::-1]; m=cv2.imread(os.path.join(MATTE,'n%04d.png'%f),0)[:,::-1].copy(); h=cv2.imread(os.path.join(MATTE,'g%04d.png'%f),0)[:,::-1].copy()
    return img,m,cv2.bitwise_and(h,m)
def place(img,m,cam,soft=1.1):
    k,x0,y0=cam
    M=np.array([[k,0,-x0*k],[0,k,-y0*k]],np.float32)
    rgb=cv2.warpAffine(img,M,(960,960),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    M3=np.array([[k/3,0,-x0*k],[0,k/3,-y0*k]],np.float32)
    a=cv2.warpAffine(m,M3,(960,960),flags=cv2.INTER_LINEAR).astype(np.float32)/255.
    a=np.clip((cv2.GaussianBlur(a,(0,0),soft)-0.42)/0.3,0,1)        # pulled 1 px inside the line: no rind of room
    return rgb,a
# ---------- the wall (c1's wall.py, mirrored = inside camera), per camera
PAD=900; LS=1.4; WALL_IN=W.mirror(W.wall_rgba(LS))
WPS=280.0/109.4                         # wall px per source px (wall.py PANEL 280 px = 109.4 source px, the r0 convention)
def wall_layers(cam):
    k,x0,y0=cam
    J=((319-REST)-x0)*k                     # screen x of the jamb = trailing edge of the panel at rest
    PW=k*TSTOP                              # panel width on screen = the full length of its track
    s=k/WPS                                 # wall px -> screen px
    wx0=79-J/s; wy0=880-1150/s              # the foot of the flat is below the frame
    kk=s/LS
    def lay(dyw):
        M=np.array([[kk,0,-wx0*s+PAD],[0,kk,-(wy0+dyw)*s]],np.float32)
        return cv2.warpAffine(WALL_IN,M,(960+2*PAD,960),flags=cv2.INTER_AREA if kk<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    full=lay(0); full[...,3]=0
    xs=np.arange(960+2*PAD)[None,:].astype(np.float32)-PAD
    wl=J-39*s                                # left end of the flat (wall.py: 40 px of flank beyond the panel)
    full[...,3]=np.clip(xs-wl+0.5,0,1)*np.ones((960,1),np.float32)
    inhole=np.clip(np.minimum(xs-J,J+PW-xs)+0.5,0,1)*np.ones((960,1),np.float32)
    stand=full.copy(); stand[...,3]*=(1-inhole)
    pan=lay(37.0)                            # the freed piece: same sheet, fibre offset 37 wall px so that it reads as a separate piece
    pa=np.clip(np.minimum(xs-J-1.5,J+PW-1.5-xs)+0.5,0,1)*np.ones((960,1),np.float32)   # the cut: 1.5 px of paper each side
    pan[...,3]=pa
    # cut edge of the green sheet: 2.5 px where the paper core shows (green mixed toward paper), both vertical edges
    rim=np.clip(1-np.minimum(xs-J-1.5,J+PW-1.5-xs)/2.5,0,1)*pa
    pan[...,:3]=pan[...,:3]*(1-0.38*rim[...,None])+np.array(W.PAPER,np.float32)/255.*0.38*rim[...,None]
    return stand,pan,J,PW
def shift(layer,dx):
    return cv2.warpAffine(layer,np.array([[1,0,dx],[0,1,0]],np.float32),(layer.shape[1],960),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
PAPER=W.paper()
_wl={}
def wall_shot(f,cam,with_boy=True):
    if cam not in _wl: _wl[cam]=wall_layers(cam)
    stand,pan,J,PW=_wl[cam]; k=cam[0]
    dx=k*travel(f)
    p=(shift(pan,dx) if dx else pan)[:,PAD:PAD+960]
    stand=stand[:,PAD:PAD+960]
    fr=W.over(PAPER,stand)
    # contact shadow of the panel where it lies on the standing wall (never on the paper of the opening): it is a sheet in front
    sh=np.maximum(cv2.GaussianBlur(shift(p[...,3],9),(0,0),7),cv2.GaussianBlur(shift(p[...,3],-4),(0,0),4))*0.62*stand[...,3]*(1-p[...,3])
    fr=(fr.astype(np.float32)*(1-sh[...,None])).astype(np.uint8)
    fr=W.over(fr,p)
    info={'J':J,'PW':PW,'edge_x':J+dx}
    if with_boy:
        img,m,h=boy(f); rgb,a=place(img[...,::-1],m,cam); _,ah=place(img,h,cam)
        fr=np.clip(fr*(1-a[...,None])+rgb*a[...,None],0,255).astype(np.uint8)          # body in front of wall and panel
        ah=ah*a; fr=np.clip(fr*(1-ah[...,None])+rgb*ah[...,None],0,255).astype(np.uint8)  # hands and forearms last: in front
        info['a']=a; info['ah']=ah
    return fr,info
# ---------- plan view: the card's ring from ref/geometry.json, its right gap piece on the same stream
G=json.load(open(os.path.join(CARD,'ref','geometry.json')))
def plan_shot(f):
    P=5.2; SSs=2; n=960*SSs
    o=G['outer_ellipse']; i=G['inner_ellipse']; rows=G['gap']['rows_empty']
    ys,xs=np.mgrid[0:n,0:n].astype(np.float32)
    def ring_alpha(dx):
        cx=(xs/SSs-700-dx)/P+o['x1']+0.5; cy=(ys/SSs-480)/P+o['cy']
        ocx,ocy,oa,ob=o['cx'],o['cy'],o['w']/2,o['h']/2
        icx,icy,ia,ib=(i['x0']+i['x1']+1)/2,(i['y0']+i['y1']+1)/2,i['w']/2,i['h']/2
        ring=(((cx-ocx)/oa)**2+((cy-ocy)/ob)**2<=1)&(((cx-icx)/ia)**2+((cy-icy)/ib)**2>1)
        band=(cy>=rows[0])&(cy<rows[1]+1)&(cx>ocx)
        return ring,band
    ring,band=ring_alpha(0)
    body=(ring&~band)
    dx=travel(f)/TSTOP*150.0
    r2,b2=ring_alpha(dx); piece=r2&b2
    # hairline cuts where the piece was freed
    cutline=cv2.dilate((ring&band).astype(np.uint8),np.ones((3,3),np.uint8))>0
    body=body&~cutline
    def ds(m): return cv2.resize(m.astype(np.float32),(960,960),interpolation=cv2.INTER_AREA)
    tex=W.wall_rgba(1.0)[70:860,60:850,:3]; tex=cv2.resize(tex,(960,960),interpolation=cv2.INTER_CUBIC)
    fr=PAPER.copy()
    for a,ddx in ((ds(body),0),(ds(piece),dx)):
        t=shift(tex,ddx) if ddx else tex
        lay=np.dstack([t,a]); fr=W.over(fr,lay.astype(np.float32))
    return fr,{'piece_dx':dx}
# ---------- edit: built from whatever frames the stream holds
def edl():
    if A.edl=='wide': return [('wide',f) for f in order if f>=84]      # the A/B pair: one unbroken wide take from the moment the opening is in frame
    out=[('med',f) for f in order if f<=87]
    out+=[('wide',f) for f in order if 80<=f<=112]
    out+=[('plan',f) for f in order if 100<=f<=113]
    out+=[('med2',f) for f in order if f>=106]
    return out
E=edl()
# ---------- S203: the model must permit every frame before it is drawn. The request is read from the other cells' records.
def request():
    kn=False; vote=False; srcs={}
    tp=os.path.join(CARD,'build','timeline.json')
    if os.path.exists(tp):
        t=json.load(open(tp)); c3s=t['cells_s']['c3-slide'][0]*t['fps']
        kb=[k for k in t.get('knocks',[]) if k['film_frame']<c3s]; kn=len(kb)>0
        srcs['knock']='build/timeline.json: %d measured blows before film frame %d (last at %s)'%(len(kb),c3s,t.get('c1_last_blow_film_frame'))
    dp=os.path.join(CARD,'cells','c2-show-of-hands','records','decision.json')
    if os.path.exists(dp):
        d=json.load(open(dp))['stakeholder_authorisation']; vote=bool(d.get('decision_frame_film') is not None and d.get('tally',0)>=3)
        srcs['vote']='cells/c2-show-of-hands/records/decision.json: tally %s, decision at c2 film frame %s (rule: %s)'%(d.get('tally'),d.get('decision_frame_film'),d.get('rule'))
    return kn,vote,srcs
KN,VOTE,REQSRC=request()
st=palace.State(); st.request=palace.Request(knock=KN,vote_passed=VOTE)
palace.cut_free(st,'panel_R')            # raises Forbidden (and nothing is rendered) if cells 1 and 2 did not hand over knock AND vote
tmp=os.path.join(SRC,'frames-'+A.name)
import shutil; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
log=[]
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x960','-r','24','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow',os.path.join(tmp,'v.mp4')],stdin=subprocess.PIPE)
for n,(shot,f) in enumerate(E):
    t=travel(f); palace.slide(st,'panel_R',t/TSTOP)          # raises Forbidden if not permitted
    cfg=palace.configuration(st); assert cfg in palace.PERMITTED,cfg
    if shot=='plan': fr,info=plan_shot(f)
    else: fr,info=wall_shot(f,{'wide':CAM_WIDE,'med':CAM_MED,'med2':CAM_MED2}[shot])
    ff.stdin.write(fr.tobytes())
    cv2.imwrite(os.path.join(tmp,'%04d.png'%n),fr[...,::-1])
    if 'a' in info:
        np.savez_compressed(os.path.join(tmp,'%04d.npz'%n),a=(info['a']*255).astype(np.uint8),ah=(info['ah']*255).astype(np.uint8))
    log.append({'n':n,'shot':shot,'src_frame':f,'travel_src_px':t,'config':cfg,'edge_x':info.get('edge_x'),'J':info.get('J'),'PW':info.get('PW'),'piece_dx':info.get('piece_dx')})
ff.stdin.close(); ff.wait()
os.makedirs(os.path.join(CELL,'records'),exist_ok=True)
json.dump({'stream':os.path.relpath(A.stream,CELL),'mode':A.mode,'edl':A.edl,'K':K,'request':{'knock':KN,'vote_passed':VOTE,'sources':REQSRC},'frames':log},open(os.path.join(CELL,'records','run_%s.json'%A.name),'w'))
# ---------- sound
if A.silent:
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(tmp,'v.mp4'),'-c','copy',A.out])
else:
    SR=48000
    def pcm(path):
        r=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar',str(SR),'-'],stdout=subprocess.PIPE,check=True); return np.frombuffer(r.stdout,np.float32)
    boy_a=pcm(BOY); el=pcm(EL)
    spf=SR//24; out=np.zeros(len(E)*spf,np.float32); street=np.zeros_like(out)
    # sync sound: each film frame carries the sound of its own source frame (1/29.97 s) stretched to 1/24 s (film run at 0.8 speed)
    i=0
    while i<len(E):
        j=i
        while j+1<len(E) and E[j+1][0]==E[i][0] and E[j+1][1]==E[j][1]+1: j+=1
        f0,f1=E[i][1],E[j][1]+1
        a0,a1=f0/29.97*SR,f1/29.97*SR; nout=(j-i+1)*spf
        seg=np.interp(np.linspace(a0,a1,nout,endpoint=False),np.arange(len(boy_a)),boy_a).astype(np.float32)
        fade=int(0.008*SR); seg[:fade]*=np.linspace(0,1,fade); seg[-fade:]*=np.linspace(1,0,fade)
        out[i*spf:i*spf+nout]=seg; i=j+1
    # street: Third Avenue El, 3.2 s, laid end to end with 0.25 s cross-fades; level follows the opening (OP-street)
    xf=int(0.25*SR); pos=0; bed=np.zeros(len(out)+len(el),np.float32)
    while pos<len(out):
        s=el.copy(); s[:xf]*=np.linspace(0,1,xf); s[-xf:]*=np.linspace(1,0,xf); bed[pos:pos+len(s)]+=s; pos+=len(s)-xf
    gain=np.repeat(np.array([travel(f)/TSTOP for _,f in E],np.float32),spf)
    # the plan shot replays the stream; the street keeps the level already reached in the room shots
    lvl=np.maximum.accumulate(np.repeat(np.array([travel(f)/TSTOP if s!='plan' else 0 for s,f in E],np.float32),spf))
    lvl=np.convolve(lvl,np.ones(spf*2)/(spf*2),mode='same')
    mix=out*0.9+bed[:len(out)]*lvl*0.8
    pk=np.abs(mix).max(); mix=mix/max(pk,1e-6)*0.89
    wp=os.path.join(tmp,'a.wav'); w=wave.open(wp,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
    json.dump({'sync_rms':float(np.sqrt((out**2).mean())),'street_rms':float(np.sqrt(((bed[:len(out)]*lvl)**2).mean())),
               'street_level_per_second':[float(lvl[k*SR:(k+1)*SR].mean()) for k in range(len(out)//SR)],
               'silent_windows_100ms_below_-60dB':int(sum(1 for k in range(0,len(mix)-4800,4800) if np.sqrt((mix[k:k+4800]**2).mean())<1e-3))},
              open(os.path.join(CELL,'records','audio_%s.json'%A.name),'w'),indent=1)
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(tmp,'v.mp4'),'-i',wp,'-c:v','copy','-c:a','aac','-b:a','128k','-shortest',A.out])
print(A.out,len(E),'frames')
