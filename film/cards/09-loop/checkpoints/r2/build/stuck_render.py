#!/usr/bin/env python3
"""Cell 2 'stuck' (film frames 264-599). Runs S128 register, S015 instrument (+fixed control), B47 hammer timing,
needle dynamics / capture angle, picture, sound, state files and measurements. Rerun: python3 build/stuck_render.py (r2: branch A's patched copy of cells/stuck/build/render.py)"""
import cv2,numpy as np,json,os,subprocess,wave,math,sys
CONTACT_X,CONTACT_Y=float(os.environ.get('CX',200)),float(os.environ.get('CY',-70))
ONLY=[int(x) for x in os.environ['ONLY'].split(',')] if os.environ.get('ONLY') else None
ROOT='/home/user/in-other-worlds/film/cards/09-loop'; CELL=ROOT+'/cells/stuck'; SRC=ROOT+'/sources/stuck'; STATE=ROOT+'/state'
BR=ROOT+'/sources/edit/r2'; OUT=ROOT+'/build/out/stuck'; FR=BR+'/frames-stuck'; os.makedirs(FR,exist_ok=True); os.makedirs(OUT,exist_ok=True)   # r2 (branch A promoted): reads the cell's layers and state; frames, stems and clip go to sources/edit/r2/, small records to build/out/stuck/; cells/ and state/ are not written
FPS=24; NF=336; F0=264; W=960; SR=48000
PAPER=np.array([231,242,250],np.float32); INK=np.array([24,29,30],np.float32)   # BGR
clock=json.load(open(CELL+'/clock.json')); P=clock['period_film_frames_24fps']
bnd=lambda k:int(round(k*P))
TPH=0.08                                   # X passes under the needle 0.08 rev after each clock boundary
tick=lambda k:int(round((k+TPH)*P))
# ---------------- S128 register ----------------
shots=[dict(id='S0',kind='real record, full frame (1958)',rev=(0,1)),
       dict(id='S1',kind='whole ring turning under needle, wide',rev=(1,3),scale=0.56,N=(545,480),arm=3.75,ham=None),
       dict(id='S2',kind='needle medium, hand enters from outside the ring and raises',rev=(3,4),scale=1.0,N=(330,610),arm=5.7,ham=1.9),
       dict(id='S3',kind='needle close, one locked framing: soft blow, a further lap, hard blow, needle runs out',rev=(4,None),scale=1.6,N=(300,640),arm=6.0,ham=3.0),
       dict(id='S4',kind='whole sheet, still: the needle draws away from the ring (cut 20 frames after the hard blow, not on a revolution boundary)',rev=(None,None),scale=0.42,N=(480,480),arm=3.2,ham=None)]
for s in shots:
    if s['id']=='S4': continue
    s['f0']=bnd(s['rev'][0]); s['f1']=bnd(s['rev'][1]) if s['rev'][1] is not None else NF
CUT4=tick(6)+20; shots[3]['f1']=CUT4; shots[4]['f0']=CUT4; shots[4]['f1']=NF; shots[4]['rev']=(CUT4/P,None)
def shot_of(f): return [s for s in shots if s['f0']<=f<s['f1']][0]
T_enter,T_soft,T_hard=tick(3)+14,tick(4)+18,tick(6)   # branch A: the hand enters 14 frames later, so it does not hang raised through S2
ticks=[tick(k) for k in range(1,7)]
# ---------------- sheet + ring: cell 1's actual ink (state/line.json, state/x.json) ----------------
LJ=[q for q in json.load(open(STATE+'/line.json')) if q.get('cell')=='round']; xj=json.load(open(STATE+'/x.json'))
Xp=np.array(xj['X'],float); ring_src='cell 1 ink: state/line.json (%d samples, cell round) and X from state/x.json'%len(LJ)
LP=np.array([[q['x'],q['y']] for q in LJ]); LW=np.array([q['width'] for q in LJ])
C=np.array([(LP[:,0].min()+LP[:,0].max())/2,(LP[:,1].min()+LP[:,1].max())/2])       # turntable spindle = centre of the ink's bounding box (measured; x.json's ring_centre is the ideal ring, not the ink)
SH=2880
D=np.zeros((SH,SH),np.float32)            # ink coverage 0..1 in sheet coordinates
def stamp(p0,p1,w):
    cv2.line(D,(int(round(p0[0]*4)),int(round(p0[1]*4))),(int(round(p1[0]*4)),int(round(p1[1]*4))),1.0,max(1,int(round(w))),cv2.LINE_AA,2)
for i in range(1,len(LP)): stamp(LP[i-1],LP[i],LW[i])                                  # the pencil ring exactly as cell 1 laid it
ang=np.unwrap(np.arctan2(-(LP[:,1]-C[1]),LP[:,0]-C[0])); rad=np.linalg.norm(LP-C,axis=1)
i_hook=int(np.argmax(ang)); a0=ang[0]                                                  # the line overshoots X's angle and is dragged back: i_hook is where it turns
keep=[0]
for i in range(1,i_hook+1):
    if ang[i]>ang[keep[-1]]+1e-4: keep.append(i)
GA,GR,GW=ang[keep]-a0,rad[keep],LW[keep]                                               # groove: radius and width against angle from X, 0 .. 2pi+overshoot
over_ang=float(GA[-1]-2*np.pi); PJ0,PJ1=0.45*over_ang,0.45*over_ang+math.radians(6)    # where the needle is pulled off the incoming line into the first pass (the kink)
PJ=(PJ0+PJ1)/2
def grv(phi):
    """radius and ink width of the groove under the needle at angle phi from X (anticlockwise). Before the kink the needle is still on the incoming (outer) line."""
    phi=phi%(2*np.pi); rC=np.interp(phi,GA,GR); rA=np.interp(phi+2*np.pi,GA,GR) if phi<=GA[-1]-2*np.pi else rC
    k=float(np.clip((phi-PJ0)/(PJ1-PJ0),0,1)); k=k*k*(3-2*k)
    return rA*(1-k)+rC*k, float(np.interp(phi,GA,GW))
