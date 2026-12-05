#!/usr/bin/env python3
"""stage.py (cell held-ring, card 10, repair r1): the band and its four operators. World units = pixels of ref/card.png, y down.
THE BAND: 144 nodes (2.5 deg apart; node 0 at W2 = 170 deg). Elastic energy
  E = KS/2 * sum (segment length - L0)^2          (stretch springs, one per segment)
    + KB/2 * sum (turning angle - rest angle)^2   (bending springs, one per interior node; signed angle, so it cannot fold)
NATURAL SHAPE (repair r1, departs from the plan's "rest shape the card circle", see amendments.md): a closed springy band
whose rest shape is a circle is round whether anyone holds it or not, so letting go could only swing it, never put it out of
true (that was r0's failure). Here the band's natural angles and lengths are solved (least squares, residual printed) so that
the card circle is its exact equilibrium ONLY under the four design holds: the climber hauling outward with F0 along his arm,
the child holding outward with PC, the marker and the policeman carrying the balance. Left alone the band is an oval.
Time stepping: implicit Euler by minimisation each frame (Gauss-Newton on the residuals, dense 288x288 solve):
  x[f+1] = argmin  E(x) + operator terms + sum_i M/2 |x_i - x_i[f] - v_i|^2 + C_i/2 |x_i - x_i[f]|^2
M is node mass, C paper friction (larger at a node a heavy body holds). No speed limit, no shape matching (r0 had both).
GRIPS ARE CONSTRAINTS: a gripped node IS the holder's hand.
  PRESS (child)     hard constraint: the node is fixed at the palm; released = constraint removed.
  HALT (policeman)  the node is tied to his stance by a stiff spring KP (he gives a little and leans).
  MARK (marker)     lays the last LAY segments, joins, then holds by a soft spring KM (a pen tip on paper).
  HAUL (climber)    stance spring KH, and from the heave on a pull F(t) along his arm; body friction CH.
Each operator's term touches ONLY ITS OWN NODE; they are coupled through the band and nothing else. The force of the band on
each hand (reaction = -dE/dx at that node) is logged every frame.
ROUNDNESS (repair): independent of position. A circle is least-squares fitted to the laid nodes every frame;
  shape = (max r - min r) / r_fit  (radial range).  rms/r_fit and the fitted centre are logged beside it.
"""
import numpy as np, math, os
CX,CY,R=179.7,143.6,79.2; C0=np.array([CX,CY])
N=144; DPHI=2.5; L0=2*R*math.sin(math.radians(DPHI/2))
SLOTS={'W1':96,'W2':0,'W3':20,'W4':60}             # 50, 170, 220, 320 deg (card: 49, 170, 221, 320)
DEFAULT_ORDER={'W1':'HAUL','W2':'MARK','W3':'PRESS','W4':'HALT'}
OPS=('HAUL','MARK','PRESS','HALT')
NF=384; LAY=10
# AUTHORED material and body constants
KS=40.0; KB=500.0; M=0.003; C=0.005
KH=0.012; CH=0.3; F0=1.0; DF=0.22; PC=0.85; ARM=-28.0     # hauler: stance spring, body friction, pull, arm direction (deg from the outward radial, toward the horizontal at W1)
TAKEUP=0.25
KM=0.02; CM=0.07                         # marker: soft hold
KP=0.07;  CP=0.2                         # policeman: stiff stance
# AUTHORED schedule (frames): marker lays; hauler takes hold; pull ramps up, and down again when the palm is back
SCHED=dict(lay=(60,112), take=(30,50), hold=(112,124), heave=(150,182), ease=(330,346), release=245, regrip=330, reach=12)
def ramp(f,a,b): return float(np.clip((f-a)/(b-a),0,1))
def ease(u): return u*u*(3-2*u)
def node_home(i):
    a=math.radians(170+DPHI*i); return np.array([CX+R*math.cos(a),CY-R*math.sin(a)])
def radial(i): h=node_home(i)-C0; return h/np.linalg.norm(h)
def pull_dir(i):
    r=radial(i); a=math.radians(-ARM); c,s=math.cos(a),math.sin(a)     # y is down: a positive screen rotation is clockwise
    return np.array([c*r[0]-s*r[1],s*r[0]+c*r[1]])
