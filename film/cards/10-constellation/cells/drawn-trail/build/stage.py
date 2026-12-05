"""Stage and trail engine for cell drawn-trail (card 10). World units = pixels of ref/card.png.
One engine, two traversals (S095), one recorded trail with revisions and a branch (S118)."""
import numpy as np, json, os, hashlib, math
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
CX,CY,R=179.7,143.6,79.2
PAPER=(251,244,232); INK=(30,30,24)
START=170.0                      # W2, the marker's own place: the stroke starts here
WORLDS={'W1':49.0,'W2':170.0,'W3':221.0,'W4':320.0}
PIECE_OF={'W1':'men_row','W4':'cop_halt','W3':'child_door'}
BAND_DEG=300.0                   # AUTHORED: rest length of the band, as degrees of the card ring (5/6 of it)
NF=288; DRAW_END=156             # frames; drawing occupies frames 0..155
LEAD=12.0                        # a piece lies LEAD degrees short of its place and is carried there by the tip
PULL_RATE=0.4                    # deg/frame the hand tries to advance once the band has run out
SLIP_STRAIN=0.115                # AUTHORED: the fist loses the end when the mean strain of the free tail exceeds this
RET_AFTER,RET_LEN,LIFT_LEN=13,18,8   # second try: RET_AFTER frames after the first slip the hand returns (RET_LEN), takes the hanging end, lifts it to the ring (LIFT_LEN), pulls
S_H=44.0/96.0                    # card px per source px of the hand cut-out
PHI0=218.0                       # ring angle at which the footage arm, unrotated, points radially inward
G=np.array([0.0,0.075]); KB=0.13; KS=0.8; DAMP=0.93; VMAX=3.0   # VMAX: speed limit of the free tail, card px/frame (repair r1: removes the one-frame whip after a slip)
#         # AUTHORED: gravity on the free tail, card px / frame^2 (down the board)

def sgn(direction): return 1.0 if direction=='acw' else -1.0
def pt(phi):
    a=np.radians(phi); return np.array([CX+R*np.cos(a),CY-R*np.sin(a)])
def phi_of(theta,direction): return START+sgn(direction)*theta
def Rm(a):
    a=math.radians(a); return np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
def order(direction):
    """the same four tokens, traversed from W2: (world, travelled degrees at which the tip reaches its place)"""
    out=[]
    for w,ph in WORLDS.items():
        if w=='W2': continue
        th=((ph-START)*sgn(direction))%360.0; out.append((w,th))
    return sorted(out,key=lambda x:x[1])
def draw_theta(direction):
    """travelled angle per drawing frame: slower while a piece is being carried (authored easing, logged in the trail)"""
    ws=order(direction); th=np.linspace(0,BAND_DEG,6001)
    w=np.ones_like(th)
    for _,t in ws: w[(th>t-LEAD-2)&(th<t+3)]=0.45
    cost=np.concatenate([[0],np.cumsum((1/w)[:-1]*np.diff(th))]); cost/=cost[-1]
    f=np.arange(DRAW_END+1)/DRAW_END
    return np.interp(f,cost,th)       # index DRAW_END == BAND_DEG