_ph=np.linspace(0,2*np.pi,720,endpoint=False); _r=np.array([grv(p)[0] for p in _ph]); R0=float(_r.mean())
_k=np.exp(-0.5*((np.arange(-90,91)*0.5)/12.0)**2); _k/=_k.sum(); _rs=np.convolve(np.concatenate([_r[-90:],_r,_r[:90]]),_k,'valid')   # 12 degree gaussian: what the camera follows
def rsm(phi): return float(np.interp(phi%(2*np.pi),_ph,_rs,period=2*np.pi))
def U(phi): return np.array([np.cos(a0+phi),-np.sin(a0+phi)])
def ring_pt(phi): return C+grv(phi)[0]*U(phi)
def ring_w(phi): return grv(phi)[1]
# incoming line's own heading just before X (what "straight on" means), measured on cell 1's samples
_i0=keep[min(len(keep)-1,int(np.searchsorted(GA,2*np.pi-math.radians(14))))]; _i1=keep[min(len(keep)-1,int(np.searchsorted(GA,2*np.pi+PJ0)))]
if _i1==_i0: _i0=keep[max(0,keep.index(_i1)-6)]
IN_DIR=(LP[_i1]-LP[_i0])/np.linalg.norm(LP[_i1]-LP[_i0])
FIRST_DIR=(LP[keep[6]]-LP[0]); FIRST_DIR=FIRST_DIR/np.linalg.norm(FIRST_DIR) if np.linalg.norm(FIRST_DIR)>1 else np.array([0.,-1.])
# bare interior of the ring in sheet coordinates (for the reserved-absence check)
INT=np.zeros((SH,SH),np.uint8); cv2.fillPoly(INT,[LP.astype(np.int32)],1); INT[cv2.dilate((D>0.05).astype(np.uint8),np.ones((9,9),np.uint8))>0]=0
rng=np.random.default_rng(9)
grain=cv2.GaussianBlur(rng.normal(0,1,(SH//2,SH//2)).astype(np.float32),(0,0),1.2); grain=cv2.resize(grain,(SH,SH))*5.0  # handmade paper tooth, +-3 levels
# ---------------- B47: hammer poses (source frame per film frame) and measured blow speeds ----------------
trk={t['src']:t for t in json.load(open(CELL+'/layers/hammer/track.json')) if t.get('area',0)>0}
pose={}; href={}                       # film frame -> source matte ; film frame -> source point that sits on the strike target
def hp(sidx): return np.array([trk[sidx]['head_x'],trk[sidx]['head_y']])
REF_A=hp(283); REF_B=hp(298)           # contact points of the two different real strokes (the hand has drawn back between them)
f=T_enter-2                                                                              # arrival: no descent, the raised hand slides in from the right edge (puppet move) while the real raise plays
for sidx in [271,272,273,274,275,276,277,278,279]:
    pose[f]=sidx; pose[f+1]=sidx; f+=2                                                    # slow raise on twos
hold1=(f,T_soft-5)
for g in range(f,T_soft-4): pose[g]=279                                                   # expressive hold, raised
for i,sidx in enumerate([281,281,282,282,283]): pose[T_soft-4+i]=sidx                     # SOFT: the first real stroke, on twos, short travel; lands on the arm's shoulder, not the head
pose[T_soft+1]=284; pose[T_soft+2]=285
for g in range(T_enter-2,T_soft+3): href[g]=REF_A
f=T_soft+3
for i,sidx in enumerate([286,287,288,289,290]):
    pose[f]=sidx; href[f]=REF_A+(REF_B-REF_A)*(i+1)/5; f+=1                               # wind-up, real frames forward; the hand draws back (as it does in the footage)
hold2=(T_soft+19,T_hard-8)
for g in range(f,T_hard-7): pose[g]=290; href[g]=REF_B                                    # second hold, high, through the dark lap
for i,sidx in enumerate([291,292,293,294,295,296,297,298]): pose[T_hard-7+i]=sidx; href[T_hard-7+i]=REF_B   # HARD: the second real stroke, forward, on ones, motion blur and all; 298 = contact on the tick
for i,sidx in enumerate([299,300,301,302,303,304]): pose[T_hard+1+i]=sidx; href[T_hard+1+i]=REF_B           # real follow-through, hammer stays down
LEAVE=(T_hard+7,T_hard+16)
for g in range(LEAVE[0],LEAVE[1]): pose[g]=304; href[g]=REF_B                             # then the cut-out is slid out of frame (puppet move)
v_soft=float(np.linalg.norm(hp(283)-hp(281))/4)                                            # source px per shown frame (281->283 shown over 4 frames)
v_hard=float(np.linalg.norm(hp(294)-hp(293)))                                              # source px per shown frame (on ones)
# ---------------- needle in the groove: lateral dynamics, capture rule ----------------
VT=61.74                                # frozen with state/capture.json (r0): groove speed used by the capture model
VT_REAL=2*np.pi*R0/P                    # the real ring's mean speed under the needle
OM,ZE,WALL=0.55,0.12,30.0               # groove restoring spring (rad/frame), damping ratio, wall half-width (sheet px)
SUB=20
def lateral(J,n=80):
    """needle hit with lateral speed J (px/frame) at frame 0. returns (escaped, frame_of_escape, y per frame, exit_speed)"""
    y=0.;v=J;ys=[]
    for f in range(n):
        for s in range(SUB):
            a=-OM*OM*y-2*ZE*OM*v; v+=a/SUB; y+=v/SUB
            if abs(y)>=WALL: return True,f+s/SUB,ys+[y],v
        ys.append(y)
    return False,None,ys,0.
lo,hi=0.,200.
for _ in range(40):
    mid=(lo+hi)/2
    if lateral(mid)[0]: hi=mid
    else: lo=mid
J_c=hi; theta_c=math.degrees(math.atan2(J_c,VT))
GAIN=0.6*J_c/v_soft                     # one free gain: source px/frame of hammer head -> lateral px/frame of needle; set so the soft blow reaches 0.6 of J_c
J_soft=GAIN*v_soft; J_hard=GAIN*v_hard; J_tick=0.12*J_c
th_soft=math.degrees(math.atan2(J_soft,VT)); th_hard=math.degrees(math.atan2(J_hard,VT))
def capture_rule(theta_deg,theta_c=theta_c): return 'capture' if theta_deg<theta_c else 'cross'
esc_soft=lateral(J_soft); esc_hard=lateral(J_hard)
assert capture_rule(th_soft)=='capture' and not esc_soft[0]
hard_escapes = capture_rule(th_hard)=='cross' and esc_hard[0]
# per-frame nib state. The hard blow's outcome is decided above (capture_rule + lateral model); the picture follows it.
f_esc=T_hard if hard_escapes else None
nib=np.zeros((NF,2)); head=np.zeros((NF,2)); anchor=np.zeros((NF,2)); width=np.zeros(NF); on_ring=np.ones(NF,bool); phi_f=np.zeros(NF); ylat=np.zeros(NF)
if f_esc: on_ring[f_esc:]=False
knock=np.zeros(NF); tickf=np.zeros(NF)
for t in ticks: tickf[t]=1
knock[T_soft]=J_soft/J_hard; knock[T_hard]=1.0
RO=json.load(open(CELL+'/runout_frozen.json'))   # the needle's run-out exactly as cells 3 and 4 were built on it (film frames 550-599): replayed, not recomputed
fs=shots[1]['f0']
def phase(f): return 2*np.pi*((f-fs)/P-TPH)+PJ      # the kink is under the needle on each tick
# ---------------- groove sound input (foraged) ----------------
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return x
bb=rd(SRC+"/bb.wav")
spf=SR/FPS; Ps=int(round(P*spf))
g0=int(515/29.97*SR); groove=bb[g0:g0+Ps].copy()            # exactly one measured revolution of the 1958 record's own track
grms=np.array([np.sqrt((groove[int(i*spf):int((i+1)*spf)]**2).mean()) for i in range(int(P)+1)]); grms/=grms.max()+1e-9
# ---------------- S015 adaptive instrument ----------------
def run_instrument(adaptive,events):
    h=0.;thr0=0.10;log=[];out=[];hist=[]
    RATE=0.30/P; HMAX=1.0; last=None
    for f,e in enumerate(events):
        if e is None: out.append(None); hist.append(None); continue
        prev=[hist[f-int(round(k*P))+j] for k in (1,2) for j in (-1,0,1) if 0<=f-int(round(k*P))+j<f and hist[f-int(round(k*P))+j] is not None]   # one revolution and two revolutions ago, +-1 frame (P is not an integer)
        nov=1.0 if not prev else min(float(np.abs(np.array(e)-np.array(p)).max()) for p in prev)
        thr=thr0+0.55*h                                   # repetition raises the threshold a new event must clear
        if adaptive:
            if nov<thr: h=min(HMAX,h+RATE)                # a lap that repeats: go deaf to it, capped (drift cap HMAX)
            else: h=h*0.72                                # novelty: recover
        g=1-h
        o=dict(f=f,novelty=round(nov,3),threshold=round(thr,3),h=round(h,4),lamp=round(0.60+0.40*g,4),tone=round(max(0.12,g),4),ink=round(max(0.,(g-0.35)/0.65),4))
        st=('rep' if nov<thr else 'new', round(h,1))
        if adaptive and st!=last: log.append(dict(o,change='state %s -> %s'%(last,st))); last=st
        out.append(o); hist.append(e)
    return out,log
def events_for(n_frames,real=True):
    ev=[]
    for f in range(n_frames):
        if f<fs: ev.append(None); continue
        if real and not on_ring[f]: ev.append([0.0,0.0,1.0,0.0,1.0]); continue      # off the groove: no groove sound, bare paper, new
        ph=((f-fs)/P-TPH)%1.0
        ev.append([float(grms[int(ph*P)%len(grms)]),float(tickf[f]),float(knock[f]) if real else 0.0,1.0,0.0])
    return ev
ev=events_for(NF); ada,alog=run_instrument(True,ev); fix,_=run_instrument(False,ev)
# control input: three identical laps only (no blows), through both mappings
ev3=[e for e in events_for(fs+int(3*P)+1,real=False)]
ada3,_=run_instrument(True,ev3); fix3,_=run_instrument(False,ev3)
def lapstats(o,k): 
    seg=[x for x in o[fs+int(k*P):fs+int((k+1)*P)] if x]; return {q:round(float(np.mean([x[q] for x in seg])),3) for q in ('lamp','tone','ink')}
control=dict(input='three identical laps (same groove chunk, same tick, old ink under the nib), no blows',
             fixed=[lapstats(fix3,k) for k in range(3)],adaptive=[lapstats(ada3,k) for k in range(3)])
lamp=np.array([o['lamp'] if o else 1.0 for o in ada]); tone=np.array([o['tone'] if o else 1.0 for o in ada]); inkg=np.array([o['ink'] if o else 0.0 for o in ada])
# needle dynamics, after the instrument: the jolt the needle takes at the kink is scaled by the instrument's tone output (a lap it has gone deaf to moves it less)
yv=0.; yy=0.; esc=None; dist=0.
for f in range(fs,NF):
    phi=phase(f); phi_f[f]=phi; u=U(phi); d=np.array([-np.sin(a0+phi),-np.cos(a0+phi)])
    if on_ring[f]:
        if f in ticks and f not in (T_soft,T_hard): yv+=0.30*J_c*tone[f]
        if f==T_soft: yv+=J_soft
        for s_ in range(SUB):
            a_=-OM*OM*yy-2*ZE*OM*yv; yv+=a_/SUB; yy+=yv/SUB
        r,w_=grv(phi); nib[f]=C+(r+yy)*u; anchor[f]=C+rsm(phi)*u; head[f]=d; ylat[f]=yy; width[f]=w_
    else:
        if esc is None:
            esc=dict(f=f,pos=np.array([RO[0]['x'],RO[0]['y']]),hd=IN_DIR.copy())
            # branch A: the run-out's ink is the frozen path (same points, same widths); only WHEN each point is reached changes. arc 0 = the needle's last point on the ring.
            RP=np.array([nib[f-1]]+[[q['x'],q['y']] for q in RO]); RARC=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(RP,axis=0),axis=1))])
            RW=np.array([RO[0]['width']]+[q['width'] for q in RO]); RH=np.array([RO[0]['heading']]+[q['heading'] for q in RO])
            def ro_s(t): u=min(1.0,(t+1)/float(NF-f_esc)); return RARC[-1]*(1-(1-u)**2.2)
        s_=ro_s(f-f_esc); nib[f]=[np.interp(s_,RARC,RP[:,0]),np.interp(s_,RARC,RP[:,1])]; hr_=math.radians(float(np.interp(s_,RARC,RH))); head[f]=[math.cos(hr_),-math.sin(hr_)]; width[f]=float(np.interp(s_,RARC,RW))
        anchor[f]=anchor[f_esc-1]                         # camera locked where it was at the blow: the needle is seen to travel
