"""THE INSTRUMENT (S086): nest(host, guest). One callable that packages what the film has made so far --
the hinged hand (cells/put/build/rig.py + layers/hand_*.png), the script-object runtime with its permission rule
(cells/put/build/runtime.py) and the one law (cells/put/build/law.py) -- and performs one act with it:
a hand takes `guest`, carries it over `host`'s hollow and tries to let it go there.
Nothing about the outcome is passed in. Fit or refusal is decided by runtime.World.accepts() from the radii.
If the hollow accepts, the guest is released and law.step_node does the rest (drop, strike, rock, rest).
If the hollow refuses, the guest bears on the host's rim as a rigid body (stage_contract.law, second sentence):
rim_step() below = the same Verlet step with the one-sided contact turned outward, plus the hand as a spring.
The hand is the only authored motion (a parametric performance on twos); its wrist flexion under load is solved
from the gap between where it commands the guest and where the rim lets the guest be.
Returns a pure-data trace (commands, events, rejections, per-tick state + hashes + display list). No pixels."""
import os, sys, json, math, hashlib, copy
import numpy as np
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CARD=os.path.dirname(os.path.dirname(CELL))
PUT=os.path.join(CARD,'cells','put'); sys.path.insert(0,os.path.join(PUT,'build'))
import law, rig, runtime                       # made by cell put; used unmodified
GROUND=641.8; X0=477.3; GAP=30.0               # the card's tangent point is the ground; the larger thing lies at the card position
NH=(math.sin(math.radians(-38)),-math.cos(math.radians(-38)))   # outward normal at the grip (as in cell put)
TH=math.radians(26.4)                           # hand root angle at the hold (as in cell put)
HOVER=(700.0,60.0)                              # grip point of the open hand before any command
T_FORK=8; T_GRAB=18; T_ARRIVE=44; T_TRY=52     # ticks: live command, grab, arrival over the hollow, attempt to let go
K_HAND=900.0; C_HAND=30.0; GRIP_MAX=118.0      # hand as spring (1/s^2), damping (1/s), stretch at which the grip fails (px)
PRESS=[(0,0,18),(4,0,100),(8,0,112),(12,0,-50),(14,0,-55),(16,2,105),(22,-2,114),(26,0,-70),(28,-4,-75),(30,-20,110),(34,-60,117),(38,-120,160)]   # (ticks after try, dx, depth): press, lift and ram, lift and ram off-centre: it goes over
HOLD_AFTER=6; LURCH=0.6                        # after the grip fails: ticks the emptied hand stays; how far it falls toward where it pushed
def lerp(a,b,u): return a+(b-a)*u
def _interp(tab,t):
    for (t0,*a),(t1,*b) in zip(tab,tab[1:]):
        if t<=t1: u=max(0.0,(t-t0)/(t1-t0)); u=u*u*(3-2*u); return [lerp(x,y,u) for x,y in zip(a,b)]
    return list(tab[-1][1:])
def rim_step(pos,prev,host_pos,Rsum,ground_y,r,target,h):
    """one substep of a rigid round body bearing on a host's rim and on the ground; target = hand command or None."""
    vx=pos[0]-prev[0]; vy=pos[1]-prev[1]; c=law.AIR*h
    ax=0.0; ay=law.G
    if target is not None:
        ax+=K_HAND*(target[0]-pos[0])-C_HAND*vx/h; ay+=K_HAND*(target[1]-pos[1])-C_HAND*vy/h
    nx=pos[0]+vx*(1-c)+ax*h*h; ny=pos[1]+vy*(1-c)+ay*h*h
    dx=nx-host_pos[0]; dy=ny-host_pos[1]; d=math.hypot(dx,dy); on_rim=False
    if d<Rsum: nx=host_pos[0]+dx/d*Rsum; ny=host_pos[1]+dy/d*Rsum; on_rim=True
    on_ground=False
    if ny>ground_y-r: ny=ground_y-r; on_ground=True
    return (nx,ny),(pos[0],pos[1]),on_rim,on_ground
