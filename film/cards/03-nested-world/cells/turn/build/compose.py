"""S179: author the scene as layers, compose by declared rules, write scene.json (flattened, consumer-ready).
Layers, weakest to strongest: base < hand < physics < variant(selection) < camera.
Rule: for each (prim path, attribute, tick) the strongest layer holding an opinion AT THAT TICK wins; a time sample beats a
default inside one layer; a layer with only a default has an opinion at every tick. (Local rule; OpenUSD resolves time samples
per layer as a whole. No USD library is used.)  usage: python3 compose.py [variant] [--order a,b,c] -> ../scene.json"""
import json, os, math, hashlib, sys
import numpy as np, cv2
import world as W
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
TR=W.TR; N=W.N_TICKS
PAPER=[251,243,234]; BLACK=[30,30,26]; OCHRE=[160,114,40]; INNER=[253,246,235]
PLANES={'ground':dict(depth=1.0,order=1),'black':dict(depth=1.0,order=2,note='the disc, its chain, pulley and crank bar: one machine, one depth'),
        'ochre':dict(depth=1.0,order=3,note='co-planar with black: it lies in the hollow; any other depth would move the reserved crescent by camera travel instead of by the law'),
        'hand':dict(depth=0.995,order=4,note='a hair nearer than the machine it grips: 0.5% more travel, about 15 px over the whole roll'),
        'fg':dict(depth=0.625,order=5)}
for _p in PLANES.values(): _p['ratio']=round(1.0/_p['depth'],6)      # parallax ratio = 1/depth (stored for consumer 1; consumer 2 derives it from depth)
A=[480.0,480.0]            # camera reference: at cam==A every plane is at its authored place
CLOSE_OFF=[-30.0,-10.0]; CLOSE_ZOOM=1.7; CUT_TICK=150; FOLLOW_K=0.25; LEASH=60.0; WIDE_SHIFT=150.0
EDITS={'film':[dict(id='ed1',ticks=[0,CUT_TICK],station='WIDE'),dict(id='ed2',ticks=[CUT_TICK,N],station='CLOSE')],
       'alt':[dict(id='ed1b',ticks=[0,CUT_TICK],station='CLOSE'),dict(id='ed2b',ticks=[CUT_TICK,N],station='WIDE')]}
AT=json.load(open(os.path.join(CELL,'layers','arm_track.json'))); FR=AT['frames']
RCR=85.0                   # crank length, stage px (grip circle about the pulley): rigid, phase from the footage
RP=round(W.GEAR_USED*W.RB,3)   # pulley radius: chain speed rp*crank rate = RB*disc rate, so the drawn chain neither slips nor stretches
SHOULDER=[-640.0,330.0]; CUFF=55.0; BEARING=160.0
def pivot_offset():
    """smallest distance along BEARING that keeps every fist pixel (all poses, on the rigid crank circle) and the sleeve >= 252 px from the black centre"""
    ux,uy=math.cos(math.radians(BEARING)),-math.sin(math.radians(BEARING)); pts=[]
    for fr in FR:
        a=cv2.imread(os.path.join(CELL,fr['file']),cv2.IMREAD_UNCHANGED)[:,:,3]; ys,xs=np.nonzero(a>8); ang=fr['crank_angle_unwrapped']
        g=np.array([RCR*math.cos(ang),RCR*math.sin(ang)]); P=np.stack([xs-fr['grip'][0],ys-fr['grip'][1]],1)[::7]+g; pts.append(P)
        F=g+np.array(fr['fist'])-np.array(fr['grip']); u=np.array(SHOULDER)-F; L=np.linalg.norm(u); u/=L; nrm=np.array([-u[1],u[0]])
        pts.append(np.array([F+u*(CUFF+d)+nrm*sgn*(56+32*d/1100+2) for d in range(0,int(L),12) for sgn in (-1,1)]))
    P=np.concatenate(pts).astype(float)
    for d in range(300,800,2):
        if np.hypot(P[:,0]+d*ux,P[:,1]+d*uy).min()>=252: return [round(d*ux,1),round(d*uy,1)]
def hand_samples(log):
    out={'asset':{}, 'anchor':{}, 'fist':{}, 'angle':{}, 'src':{}}
    pose=None
    for r in log:
        t=r['tick']; on_ones = r['rate']>1.5
        if pose is None or on_ones or t%2==0 or r['rate']==0: pose=min(int(round(r['src'])),len(FR)-1)
        fr=FR[pose]; out['asset'][t]=fr['file']; out['anchor'][t]=fr['grip']; out['fist'][t]=fr['fist']; out['angle'][t]=fr['crank_angle_unwrapped']; out['src'][t]=pose
    return out