exit_vs_first=math.degrees(math.acos(float(np.clip(IN_DIR@FIRST_DIR,-1,1))))   # angle between the needle's heading as it leaves and the track it refused (first pass at X)
root_off=float(np.min(np.linalg.norm(LP-np.array([RO[0]['x'],RO[0]['y']]),axis=1)))   # r2: on the present ring the exit heading is only about 11.5 degrees off the first pass (exit_vs_first), under theta_c; what decides the exit is the blow angle th_hard and the wall: the run-out's root must lie outside the groove wall
assert root_off>WALL, root_off
rec12=[o['lamp'] for o in ada[f_esc:f_esc+13]] if f_esc else []
# ---------------- picture ----------------
def load_rgba(p): return cv2.imread(p,cv2.IMREAD_UNCHANGED)
ham={i:load_rgba(f'{CELL}/layers/hammer/{i:04d}.png') for i in set(pose.values())}
json.dump(sorted(set(pose.values())),open(OUT+'/hammer_used.json','w'))
arm=[load_rgba(f'{CELL}/layers/arm/{i:04d}.png') for i in range(1,41)]
def over(dst,rgba,M):
    wr=cv2.warpAffine(rgba,M,(W,W),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)).astype(np.float32)
    a=np.clip(wr[:,:,3:4]/255.,0,1); a=np.clip((a-0.35)/0.3,0,1)        # hard paper edge, not a soft blend
    dst[:]=dst*(1-a)+wr[:,:,:3]*a; return a[:,:,0]