REST=np.array([node_home(i) for i in range(N)])
def fit_circle(x):
    A=np.c_[2*x,np.ones(len(x))]; b=(x**2).sum(1); (a,bb,c),*_=np.linalg.lstsq(A,b,rcond=None)
    r=np.linalg.norm(x-[a,bb],axis=1); rf=math.sqrt(max(c+a*a+bb*bb,1e-9)); return np.array([a,bb]),rf,r
def shape(x):
    """position-independent out-of-round: radial range over the fitted radius; also rms and the fitted centre"""
    c,rf,r=fit_circle(x); return float((r.max()-r.min())/rf), float(np.sqrt(((r-rf)**2).mean())/rf), c
def _angles(x,closed):
    n=len(x)
    if closed: a=x-np.roll(x,1,0); b=np.roll(x,-1,0)-x; idx=np.arange(n)
    else: a=x[1:-1]-x[:-2]; b=x[2:]-x[1:-1]; idx=np.arange(1,n-1)
    th=np.arctan2(a[:,0]*b[:,1]-a[:,1]*b[:,0],(a*b).sum(1)); return th,a,b,idx
TH_C=_angles(REST,True)[0]
def _jac(x,closed):
    n=len(x); i0=np.arange(n) if closed else np.arange(n-1); i1=(i0+1)%n
    d=x[i1]-x[i0]; l=np.linalg.norm(d,axis=1); u=d/l[:,None]
    th,a,b,ib=_angles(x,closed); ns=len(i0); nb=len(ib); Js=np.zeros((ns,2*n)); Jb=np.zeros((nb,2*n)); rows=np.arange(ns)
    for k in (0,1): Js[rows,2*i0+k]=-u[:,k]; Js[rows,2*i1+k]=u[:,k]
    pa=np.c_[-a[:,1],a[:,0]]/(a**2).sum(1)[:,None]; pb=np.c_[-b[:,1],b[:,0]]/(b**2).sum(1)[:,None]
    im=(ib-1)%n; ip=(ib+1)%n; rowb=np.arange(nb)
    for k in (0,1): Jb[rowb,2*im+k]=pa[:,k]; Jb[rowb,2*ip+k]=pb[:,k]; Jb[rowb,2*ib+k]=-(pa[:,k]+pb[:,k])
    return l,th,ib,Js,Jb
def design_loads(node):
    """the four holds under which the band is the card circle: HAUL and PRESS are given, MARK and HALT carry the balance
    (minimum-norm solution of force and moment equilibrium)"""
    P={'HAUL':F0*pull_dir(node['HAUL']),'PRESS':PC*radial(node['PRESS'])}
    A=np.zeros((3,4)); b=np.zeros(3)
    for k,op in enumerate(('MARK','HALT')):
        r=node_home(node[op])-C0; A[0,2*k]=1; A[1,2*k+1]=1; A[2,2*k]=-r[1]; A[2,2*k+1]=r[0]
    for op in ('HAUL','PRESS'):
        r=node_home(node[op])-C0; b[0]-=P[op][0]; b[1]-=P[op][1]; b[2]-=r[0]*P[op][1]-r[1]*P[op][0]
    q=np.linalg.lstsq(A,b,rcond=None)[0]; P['MARK']=q[:2]; P['HALT']=q[2:]; return P
def natural(node):
    """natural angles and lengths such that REST is in equilibrium under design_loads: elastic gradient at REST = external force"""
    P=design_loads(node); l,th,ib,Js,Jb=_jac(REST,True); Fx=np.zeros((N,2))
    for op,pv in P.items(): Fx[node[op]]+=pv
    A=np.c_[Jb.T,Js.T]; sol,res,rk,_=np.linalg.lstsq(A,Fx.reshape(-1),rcond=None)
    err=float(np.abs(A@sol-Fx.reshape(-1)).max())
    return th-sol[:N]/KB, l-sol[N:]/KS, P, err
_NAT={}
def set_natural(node):
    global NAT_TH,NAT_L,PDES,NAT_ERR
    key=tuple(sorted(node.items()))
    if key not in _NAT: _NAT[key]=natural(node)
    NAT_TH,NAT_L,PDES,NAT_ERR=_NAT[key]