def phys_samples(log):
    o={'/World/Black':{'translate':{},'rotate':{}},'/World/Black/Hollow':{'translate':{}},'/World/Black/Hollow/Ochre':{'translate':{}},'/World/Black/Hollow/Ochre/Middle':{'translate':{}}}
    for r in log:
        t=r['tick']; o['/World/Black']['translate'][t]=r['black']; o['/World/Black']['rotate'][t]=r['theta']
        o['/World/Black/Hollow']['translate'][t]=r['hollow']; o['/World/Black/Hollow/Ochre']['translate'][t]=r['ochre']; o['/World/Black/Hollow/Ochre/Middle']['translate'][t]=r['middle']
    return {p:{a:{'samples':s} for a,s in v.items()} for p,v in o.items()}
def scraps():
    """torn-paper scraps lying under the ground line at irregular spacing (seeded): what the roll is seen and measured against"""
    rng=np.random.default_rng(11); x=-700.0; out=[]
    while x<4600:
        x+=rng.uniform(45,230); n=int(rng.integers(5,8)); r=rng.uniform(7,22); cy=W.GROUND_Y+8+r+rng.uniform(0,14)
        ang=np.sort(rng.uniform(0,2*math.pi,n)); out.append([[round(x+r*rng.uniform(0.55,1.25)*math.cos(a),1),round(cy+r*rng.uniform(0.45,1.0)*math.sin(a),1)] for a in ang])
    return out