ro_i=0; # ---- branch A staging of the two blows (S3): one whole matte (source frame 304) carried rigidly; the swing is a rotation about the fist ----
HAM_R=load_rgba(f'{CELL}/layers/hammer/0304.png'); _ys,_xs=np.nonzero(HAM_R[:,:,3]>128)
_hs=_xs>=_xs.max()-24; Hs_=np.array([_xs[_hs].mean(),float(_ys[_hs].max())]); Ps_=np.array([_xs.min()+8.,float(_ys[_xs<_xs.min()+16].mean())])   # striking face (underside of the head); grip
HEADM=np.zeros(HAM_R.shape[:2],np.uint8); HEADM[:, _xs.max()-24:]=HAM_R[:,_xs.max()-24:,3]
_v=np.diag([-1.,1.])@(Ps_-Hs_); HA0=math.atan2(_v[1],_v[0]); HLEN=float(np.linalg.norm(_v)); KH=4.2; BETA0=math.radians(42.); FOLLOW=14
CONTACT=np.array([CONTACT_X,CONTACT_Y]); TIP_LOCK=None
_keys=[(188,16),(200,9),(205,13),(T_soft,0),(T_soft+2,0),(T_soft+12,9),(T_soft+30,15),(T_hard-24,28),(T_hard-7,36),(T_hard-4,38),(T_hard-3,31),(T_hard-2,21),(T_hard-1,10),(T_hard,0),(T_hard+FOLLOW,0),(NF,12)]
def lift_deg(f):
    for (a,va),(b,vb) in zip(_keys,_keys[1:]):
        if a<=f<=b:
            u=(f-a)/float(b-a); u=u if (b<=T_soft and a>=205) or (a>=T_hard-4 and b<=T_hard) else u*u*(3-2*u)     # the two descents are linear (a falling head does not ease in to the arm)
            return va+(vb-va)*u
    return _keys[0][1]
HOP_PEAK=3.5*float(max(np.abs(esc_soft[2])))          # sheet px: the lateral model's own peak excursion for the soft blow, enlarged 3.5 times for the eye
HOP=[(T_soft+3,16,1.0),(T_soft+19,7,0.22)]            # first rebound 16 frames, second 7 frames: lands at T_soft+19 and T_soft+26
def hop_px(f):
    for a,n_,g in HOP:
        if a<=f<a+n_: u=(f-a)/float(n_); return HOP_PEAK*g*4*u*(1-u)
    return 0.
