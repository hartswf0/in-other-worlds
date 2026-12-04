"""The execution (S226) for cell turn: one event log, one retained world, the law stepping it.
Authored: only the hand (crank phase from the footage) and the events. Computed: roll, lag, swing, overshoot, over-the-top.
usage: python3 world.py            -> writes ../world/*.json"""
import json, math, os, hashlib, copy, sys
import law
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
GEO=json.load(open(os.path.join(CELL,'..','..','ref','geometry.json')))['stage_px']
TR=json.load(open(os.path.join(CELL,'layers','hand_track.json')))
T=GEO['tangent_point']; RB,RH,RO,RM=GEO['radii']; CX=GEO['centre_x']
GROUND_Y=T[1]; D_H=RB-RH; L_O=RH-RO; L_M=RO-RM
FPS=24; SRC_FPS=29.97; STEP=SRC_FPS/FPS
PEAKS=[7,24,43]            # source frames where the grip bearing peaks: one crank turn apart (measured, cut_hand.py printout)
LOOP=(7,43)                # two whole turns, 36 distinct source frames
GEAR=float(os.environ.get('GEAR',0.0))      # disc turns per crank turn; 0 = derive so the hard run rolls the black disc exactly once round (ends on the card)
N_TICKS=228; RAMP_TICKS=int(os.environ.get('RAMP',14)); STOP_RAMP=int(os.environ.get('STOPRAMP',6))
START1=8; STOP1=int(os.environ.get('STOP1',56)); STOP2=int(os.environ.get('STOP2',152))
EVENTS=[dict(tick=0,id='e0',type='hold',note='hand at rest on the crank'),
        dict(tick=START1,id='e1',type='crank',rate=1.0,note='the footage at its own speed, reached over 4 ticks'),
        dict(tick=STOP1,id='e2',type='stop',note='the hand brakes the crank over STOP_RAMP ticks: a real crank cannot stop in one tick'),
        dict(tick=118,id='e3',type='live_command',command='crank',rate=None,note='rate set by the variant: gentle 1.0, hard 2.0'),
        dict(tick=STOP2,id='e4',type='stop')]
COMMAND_TICK=118; VARIANT_RATE={'gentle':1.0,'hard':float(os.environ.get('HARD',3.0))}; QUIET=os.environ.get('QUIET')
def turns_at(src):       # crank turns as a function of source frame position inside the loop
    a,b,c=PEAKS
    return (src-a)/(b-a) if src<b else 1+(src-b)/(c-b)
def new_world():
    bc=(CX,GROUND_Y-RB); hc=(CX,bc[1]+D_H); oc=(CX,hc[1]+L_O); mc=(CX,oc[1]+L_M)
    return dict(tick=0,rate=0.0,src=float(LOOP[0]),turns=0.0,theta=0.0,black=list(bc),hollow=list(hc),
                ochre=dict(pos=list(oc),prev=list(oc)),middle=dict(pos=list(mc),prev=list(mc)),wind_o=0.0,ang_o=0.0,impact=0.0,target=0.0,ramp=0.0)
def geom(theta):
    bx=CX+RB*theta; by=GROUND_Y-RB
    return (bx,by),(bx-D_H*math.sin(theta),by+D_H*math.cos(theta))
def step(w,events,variant):
    """advance the retained world one tick. Events at this tick are applied first (source event order kept)."""
    for e in events:
        if e['tick']==w['tick']:
            if e['type']=='crank': w['target']=e['rate']; w['ramp']=e['rate']/4
            elif e['type']=='stop': w['target']=0.0; w['ramp']=-w['rate']/STOP_RAMP
            elif e['type']=='live_command': w['target']=VARIANT_RATE[variant]; w['ramp']=VARIANT_RATE[variant]/RAMP_TICKS
    if w['ramp']>0:
        w['rate']=min(w['target'],w['rate']+w['ramp'])
        if w['rate']>=w['target']: w['ramp']=0.0
    elif w['ramp']<0:
        w['rate']=max(0.0,w['rate']+w['ramp'])
        if w['rate']<=1e-9: w['rate']=0.0; w['ramp']=0.0
    span=LOOP[1]-LOOP[0]
    th0=w['theta']; t0=turns_at(w['src'])
    s=w['src']+STEP*w['rate']; dturn=0.0
    if s>=LOOP[1]: dturn=(2.0-t0); s-=span; t0=0.0
    dturn+=turns_at(s)-t0
    w['src']=s; w['turns']+=dturn; th1=th0+GEAR_USED*2*math.pi*dturn
    h=1.0/(FPS*law.SUB); imp=0.0
    for k in range(1,law.SUB+1):
        th=th0+(th1-th0)*k/law.SUB; _,hc=geom(th)
        o=w['ochre']; a0=w['ang_o']
        p,pv,taut,i1=law.step_node(tuple(o['pos']),tuple(o['prev']),hc,L_O,h); o['pos'],o['prev']=list(p),list(pv)
        a1=math.atan2(p[0]-hc[0],p[1]-hc[1]); d=a1-a0; d=(d+math.pi)%(2*math.pi)-math.pi; w['wind_o']+=d; w['ang_o']=a1
        m=w['middle']; p2,pv2,t2,i2=law.step_node(tuple(m['pos']),tuple(m['prev']),p,L_M,h); m['pos'],m['prev']=list(p2),list(pv2)
        imp=max(imp,i1,i2)
    w['theta']=th1; b,hc=geom(th1); w['black']=list(b); w['hollow']=list(hc); w['impact']=imp; w['tick']+=1