def _thing(t):
    t=dict(t); t.setdefault('r_ground',t['r']); t.setdefault('r_rim',t['r']); t.setdefault('r_grip',t['r']); t.setdefault('hollow_r',None); t.setdefault('img',None); t.setdefault('hollow_off',None); return t
def layout(a,b):
    """where two things lie before anyone touches them: independent of which is host and which is guest."""
    big,small=(a,b) if (a['r'],a['id'])>=(b['r'],b['id']) else (b,a)
    return {big['id']:[X0,GROUND-big['r_ground']], small['id']:[X0+big['r']+GAP+small['r'],GROUND-small['r_ground']]}
def _objects(a,b):
    pos=layout(a,b); obs=[{'id':'stage','kind':'stage','r':1e9,'colour':None,'host':None,'owner':'stage','state':'fixed','pos':[X0,GROUND]}]
    for t in sorted((a,b),key=lambda t:t['id']):
        obs.append({'id':t['id'],'kind':'disc','r':t['r'],'colour':t.get('colour'),'host':None,'owner':'stage','state':'idle','pos':list(pos[t['id']])})
        if t['hollow_r']:
            pend=t['hollow_off'] is None                  # a flat paper disc's hollow hangs by the law; a photographed thing's opening is part of its picture
            hp=[pos[t['id']][0],pos[t['id']][1]+t['r']-t['hollow_r']] if pend else [pos[t['id']][0]+t['hollow_off'][0],pos[t['id']][1]+t['hollow_off'][1]]
            obs.append({'id':t['id']+'.hollow','kind':'hollow','r':t['hollow_r'],'colour':t.get('hollow_colour'),'host':t['id'] if pend else None,
                        'owner':t['id'],'state':'resting' if pend else 'fixed','pos':hp})
    return obs
def _hand(grip,root_angle,wrist,pinch):
    root=rig.root_for_grip(grip,root_angle,wrist,pinch); return rig.matrices(root,root_angle,wrist,pinch),root
def _flex(cmd_grip,anchor,pinch):
    """the hand commands cmd_grip but the thing is at anchor: keep the forearm where it pushes, bend the wrist to stay on the thing."""
    M0,root=_hand(cmd_grip,TH,0.0,pinch); best=None
    for i in range(-45,46):
        w=math.radians(i); M=rig.matrices(root,TH,w,pinch); g=rig.joints_world(M)['grip']; e=math.hypot(g[0]-anchor[0],g[1]-anchor[1])
        if best is None or e<best[0]: best=(e,w,g)
    e,w,g=best; root=(root[0]+anchor[0]-g[0],root[1]+anchor[1]-g[1])
    return rig.matrices(root,TH,w,pinch),root,w,e
def snapshot(W,S,t):
    """the retained event-world after tick t, as plain data (objects incl. velocities, counters, logs, and the hand's session state)."""
    return json.loads(json.dumps({'tick':t,'world':{'o':W.o,'tick':W.tick,'seq':W.seq,'log':W.log,'rejections':W.rejections},'session':S}))
def restore(things,snap):
    a,b=[_thing(x) for x in things]; W=runtime.World(_objects(a,b)); w=copy.deepcopy(snap['world'])
    W.o=w['o']; W.tick=w['tick']; W.seq=w['seq']; W.log=w['log']; W.rejections=w['rejections']; W.queue=[]
    return W,copy.deepcopy(snap['session'])
def nest(host,guest,ticks=100,snapshot_at=()):
    """THE INSTRUMENT: perform the act; return the trace. = a fresh world of the two things + the live command nest(host,guest) at tick T_FORK."""
    return run([host,guest],{T_FORK:['nest',host['id'],guest['id']]},ticks,snapshot_at=snapshot_at)