ro_i=0; lines=[]; ink_lap={}; mattew=[]; cumdep=0.; interior=[]; armw=[]; guard=[]
src0=[515+int(round(i*29.97/24)) for i in range(shots[0]['f1'])]
RHO=math.radians(15); RR=np.array([[math.cos(RHO),math.sin(RHO)],[-math.sin(RHO),math.cos(RHO)]])   # hammer cut-out: mirrored, then tipped 15 degrees so the hand comes down from the upper right, outside the ring
for f in range(NF):
    s=shot_of(f)
    if s['id']=='S0':
        im=cv2.imread(f'{SRC}/bb/{src0[f]:04d}.png')[:,40:280]; fr=cv2.resize(im,(W,W),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    else:
        if f>fs:
            if on_ring[f]:
                add=0.0*inkg[f]/P; cumdep+=add   # r2: the needle lays no new ink on the ring (cells 3-4 never drew it); the instrument's ink output stays a logged number                            # width the nib adds this frame (sheet px), from the instrument
                stamp(ring_pt(phi_f[f-1]),ring_pt(phi_f[f]),width[f]+cumdep); given=add
            else:
                s_=ro_s(f-f_esc); given=width[f]
                while ro_i<len(RP)-1 and RARC[ro_i+1]<=s_+1e-6:
                    stamp(RP[ro_i],RP[ro_i+1],RW[ro_i+1]); lines.append(dict(RO[ro_i],i=len(lines),frame=F0+f,frame_r1=RO[ro_i]['frame'])); ro_i+=1      # whole frozen segments, exactly as r1 stamped them
                if ro_i<len(RP)-1: stamp(RP[ro_i],nib[f],RW[ro_i+1])                                                                                 # and the part of the next one the needle has covered
            lap=int((f-fs)/P-TPH+1); ink_lap[lap]=ink_lap.get(lap,0)+ (given if on_ring[f] else 0)
            if on_ring[f]: lines.append(dict(i=len(lines),cell='stuck',frame=F0+f,x=round(float(nib[f][0]),1),y=round(float(nib[f][1]),1),width=round(float(width[f]+(cumdep if on_ring[f] else 0)),2),
                              heading=round(math.degrees(math.atan2(-head[f][1],head[f][0])),2),nib_id='needle',contact=True,ink_given=round(float(given),3),on_old_track=bool(on_ring[f])))
        sc=s['scale']; N=np.array(s['N'],float); hd=head[f] if on_ring[f] else head[f_esc-1]
        c,sn=-hd[1],hd[0]            # R maps hd -> (0,-1): heading up the screen, nib anchor fixed at N
        Rm=np.array([[c,sn],[-sn,c]])*sc
        M=np.hstack([Rm,(N-Rm@anchor[f]).reshape(2,1)])
        if s['id']=='S4': Rm=np.eye(2)*sc; M=np.hstack([Rm,(N-Rm@np.array([1330.,960.])).reshape(2,1)])
        cov=cv2.warpAffine(D,M,(W,W),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR,borderValue=0)
        gr=cv2.warpAffine(grain,M,(W,W),flags=cv2.INTER_LINEAR,borderValue=0)
        inside=cv2.warpAffine(INT,M,(W,W),flags=cv2.INTER_NEAREST,borderValue=0)
        cov=np.clip(cov,0,1)[:,:,None]
        fr=(PAPER+gr[:,:,None])*(1-cov)+INK*cov
        # pickup arm: tip on the nib, arm reaching in from the right, outside the ring. Its shudder is the needle's lateral motion, enlarged.
        tip=M[:,:2]@nib[f]+M[:,2]; k=s['arm']
        bounce=-abs(ylat[f])*3.0*sc if on_ring[f] else 0
        hop=hop_px(f)*sc; tip=tip+np.array([0.70,-0.71])*hop if on_ring[f] else tip        # branch A: the soft blow's rebound, shown long enough to see: up off the line and back onto the same line
        if on_ring[f] and T_soft<=f<=T_soft+2: bounce=7.0*sc                               # held under the hammer for three frames
        rot=math.radians(-0.6*ylat[f]) if on_ring[f] else 0
        ca,sa=math.cos(rot)*k,math.sin(rot)*k; A=np.array([[ca,-sa],[sa,ca]])
        Ma=np.hstack([A,(tip+np.array([0,bounce])-A@np.array([6.,40.])).reshape(2,1)])
        pa=over(fr,arm[f%40],Ma); xs=np.nonzero(pa.max(0)>0.5)[0]; armw.append(dict(f=f,shot=s['id'],width_px=int(xs.max()-xs.min()+1) if len(xs) else 0))
        photo=pa>0.5
        if s['id']=='S3':
            lf=lift_deg(f); be=BETA0-math.radians(lf)
            tip0=M[:,:2]@nib[min(f,T_hard-1)]+M[:,2] if on_ring[f] else TIP_LOCK
            if on_ring[f]: TIP_LOCK=M[:,:2]@(C+grv(phi_f[f])[0]*U(phi_f[f]))+M[:,2]
            fol=np.zeros(2)
            if T_soft<=f<=T_soft+2: fol=np.array([0.,7.0*sc])
            if f>=T_hard: fol=(M[:,:2]@nib[min(f,T_hard+FOLLOW)]+M[:,2])-TIP_LOCK
            Pp=N+CONTACT+KH*HLEN*np.array([math.cos(BETA0),-math.sin(BETA0)])+fol
            rot_=-be-HA0; Lh=KH*np.array([[math.cos(rot_),-math.sin(rot_)],[math.sin(rot_),math.cos(rot_)]])@np.diag([-1.,1.])
            Mh=np.hstack([Lh,(Pp-Lh@Ps_).reshape(2,1)])
            a=over(fr,HAM_R,Mh); xs=np.nonzero(a.max(0)>0.5)[0]; photo|=a>0.5
            hy,hx=np.nonzero(cv2.warpAffine(HEADM,Mh,(W,W),flags=cv2.INTER_LINEAR)>100)
            mattew.append(dict(f=f,src=304,width_px=int(xs.max()-xs.min()+1) if len(xs) else 0,head_w=int(hx.max()-hx.min()+1) if len(hx) else 0,head_h=int(hy.max()-hy.min()+1) if len(hy) else 0,lift_deg=round(lf,1)))
        elif s['ham'] and f in pose:
            SOFT_T=np.array([0.27*118*min(k,6.0)*(0.8 if s['id']=='S2' else 1),-0.30*50*k]); HARD_T=np.array([0.20*118*k,-0.50*50*k])   # soft: on the arm's shoulder, further out; hard: on the pickup head end
            q=float(np.clip((f-(T_soft+2))/16.0,0,1)) if s['id']=='S3' else 0.; q=q*q*(3-2*q)   # after the soft blow the hand draws back and comes nearer (ref and scale move together over 16 frames, then hold still)
            kh=s['ham']; Lh=kh*RR@np.diag([-1.,1.])
            hr=REF_A*(1-q)+REF_B*q if T_soft+2<f<T_hard-7 else href[f]
            base=N+SOFT_T*(1-q)+HARD_T*q
            if f<T_enter+8: base=base+np.array([520.,-60.])*(1-(f-(T_enter-2))/10.0)**2
            if f>=LEAVE[0]: base=base+np.array([70.,-45.])*(f-LEAVE[0]+1)**1.3
            for dx in range(0,241,12):                                        # guard: if any of the cut-out would lie over the bare interior, it is moved outward until none does
                tgt=base+np.array([dx,0.]); Mh=np.hstack([Lh,(tgt-Lh@hr).reshape(2,1)])
                wr_=cv2.warpAffine(ham[pose[f]][:,:,3],Mh,(W,W),flags=cv2.INTER_LINEAR,borderValue=0)
                if not ((wr_>100)&(inside>0)).any(): break
            guard.append(dx)
            a=over(fr,ham[pose[f]],Mh); xs=np.nonzero(a.max(0)>0.5)[0]; photo|=a>0.5
            mattew.append(dict(f=f,src=pose[f],width_px=int(xs.max()-xs.min()+1) if len(xs) else 0))
        interior.append(dict(f=f,shot=s['id'],photo_px_inside=int((photo&(inside>0)).sum()),interior_px=int((inside>0).sum())))
        fr=fr*lamp[f]
    cv2.imwrite(f'{FR}/{f:04d}.png',np.clip(fr,0,255).astype(np.uint8))
# ---------------- sound ----------------
n=int(NF*spf); t=np.arange(n)/SR
def place(buf,x,at,gain=1.0):
    a=int(at); b=min(len(buf),a+len(x)); 
    if b>a: buf[a:b]+=x[:b-a]*gain
def env_frames(v): return np.interp(np.arange(n)/spf,np.arange(NF)+0.5,v)
# foraged bed: optical-track surface noise from 'Going Steady?' (1951), clip 5.0-6.5 s, a stretch with no voiced sound in it (see audio_check in b47.json).
# The 1942 track used in r0 is dropped: its statistics are those of speech or music and it could not be auditioned.
gs=rd(SRC+'/bed_e3bb83b5.wav'); q0=gs[int(5.0*SR):int(6.5*SR)].copy(); xf=2400; r_=np.linspace(0,1,xf)
pal=[]; cur=q0
while sum(len(x) for x in pal)<n+len(q0):
    pal.append(cur); cur=cur[::-1]                                                         # forward, backward, forward: no splice click, no fixed-length repeat heard as a cycle of the same direction
bed=np.concatenate(pal)[:n].copy(); bed*=0.035/(np.sqrt((bed**2).mean())+1e-9)
def lowpass(x,fc):
    X=np.fft.rfft(x); fq=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(fq/fc)**8); return np.fft.irfft(X,len(x)).astype(np.float32)
