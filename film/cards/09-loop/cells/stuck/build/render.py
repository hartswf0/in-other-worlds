#!/usr/bin/env python3
"""Cell 2 'stuck' (film frames 264-599). Runs S128 register, S015 instrument (+fixed control), B47 hammer timing,
needle dynamics / capture angle, picture, sound, state files and measurements. Rerun: python3 build/render.py"""
import cv2,numpy as np,json,os,subprocess,wave,math,sys
ROOT='/home/user/in-other-worlds/film/cards/09-loop'; CELL=ROOT+'/cells/stuck'; SRC=ROOT+'/sources/stuck'; STATE=ROOT+'/state'
FR=SRC+'/frames-stuck'; os.makedirs(FR,exist_ok=True); os.makedirs(STATE,exist_ok=True)
FPS=24; NF=336; F0=264; W=960; SR=48000
PAPER=np.array([231,242,250],np.float32); INK=np.array([24,29,30],np.float32)   # BGR
clock=json.load(open(CELL+'/clock.json')); P=clock['period_film_frames_24fps']
bnd=lambda k:int(round(k*P))
TPH=0.08                                   # X passes under the needle 0.08 rev after each clock boundary
tick=lambda k:int(round((k+TPH)*P))
# ---------------- S128 register ----------------
shots=[dict(id='S0',kind='real record, full frame (1958)',rev=(0,1)),
       dict(id='S1',kind='whole ring turning under needle, wide',rev=(1,4),scale=0.62,N=(767,480),arm=3.3,ham=None),
       dict(id='S2',kind='needle medium, hand enters and holds',rev=(4,5),scale=1.1,N=(600,560),arm=4.6,ham=2.8),
       dict(id='S3',kind='needle close, two blows, escape',rev=(5,None),scale=1.5,N=(600,560),arm=6.0,ham=3.64)]
for s in shots:
    s['f0']=bnd(s['rev'][0]); s['f1']=bnd(s['rev'][1]) if s['rev'][1] is not None else NF
def shot_of(f): return [s for s in shots if s['f0']<=f<s['f1']][0]
T_enter,T_soft,T_hard=tick(4),tick(5),tick(6)
ticks=[tick(k) for k in range(1,7)]
# ---------------- sheet + ring (cell 1's ring if state exists, else provisional) ----------------
XJ=STATE+'/x.json'; ring_src='provisional ring from ref/geometry.json (state/x.json absent at build time)'
Xp=np.array([1436.,1141.]); R0=463.
if os.path.exists(XJ):
    try:
        xj=json.load(open(XJ)); Xp=np.array([float(xj.get('x',xj.get('X',[0,0])[0] if isinstance(xj.get('X'),list) else 1436)),float(xj.get('y',1141))]); ring_src='X read from state/x.json; ring radius from ref/geometry.json'
    except Exception as e: ring_src+=' (x.json unreadable: %s)'%e
C=Xp-np.array([R0,0.])
def ring_r(phi):   # slight ellipse + the kink where the pencil dragged the line shut (at phi=0, i.e. X)
    return R0*(1-0.035*(1-np.cos(2*phi))/2)+16*np.exp(-((np.angle(np.exp(1j*phi))+0.07)/0.05)**2)
def ring_pt(phi): r=ring_r(phi); return C+np.array([r*np.cos(phi),-r*np.sin(phi)])   # phi increases anticlockwise on screen: at X heading is up
def ring_w(phi): return 58+26*np.cos(phi-np.pi)+10*np.cos(2*phi+1.0)                   # heavy far left, thinner along top/right
SH=2880
D=np.zeros((SH,SH),np.float32)            # ink coverage 0..1 in sheet coordinates
def stamp(p0,p1,w):
    cv2.line(D,(int(round(p0[0]*4)),int(round(p0[1]*4))),(int(round(p1[0]*4)),int(round(p1[1]*4))),1.0,max(1,int(round(w))),cv2.LINE_AA,2)
