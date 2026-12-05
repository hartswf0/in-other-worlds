#!/usr/bin/env python3
"""stage.py (cell held-ring, card 10): the band and its four operators. World units = pixels of ref/card.png, y down.
THE BAND: a chain of 145 nodes (144 segments of 2.5 deg; node 0 = the start at W2, node 144 = the end, which is joined to
node 0 when the last of the line has been laid). Rest shape: the card circle. Position-based dynamics, per frame:
  - stretch springs: every segment is projected toward its rest length (stiffness KS per iteration)
  - bending springs: overlapping 180-degree spans of the band (73 nodes, every 6th node) are each matched to their rest arc
    by a best-fit rigid motion and the nodes pulled toward it (stiffness KB per iteration); this resists any change of
    curvature at the scale of a span and leaves the ring free to translate, rotate and go oval
  - damping on node velocity, and a speed limit VMAX px per frame (paper friction), so a change takes frames, not one frame
  - grips: a gripped node is pulled toward its holder's hand with that holder's firmness; the pull the band exerts back
    on the hand (reaction) is logged.
Earlier attempts in this file (explicit force integration with second-difference bending) are recorded in proof.md: with
explicit steps the hoop could not be made stiff enough for a small holder's grip to carry load.
THE FOUR OPERATORS (S195) act on the band and on nothing else, and read only their own node of it:
  HAUL  (firemen): takes the line at frame TAKE; firmness 0.15; its hand target moves OUTWARD by OUT_PX during the heave
  MARK  (marker hand): lays the last LAY segments of the line one node at a time, joins end to start, then holds softly (0.01)
  PRESS (child): holds a point with firmness 0.8 while the palm is up (grip state read from the footage), nothing when it drops
  HALT  (policeman): pins a point absolutely (firmness 1), takes the reaction and does not yield
run() returns a per-frame log: node positions, grip states, reaction at each grip, roundness."""
import numpy as np, json, os, math
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
CX,CY,R=179.7,143.6,79.2; C0=np.array([CX,CY])
NSEG=144; DPHI=2.5; L0=2*R*math.sin(math.radians(DPHI/2))
SLOTS={'W1':96,'W2':0,'W3':20,'W4':60}            # node of each card position (170+2.5*i deg -> 50, 170, 220, 320; card: 49, 170, 221, 320)
DEFAULT_ORDER={'W1':'HAUL','W2':'MARK','W3':'PRESS','W4':'HALT'}
NF=384; SUB=2; IT=10
KS=0.9; KB=1.0; DAMP=0.90; VMAX=1.5; SPAN=73; STEP=6          # AUTHORED material constants
FIRM=dict(HAUL=0.15,MARK=0.01,PRESS=0.8,HALT=1.0)  # AUTHORED: how firmly each holder holds, per iteration
OUT_PX=30.0; REACH=16; TAKE=30; LAY=10                        # AUTHORED: heave distance; frame the firemen take hold; segments MARK still has to lay
SCHED=dict(lay=(96,150), out=(192,236,350,372), release=280, regrip=340)   # AUTHORED: when each body acts
def ramp(f,a,b): return float(np.clip((f-a)/(b-a),0,1))
def ease(u): return u*u*(3-2*u)
def pt(deg):
    a=math.radians(deg); return np.array([CX+R*math.cos(a),CY-R*math.sin(a)])
def node_home(i): return pt(170+DPHI*i)
def radial(i): h=node_home(i)-C0; return h/np.linalg.norm(h)
REST=np.array([node_home(i) for i in range(NSEG+1)])
def roundness(x,n=NSEG+1):
    """max radial deviation of the laid band from the card circle, or the closure gap between its two ends if larger, over r"""
    return float(max(np.abs(np.linalg.norm(x[:n]-C0,axis=1)-R).max(),np.linalg.norm(x[0]-x[n-1]))/R)
# spans for bending: open chain spans, plus wrap-around spans once joined (node 144 coincides with node 0)
_OPEN=[np.arange(s,s+SPAN) for s in range(0,NSEG+1-SPAN+1,STEP)]
_WRAP=[np.arange(s,s+SPAN)%NSEG for s in range(NSEG+1-SPAN+STEP-((NSEG+1-SPAN)%STEP or STEP)+0,NSEG,STEP)]
def _match(xp,idx):
    """pull nodes toward the best-fit rigid placement of each span's rest arc; idx: (k,SPAN) int array"""
    P=xp[idx]; Q=REST[idx%(NSEG+1)] if False else RESTW[idx]
    pc=P.mean(1,keepdims=True); qc=Q.mean(1,keepdims=True); p=P-pc; q=Q-qc
    a=np.arctan2((q[...,0]*p[...,1]-q[...,1]*p[...,0]).sum(1),(q[...,0]*p[...,0]+q[...,1]*p[...,1]).sum(1))
    c=np.cos(a)[:,None]; s=np.sin(a)[:,None]
    g=np.stack([c*q[...,0]-s*q[...,1],s*q[...,0]+c*q[...,1]],-1)+pc
    acc=np.zeros_like(xp); cnt=np.zeros(len(xp))
    np.add.at(acc,idx.ravel(),(g-P).reshape(-1,2)); np.add.at(cnt,idx.ravel(),1.0)
    m=cnt>0; xp[m]+=KB*acc[m]/cnt[m][:,None]
RESTW=REST.copy()