groove=lowpass(groove,350.0)                                                               # the record's own sound kept below 350 Hz: no intelligible words can pass, whatever is on the track
tone_env=env_frames(tone)
gbus=np.zeros(n)
place(gbus,lowpass(bb[g0:g0+shots[0]['f1']*int(spf)].copy(),350.0),0,1.0)                                      # the record shot plays its own track in source time
fade=np.ones(Ps); fade[:240]=np.linspace(0,1,240); fade[-240:]=np.linspace(1,0,240)
start=tick(1)*spf; k=0
end_groove=(f_esc if f_esc else NF)*spf
while start+k*P*spf<end_groove:
    place(gbus,groove*fade,start+k*P*spf,1.0); k+=1
place(gbus,(groove*fade)[-int((tick(1)-fs)*spf):],fs*spf,1.0)                            # the part-lap before the first tick
gbus[int(end_groove):]=0
gbus*=0.11/(np.sqrt((groove**2).mean())+1e-9)
gbus[int(fs*spf):]*=tone_env[int(fs*spf):]
if f_esc:
    m_=n-int(end_groove); seg=gs[int(4.6*SR):int(4.6*SR)+m_].copy(); seg=seg-lowpass(seg,900.0); seg*=0.09/(np.sqrt((seg**2).mean())+1e-9)
    spd=env_frames(np.concatenate([[0],np.linalg.norm(np.diff(nib,axis=0),axis=1)]))[int(end_groove):int(end_groove)+m_]
    place(gbus,seg*tone_env[int(end_groove):int(end_groove)+m_]*np.clip(0.35+spd/40.0,0,1.6),end_groove,1.0)   # off the groove: the same surface noise, its upper band only, level following the nib's speed over bare paper
# handmade tone from the line score: 220 Hz + partials, amplitude follows the width under the nib, level from the instrument
wenv=env_frames(np.where(np.arange(NF)>=fs,width/90.0,0)); f1=220.0
tn=sum(a*np.sin(2*np.pi*f1*h*t+ph) for h,a,ph in [(1,1,0),(2,0.5,1),(3,0.33,2),(4.02,0.2,0.5),(5,0.12,1.3)])
tn*=(1+0.15*np.sin(2*np.pi*t/(P/FPS)))*wenv*tone_env*0.035
# tick (handmade): a short damped click when the kink passes; knocks (handmade): damped wood-like thud, level from the measured blow speed
def click(dur,f_hz,dec,noise,seed):
    m=int(dur*SR); tt=np.arange(m)/SR; r=np.random.default_rng(seed)
    return (np.sin(2*np.pi*f_hz*tt)*(1-noise)+r.normal(0,1,m)*noise)*np.exp(-tt/dec)
