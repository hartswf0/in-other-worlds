"""S179: author the scene as layers, compose by declared rules, write scene.json (flattened, consumer-ready).
Layers, weakest to strongest: base < hand < physics < variant(selection) < camera.
Rule: for each (prim path, attribute, tick) the strongest layer holding an opinion AT THAT TICK wins; a time sample beats a
default inside one layer; a layer with only a default has an opinion at every tick. (Local rule; OpenUSD resolves time samples
per layer as a whole. No USD library is used.)  usage: python3 compose.py [variant] [--order a,b,c] -> ../scene.json"""
import json, os, math, hashlib, sys
import numpy as np, cv2
import world as W
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
TR=W.TR; FR=TR['frames']; N=W.N_TICKS
PAPER=[251,243,234]; BLACK=[30,30,26]; OCHRE=[160,114,40]; INNER=[253,246,235]
PLANES={'ground':dict(depth=1.0,ratio=1.0,order=1),'black':dict(depth=1.0,ratio=1.0,order=2),
        'ochre':dict(depth=1.0,ratio=1.0,order=3,note='co-planar with black: it lies in the hollow; any other ratio would move the reserved crescent by camera travel instead of by the law'),
        'hand':dict(depth=0.98,ratio=1.02,order=4),'fg':dict(depth=0.62,ratio=1.6,order=5)}
A=[480.0,480.0]            # camera reference: at cam==A every plane is at its authored place
CLOSE_OFF=[0.0,-20.0]; CLOSE_ZOOM=1.7; CUT_TICK=138; FOLLOW_K=0.25; LEASH=60.0; WIDE_SHIFT=180.0
EDITS={'film':[dict(id='ed1',ticks=[0,CUT_TICK],station='WIDE'),dict(id='ed2',ticks=[CUT_TICK,N],station='CLOSE')],
       'alt':[dict(id='ed1b',ticks=[0,CUT_TICK],station='CLOSE'),dict(id='ed2b',ticks=[CUT_TICK,N],station='WIDE')]}
def pivot_offset():
    """smallest distance (along the 150 degree bearing, up-left) that keeps every hand pixel >= 252 px from the black centre"""
    ux,uy=-math.cos(math.radians(30)),-math.sin(math.radians(30)); pts=[]
    for fr in FR:
        a=cv2.imread(os.path.join(CELL,fr['file']),cv2.IMREAD_UNCHANGED)[:,:,3]
        ys,xs=np.nonzero(a>8); pts.append(np.stack([xs-fr['hub_in_cutout'][0],ys-fr['hub_in_cutout'][1]],1)[::7])
    P=np.concatenate(pts).astype(float)
    for d in range(260,700,2):
        if np.hypot(P[:,0]+d*ux,P[:,1]+d*uy).min()>=252: return [round(d*ux,1),round(d*uy,1)]
def hand_samples(log):
    out={'asset':{}, 'hub':{}, 'grip':{}, 'src':{}}
    pose=None
    for r in log:
        t=r['tick']; on_ones = r['rate']>1.5
        if pose is None or on_ones or t%2==0 or r['rate']==0: pose=int(round(r['src']))%len(FR) if r['src']<len(FR)-0.5 else len(FR)-1
        fr=FR[pose]; out['asset'][t]=fr['file']; out['hub'][t]=fr['hub_in_cutout']; out['grip'][t]=fr['grip_in_cutout']; out['src'][t]=pose
    return out
def phys_samples(log):
    o={'/World/Black':{'translate':{},'rotate':{}},'/World/Black/Hollow':{'translate':{}},'/World/Black/Hollow/Ochre':{'translate':{}},'/World/Black/Hollow/Ochre/Middle':{'translate':{}}}
    for r in log:
        t=r['tick']; o['/World/Black']['translate'][t]=r['black']; o['/World/Black']['rotate'][t]=r['theta']
        o['/World/Black/Hollow']['translate'][t]=r['hollow']; o['/World/Black/Hollow/Ochre']['translate'][t]=r['ochre']; o['/World/Black/Hollow/Ochre/Middle']['translate'][t]=r['middle']
    return {p:{a:{'samples':s} for a,s in v.items()} for p,v in o.items()}
