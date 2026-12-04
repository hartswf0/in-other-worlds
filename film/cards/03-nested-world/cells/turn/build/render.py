"""Consumer 1 (cv2): renders scene.json. It reads only scene.json and the assets it names; it knows nothing of the law.
usage: python3 render.py [scene.json] [edit] [outdir] [--ticks a,b,c] [--skip path-prefix,...]"""
import json, os, sys, math
import numpy as np, cv2
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SS=2; _cache={}
def val(attr,t): return attr['timeSamples'][t] if isinstance(attr,dict) and 'timeSamples' in attr else attr
def station_at(scene,edit,t):
    for e in scene['edits'][edit]:
        if e['ticks'][0]<=t<e['ticks'][1]: return e['station']
    return scene['edits'][edit][-1]['station']
def project(scene,plane,w,cam):
    A=scene['camera_reference']; r=scene['planes'][plane]['ratio']; z=cam[2]; C=(scene['frame'][0]/2,scene['frame'][1]/2)
    return (C[0]+z*((w[0]-A[0])-r*(cam[0]-A[0])), C[1]+z*((w[1]-A[1])-r*(cam[1]-A[1])))
def transforms(scene,t,station):
    """screen-space transform of every prim: path -> dict(x,y,s) (s = px per world px)"""
    cam=scene['camera'][station]['timeSamples'][t]; out={}
    for p,pr in scene['prims'].items():
        ty=pr.get('type')
        if ty=='disc': x,y=project(scene,pr['plane'],val(pr['translate'],t),cam); out[p]=dict(x=x,y=y,s=cam[2])
        elif ty=='image':
            if 'centre' in pr:
                c=project(scene,pr['plane'],pr['centre'],cam); k=cam[2]*pr['scale']; out[p]=dict(x=c[0]-pr['anchor'][0]*k,y=c[1]-pr['anchor'][1]*k,s=k)
            else:
                c=project(scene,pr['plane'],val(pr['translate'],t),cam); out[p]=dict(x=c[0],y=c[1],s=cam[2]*pr['scale'])
        elif ty=='segment':
            a=project(scene,pr['plane'],val(pr['a'],t),cam); b=project(scene,pr['plane'],val(pr['b'],t),cam); out[p]=dict(x=a[0],y=a[1],x2=b[0],y2=b[1],s=cam[2])
        elif ty=='groundline': o=project(scene,pr['plane'],(0.0,pr['y']),cam); out[p]=dict(x=o[0],y=o[1],s=cam[2])
    return out
def asset(path):
    if path not in _cache: _cache[path]=cv2.imread(os.path.join(CELL,path),cv2.IMREAD_UNCHANGED)
    return _cache[path]
def paste(canvas,rgba,x,y,s):
    """continuous coords: the cut-out's top-left corner at (x,y) px, scale s. Only the covered region is warped."""
    Hc,Wc=canvas.shape[:2]; k=s*SS; h,w=rgba.shape[:2]
    if k<1: rgba=cv2.resize(rgba,(max(1,int(round(w*k))),max(1,int(round(h*k)))),interpolation=cv2.INTER_AREA); k=1.0; h,w=rgba.shape[:2]
    x0=int(math.floor(x*SS))-1; y0=int(math.floor(y*SS))-1; x1=int(math.ceil(x*SS+w*k))+1; y1=int(math.ceil(y*SS+h*k))+1
    cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(Wc,x1),min(Hc,y1)
    if cx1<=cx0 or cy1<=cy0: return
    # pixel-centre convention: source centre (i+0.5) -> dest (x*SS + (i+0.5)*k); dest index = that - 0.5
    M=np.float32([[k,0,x*SS+0.5*k-0.5-cx0],[0,k,y*SS+0.5*k-0.5-cy0]])
    wp=cv2.warpAffine(rgba,M,(cx1-cx0,cy1-cy0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    a=wp[:,:,3:4].astype(np.float32)/255; reg=canvas[cy0:cy1,cx0:cx1]; reg[:]=(reg*(1-a)+wp[:,:,:3]*a+0.5).astype(np.uint8)
def bgr(c): return (int(c[2]),int(c[1]),int(c[0]))
def render(scene,t,station,skip=()):
    Wd,Ht=scene['frame']; canvas=np.zeros((Ht*SS,Wd*SS,3),np.uint8); canvas[:]=bgr(scene['paper'])
    T=transforms(scene,t,station); prims=scene['prims']
    order=sorted(T,key=lambda p:(scene['planes'][prims[p]['plane']]['order'],p))
    for p in order:
        if any(p.startswith(s) for s in skip): continue
        pr=prims[p]; tr=T[p]; ty=pr['type']
        if ty=='disc': cv2.circle(canvas,(int(round((tr['x']*SS-0.5)*16)),int(round((tr['y']*SS-0.5)*16))),int(round(pr['r']*tr['s']*SS*16)),bgr(pr['colour']),-1,cv2.LINE_AA,4)
        elif ty=='image': paste(canvas,asset(val(pr['asset'],t)),tr['x'],tr['y'],tr['s'])
        elif ty=='segment': cv2.line(canvas,(int(round((tr['x']*SS-0.5)*16)),int(round((tr['y']*SS-0.5)*16))),(int(round((tr['x2']*SS-0.5)*16)),int(round((tr['y2']*SS-0.5)*16))),bgr(pr['colour']),int(round(pr['width']*tr['s']*SS)),cv2.LINE_AA,4)
        elif ty=='groundline':
            s=tr['s']; y0=tr['y']; th=pr['thickness']*s
            cv2.rectangle(canvas,(0,int(round(y0*SS))),(Wd*SS,int(round((y0+th)*SS))-1),bgr(pr['colour']),-1)
            sp=pr['notch_every']*s; k0=math.floor((0-tr['x'])/sp)-1
            for k in range(k0,k0+int(Wd/sp)+4):
                x=tr['x']+k*sp
                cv2.rectangle(canvas,(int(round((x-2*s)*SS)),int(round(y0*SS))),(int(round((x+2*s)*SS))-1,int(round((y0+th+pr['notch_len']*s)*SS))-1),bgr(pr['colour']),-1)
    return cv2.resize(canvas,(Wd,Ht),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    args=[a for a in sys.argv[1:] if not a.startswith('--')]; opt={a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if a.startswith('--')}
    sp=args[0] if args else f'{CELL}/scene.json'; edit=args[1] if len(args)>1 else 'film'
    out=args[2] if len(args)>2 else os.path.join(CELL,'..','..','sources','turn','frames-render'); os.makedirs(out,exist_ok=True)
    scene=json.load(open(sp)); ticks=[int(x) for x in opt['--ticks'].split(',')] if '--ticks' in opt else range(scene['ticks'])
    skip=tuple(opt['--skip'].split(',')) if '--skip' in opt else ()
    for t in ticks: cv2.imwrite(f'{out}/p{t:04d}.png',render(scene,t,station_at(scene,edit,t),skip))
    print('rendered',len(list(ticks)),'->',out)