ev_bus=np.zeros(n)
for i,tk in enumerate(ticks): place(ev_bus,click(0.05,2400,0.008,0.5,i),tk*spf,0.30*max(0.25,tone[tk]))
place(ev_bus,click(0.25,180,0.05,0.15,50)+0.6*click(0.25,1900,0.012,0.6,51),T_soft*spf,0.42)   # branch A: the soft blow has its own knock, about half the hard one
for a_,n_,g_ in HOP: place(ev_bus,click(0.08,900,0.012,0.4,70+n_),(a_+n_)*spf,0.16*math.sqrt(g_))   # the needle coming back down on the line
place(ev_bus,click(0.45,150,0.09,0.15,60)+0.8*click(0.45,1700,0.02,0.6,61),T_hard*spf,0.85)
mix=bed+gbus+tn+ev_bus; pk=np.abs(mix).max(); mix*=min(1.0,0.97/pk)
w=wave.open(BR+'/stuck_mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',FR+'/%04d.png','-i',BR+'/stuck_mix.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','27','-preset','slow','-c:a','aac','-b:a','96k','-shortest',BR+'/stuck_clip.mp4'],check=True)
# ---------------- measurements from the rendered track ----------------
subprocess.run(['ffmpeg','-v','error','-y','-i',BR+'/stuck_clip.mp4','-ac','1','-ar','48000',BR+'/stuck_dec.wav'],check=True)
dec=rd(BR+'/stuck_dec.wav')
hpf=np.diff(dec,prepend=0); hop=200; e=np.array([np.sqrt((hpf[i:i+400]**2).mean()) for i in range(0,len(hpf)-400,hop)])
def onset(fr_):
    c=int(fr_*spf/hop); a=max(1,c-int(6*spf/hop)); b=c+int(6*spf/hop); rise=e[a:b]-np.array([e[max(0,j-10):j].mean() for j in range(a,b)])
    j=a+int(np.argmax(rise>0.5*rise.max())); return j*hop/spf