def run(order=None, present=('HAUL','MARK','PRESS','HALT'), press_holds=None, nf=NF, sched=SCHED, holds=None, out_px=None):
    """order: slot->operator (S269 circular orders). present: operators that exist at all (S195 ablation removes one).
    holds: dict operator->bool (S269): an operator with False lets go at sched['release'] and stays off.
    press_holds: per-frame bool list for PRESS read from the footage (palm up / down); default: off between release and regrip."""
    order=order or DEFAULT_ORDER; node={op:SLOTS[s] for s,op in order.items()}; out_px=OUT_PX if out_px is None else out_px
    x=REST.copy(); v=np.zeros_like(x); n=NSEG+1-LAY; joined=False; was_press=True; re_f=None; re_x=None
    openI=np.array(_OPEN); wrapI=np.array(_WRAP) if len(_WRAP) else None
    log=dict(x=[],grip=[],react=[],round=[],joined=[],target=[],n=[])
    ops=('HAUL','MARK','PRESS','HALT')
    for f in range(nf):
        tg={}; grip={}
        for op in present:
            i=node[op]; rel=(holds is not None) and (not holds.get(op,True)) and f>=sched['release']
            if op=='HAUL':
                o0,o1,o2,o3=sched['out']; ou=ease(ramp(f,o0,o1))*(1-ease(ramp(f,o2,o3)))
                tg[op]=node_home(i)+radial(i)*out_px*ou; grip[op]=(not rel) and f>=TAKE
            elif op=='PRESS':
                if holds is not None: g=not rel
                elif press_holds is not None: g=bool(press_holds[f])
                else: g=not (sched['release']<=f<sched['regrip'])
                if g and not was_press: re_f=f; re_x=x[i].copy()      # the palm comes back to the line where the line now is ...
                u=ease(ramp(f,re_f,re_f+REACH)) if re_f is not None else 1.0
                tg[op]=(1-u)*re_x+u*node_home(i) if re_f is not None else node_home(i)   # ... and draws it home over REACH frames
                grip[op]=g; was_press=g
            else: tg[op]=node_home(i); grip[op]=not rel
        if 'MARK' in present and grip['MARK'] and not joined:        # MARK extends the line: one more node laid, continuing the band's own curve
            want=NSEG+1-LAY+int(LAY*ramp(f,*sched['lay'])+1e-9)
            while n<want:
                d=x[n-1]-x[n-2]; a=math.radians(-DPHI); rot=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
                x[n]=x[n-1]+rot@d/np.linalg.norm(d)*L0; v[n]=v[n-1]; n+=1
            if n==NSEG+1 and f>=sched['lay'][1]: joined=True
        react={op:np.zeros(2) for op in ops}
        for s in range(SUB):
            xp=x.copy(); xp[:n]+=v[:n]/SUB
            for it in range(IT):
                before=xp.copy()
                d=xp[1:n]-xp[:n-1]; l=np.linalg.norm(d,axis=1); c=(KS*0.5*(l-L0)/l)[:,None]*d
                xp[:n-1]+=c; xp[1:n]-=c
                oi=openI[openI[:,-1]<n]; _match(xp,oi)
                if joined:
                    dj=xp[0]-xp[NSEG]; xp[NSEG]+=0.5*dj; xp[0]-=0.5*dj
                    if wrapI is not None: _match(xp,wrapI); xp[NSEG]=xp[0]
                band=xp-before
                for op in present:
                    if not grip[op]: continue
                    i0=node[op]
                    idx=[0,NSEG] if (i0==0 and joined) else ([i0] if (op in ('HALT','MARK') or i0==0) else [i0-1,i0,i0+1])   # two hands or a palm hold a short length, not a point
                    for j in idx:
                        if j>=n or j<0: continue
                        react[op]+=band[j]; xp[j]+=FIRM[op]*(tg[op]+REST[j]-REST[i0 if j not in (0,NSEG) else j]-xp[j])
                if joined: m_=(xp[0]+xp[NSEG])/2; xp[0]=m_; xp[NSEG]=m_
            dx=xp[:n]-x[:n]; sp=np.linalg.norm(dx,axis=1); lim=np.minimum(1.0,(VMAX/SUB)/np.maximum(sp,1e-9))   # paper friction: the band cannot slide faster than VMAX px a frame
            xp[:n]=x[:n]+dx*lim[:,None]
            if joined: xp[NSEG]=xp[0]
            v[:n]=(xp[:n]-x[:n])*SUB*DAMP; x[:n]=xp[:n]
        if n<NSEG+1: x[n:]=x[n-1]
        log['x'].append(x.copy()); log['grip'].append({op:bool(grip.get(op,False)) for op in ops}); log['n'].append(n)
        log['react'].append({op:[float(react[op][0]),float(react[op][1])] for op in ops}); log['round'].append(roundness(x,n))
        log['joined'].append(joined); log['target'].append({op:[float(tg[op][0]),float(tg[op][1])] for op in tg})
    log['x']=np.array(log['x']); log['node']=node
    return log

def outcome(log):
    r=np.array(log['round']); end=float(r[-12:].mean())
    if not log['joined'][-1]: return 'OPEN'
    return 'ROUND' if end<0.02 else ('EGG' if end<0.12 else 'SPRUNG')
def summary(log):
    r=np.array(log['round'])
    return dict(round_held=round(float(r[160:190].max()),4),round_heave=round(float(r[244:278].mean()),4),round_released=round(float(r[300:338].mean()),4),
                round_end=round(float(r[-10:].max()),4),joined=bool(log['joined'][-1]),outcome=outcome(log))
if __name__=='__main__':
    import time; t=time.time(); L=run(); print('sim s',round(time.time()-t,2)); print(summary(L))
    r=np.array(L['round']); print(' '.join(f'{f}:{r[f]*100:.1f}' for f in range(0,NF,8)))
    x=L['x']; print('child node',[round(float(np.linalg.norm(x[f][20]-node_home(20))),1) for f in range(240,384,8)])
    print('haul node',[round(float(np.linalg.norm(x[f][96]-node_home(96))),1) for f in range(240,384,8)])