set_natural({op:SLOTS[s] for s,op in DEFAULT_ORDER.items()})
def elastic(x,closed,want_J=True):
    """residuals and Jacobian of the band's springs. x: (n,2). returns energy, gradient (n,2), JtJ (2n,2n)"""
    n=len(x)
    i0=np.arange(n) if closed else np.arange(n-1); i1=(i0+1)%n
    d=x[i1]-x[i0]; l=np.linalg.norm(d,axis=1); u=d/l[:,None]; rs=l-NAT_L[i0]
    th,a,b,ib=_angles(x,closed); rb=th-NAT_TH[ib]
    E=0.5*KS*(rs**2).sum()+0.5*KB*(rb**2).sum()
    ns=len(i0); nb=len(ib); J=np.zeros((ns+nb,2*n)); rows=np.arange(ns)
    ws=math.sqrt(KS); wb=math.sqrt(KB)
    for k in (0,1):
        J[rows,2*i0+k]=-ws*u[:,k]; J[rows,2*i1+k]=ws*u[:,k]
    pa=np.c_[-a[:,1],a[:,0]]/(a**2).sum(1)[:,None]; pb=np.c_[-b[:,1],b[:,0]]/(b**2).sum(1)[:,None]
    im=(ib-1)%n; ip=(ib+1)%n; rowb=ns+np.arange(nb)
    for k in (0,1):
        J[rowb,2*im+k]=wb*pa[:,k]; J[rowb,2*ip+k]=wb*pb[:,k]; J[rowb,2*ib+k]=-wb*(pa[:,k]+pb[:,k])
    r=np.r_[ws*rs,wb*rb]; g=(J.T@r).reshape(n,2)
    return E,g,(J.T@J if want_J else None)
def step(x,v,closed,fixed,springs,forces,cdiag):
    """one implicit frame. fixed: {node: pos}. springs: {node: (k, anchor)}. forces: {node: vec}. cdiag: (n,) friction per node.
    returns new x, and the band's elastic force on every node (n,2)"""
    n=len(x); xn=x.copy(); y=x+v; xx=y.copy()
    for i,p in fixed.items(): xx[i]=p
    free=np.ones(n,bool); free[list(fixed)]=False; fm=np.repeat(free,2)
    diag=np.repeat(M+cdiag,2).astype(float)
    for i,(k,_) in springs.items(): diag[2*i:2*i+2]+=k
    def grad(xx):
        E,g,H=elastic(xx,closed); g=g+M*(xx-y)+cdiag[:,None]*(xx-xn)
        for i,(k,a) in springs.items(): g[i]+=k*(xx[i]-a)
        for i,F in forces.items(): g[i]-=F
        return g,H
    for it in range(14):
        g,H=grad(xx); H[np.diag_indices(2*n)]+=diag+1e-6
        dx=np.linalg.solve(H[np.ix_(fm,fm)],-g.reshape(-1)[fm]); mx=np.abs(dx).max()
        if mx>2.0: dx*=2.0/mx
        xx.reshape(-1)[fm]+=dx
        if mx<2e-4: break
    E,g,_=elastic(xx,closed,False)
    return xx,-g