def total_turns(variant):
    w=new_world(); t=0.0
    global GEAR_USED; g=GEAR_USED; GEAR_USED=0.0
    while w['tick']<N_TICKS: step(w,EVENTS,variant)
    GEAR_USED=g; return w['turns']
def record(w):
    return dict(tick=w['tick'],rate=w['rate'],src=round(w['src'],4),turns=round(w['turns'],5),theta=round(w['theta'],6),
        black=[round(v,3) for v in w['black']],hollow=[round(v,3) for v in w['hollow']],ochre=[round(v,3) for v in w['ochre']['pos']],
        middle=[round(v,3) for v in w['middle']['pos']],wind_o=round(w['wind_o'],4),impact=round(w['impact'],1))
def h(rec): return hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest()[:16]
def run(variant,upto=N_TICKS,start=None):
    w=copy.deepcopy(start) if start else new_world(); log=[]; snap=None
    if not start: log.append(record(w))
    while w['tick']<upto:
        if w['tick']==COMMAND_TICK: snap=copy.deepcopy(w)
        step(w,EVENTS,variant); log.append(record(w))
    return log,snap,w
GEAR_USED=GEAR
ROUNDS=int(os.environ.get('ROUNDS',2))
if GEAR==0.0: GEAR_USED=ROUNDS/total_turns('hard')
if __name__=='__main__':
    out=os.path.join(CELL,'world'); os.makedirs(out,exist_ok=True)
    res={}
    for v in ('gentle','hard'):
        log,snap,w=run(v); res[v]=log
        if not QUIET: json.dump(dict(schema='iow-card03-turn-trace/1',variant=v,fps=FPS,gear=GEAR_USED,events=EVENTS,variant_rate=VARIANT_RATE[v],
            law=dict(module='build/law.py (byte copy of cells/put/build/law.py)',G=law.G,SUB=law.SUB,AIR=law.AIR,WALL=law.WALL),
            lengths=dict(D_hollow=D_H,L_ochre=L_O,L_middle=L_M),ticks=log,state_hash=[h(r) for r in log]),open(f'{out}/run_{v}.trace.json','w'))
        if v=='hard' and not QUIET: json.dump(snap,open(f'{out}/retained_world_tick{COMMAND_TICK}.json','w'),indent=1)
        import numpy as np
        wo=[r['wind_o'] for r in log]; d=[math.hypot(r['ochre'][0]-r['hollow'][0],r['ochre'][1]-r['hollow'][1]) for r in log]
        print(v,'gear',round(GEAR_USED,4),'theta_end',round(log[-1]['theta'],4),'maxdev',round(max(abs(x-L_O) for x in d),3),'travel',round(log[-1]['black'][0]-CX),'wind@68',round(wo[68],2),'min/max wind 0..118',round(min(wo[:119]),2),round(max(wo[:119]),2),
          '118..stop',round(min(wo[118:STOP2+1]),2),round(max(wo[118:STOP2+1]),2),'max after',round(max(wo[STOP2:]),2),'end',round(wo[-1],2),'min dist',round(min(d),2),'L',round(L_O,2),
          'end speed',round(math.hypot(log[-1]['ochre'][0]-log[-2]['ochre'][0],log[-1]['ochre'][1]-log[-2]['ochre'][1]),3))