def run(things,queue,ticks=100,resume=None,snapshot_at=()):
    """the event-world. things: the two things lying on the stage. queue: {tick: live command}; the only live command is
    ['nest',host_id,guest_id]. resume: a snapshot (from a stored trace) to continue from instead of starting fresh.
    Nothing about host/guest exists in the world until the command is taken from the queue."""
    T={x['id']:x for x in (_thing(y) for y in things)}; queue={int(k):v for k,v in queue.items()}
    if resume is None:
        W=runtime.World(_objects(*T.values())); S={'mode':'free','t_try':None,'hand_end':None,'host':None,'guest':None,'t_cmd':None,'plan':None}; t0=0
    else:
        W,S=restore(list(T.values()),resume); t0=resume['tick']+1
    extra={'bear':lambda o,**k:o.__setitem__('state','bearing'),'slip':lambda o,**k:(o.__setitem__('state','rolling'),o.__setitem__('holder',None),o.__setitem__('owner','stage')),
           'ground':lambda o,**k:None,'leave_rim':lambda o,**k:None,'knock':lambda o,**k:None}
    W.handlers.update(extra)
    out=[]; snaps={}
    def bind():
        host=T[S['host']]; guest=T[S['guest']]; g=W.o[guest['id']]; hcen=W.o[host['id']]['pos']; hid=host['id']+'.hollow'; hol=W.o.get(hid)
        return host,guest,g,hcen,hid,hol
    def children(parent,g,before):
        d=(g['pos'][0]-before[0],g['pos'][1]-before[1])
        for o in W.o.values():
            if o['owner']==parent and o['kind']=='hollow' and o['state']=='fixed': o['pos']=[o['pos'][0]+d[0],o['pos'][1]+d[1]]
    for t in range(t0,ticks):
        tick_cmds=[]
        # ---- a live command is taken from the queue into the world as it stands ----
        if t in queue and S['guest'] is None:
            c=queue[t]; assert c[0]=='nest' and c[1] in T and c[2] in T and c[1]!=c[2]; tick_cmds.append(list(c))
            S['host'],S['guest'],S['t_cmd']=c[1],c[2],t; host,guest,g,hcen,hid,hol=bind()
            g0=list(g['pos']); P0=(g0[0]+guest['r_grip']*NH[0],g0[1]+guest['r_grip']*NH[1])
            fits_plan=bool(hol) and guest['r']<hol['r']     # used only to aim the hand; the decision itself is W.release() below
            if hol and fits_plan: q=hol['r']-guest['r']+guest['r_grip']; P2=(hol['pos'][0]+q*NH[0],hol['pos'][1]+q*NH[1])   # guest's edge on the hollow's wall
            else:
                top=(hcen[0]-6.0,hcen[1]-(host['r_rim']+guest['r_ground'])-26.0); P2=(top[0]+guest['r_grip']*NH[0],top[1]+guest['r_grip']*NH[1])
            P1=((P0[0]+P2[0])/2,min(P0[1],P2[1])-170.0)
            Mh,_=_hand(P2,TH,0.0,0.0); local=np.linalg.inv(Mh['thumb'])@np.array([P2[0]-guest['r_grip']*NH[0],P2[1]-guest['r_grip']*NH[1],1.0])
            S['plan']={'P0':list(P0),'P1':list(P1),'P2':list(P2),'local':[float(x) for x in local]}
        tq=t if S['t_cmd'] is None else t-(S['t_cmd']-T_FORK)      # ticks on the performance's own clock
        tt=tq-(tq%2); pinch=1.12; wrist=0.0; ang=TH; grip=list(HOVER); flex_gap=0.0; mats=None; mode=S['mode']
        if S['guest'] is None:
            grip=[HOVER[0],HOVER[1]+2.0*math.sin((t-(t%2))/8*math.pi)]; wrist=math.radians(-6)
        else:
            host,guest,g,hcen,hid,hol=bind(); P0,P1,P2=S['plan']['P0'],S['plan']['P1'],S['plan']['P2']; local=np.array(S['plan']['local']); before=list(g['pos'])
            # ---- the authored hand (on twos) ----
            if tt<T_GRAB:
                u=(tt-T_FORK+2)/(T_GRAB-T_FORK); s=u*u*(3-2*u); grip=[lerp(HOVER[0],P0[0],s),lerp(HOVER[1],P0[1],s)]; pinch=lerp(1.12,0.9,s); wrist=math.radians(-6*(1-s))
            elif tt<T_ARRIVE:
                u=(tt-T_GRAB)/(T_ARRIVE-2-T_GRAB); u=min(1.0,u); s=u*u*(3-2*u); pinch=0.0
                grip=[(1-s)**2*P0[0]+2*s*(1-s)*P1[0]+s*s*P2[0],(1-s)**2*P0[1]+2*s*(1-s)*P1[1]+s*s*P2[1]]; ang=TH-math.radians(5)*math.sin(math.pi*s); wrist=math.radians(4)*math.sin(math.pi*s)
            elif mode in('free','held') and tt<T_TRY:
                pinch=0.0; back={46:6,48:10}.get(tt,0); grip=[P2[0]+NH[0]*back,P2[1]+NH[1]*back]; wrist=math.radians({46:-2,48:-3}.get(tt,0))
            # ---- commands to the world ----
            if tq==T_GRAB: W.grab('hand',guest['id']); mode='held'; tick_cmds.append(['grab','hand',guest['id']])
            if mode=='held' and tq>=T_TRY:
                try:
                    W.release('hand',guest['id'],hid if hol else 'stage'); mode='released'; S['t_try']=tq; tick_cmds.append(['release','hand',guest['id'],hid])
                except runtime.Rejected as e:
                    tick_cmds.append(['release_refused','hand',guest['id'],hid]); mode='bearing'; S['t_try']=tq
                    g['prev']=list(g['pos']); W.emit('bear',guest['id'],on=host['id']); W.dispatch()
            t_try=S['t_try']; Rsum=host['r_rim']+guest['r_ground']
            if mode=='held':
                mats,root=_hand(grip,ang,wrist,pinch); c=(mats['thumb']@local)[:2]
                W.move('hand',guest['id'],c); tick_cmds.append(['move','hand',guest['id'],[round(float(c[0]),4),round(float(c[1]),4)]])
            elif mode=='bearing':
                dxp,depth=_interp(PRESS,tt-t_try); top=(hcen[0],hcen[1]-Rsum)
                target=(top[0]+dxp,top[1]+depth); tick_cmds.append(['press','hand',guest['id'],[round(target[0],3),round(target[1],3)]])
                h=1.0/law.FPS/law.SUB
                for s_ in range(law.SUB):
                    p,pv,onr,ong=rim_step(g['pos'],g['prev'],hcen,Rsum,GROUND,guest['r_ground'],target,h); g['pos']=list(p); g['prev']=list(pv)
                if onr and not g.get('_onr',True): W.emit('knock',guest['id'],on=host['id']); W.dispatch()
                g['_onr']=onr
                stretch=math.hypot(target[0]-g['pos'][0],target[1]-g['pos'][1])
                anchor=(g['pos'][0]+guest['r_grip']*NH[0],g['pos'][1]+guest['r_grip']*NH[1]); cmdgrip=(target[0]+guest['r_grip']*NH[0],target[1]+guest['r_grip']*NH[1])
                mats,root,wrist,flex_gap=_flex(cmdgrip,anchor,0.0); pinch=0.0
                if stretch>GRIP_MAX:
                    W.emit('slip',guest['id'],stretch=stretch,side='left' if g['pos'][0]<hcen[0] else 'right'); W.dispatch(); mode='rolling'; S['hand_end']=[tt,list(anchor),wrist,list(cmdgrip)]
            elif mode=='rolling':
                h=1.0/law.FPS/law.SUB; was=(g.get('_onr',True),g.get('_ong',False))
                for s_ in range(law.SUB):
                    p,pv,onr,ong=rim_step(g['pos'],g['prev'],hcen,Rsum,GROUND,guest['r_ground'],None,h); g['pos']=list(p); g['prev']=list(pv)
                if was[0] and not onr: W.emit('leave_rim',guest['id'])
                if ong and not was[1]: W.emit('ground',guest['id'],speed=abs(g['pos'][0]-before[0])*law.FPS)
                g['_onr'],g['_ong']=onr,ong; W.dispatch()
                te,an,w0,cg=S['hand_end']; u=min(1.0,max(0.0,(tt-te-HOLD_AFTER)/14.0))      # the hand, its load gone, lurches where it pushed, opens, stays a moment, and goes
                lur=math.sin(min(1.0,(tt-te)/4.0)*math.pi/2); pinch=lerp(0.2,1.12,min(1.0,(tt-te)/4.0))
                grip=[lerp(an[0],cg[0],LURCH*lur)+NH[0]*420*u*u,lerp(an[1],cg[1],LURCH*lur)+NH[1]*420*u*u]; wrist=w0*(1-min(1.0,(tt-te)/6.0)); mats,root=_hand(grip,TH,wrist,pinch)
            elif mode=='released':
                dt=tt-t_try; pinch={0:0.9,2:1.05}.get(dt,1.12); back={0:36,2:40,4:43}.get(dt,44); u=max(0.0,min(1.0,(dt-12)/24.0)); s=u**1.8
                grip=[P2[0]+NH[0]*(back+560*s),P2[1]+NH[1]*(back+560*s)]; wrist=math.radians(-5*min(1,dt/6)); mats,root=_hand(grip,TH,wrist,pinch)
            if mats is None: mats,root=_hand(grip,ang,wrist,pinch)
            children(guest['id'],g,before)
        if mats is None: mats,root=_hand(grip,ang,wrist,pinch)
        S['mode']=mode
        W.step()
        pose={'root':[round(float(root[0]),3),round(float(root[1]),3)],'root_angle':round(TH if mode in('bearing','rolling','released') else ang,5),'wrist':round(wrist,5),'pinch':round(pinch,4)}
        st={'tick':t,'mode':mode,'commands':tick_cmds,'pose':pose,'flex_gap':round(flex_gap,3),
            'objects':{i:[round(o['pos'][0],3),round(o['pos'][1],3),o['state']] for i,o in sorted(W.o.items()) if i!='stage'},
            'world_hash':W.hash()}
        st['state_hash']=hashlib.sha256((st['world_hash']+json.dumps(pose,sort_keys=True)).encode()).hexdigest()
        st['mats']={k:[[round(float(x),5) for x in row] for row in m[:2]] for k,m in mats.items()}
        out.append(st)
        if t in snapshot_at: snaps[t]=snapshot(W,S,t)
    inside=False; final_state=None
    if S['guest']:
        final=W.o[S['guest']]; final_state=final['state']; inside=final.get('host')==S['host']+'.hollow'
    a,b=list(T.values())
    return {'schema':'iow-card03-nest/2','host':S['host'],'guest':S['guest'],'things':sorted(T),'queue':{str(k):v for k,v in queue.items()},'resumed_from_tick':(None if resume is None else resume['tick']),
            'radii':({'guest_r':T[S['guest']]['r'],'host_r':T[S['host']]['r'],'host_hollow_r':T[S['host']]['hollow_r']} if S['guest'] else None),
            'outcome':('fits' if inside else 'refused') if S['guest'] else 'no command','guest_final_state':final_state,'events':W.log,'rejections':W.rejections,'ticks':out,
            'ticks_fork':T_FORK,'layout':layout(a,b),'snapshots':{str(k):v for k,v in snaps.items()}}
def display_list(trace,things,tick):
    """what to draw at one tick, in stage coordinates, back to front. Pure data."""
    st=trace['ticks'][tick]; ob=st['objects']; ops=[]; h=things[trace['host']]; g=things[trace['guest']]
    def thing(t):
        p=ob[t['id']]
        if t.get('img'):
            k=t['img_scale']; ops.append(['img',t['img'],[[k,0,p[0]-k*t['img_c'][0]],[0,k,p[1]-k*t['img_c'][1]]]])
        else:
            ops.append(['circle',p[0],p[1],t['r'],t['colour']])
            if t.get('hollow_r'): q=ob[t['id']+'.hollow']; ops.append(['circle',q[0],q[1],t['hollow_r'],t['hollow_colour']])
    thing(h); ops.append(['img','hand_fingers',st['mats']['fingers']]); thing(g)
    for n in ('forearm','palm','thumb'): ops.append(['img','hand_'+n,st['mats'][n]])
    return ops
