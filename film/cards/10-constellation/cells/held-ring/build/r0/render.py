#!/usr/bin/env python3
"""render.py (cell held-ring). Two stages, kept apart on purpose:
  package(): runs the band (stage.py) with PRESS's grip read from the child's exposure sheet, and writes the SCENE PACKAGE
             package/scene.json (B20 node graph: pegs, drawing substitutions, exposure sheet at 24 fps, anchors, cameras,
             composite order, dependency hashes) + package/band.npz (per-frame band log).
  render():  reads ONLY the package and layers/, builds a scene graph per frame (B26: containers, 3x3 transform matrices,
             alpha masks, z-order and pivot contracts asserted), writes frames and metrics.
usage: render.py package | render.py render <outdir> | render.py all"""
import numpy as np, cv2, json, os, sys, math, hashlib, time, resource
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'..','..'))
sys.path.insert(0,HERE)
LAY=os.path.join(CELL,'layers'); PKG=os.path.join(CELL,'package'); SRCOUT=os.path.join(CARD,'sources','held-ring')
PAPER=(251,244,232); INK=(30,30,24); W=960; S0=960/361.0; NF=384; LINE=1.6
SHOTS=[dict(id='A',f0=0,f1=84,cam='close_fire'),dict(id='B',f0=84,f1=192,cam='wide'),dict(id='C',f0=192,f1=240,cam='close_fire'),
       dict(id='D',f0=240,f1=264,cam='wide'),dict(id='E',f0=264,f1=300,cam='close_child'),dict(id='F',f0=300,f1=324,cam='wide'),
       dict(id='G',f0=324,f1=354,cam='close_child'),dict(id='H',f0=354,f1=384,cam='wide')]
ZORDER=['band','halt','mark','fire','child']          # z contract, back to front
# height on the card follows the disc radii 23.5 : 13.8 : 9.5 : 6.6 (x2.8 card px)
HOLD=dict(fire=dict(op='HAUL',flip=True, rot=-50.0,height=65.8,src_h=198.0),
          halt=dict(op='HALT',flip=True, rot=0.0,  height=38.6,src_h=290.0),
          mark=dict(op='MARK',flip=False,rot=0.0,  height=26.6,src_h=96.0),
          child=dict(op='PRESS',flip=True,rot=0.0, height=18.5,src_h=190.0))
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
def pingpong(seq,k): n=len(seq); k%= (2*n-2); return seq[k] if k<n else seq[2*n-2-k]