on={k:round(float(onset(v)),2) for k,v in dict(entry=T_enter,soft=T_soft,hard=T_hard).items()}
gest=dict(entry=T_enter,soft=T_soft,hard=T_hard)   # frame where the hand is first large / hammer contact pose
sync={k:dict(gesture_frame=gest[k],audio_onset_frame=on[k],offset_frames=round(on[k]-gest[k],2)) for k in gest}
win=int(0.5*SR); mn=min(20*np.log10(np.sqrt((dec[i:i+win]**2).mean())+1e-9) for i in range(0,len(dec)-win,win//4))
def lapnum(k):
    a,b=tick(k),tick(k+1); seg=dec[int(a*spf):int(b*spf)]
    return dict(lap='tick %d to %d'%(k,k+1),frames=[a,b],lamp_mean=round(float(lamp[a:b].mean()),3),tone_level_mean=round(float(tone[a:b].mean()),3),
                ink_added_px=round(float(ink_lap.get(k,0)),2),rendered_audio_dBFS=round(float(20*np.log10(np.sqrt((seg**2).mean())+1e-9)),1),
                frame_mean_luma=round(float(np.mean([cv2.imread(f'{FR}/{g:04d}.png',0).mean() for g in range(a,b,4)])),1))
laps=[lapnum(k) for k in range(1,6)]
# ---------------- registers and state ----------------
reg=[]
for s in shots:
    r=dict(shot=s['id'],kind=s['kind'],screen_frames_cell=[s['f0'],s['f1']-1],screen_frames_film=[F0+s['f0'],F0+s['f1']-1],screen_time_s=[round(s['f0']/24,3),round(s['f1']/24,3)],
           represented_phase_rev=[s['rev'][0],round(s['f1']/P,3)],cut_in_boundary_exact_frame=round(s['rev'][0]*P,2),cut_in_error_frames=round(s['f0']-s['rev'][0]*P,2))
    if s['id']=='S0': r['source']=dict(clip='11bb2e14',source_frames=[src0[0],src0[-1]],source_time_s=[round(438.071+src0[0]/29.97,2),round(438.071+src0[-1]/29.97,2)],note='one measured revolution shown at source speed')
    else: r['source']=dict(clip=None,note='handmade sheet; represented time = turntable phase; needle arm from 71e98a2b loop frames (f mod 40); hammer from b3ef2f32 source frames per build pose table')
    reg.append(r)
reg_out=dict(clock=clock,period_film_frames=P,tick_phase_rev=TPH,shots=reg,
    period_status='UNCONFIRMED. Every boundary in this register is k times one measured period (47.12 film frames) whose autocorrelation peak is weak (0.20) on a 1.5-revolution window. Second shot (clip frames 446-511) peaks at 29.62 source frames; read as a half turn that is 59.24, 0.7 percent from 58.84; read as a full turn it would be 121 rpm, which no record speed matches. Neither 33 1/3 (53.9 source frames) nor 45 (40.0) nor 78 (23.1) is where the peak is. If the true period is a multiple or fraction of this one, the cuts are on multiples or fractions of a turn, not on turns.',
    gaps=[dict(what='cell end',frame=NF,exact_boundary=round(7*P,2),error_frames=round(NF-7*P,2),note='the cell end is fixed by plan.json at film frame 599/600; it is 6.2 frames after revolution boundary 7. Left visible, not hidden.'),
          dict(what='source time of sheet shots',note='the sheet shots have no source time; only represented phase'),
          dict(what='revolutions not covered by real footage',note='revs 1-7 are represented by the handmade sheet; only rev 0-1 is real record footage')],
    max_cut_error_frames=max(abs(r['cut_in_error_frames']) for r in reg))
json.dump(reg_out,open(OUT+'/register.json','w'),indent=1)
json.dump(dict(mapping='S015 adaptive; see cells/stuck/build/render.py run_instrument',drift_cap='h<=1.0 so lamp>=0.60',changes=alog,per_frame=[o for o in ada if o],control=control,
               laps=laps,recovery=dict(escape_frame=f_esc,lamp_next_12=rec12,frames_to_0p9=next((i for i,v in enumerate(rec12) if v>=0.9),None))),open(OUT+'/instrument.json','w'),indent=0)
json.dump(dict(owner='cell stuck (S015)',range=[0.60,1.0],film_frames=[F0,F0+NF-1],lamp=[round(float(v),4) for v in lamp],
               mapping=dict(fn='run_instrument in cells/stuck/build/render.py',rate_per_frame=0.30/P,threshold='0.10+0.55*h',recover='h*=0.72 per novel frame',cap=1.0,outputs='lamp=0.60+0.40*(1-h); tone=max(0.12,1-h); ink=max(0,(1-h-0.35)/0.65)')),open(OUT+'/lamp.json','w'),indent=0)
cap=dict(theta_c_deg=round(theta_c,2),rule='angle between nib heading and old track below theta_c: capture (follows old track); at or above: cross',
    derived_from=dict(model='needle in groove: lateral spring OM=%.2f rad/frame, damping ratio %.2f, wall half-width %.0f sheet px, groove speed %.2f px/frame (frozen from r0; the real ring gives %.2f)'%(OM,ZE,WALL,VT,VT_REAL),
      J_c_px_per_frame=round(J_c,2),soft=dict(hammer_head_speed_src_px_per_frame=round(v_soft,2),J=round(J_soft,2),theta_deg=round(th_soft,2),peak_excursion_px=round(float(max(np.abs(esc_soft[2]))),1),outcome=capture_rule(th_soft)),
      hard=dict(hammer_head_speed_src_px_per_frame=round(v_hard,2),J=round(J_hard,2),theta_deg=round(th_hard,2),outcome=capture_rule(th_hard),escape_frame_cell=f_esc,exit_heading_vs_refused_track_deg=round(exit_vs_first,2) if f_esc else None),
      gain_note='one gain maps hammer-head speed to needle speed; it is set so the soft blow is 0.6 of J_c. The hard blow is then decided by the measured speed ratio %.2f (it would have failed below 1.67).'%(v_hard/v_soft)),
    frozen=True,evidence='structurally verified (computed); blow speeds measured from mattes')
json.dump(cap,open(OUT+'/capture.json','w'),indent=1)
L=NF-1
json.dump(dict(cell='stuck',film_frame=F0+L,nib=dict(id='needle',x=round(float(nib[L][0]),1),y=round(float(nib[L][1]),1),heading_deg=round(math.degrees(math.atan2(-head[L][1],head[L][0])),2),speed_px_per_frame=round(float(np.linalg.norm(nib[L]-nib[L-1])),2),width=round(float(width[L]),1)),
    lamp=round(float(lamp[L]),4),ink=dict(file='cells/stuck/line_stuck.json',samples=len(lines),note='needle samples in the schema of state/line.json, drawn over cell 1 ink read from that file; to be appended by the editor (this maker does not write to line.json)'),
    X=[float(Xp[0]),float(Xp[1])],ring=ring_src,ring_centre=[float(C[0]),float(C[1])],ring_radius=R0,escape=dict(film_frame=F0+f_esc if f_esc else None,point=[round(float(esc['pos'][0]),1),round(float(esc['pos'][1]),1)] if f_esc else None),
    tone_hz=220.0,revolution_period_frames=P),open(OUT+'/handover_stuck.json','w'),indent=1)
json.dump(lines,open(OUT+'/line_stuck.json','w'))
json.dump(dict(sync=sync,hold_frames=dict(first=[hold1[0],hold1[1]],first_len=hold1[1]-hold1[0]+1,second=[hold2[0],hold2[1]],second_len=hold2[1]-hold2[0]+1),
    hammer_matte_width_px=dict(min=min(m['width_px'] for m in mattew if m['width_px']),median=float(np.median([m['width_px'] for m in mattew])),max=max(m['width_px'] for m in mattew),frames_visible=len(mattew),distinct_source_mattes=len(set(pose.values()))),
    quietest_half_second_dBFS=round(float(mn),1),interior=dict(max_photo_px_inside_ring=max(i['photo_px_inside'] for i in interior),by_shot={k:max(i['photo_px_inside'] for i in interior if i['shot']==k) for k in ('S1','S2','S3')},frames_checked=len(interior),hammer_frames_moved_by_guard=int(sum(1 for g in guard if g>0)),max_guard_shift_px=int(max(guard))),arm_width_px={k:float(np.median([a['width_px'] for a in armw if a['shot']==k])) for k in ('S1','S2','S3')},blows=dict(soft=dict(mattes=[281,282,283],contact_matte=283,shown='on twos',v=round(v_soft,2)),hard=dict(mattes=list(range(291,299)),contact_matte=298,shown='on ones',v=round(v_hard,2))),exit_vs_first_deg=round(exit_vs_first,2),ticks=ticks,T=dict(enter=T_enter,soft=T_soft,hard=T_hard,escape=f_esc)),open(OUT+'/b47.json','w'),indent=1)
print(json.dumps(dict(P=P,cuts=[(r['shot'],r['screen_frames_cell'],r['cut_in_error_frames']) for r in reg],theta=(th_soft,theta_c,th_hard),v=(v_soft,v_hard),f_esc=f_esc,sync=sync,laps=laps,control=control,rec12=rec12,quiet=mn,
   hold=(hold1,hold2),nib_end=nib[L].tolist(),matte=min(m['width_px'] for m in mattew if m['width_px']),interior=max(i['photo_px_inside'] for i in interior),PJ=math.degrees(PJ),R0=R0,C=C.tolist(),exit=exit_vs_first),indent=0,default=str))