def run(order=None, present=OPS, holds=None, press_cb=None, nf=NF, sched=SCHED):
    """order: slot -> operator (S269 circular orders). present: operators that exist at all (S195 ablation).
    holds: {operator: bool} (S269): False = lets go at sched['release'] and stays off.
    press_cb(f, own_node_position) -> (gripping, palm_position): PRESS driven by the child's footage (render.py); it is given
    its own node and nothing else. Default: off between release and regrip, then draws the line home over 'reach' frames."""
    order=order or DEFAULT_ORDER; node={op:SLOTS[s] for s,op in order.items()}; set_natural(node); P=PDES
    x=REST.copy(); v=np.zeros_like(x); n=N-LAY; joined=False; re_f=None; re_x=None; was=True
    log=dict(x=[],grip=[],react=[],shape=[],rms=[],centre=[],joined=[],n=[],hand=[])
    WARM=80                                                        # frames before the scene: the open line settles in the hands that already hold it
    for f in range(-WARM,nf):
        grip={op:False for op in OPS}; fixed={}; springs={}; forces={}; cd=np.full(N,C)
        def off(op): return (holds is not None) and (not holds.get(op,True)) and f>=sched['release']
        if 'HAUL' in present and f>=sched['take'][0] and not off('HAUL'):
            i=node['HAUL']; grip['HAUL']=True; springs[i]=(KH,node_home(i)); cd[i]+=CH
            u=ease(ramp(f,*sched['heave']))*(1-ease(ramp(f,*sched['ease'])))
            forces[i]=(F0*(TAKEUP*ease(ramp(f,*sched['take']))+(1-TAKEUP)*ease(ramp(f,*sched['hold'])))+DF*u)*pull_dir(i)   # takes up the slack, hauls steadily once the line is joined, then heaves
        if 'HALT' in present and not off('HALT'):
            i=node['HALT']; grip['HALT']=True; springs[i]=(KP,node_home(i)+P['HALT']/KP); cd[i]+=CP   # braced: at home he supplies exactly his design hold
        if 'MARK' in present and not off('MARK'):
            grip['MARK']=True
            want=N-LAY+int(LAY*ramp(f,*sched['lay'])+1e-9)
            while n<min(want,N) and not joined:                     # a newly laid node continues the line's natural curve, steered so the last one meets the start
                d=x[n-1]-x[n-2]; h0=math.atan2(d[1],d[0])+NAT_TH[n-1]; left=N-n
                to=x[0]-x[n-1]; need=(math.atan2(to[1],to[0])-h0+math.pi)%(2*math.pi)-math.pi
                h=h0+(2.0*need/(left+1) if left>1 else need)-(NAT_TH[n-1:].sum()-NAT_TH[n-1])*0   # AUTHORED steering of the pen
                x[n]=x[n-1]+np.array([math.cos(h),math.sin(h)])*NAT_L[n-1]; v[n]=v[n-1]; n+=1
            if n==N and f>=sched['lay'][1]: joined=True
            if joined:
                i=node['MARK']; w=ease(ramp(f,*sched['hold'])); springs[i]=(KM,node_home(i)); forces[i]=forces.get(i,0)+w*P['MARK']; cd[i]+=CM
        if 'PRESS' in present:
            i=node['PRESS']
            if holds is not None: g=not off('PRESS'); tgt=node_home(i)
            elif press_cb is not None: g,tgt=press_cb(f,x[i].copy())
            else:
                g=not (sched['release']<=f<sched['regrip'])
                if g and not was: re_f=f; re_x=x[i].copy()
                u=ease(ramp(f,re_f,re_f+sched['reach'])) if re_f is not None else 1.0
                tgt=(1-u)*re_x+u*node_home(i) if re_f is not None else node_home(i)
            was=g
            if g: grip['PRESS']=True; fixed[i]=np.asarray(tgt,float)
        act=slice(0,n)
        keep=lambda d:{i:val for i,val in d.items() if i<n}
        xs,Fb=step(x[act],v[act],joined,keep(fixed),keep(springs),keep(forces),cd[act])
        v[act]=xs-x[act]; x[act]=xs
        if f<0: continue
        s,rm,c=shape(x[:n]); xl=x.copy()
        if n<N: xl[n:]=x[n-1]
        log['x'].append(xl); log['grip'].append(dict(grip)); log['n'].append(n); log['joined'].append(joined)
        log['react'].append({op:([float(Fb[node[op]][0]),float(Fb[node[op]][1])] if (grip[op] and node[op]<n) else [0.0,0.0]) for op in OPS})
        log['shape'].append(s); log['rms'].append(rm); log['centre'].append([float(c[0]),float(c[1])])
    log['x']=np.array(log['x']); log['node']=node
    return log
WIN=dict(held=(120,148),heave=(190,240),released=(290,330),end=(374,384))
def summary(log):
    s=np.array(log['shape']); c=np.array(log['centre'])
    d={k:round(float(s[a:b].mean()),4) for k,(a,b) in WIN.items()}
    d['joined']=bool(log['joined'][-1]); d['centre_shift_released']=round(float(np.linalg.norm(c[WIN['released'][0]:WIN['released'][1]].mean(0)-c[130])),2)
    return d
def outcome(log):
    if not log['joined'][-1]: return 'OPEN'
    s=float(np.array(log['shape'])[WIN['released'][0]:WIN['released'][1]].mean())
    return 'ROUND' if s<0.02 else ('EGG' if s<0.12 else 'SPRUNG')
if __name__=='__main__':
    print('natural-shape solve residual',NAT_ERR,'design holds',{k:[round(float(a),3) for a in v] for k,v in PDES.items()})
    import time; t=time.time(); L=run(); print('sim s',round(time.time()-t,2)); print(summary(L))
    s=np.array(L['shape']); print(' '.join(f'{f}:{s[f]*100:.1f}' for f in range(112,NF,8)))
    x=L['x']
    for op,i in L['node'].items(): print(op,[round(float(np.linalg.norm(x[f][i]-node_home(i))),1) for f in range(144,384,16)])
    print('react',{op:[round(float(np.hypot(*L['react'][f][op])),2) for f in (140,230,300,380)] for op in OPS})