def author_layers():
    tg=json.load(open(f'{CELL}/world/run_gentle.trace.json')); th=json.load(open(f'{CELL}/world/run_hard.trace.json'))
    rest=tg['ticks'][0]; off=pivot_offset(); reel=TR['reel']; D=math.hypot(*off); e=[-off[0]/D,-off[1]/D]; c=(RP-W.RB)/D; sn=math.sqrt(1-c*c); spans=[]
    for sg in (1,-1):
        n=[e[0]*c-e[1]*sn*sg, e[1]*c+e[0]*sn*sg]; spans.append([[round(off[0]+RP*n[0],3),round(off[1]+RP*n[1],3)],[round(W.RB*n[0],3),round(W.RB*n[1],3)],sg])
    base={'id':'base','opinions':{
      '/World/Ground':{'type':{'default':'band'},'plane':{'default':'ground'},'z':{'default':0},'y':{'default':W.GROUND_Y},'thickness':{'default':4},'colour':{'default':BLACK}},
      '/World/Ground/Scraps':{'type':{'default':'polys'},'plane':{'default':'ground'},'z':{'default':1},'colour':{'default':BLACK},'polys':{'default':scraps()}},
      '/World/Chain':{'type':{'default':'dashes'},'plane':{'default':'black'},'z':{'default':0},'follows':{'default':'/World/Black'},'spans':{'default':spans},'period':{'default':34.0},'dash':{'default':20.0},'width':{'default':9},'core':{'default':3},'colour':{'default':BLACK},'phase':{'default':0.0}},
      '/World/Black':{'type':{'default':'disc'},'plane':{'default':'black'},'z':{'default':2},'r':{'default':W.RB},'colour':{'default':BLACK},'translate':{'default':rest['black']},'rotate':{'default':0.0}},
      '/World/Black/Hollow':{'type':{'default':'disc'},'plane':{'default':'black'},'z':{'default':3},'r':{'default':W.RH},'colour':{'default':PAPER},'translate':{'default':rest['hollow']},'reserved':{'default':True}},
      '/World/Black/Hollow/Ochre':{'type':{'default':'disc'},'plane':{'default':'ochre'},'z':{'default':0},'r':{'default':W.RO},'colour':{'default':OCHRE},'translate':{'default':rest['ochre']}},
      '/World/Black/Hollow/Ochre/Middle':{'type':{'default':'disc'},'plane':{'default':'ochre'},'z':{'default':1},'r':{'default':W.RM},'colour':{'default':INNER},'translate':{'default':rest['middle']},'reserved':{'default':True}},
      '/World/Crank':{'type':{'default':'xform'},'follows':{'default':'/World/Black'},'offset':{'default':off},'crank_length':{'default':RCR},'shoulder':{'default':SHOULDER},'cuff':{'default':CUFF}},
      '/World/Crank/Pulley':{'type':{'default':'disc'},'plane':{'default':'black'},'z':{'default':4},'r':{'default':RP},'colour':{'default':BLACK}},
      '/World/Crank/Bar':{'type':{'default':'segment'},'plane':{'default':'black'},'z':{'default':5},'width':{'default':12},'colour':{'default':BLACK}},
      '/World/Crank/Fist':{'type':{'default':'image'},'plane':{'default':'hand'},'z':{'default':0},'scale':{'default':1.0},'asset':{'default':FR[7]['file']},'anchor':{'default':FR[7]['grip']},'fist':{'default':FR[7]['fist']},'angle':{'default':FR[7]['crank_angle_unwrapped']}},
      '/World/Crank/Sleeve':{'type':{'default':'image'},'plane':{'default':'hand'},'z':{'default':1},'scale':{'default':1.0},'asset':{'default':AT['sleeve']['file']},'anchor':{'default':AT['sleeve']['anchor']}},
      '/Camera':{'WIDE':{'default':[A[0],A[1],1.0]},'CLOSE':{'default':[A[0],A[1],1.0]}}}}
    rng=np.random.default_rng(2); x=250.0
    for k in range(8):
        base['opinions'][f'/World/Fg/Reel_{k}']={'type':{'default':'image'},'plane':{'default':'fg'},'z':{'default':k},'asset':{'default':reel['file']},'scale':{'default':0.62},'translate':{'default':[round(x,1),905.0]},'anchor':{'default':reel['centre_in_cutout']}}
        x+=float(rng.uniform(560,980))
    hg=hand_samples(tg['ticks']); hh=hand_samples(th['ticks']); HA=('asset','anchor','fist','angle','src')
    hand={'id':'hand','opinions':{'/World/Crank/Fist':{a:{'samples':hg[a]} for a in HA}}}
    phys={'id':'physics','opinions':phys_samples(tg['ticks']),'note':'time samples computed by build/world.py under build/law.py from the gentle execution (all ticks)'}
    ct=W.COMMAND_TICK
    def after(d): return {p:{a:{'samples':{t:v for t,v in s['samples'].items() if t>ct}} for a,s in v.items()} for p,v in d.items()}
    var={'id':'variant','variantSet':'crank2','selection':'hard','variants':{
        'gentle':{'opinions':{}},
        'hard':{'opinions':{**after(phys_samples(th['ticks'])),'/World/Crank/Fist':{a:{'samples':{t:v for t,v in hh[a].items() if t>ct}} for a in HA}}}}}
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
    # flatten the inheritance: /World/Crank follows /World/Black + offset -> world samples for pulley, bar, chain, fist, sleeve
    bt=prims['/World/Black']['translate']['timeSamples']; rot=prims['/World/Black']['rotate']['timeSamples']; C=prims['/World/Crank']; off=C['offset']
    piv=[[round(b[0]+off[0],3),round(b[1]+off[1],3)] for b in bt]
    prims['/World/Crank/Pulley']['translate']={'timeSamples':piv}
    prims['/World/Chain']['translate']={'timeSamples':bt}; prims['/World/Chain']['phase']={'timeSamples':[round(W.RB*r,3) for r in rot]}
    H=prims['/World/Crank/Fist']; ts=lambda v:v['timeSamples'] if isinstance(v,dict) else [v]*(N+1)
    grip=[[round(p[0]+RCR*math.cos(a),3),round(p[1]+RCR*math.sin(a),3)] for p,a in zip(piv,ts(H['angle']))]
    H['translate']={'timeSamples':grip}                       # the image's anchor (the grip) sits here
    prims['/World/Crank/Bar']['a']={'timeSamples':piv}; prims['/World/Crank/Bar']['b']={'timeSamples':grip}
    tr=[]; ro=[]
    for p,g,an,fi in zip(piv,grip,ts(H['anchor']),ts(H['fist'])):
        F=[g[0]+fi[0]-an[0],g[1]+fi[1]-an[1]]; S=[p[0]+C['shoulder'][0],p[1]+C['shoulder'][1]]; d=math.hypot(S[0]-F[0],S[1]-F[1]); u=[(S[0]-F[0])/d,(S[1]-F[1])/d]
        tr.append([round(F[0]+u[0]*C['cuff'],3),round(F[1]+u[1]*C['cuff'],3)]); ro.append(round(math.atan2(u[1],u[0]),5))
    prims['/World/Crank/Sleeve']['translate']={'timeSamples':tr}; prims['/World/Crank/Sleeve']['rotate']={'timeSamples':ro}
    camera={s:{'timeSamples':[resolve(layers,order,'/Camera',s,t,selection) for t in range(N+1)]} for s in ('WIDE','CLOSE')}
    scene=dict(schema='iow-card03-turn-scene/1',fps=24,ticks=N,frame=[960,960],paper=PAPER,camera_reference=A,
        projection='screen = C + zoom * ((w - A) - (cam - A)/depth), C = frame centre; depth from the prim\'s plane (ratio = 1/depth)',
        planes=PLANES,draw_order='planes by order; within a plane by the prim attribute z',
        layer_stack=[dict(id=i,strength=k) for k,i in enumerate(order)],variant_selection={'crank2':selection},
        composition_rule=__doc__,prims=prims,camera=camera,edits=EDITS,command_tick=W.COMMAND_TICK,
        relations_not_in_this_file=['the law (damped one-sided pendulum, build/law.py): time samples are its results, a consumer cannot re-derive or extend them',
            'rolling without slipping (x = R * theta) and the chain ratio between crank turns and disc angle (pulley r / disc R)','the rigid crank: grip = pulley + crank_length*(cos,sin)(angle); the sleeve aim at the shoulder: only their samples are here',
            'the crank phase measured from the footage; the event log and live command (world/*.trace.json)',
            'the camera follow rule (cam += 0.25*(target-cam), leash 60 px, figure framed 150 px right of card position); only its samples are here',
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
    print(out,os.path.getsize(out),'pivot offset',scene['prims']['/World/Crank']['offset'],'pulley r',RP)