class Tail:
    """the part of the band beyond the last world that holds it: a chain with stretch and bending, one end clamped, one free or held"""
    def __init__(s,direction,th_anchor):
        s.dir=direction; s.n=int(round((BAND_DEG-th_anchor)/3.0)); s.th=np.linspace(th_anchor,BAND_DEG,s.n+1)
        s.x=np.array([pt(phi_of(t,direction)) for t in s.th]); s.v=np.zeros_like(s.x)
        s.rest=np.linalg.norm(np.diff(s.x,axis=0),axis=1); s.rest2=np.linalg.norm(s.x[2:]-s.x[:-2],axis=1)
        s.x0=s.x.copy(); s.rot=[None]
        for i in range(1,s.n):
            a=s.x[i]-s.x[i-1]; b=s.x[i+1]-s.x[i]; ang=math.atan2(a[0]*b[1]-a[1]*b[0],a@b); s.rot.append(np.array([[math.cos(ang),-math.sin(ang)],[math.sin(ang),math.cos(ang)]]))
    def strain(s): return float((np.linalg.norm(np.diff(s.x,axis=0),axis=1)/s.rest).mean()-1.0)
    def step(s,pin=None,sub=4,it=6,ks=KS,kb=KB,damp=DAMP):
        for _ in range(sub):
            xp=s.x+s.v/sub+G/(sub*sub); xp[0]=s.x0[0]; xp[1]=s.x0[1]; xin=s.x
            for _ in range(it):
                if pin is not None: xp[-1]=pin
                d=xp[1:]-xp[:-1]; l=np.linalg.norm(d,axis=1); c=((l-s.rest)/l)[:,None]*d*0.5*ks
                xp[:-1]+=c; xp[1:]-=c
                for i in range(1,s.n):                      # hinge with the rest turn of the circle: bending stiffness
                    a=xp[i]-xp[i-1]; a/=np.linalg.norm(a); tgt=xp[i]+s.rot[i]@a*s.rest[i]
                    c=(tgt-xp[i+1])*kb; xp[i+1]+=c*0.5; xp[i]-=c*0.25; xp[i-1]-=c*0.25
                xp[0]=s.x0[0]; xp[1]=s.x0[1]
                if pin is not None: xp[-1]=pin
            if pin is None:                                 # free tail: no node moves faster than VMAX
                dd=xp-xin; l=np.linalg.norm(dd,axis=1); k=np.minimum(1.0,(VMAX/sub)/np.maximum(l,1e-9)); xp=xin+dd*k[:,None]
            s.v=(xp-s.x)*sub*damp; s.x=xp