def author_layers():
    tg=json.load(open(f'{CELL}/world/run_gentle.trace.json')); th=json.load(open(f'{CELL}/world/run_hard.trace.json'))
    rest=tg['ticks'][0]; off=pivot_offset(); reel=TR['reel']
    base={'id':'base','opinions':{
      '/World/Ground':{'type':{'default':'groundline'},'plane':{'default':'ground'},'y':{'default':W.GROUND_Y},'thickness':{'default':4},'notch_every':{'default':120},'notch_len':{'default':16},'colour':{'default':BLACK}},
      '/World/Black':{'type':{'default':'disc'},'plane':{'default':'black'},'r':{'default':W.RB},'colour':{'default':BLACK},'translate':{'default':rest['black']},'rotate':{'default':0.0}},
      '/World/Black/Hollow':{'type':{'default':'disc'},'plane':{'default':'black'},'r':{'default':W.RH},'colour':{'default':PAPER},'translate':{'default':rest['hollow']},'reserved':{'default':True}},
      '/World/Black/Hollow/Ochre':{'type':{'default':'disc'},'plane':{'default':'ochre'},'r':{'default':W.RO},'colour':{'default':OCHRE},'translate':{'default':rest['ochre']}},
      '/World/Black/Hollow/Ochre/Middle':{'type':{'default':'disc'},'plane':{'default':'ochre'},'r':{'default':W.RM},'colour':{'default':INNER},'translate':{'default':rest['middle']},'reserved':{'default':True}},
      '/World/Crank':{'type':{'default':'xform'},'plane':{'default':'hand'},'follows':{'default':'/World/Black'},'offset':{'default':off}},
      '/World/Crank/Pivot':{'type':{'default':'disc'},'plane':{'default':'hand'},'r':{'default':9},'colour':{'default':BLACK}},
      '/World/Crank/Arm':{'type':{'default':'segment'},'plane':{'default':'hand'},'width':{'default':12},'colour':{'default':BLACK}},
      '/World/Crank/Hand':{'type':{'default':'image'},'plane':{'default':'hand'},'scale':{'default':1.0},'asset':{'default':FR[7]['file']},'hub':{'default':FR[7]['hub_in_cutout']},'grip':{'default':FR[7]['grip_in_cutout']}},
      '/Camera':{'WIDE':{'default':[A[0],A[1],1.0]},'CLOSE':{'default':[A[0],A[1],1.0]}}}}
    for k in range(5):
        base['opinions'][f'/World/Fg/Reel_{k}']={'type':{'default':'image'},'plane':{'default':'fg'},'asset':{'default':reel['file']},'scale':{'default':0.62},'centre':{'default':[330+820*k,905.0]},'anchor':{'default':reel['centre_in_cutout']}}
    hg=hand_samples(tg['ticks']); hh=hand_samples(th['ticks'])
    hand={'id':'hand','opinions':{'/World/Crank/Hand':{a:{'samples':hg[a]} for a in ('asset','hub','grip','src')}}}
    phys={'id':'physics','opinions':phys_samples(tg['ticks']),'note':'time samples computed by build/world.py under build/law.py from the gentle execution (all ticks)'}
    ct=W.COMMAND_TICK
    def after(d): return {p:{a:{'samples':{t:v for t,v in s['samples'].items() if t>ct}} for a,s in v.items()} for p,v in d.items()}
    var={'id':'variant','variantSet':'crank2','selection':'hard','variants':{
        'gentle':{'opinions':{}},
        'hard':{'opinions':{**after(phys_samples(th['ticks'])),'/World/Crank/Hand':{a:{'samples':{t:v for t,v in hh[a].items() if t>ct}} for a in ('asset','hub','grip','src')}}}}}
    # camera layer: both stations sampled on every tick from the (selected-variant) black track; filled in compose()
    cam={'id':'camera','opinions':{}}
    return [base,hand,phys,var,cam]
ORDER=['base','hand','physics','variant','camera']      # weakest -> strongest
def layer_opinions(l,selection=None):
    if 'variantSet' in l: return l['variants'][selection or l['selection']]['opinions']
    return l['opinions']
def resolve(layers,order,path,attr,tick,selection=None,trace=None):
    for lid in reversed(order):
        l=next(x for x in layers if x['id']==lid); op=layer_opinions(l,selection).get(path,{}).get(attr)
        if op is None: continue
        if 'samples' in op and (tick in op['samples'] or str(tick) in op['samples']):
            if trace is not None: trace.append(lid)
            return op['samples'].get(tick,op['samples'].get(str(tick)))
        if 'default' in op:
            if trace is not None: trace.append(lid)
            return op['default']
    return None