ph=np.linspace(0,2*np.pi,721)
for a,b in zip(ph[:-1],ph[1:]): stamp(ring_pt(a),ring_pt(b),ring_w(a))
rng=np.random.default_rng(9)
grain=cv2.GaussianBlur(rng.normal(0,1,(SH//2,SH//2)).astype(np.float32),(0,0),1.2); grain=cv2.resize(grain,(SH,SH))*5.0  # handmade paper tooth, +-3 levels
# ---------------- B47: hammer poses (source frame per film frame) and measured blow speeds ----------------
trk={t['src']:t for t in json.load(open(CELL+'/layers/hammer/track.json')) if t.get('area',0)>0}
pose={}
for i,sidx in enumerate([264,265,266,267,268,269,270]): pose[T_enter-2+i]=sidx           # arrival: big on the tick
f=T_enter+5
for sidx in [271,272,273,274,275,276,277,278,279]:
    pose[f]=sidx; pose[f+1]=sidx; f+=2                                                    # slow raise on twos
hold1=(f,T_soft-5)
for g in range(f,T_soft-4): pose[g]=279                                                   # expressive hold, raised
for i,sidx in enumerate([281,282,283,284,285]): pose[T_soft-4+i]=sidx                     # soft blow, contact pose 285 on the tick
pose[T_soft+1]=286; pose[T_soft+2]=286
f=T_soft+3
for sidx in [287,288,289,290]: pose[f]=sidx; pose[f+1]=sidx; f+=2                         # wind-up higher
hold2=(f,T_hard-4)
for g in range(f,T_hard-3): pose[g]=290                                                   # second hold, high
for i,sidx in enumerate([289,288,287,286]): pose[T_hard-3+i]=sidx                         # hard blow = the real raise run backwards
pose[T_hard+1]=286; pose[T_hard+2]=285
for i,sidx in enumerate([286,287,288,289,290,291,292,293,294,295]): pose[T_hard+3+i]=sidx # lifts away and leaves
def hp(sidx): return np.array([trk[sidx]['head_x'],trk[sidx]['head_y']])
v_soft=float(np.linalg.norm(hp(285)-hp(281))/4); v_hard=float(np.linalg.norm(hp(286)-hp(289))/3)   # source px per shown frame
STRIKE=hp(285)                                                                             # source point that lands on the pickup head
# ---------------- needle in the groove: lateral dynamics, capture rule ----------------
VT=2*np.pi*R0/P                         # nib speed along the groove, sheet px / frame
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
# per-frame nib state
ylat=np.zeros(NF); yv=0.; yy=0.; escaped=False; f_esc=None
nib=np.zeros((NF,2)); head=np.zeros((NF,2)); anchor=np.zeros((NF,2)); width=np.zeros(NF); on_ring=np.ones(NF,bool); phi_f=np.zeros(NF)
knock=np.zeros(NF); tickf=np.zeros(NF)
for t in ticks: tickf[t]=1
knock[T_soft]=J_soft/J_hard; knock[T_hard]=1.0
fs=shots[1]['f0']
for f in range(fs,NF):
    if not escaped:
        if f in ticks: yv+=J_tick*(1 if f not in (T_soft,T_hard) else 0)
        if f==T_soft: yv+=J_soft
        if f==T_hard: yv+=J_hard
        for s in range(SUB):
            a=-OM*OM*yy-2*ZE*OM*yv; yv+=a/SUB; yy+=yv/SUB
            if abs(yy)>=WALL and hard_escapes and f>=T_hard: escaped=True; f_esc=f; break
        phi=2*np.pi*((f-fs)/P-TPH)      # phi=0 (X) under the needle on each tick
        phi_f[f]=phi; g=ring_pt(phi); d=np.array([-np.sin(phi),-np.cos(phi)])   # camera/turntable heading from the smooth circle, so the kink passes as a bump and does not swing the view
        nrm=(g-C)/np.linalg.norm(g-C)
        anchor[f]=g; head[f]=d; nib[f]=g+nrm*yy; ylat[f]=yy; width[f]=ring_w(phi)
        if escaped:
            th=math.atan2(yv,VT); hd=d*math.cos(th)+nrm*math.sin(th); hd/=np.linalg.norm(hd)
            esc=dict(f=f,pos=nib[f].copy(),hd=hd,theta_exit=math.degrees(th),y=yy,d=d.copy(),nrm=nrm.copy()); dist=0.
    else:
        t=f-esc['f']; sp=VT*math.exp(-t/5.0)+5.5; dist+=sp
        nib[f]=esc['pos']+esc['hd']*dist; on_ring[f]=False; ylat[f]=esc['y']
        k=1-math.exp(-t/6.0); hdv=esc['d']*(1-k)+esc['hd']*k; head[f]=hdv/np.linalg.norm(hdv)
        anchor[f]=nib[f]-esc['nrm']*esc['y']*math.exp(-t/6.0)
        width[f]=float(np.clip(96-1.25*sp,22,92))        # nib model: heavy where slow, hairline where quick
# ---------------- groove sound input (foraged) ----------------
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return x
bb=rd(SRC+'/bb.wav'); b3=rd(SRC+'/b3.wav')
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
        o=dict(f=f,novelty=round(nov,3),threshold=round(thr,3),h=round(h,4),lamp=round(0.45+0.55*g,4),tone=round(max(0.12,g),4),ink=round(max(0.,(g-0.35)/0.65),4))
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
rec12=[o['lamp'] for o in ada[f_esc:f_esc+13]] if f_esc else []
# ---------------- picture ----------------
def load_rgba(p): return cv2.imread(p,cv2.IMREAD_UNCHANGED)
ham={i:load_rgba(f'{CELL}/layers/hammer/{i:04d}.png') for i in set(pose.values())}
arm=[load_rgba(f'{CELL}/layers/arm/{i:04d}.png') for i in range(1,41)]
def over(dst,rgba,M):
    wr=cv2.warpAffine(rgba,M,(W,W),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)).astype(np.float32)
    a=np.clip(wr[:,:,3:4]/255.,0,1); a=np.clip((a-0.35)/0.3,0,1)        # hard paper edge, not a soft blend
    dst[:]=dst*(1-a)+wr[:,:,:3]*a; return a[:,:,0]
lines=[]; ink_lap={}; mattew=[]; cumdep=0.
src0=[515+int(round(i*29.97/24)) for i in range(shots[0]['f1'])]
for f in range(NF):
    s=shot_of(f)
    if s['id']=='S0':
        im=cv2.imread(f'{SRC}/bb/{src0[f]:04d}.png')[:,40:280]; fr=cv2.resize(im,(W,W),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    else:
        # ink laid this frame (only where the nib is in contact)
        if f>fs:
            if on_ring[f]:
                add=14.0*inkg[f]/P; cumdep+=add                           # width the nib adds this frame (sheet px), from the instrument
                stamp(anchor[f-1],anchor[f],width[f]+cumdep); given=add
            else:
                stamp(nib[f-1],nib[f],width[f]); given=width[f]
            lap=int((f-fs)/P-TPH+1); ink_lap[lap]=ink_lap.get(lap,0)+ (given if on_ring[f] else 0)
            lines.append(dict(i=len(lines),cell='stuck',frame=F0+f,x=round(float(nib[f][0]),1),y=round(float(nib[f][1]),1),width=round(float(width[f]+(cumdep if on_ring[f] else 0)),2),
                              heading=round(math.degrees(math.atan2(-head[f][1],head[f][0])),2),nib_id='needle',contact=True,ink_given=round(float(given),3),on_old_track=bool(on_ring[f])))
        sc=s['scale']; N=np.array(s['N'],float); hd=head[f]
        # rotate so that the heading points up the screen; nib anchor fixed at N
        c,sn=-hd[1],hd[0]            # R maps hd -> (0,-1)
        Rm=np.array([[c,sn],[-sn,c]])*sc
        assert abs((Rm@hd)[0])<1e-6*sc+1e-6 and (Rm@hd)[1]<0
        M=np.hstack([Rm,(N-Rm@anchor[f]).reshape(2,1)])
        cov=cv2.warpAffine(D,M,(W,W),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR,borderValue=0)
        gr=cv2.warpAffine(grain,M,(W,W),flags=cv2.INTER_LINEAR,borderValue=0)
        cov=np.clip(cov,0,1)[:,:,None]
        fr=(PAPER+gr[:,:,None])*(1-cov)+INK*cov
        # pickup arm: tip on the nib, arm reaching in from the right, outside the ring
        tip=N+Rm@(nib[f]-anchor[f]); k=s['arm']
        bounce=-abs(ylat[f])*0.25*sc if on_ring[f] else 0
        rot=math.radians(-0.25*ylat[f]) if on_ring[f] else 0
        ca,sa=math.cos(rot)*k,math.sin(rot)*k; A=np.array([[ca,-sa],[sa,ca]])
        Ma=np.hstack([A,(tip+np.array([0,bounce])-A@np.array([11.,40.])).reshape(2,1)])
        over(fr,arm[f%40],Ma)
        # hammer hand
        if s['ham'] and f in pose:
            kh=s['ham']; target=tip+np.array([30.,-8.*k])            # top of the pickup head
            tgt_rest=N+np.array([30.,-8.*k])
            Mh=np.array([[kh,0,tgt_rest[0]-kh*STRIKE[0]],[0,kh,tgt_rest[1]-kh*STRIKE[1]]])
            a=over(fr,ham[pose[f]],Mh); xs=np.nonzero(a.max(0)>0.5)[0]
            mattew.append(dict(f=f,src=pose[f],width_px=int(xs.max()-xs.min()+1) if len(xs) else 0))
        fr=fr*lamp[f]
    cv2.imwrite(f'{FR}/{f:04d}.png',np.clip(fr,0,255).astype(np.uint8))
# ---------------- sound ----------------
n=int(NF*spf); t=np.arange(n)/SR
def place(buf,x,at,gain=1.0):
    a=int(at); b=min(len(buf),a+len(x)); 
    if b>a: buf[a:b]+=x[:b-a]*gain
def env_frames(v): return np.interp(np.arange(n)/spf,np.arange(NF)+0.5,v)
bed=b3[int(2.0*SR):int(2.0*SR)+n].copy(); bed*=0.05/ (np.sqrt((bed**2).mean())+1e-9)        # foraged bed, continuous, about -26 dBFS RMS
tone_env=env_frames(tone)
gbus=np.zeros(n)
place(gbus,bb[g0:g0+shots[0]['f1']*int(spf)],0,1.0)                                      # the record shot plays its own track in source time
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
    m_=n-int(end_groove); seg=bb[int(2.0*SR):int(2.0*SR)+m_].copy(); seg*=0.10/(np.sqrt((seg**2).mean())+1e-9)
    place(gbus,seg*tone_env[int(end_groove):int(end_groove)+m_],end_groove,1.0)   # off the groove: a different, non-repeating stretch of the same record's track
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
place(ev_bus,click(0.25,180,0.05,0.15,50)+0.6*click(0.25,1900,0.012,0.6,51),T_soft*spf,0.22)
place(ev_bus,click(0.45,150,0.09,0.15,60)+0.8*click(0.45,1700,0.02,0.6,61),T_hard*spf,0.85)
mix=bed+gbus+tn+ev_bus; pk=np.abs(mix).max(); mix*=min(1.0,0.97/pk)
w=wave.open(SRC+'/stuck_mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',FR+'/%04d.png','-i',SRC+'/stuck_mix.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','slow','-c:a','aac','-b:a','128k','-shortest',CELL+'/clip.mp4'],check=True)
# ---------------- measurements from the rendered track ----------------
subprocess.run(['ffmpeg','-v','error','-y','-i',CELL+'/clip.mp4','-ac','1','-ar','48000',SRC+'/stuck_dec.wav'],check=True)
dec=rd(SRC+'/stuck_dec.wav')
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
    gaps=[dict(what='cell end',frame=NF,exact_boundary=round(7*P,2),error_frames=round(NF-7*P,2),note='the cell end is fixed by plan.json at film frame 599/600; it is 6.2 frames after revolution boundary 7. Left visible, not hidden.'),
          dict(what='source time of sheet shots',note='the sheet shots have no source time; only represented phase'),
          dict(what='revolutions not covered by real footage',note='revs 1-7 are represented by the handmade sheet; only rev 0-1 is real record footage')],
    max_cut_error_frames=max(abs(r['cut_in_error_frames']) for r in reg))
json.dump(reg_out,open(CELL+'/register.json','w'),indent=1)
json.dump(dict(mapping='S015 adaptive; see cells/stuck/build/render.py run_instrument',drift_cap='h<=1.0 so lamp>=0.45',changes=alog,per_frame=[o for o in ada if o],control=control,
               laps=laps,recovery=dict(escape_frame=f_esc,lamp_next_12=rec12,frames_to_0p9=next((i for i,v in enumerate(rec12) if v>=0.9),None))),open(CELL+'/instrument.json','w'),indent=0)
json.dump(dict(owner='cell stuck (S015)',range=[0.45,1.0],film_frames=[F0,F0+NF-1],lamp=[round(float(v),4) for v in lamp],
               mapping=dict(fn='run_instrument in cells/stuck/build/render.py',rate_per_frame=0.30/P,threshold='0.10+0.55*h',recover='h*=0.72 per novel frame',cap=1.0,outputs='lamp=0.45+0.55*(1-h); tone=max(0.12,1-h); ink=max(0,(1-h-0.35)/0.65)')),open(STATE+'/lamp.json','w'),indent=0)
cap=dict(theta_c_deg=round(theta_c,2),rule='angle between nib heading and old track below theta_c: capture (follows old track); at or above: cross',
    derived_from=dict(model='needle in groove: lateral spring OM=%.2f rad/frame, damping ratio %.2f, wall half-width %.0f sheet px, groove speed %.2f px/frame (2*pi*R/P)'%(OM,ZE,WALL,VT),
      J_c_px_per_frame=round(J_c,2),soft=dict(hammer_head_speed_src_px_per_frame=round(v_soft,2),J=round(J_soft,2),theta_deg=round(th_soft,2),peak_excursion_px=round(float(max(np.abs(esc_soft[2]))),1),outcome=capture_rule(th_soft)),
      hard=dict(hammer_head_speed_src_px_per_frame=round(v_hard,2),J=round(J_hard,2),theta_deg=round(th_hard,2),outcome=capture_rule(th_hard),escape_frame_cell=f_esc,exit_angle_deg=round(esc['theta_exit'],2) if f_esc else None),
      gain_note='one gain maps hammer-head speed to needle speed; it is set so the soft blow is 0.6 of J_c. The hard blow is then decided by the measured speed ratio %.2f (it would have failed below 1.67).'%(v_hard/v_soft)),
    frozen=True,evidence='structurally verified (computed); blow speeds measured from mattes')
json.dump(cap,open(STATE+'/capture.json','w'),indent=1)
L=NF-1
json.dump(dict(cell='stuck',film_frame=F0+L,nib=dict(id='needle',x=round(float(nib[L][0]),1),y=round(float(nib[L][1]),1),heading_deg=round(math.degrees(math.atan2(-head[L][1],head[L][0])),2),speed_px_per_frame=round(float(np.linalg.norm(nib[L]-nib[L-1])),2),width=round(float(width[L]),1)),
    lamp=round(float(lamp[L]),4),ink=dict(file='cells/stuck/line_stuck.json',samples=len(lines),note='state/line.json was absent at build time; these samples use its schema and are to be appended by the editor after cell 1'),
    X=[float(Xp[0]),float(Xp[1])],ring=ring_src,ring_centre=[float(C[0]),float(C[1])],ring_radius=R0,escape=dict(film_frame=F0+f_esc if f_esc else None,point=[round(float(esc['pos'][0]),1),round(float(esc['pos'][1]),1)] if f_esc else None),
    tone_hz=220.0,revolution_period_frames=P),open(STATE+'/handover_stuck.json','w'),indent=1)
json.dump(lines,open(CELL+'/line_stuck.json','w'))
json.dump(dict(sync=sync,hold_frames=dict(first=[hold1[0],hold1[1]],first_len=hold1[1]-hold1[0]+1,second=[hold2[0],hold2[1]],second_len=hold2[1]-hold2[0]+1),
    hammer_matte_width_px=dict(min=min(m['width_px'] for m in mattew if m['width_px']),median=float(np.median([m['width_px'] for m in mattew])),max=max(m['width_px'] for m in mattew),frames_visible=len(mattew),distinct_source_mattes=len(set(pose.values()))),
    quietest_half_second_dBFS=round(float(mn),1),ticks=ticks,T=dict(enter=T_enter,soft=T_soft,hard=T_hard,escape=f_esc)),open(CELL+'/b47.json','w'),indent=1)
print(json.dumps(dict(P=P,cuts=[(r['shot'],r['screen_frames_cell'],r['cut_in_error_frames']) for r in reg],theta=(th_soft,theta_c,th_hard),v=(v_soft,v_hard),f_esc=f_esc,sync=sync,laps=laps,control=control,rec12=rec12,quiet=mn,
   hold=(hold1,hold2),nib_end=nib[L].tolist(),matte=min(m['width_px'] for m in mattew if m['width_px'])),indent=0,default=str))