def exposure():
    """exposure sheet: for each film frame, the drawing (source frame number) of each holder"""
    cut=json.load(open(f'{LAY}/cutouts.json')); have={w:[d['frame'] for d in cut[w]] for w in cut}
    X={w:[] for w in HOLD}
    fire=have['fire']; mark=[f for f in have['mark'] if f<=50]; halt=[f for f in have['halt'] if f<=22]
    for f in range(NF):
        hauling=(f<84) or (192<=f<264) or (280<=f<372)
        X['fire'].append(pingpong(fire,f if hauling else f//2))                     # on ones while hauling, on twos otherwise
        X['mark'].append(pingpong(mark,f if 96<=f<150 else f//2))
        X['halt'].append(halt[min(max((f-6)//2,0),len(halt)-1)] if f<60 else pingpong(halt[-4:],(f-60)//4))   # the arm goes up once, then small life on fours
        if f<264: c=pingpong(list(range(52,61)),f//2+8)
        elif f<300: c=60-(f-264)                                                   # REVERSED source order 60..25: the palm comes off and the child turns to the door
        elif f<324: c=24-(f-300)//2                                                # still reversed, on twos: turned away
        elif f<354: c=30+(f-324)                                                   # forward source order 30..59: the palm goes back up
        else: c=60
        X['child'].append(int(c))
    return X
CHILD_UP=46            # from source frame 46 the tracked hand is up on the door (layers/cutouts.json hand_src); below it the palm is down

def package():
    import stage
    os.makedirs(PKG,exist_ok=True)
    X=exposure()
    cut=json.load(open(f'{LAY}/cutouts.json')); rec={w:{d['frame']:d for d in cut[w]} for w in cut}
    hs=np.array([rec['child'][f]['hand_src'] for f in range(50,61)]); CH_PIV=[float(np.median(hs[:,0])),float(np.median(hs[:,1]))]
    # PRESS's grip is READ FROM THE FOOTAGE: the palm is on the line iff the child's matte comes within 6 source px of the hold point
    pd={}
    for fr in sorted(set(X['child'])):
        d=rec['child'][fr]; a=cv2.imread(f'{LAY}/child/{fr:04d}.png',cv2.IMREAD_UNCHANGED)[...,3]>127; ys,xs=np.nonzero(a)
        pd[fr]=float(np.sqrt(((xs+d['bbox'][0]-CH_PIV[0])**2+(ys+d['bbox'][1]-CH_PIV[1])**2).min()))
    press=[pd[c]<=6.0 for c in X['child']]
    L=stage.run(press_holds=press)
    pegs={w:[] for w in HOLD}; node=L['node']
    body={'child':None}
    for f in range(NF):
        x=L['x'][f]; g=L['grip'][f]
        for w,h in HOLD.items():
            op=h['op']; i=node[op]; home=stage.node_home(i); rot=h['rot']
            if w=='fire':
                if g[op]: pos=x[i]; out=float((x[i]-home)@stage.radial(i)); rot=h['rot']-0.9*out      # leans back as far as the line lets him go
                else: u=stage.ease(stage.ramp(f,4,stage.TAKE)); pos=home+stage.radial(i)*14*(1-u)     # AUTHORED walk-in before taking hold
            elif w=='mark':
                pos=x[L['n'][f]-1] if not L['joined'][f] else x[0]
            elif w=='child':
                if g[op]: pos=x[i]; body['child']=pos.copy()
                else: pos=body['child'] if body['child'] is not None else home               # stands where it stood when the palm came off
                if (not g[op]) and f>=324:                                                    # AUTHORED reach: steps toward where the line now is
                    u=stage.ease(stage.ramp(f,324,340)); pos=(1-u)*body['child']+u*x[i]
            else: pos=x[i]
            d=rec[w][X[w][f]]
            if w=='child': piv=[CH_PIV[0]-d['bbox'][0],CH_PIV[1]-d['bbox'][1]]
            else: piv=d['hand']
            if w=='fire': piv=[piv[0]+13,piv[1]+2]          # by eye: the fist is 13 source px beyond the tracked wrist point
            pegs[w].append(dict(pos=[float(pos[0]),float(pos[1])],rot=float(rot),pivot=[float(piv[0]),float(piv[1])],drawing=int(X[w][f]),gripping=bool(g[op])))
    deps={}
    for w in HOLD:
        for fr in sorted(set(X[w])): p=f'layers/{w}/{fr:04d}.png'; deps[p]=sha(os.path.join(CELL,p))
    np.savez_compressed(f'{PKG}/band.npz',x=L['x'].astype(np.float32),n=np.array(L['n']),joined=np.array(L['joined']),round=np.array(L['round']),
                        grip=np.array([[L['grip'][f][o] for o in ('HAUL','MARK','PRESS','HALT')] for f in range(NF)]),
                        react=np.array([[L['react'][f][o] for o in ('HAUL','MARK','PRESS','HALT')] for f in range(NF)],np.float32))
    cams=dict(wide=dict(scale=S0,centre=[180.5,180.5]),
              close_fire=dict(scale=S0*3.5,centre=[float(stage.node_home(96)[0]+26),float(stage.node_home(96)[1]-2)]),
              close_child=dict(scale=S0*7.0,centre=[float(stage.node_home(20)[0]-5),float(stage.node_home(20)[1]+6)]))
    scene=dict(format=dict(w=W,h=W,fps=24,frames=NF),paper=PAPER,ink=INK,line_card_px=LINE,
        nodes=[dict(id='camera',type='peg',parent=None),dict(id='band',type='drawing-vector',parent='camera',z=10,source='package/band.npz'),
               dict(id='ringmask',type='matte',parent='camera',source='band',rule='inside of the band polygon, eroded 2 px at output; cuts every holder')]+
              [dict(id=f'peg_{w}',type='peg',parent='camera',anchor='grip node of '+HOLD[w]['op']) for w in HOLD]+
              [dict(id=f'draw_{w}',type='drawing-substitution',parent=f'peg_{w}',matte='ringmask',z=20+10*k,flip=HOLD[w]['flip'],
                    scale=HOLD[w]['height']/HOLD[w]['src_h'],library=f'layers/{w}/') for k,w in enumerate(['halt','mark','fire','child'])]+
              [dict(id='composite',type='composite',inputs=ZORDER,order='back to front')],
        zorder=ZORDER,shots=SHOTS,cameras=cams,holders=HOLD,xsheet=X,pegs=pegs,deps=deps,node_of=node,
        band_sha=sha(f'{PKG}/band.npz'),child_grip_rule='PRESS grips iff the child matte comes within 6 source px of the hold point',palm_dist_src_px={str(k):round(v,2) for k,v in pd.items()},press_holds=press)
    json.dump(scene,open(f'{PKG}/scene.json','w'))
    return scene

class Node:                                       # B26: a scene-graph container
    def __init__(s,name,z=0,local=None,parent=None): s.name=name; s.z=z; s.local=np.eye(3) if local is None else local; s.parent=parent; s.children=[]; s.tex=None; s.pivot=None; s.mask=None
    def add(s,c): c.parent=s; s.children.append(c); return c
    def world(s): return s.local if s.parent is None else s.parent.world()@s.local
def T(x,y): m=np.eye(3); m[0,2]=x; m[1,2]=y; return m
def Sc(a,b): m=np.eye(3); m[0,0]=a; m[1,1]=b; return m
def Rt(deg): a=math.radians(deg); m=np.eye(3); m[:2,:2]=[[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]; return m
_tex={}
def tex(w,fr):
    if (w,fr) not in _tex: _tex[(w,fr)]=cv2.imread(f'{LAY}/{w}/{fr:04d}.png',cv2.IMREAD_UNCHANGED)
    return _tex[(w,fr)]

def check_deps(scene):
    bad=[p for p,h in scene['deps'].items() if not os.path.exists(os.path.join(CELL,p)) or sha(os.path.join(CELL,p))!=h]
    if sha(f'{PKG}/band.npz')!=scene['band_sha']: bad.append('package/band.npz')
    ids={n['id'] for n in scene['nodes']}
    for n in scene['nodes']:
        if n.get('parent') and n['parent'] not in ids: bad.append('parent of '+n['id'])
        if n.get('matte') and n['matte'] not in ids: bad.append('matte of '+n['id'])
    return bad

def render(outdir):
    scene=json.load(open(f'{PKG}/scene.json')); bad=check_deps(scene); assert not bad, bad
    B=np.load(f'{PKG}/band.npz'); os.makedirs(outdir,exist_ok=True)
    met=[]; times=[]; hashes=hashlib.sha256()
    for f in range(NF):
        t0=time.perf_counter()
        shot=[s for s in scene['shots'] if s['f0']<=f<s['f1']][0]; cam=scene['cameras'][shot['cam']]
        root=Node('camera',local=T(W/2,W/2)@Sc(cam['scale'],cam['scale'])@T(-cam['centre'][0],-cam['centre'][1]))
        band=root.add(Node('band',z=10)); n=int(B['n'][f]); x=B['x'][f][:n].astype(np.float64)
        Mw=root.world(); scr=(x@Mw[:2,:2].T+Mw[:2,2])
        lw=LINE*cam['scale']
        img=np.full((W,W,3),PAPER[::-1],np.uint8)
        poly=np.round(scr*16).astype(np.int32)
        inside=np.zeros((W,W),np.uint8); cv2.fillPoly(inside,[poly],255,cv2.LINE_8,4)
        k=max(1,int(round(lw/2))); inner=cv2.erode(inside,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1)))   # inside the band's inner edge
        mask_keep=cv2.erode(inside,np.ones((5,5),np.uint8))==0                      # the ring matte: holders exist only outside it
        cv2.polylines(img,[poly],bool(B['joined'][f]),INK[::-1],max(1,int(round(lw))),cv2.LINE_AA,4)
        cover=np.zeros((W,W),np.uint8); order=['band']; piv_err={}; align={}
        for w in ['halt','mark','fire','child']:
            h=scene['holders'][w]; p=scene['pegs'][w][f]; sc=h['height']/h['src_h']*(1/1.5 if False else 1)
            peg=root.add(Node('peg_'+w,z=scene['zorder'].index(w)*10+10,local=T(*p['pos'])@Rt(p['rot'])))
            t=tex(w,p['drawing']); tw=t.shape[1]
            flip=Sc(-1,1)@T(-(tw-1),0) if h['flip'] else np.eye(3)
            pv=np.array([p['pivot'][0],p['pivot'][1],1.0])
            if h['flip']: pvf=flip@pv
            else: pvf=pv
            spr=peg.add(Node('draw_'+w,z=peg.z,local=Sc(sc,sc)@T(-pvf[0],-pvf[1])@flip)); spr.tex=t; spr.pivot=pv
            M=spr.world(); ps=M@pv; anchor=Mw@np.array([p['pos'][0],p['pos'][1],1.0]); piv_err[w]=float(np.linalg.norm(ps[:2]-anchor[:2]))
            col=cv2.warpAffine(t[...,:3],M[:2],(W,W),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            al=cv2.warpAffine(t[...,3],M[:2],(W,W),flags=cv2.INTER_LINEAR,borderValue=0)
            a=(al>=128)                                                            # crisp scissor edge: alpha is 0 or 1 at 960
            if p['gripping']:                                                      # measured: distance from the grip to the nearest opaque pixel of the drawing
                ys,xs=np.nonzero(a); gi=scr[min(scene['node_of'][h['op']],n-1)] if w!='mark' else anchor[:2]
                align[w]=float(np.sqrt(((xs-gi[0])**2+(ys-gi[1])**2).min())) if len(xs) else None
            a&=mask_keep; img[a]=col[a]; cover[a]=255; order.append(w)
        # contracts (B26)
        assert order==scene['zorder'], (f,order)
        assert all(e<1e-6 for e in piv_err.values()), (f,piv_err)
        # reserved absence (B3): the enclosed region inside the band's inner edge, shrunk 6 px
        reg=cv2.erode(inner,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))>0
        if reg.any():
            diff=np.abs(img[reg].astype(np.int32)-np.array(PAPER[::-1])); b3mean=float(diff.mean()); b3cut=int(cover[reg].sum()//255); b3max=int(diff.max())
        else: b3mean=0.0; b3cut=0; b3max=0
        cv2.imwrite(f'{outdir}/{f:04d}.png',img); hashes.update(img.tobytes())
        times.append(time.perf_counter()-t0)
        met.append(dict(f=f,shot=shot['id'],round=float(B['round'][f]),grip=[bool(v) for v in B['grip'][f]],pivot_err=max(piv_err.values()),align_px=align,
                        b3_mean=b3mean,b3_cutout_px=b3cut,b3_max=b3max,region_px=int(reg.sum())))
    res=dict(frames=NF,frames_sha256=hashes.hexdigest(),frame_ms_mean=round(1000*float(np.mean(times)),2),frame_ms_max=round(1000*float(np.max(times)),2),
             peak_rss_mb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,1),per_frame=met)
    return res
if __name__=='__main__':
    cmd=sys.argv[1] if len(sys.argv)>1 else 'all'
    if cmd in ('package','all'): package(); print('package written')
    if cmd in ('render','all'):
        out=sys.argv[2] if len(sys.argv)>2 else os.path.join(SRCOUT,'frames-out')
        r=render(out); json.dump(r,open(os.path.join(CELL,'build','metrics.json') if cmd=='all' else os.path.join(out,'metrics.json'),'w'))
        print({k:v for k,v in r.items() if k!='per_frame'})