def compose(selection='hard',order=ORDER):
    layers=author_layers()
    # camera layer authored against the composed black track of the selected variant (dependency: physics+variant)
    cam=layers[4]; cx=A[0]-WIDE_SHIFT; wide={}; close={}
    for t in range(N+1):
        b=resolve(layers,[o for o in order if o!='camera'],'/World/Black','translate',t,selection)
        tgt=b[0]+(A[0]-W.CX)-WIDE_SHIFT
        if t>0: cx+=FOLLOW_K*(tgt-cx); cx=max(cx,tgt-LEASH)
        wide[t]=[round(cx,3),A[1],1.0]; close[t]=[round(b[0]+CLOSE_OFF[0],3),round(b[1]+CLOSE_OFF[1],3),CLOSE_ZOOM]
    cam['opinions']['/Camera']={'WIDE':{'samples':wide},'CLOSE':{'samples':close}}
    paths=sorted({p for l in layers for v in ([l['opinions']] if 'opinions' in l else [x['opinions'] for x in l['variants'].values()]) for p in v})
    prims={}
    for p in paths:
        if p=='/Camera': continue
        attrs=sorted({a for l in layers for v in ([l['opinions']] if 'opinions' in l else [x['opinions'] for x in l['variants'].values()]) for a in v.get(p,{})})
        pr={}
        for a in attrs:
            vals=[resolve(layers,order,p,a,t,selection) for t in range(N+1)]
            pr[a]=vals[0] if all(v==vals[0] for v in vals) else {'timeSamples':vals}
        prims[p]=pr
    # flatten the one inheritance relation: /World/Crank follows /World/Black + offset  -> world translate per tick for Pivot, Hand, Arm
    bt=prims['/World/Black']['translate']['timeSamples']; off=prims['/World/Crank']['offset']
    piv=[[round(b[0]+off[0],3),round(b[1]+off[1],3)] for b in bt]
    prims['/World/Crank/Pivot']['translate']={'timeSamples':piv}
    H=prims['/World/Crank/Hand']
    hub=H['hub']['timeSamples'] if isinstance(H['hub'],dict) else [H['hub']]*(N+1); grip=H['grip']['timeSamples'] if isinstance(H['grip'],dict) else [H['grip']]*(N+1)
    H['translate']={'timeSamples':[[round(p[0]-h[0],3),round(p[1]-h[1],3)] for p,h in zip(piv,hub)]}
    prims['/World/Crank/Arm']['a']={'timeSamples':piv}
    prims['/World/Crank/Arm']['b']={'timeSamples':[[round(p[0]+g[0]-h[0],3),round(p[1]+g[1]-h[1],3)] for p,g,h in zip(piv,grip,hub)]}
    camera={s:{'timeSamples':[resolve(layers,order,'/Camera',s,t,selection) for t in range(N+1)]} for s in ('WIDE','CLOSE')}
    scene=dict(schema='iow-card03-turn-scene/1',fps=24,ticks=N,frame=[960,960],paper=PAPER,camera_reference=A,
        projection='screen = C + zoom * ((w - A) - ratio * (cam - A)), C = frame centre; ratio from the prim\'s plane',
        planes=PLANES,draw_order='planes by order; within a plane by prim path order (parent before child)',
        layer_stack=[dict(id=i,strength=k) for k,i in enumerate(order)],variant_selection={'crank2':selection},
        composition_rule=__doc__,prims=prims,camera=camera,edits=EDITS,command_tick=W.COMMAND_TICK,
        relations_not_in_this_file=['the law (damped one-sided pendulum, build/law.py): time samples are its results, a consumer cannot re-derive or extend them',
            'rolling without slipping (x = R * theta) and the gear between crank turns and disc angle',
            'the crank phase measured from the footage; the event log and live command (world/*.trace.json)',
            'the camera follow rule (cam += 0.25*(target-cam), leash 60 px, figure framed 180 px right of card position); only its samples are here',
            'the reserved-zone rule (nothing may be drawn in Hollow minus Ochre, or in Middle): flagged reserved=true, not enforced by a consumer',
            'sound'])
    return scene,layers
if __name__=='__main__':
    sel=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('-') else 'hard'
    scene,layers=compose(sel)
    out=f'{CELL}/scene.json' if sel=='hard' else f'{CELL}/world/scene_{sel}.json'
    json.dump(scene,open(out,'w'),separators=(',',':'))
    os.makedirs(f'{CELL}/scene_layers',exist_ok=True)
    for l in layers: json.dump(l,open(f'{CELL}/scene_layers/{ORDER.index(l["id"])}_{l["id"]}.json','w'),separators=(',',':'))
    print(out,os.path.getsize(out),'pivot offset',scene['prims']['/World/Crank']['offset'])