def run(direction,track=None,NF=NF):
    """returns per-frame state. track: tip positions of the hand source frames (needed only for the withdrawals)."""
    ws=order(direction); thd=draw_theta(direction)
    anchor=max([t for _,t in ws if t<=BAND_DEG]); tail=None
    if track is None: track=json.load(open(os.path.join(CELL,'layers','hand','track.json')))
    tip=lambda p: np.array(track['frames'][str(p)]['tip'])
    st=[]; grip=True; slip=[]; thmax=0.0; P=None; beta=None; pbase=None; vout=None; wd=None; th_tip=0.0
    for f in range(NF):
        ev=None
        if f<DRAW_END:                                   # the hand lays the band, tip at its end
            th_tip=float(thd[f]); pose=6+int(f*35/DRAW_END); posef=6+f*35/DRAW_END
            P=pt(phi_of(th_tip,direction)); beta=-sgn(direction)*0+(-(phi_of(th_tip,direction)-PHI0)); end=P.copy(); mode='draw'
        else:
            if tail is None: tail=Tail(direction,anchor)
            RET0=slip[0]+RET_AFTER if slip else 10**9; GRAB=RET0+RET_LEN; LIFT_END=GRAB+LIFT_LEN
            if f<RET0:                                   # first try
                if grip:
                    th_tip=BAND_DEG+PULL_RATE*(f-DRAW_END+1); posef=41+(f-DRAW_END)*7/20.0; pose=min(47,int(posef))
                    P=pt(phi_of(th_tip,direction)); beta=-(phi_of(th_tip,direction)-PHI0); tail.step(pin=P); mode='strain'
                    if tail.strain()>SLIP_STRAIN: grip=False; slip.append(f); ev='slip'; wd=0; pbase=P.copy()
                else:
                    tail.step(); wd+=1; mode='withdraw'
                    if wd<=10: pose=47+wd; P=pbase+S_H*Rm(beta)@(tip(pose)-tip(47)); vout=S_H*Rm(beta)@(tip(57)-tip(55))/2
                    else: pose=57; P=P+vout
            else:                                        # second try
                if f<GRAB:
                    tail.step(); u=(f-RET0+1)/(GRAB-RET0); u=1-(1-u)**3
                    if f==RET0: pstart=P.copy()
                    P=pstart+(tail.x[-1]-pstart)*u; pose=6+(f-RET0)//3; mode='return'
                elif len(slip)<2:
                    if f==GRAB: ev='grab'; pg=tail.x[-1].copy()
                    if f<LIFT_END:
                        u=(f-GRAB+1)/(LIFT_END-GRAB); u=u*u*(3-2*u); P=pg+(pt(phi_of(BAND_DEG,direction))-pg)*u; th_tip=BAND_DEG; mode='lift'
                    else:
                        th_tip=BAND_DEG+PULL_RATE*(f-LIFT_END+1); P=pt(phi_of(th_tip,direction)); beta=-(phi_of(th_tip,direction)-PHI0); mode='strain'
                    pose=min(47,12+int((f-GRAB)*1.3)); tail.step(pin=P)
                    if tail.strain()>SLIP_STRAIN: slip.append(f); ev='slip'; wd=0; pbase=P.copy()
                else:
                    tail.step(); wd+=1; mode='withdraw'
                    if wd<=10: pose=47+wd; P=pbase+S_H*Rm(beta)@(tip(pose)-tip(47))
                    else: pose=57; P=P+vout
                posef=float(pose)
            end=tail.x[-1].copy()
        thmax=max(thmax,th_tip if mode in('draw','strain') else thmax)
        pieces={}
        for w,t in ws:
            if thmax<t-LEAD: pieces[w]=dict(state='apart',th=t-LEAD,u=0.0)
            elif thmax<t: pieces[w]=dict(state='carried',th=thmax,u=(thmax-(t-LEAD))/LEAD)
            else: pieces[w]=dict(state='placed',th=t,u=1.0)
        gripping = mode in('draw','strain','lift')
        st.append(dict(f=f,mode=mode,ev=ev,th_tip=th_tip,P=P.copy(),beta=float(beta),pose=int(pose),posef=float(posef),gripping=gripping,
                       end=end.copy(),tail=None if tail is None else tail.x.copy(),anchor=anchor,strain=0.0 if tail is None else tail.strain(),pieces=pieces))
    return st,dict(direction=direction,order=[w for w,_ in ws],reach=ws,anchor=anchor,slips=slip)

def stroke_points(s,direction,step=1.0):
    """centre line of the ink/band at one frame, start to end, world coords"""
    if s['tail'] is None:
        ths=np.append(np.arange(0,s['th_tip'],step),s['th_tip'])
        return np.array([pt(phi_of(t,direction)) for t in ths])
    ths=np.arange(0,s['anchor'],step)
    return np.vstack([np.array([pt(phi_of(t,direction)) for t in ths]),s['tail']])
def geom_hash(states,direction):
    h=hashlib.sha256()
    for s in states: h.update(np.round(stroke_points(s,direction),4).astype('<f8').tobytes())
    return h.hexdigest()
def piece_pose(pc,w,direction):
    """world centre and tangent angle (deg, y-down polar) of a piece"""
    u=pc['u']; uu=u*u*(3-2*u); phi=phi_of(pc['th'],direction); a=np.radians(phi)
    off=12.0*(1-uu); c=np.array([CX+(R+off)*np.cos(a),CY-(R+off)*np.sin(a)])
    return c,-22.0*(1-uu)*sgn(direction)      # r1: pieces are upright photographs; tilted while apart, squared up as the tip carries them home
if __name__=='__main__':
    for d in ('acw','cw'):
        st,info=run(d); print(info,geom_hash(st,d)[:16])
        print('  end radial dev last:',np.linalg.norm(st[-1]['end']-np.array([CX,CY]))-R,'max strain',max(s['strain'] for s in st))
        print('  end per frame (dist from rest end):',[round(float(np.linalg.norm(s['end']-pt(phi_of(BAND_DEG,d)))),1) for s in st[150:288:4]])
