"""Consumer 1 (cv2): renders scene.json. It reads only scene.json and the assets it names; it knows nothing of the law.
usage: python3 render.py [scene.json] [edit] [outdir] [--ticks=a,b,c] [--skip=path-prefix,...] [--only=plane,...]"""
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
def transforms(scene,t,station,cam=None):
    """screen-space transform of every drawn prim: path -> dict(x,y,s[,rot][,x2,y2])"""
    cam=cam or scene['camera'][station]['timeSamples'][t]; out={}
    for p,pr in scene['prims'].items():
        ty=pr.get('type'); pl=pr.get('plane')
        if ty=='disc': x,y=project(scene,pl,val(pr['translate'],t),cam); out[p]=dict(x=x,y=y,s=cam[2])
        elif ty=='image':
            c=project(scene,pl,val(pr['translate'],t),cam); out[p]=dict(x=c[0],y=c[1],s=cam[2]*pr['scale'],rot=val(pr.get('rotate',0.0),t))
        elif ty=='segment':
            a=project(scene,pl,val(pr['a'],t),cam); b=project(scene,pl,val(pr['b'],t),cam); out[p]=dict(x=a[0],y=a[1],x2=b[0],y2=b[1],s=cam[2])
        elif ty in ('band','polys'): o=project(scene,pl,(0.0,pr.get('y',0.0)),cam); out[p]=dict(x=o[0],y=o[1],s=cam[2])
        elif ty=='dashes': o=project(scene,pl,val(pr['translate'],t),cam); out[p]=dict(x=o[0],y=o[1],s=cam[2],phase=val(pr['phase'],t)*cam[2])
    return out
def asset(path):
    if path not in _cache: _cache[path]=cv2.imread(os.path.join(CELL,path),cv2.IMREAD_UNCHANGED)
    return _cache[path]
def paste(canvas,rgba,x,y,s,rot,anchor):
    """the cut-out's anchor pixel lands at screen (x,y); scale s, rotation rot (rad, clockwise on screen)."""
    Hc,Wc=canvas.shape[:2]; k=s*SS; co,si=math.cos(rot)*k,math.sin(rot)*k; ax,ay=anchor[0]-0.5,anchor[1]-0.5   # pixel-centre convention
    M=np.float32([[co,-si,x*SS-0.5-(co*ax-si*ay)],[si,co,y*SS-0.5-(si*ax+co*ay)]])
    h,w=rgba.shape[:2]; cs=cv2.transform(np.float32([[[0,0],[w,0],[w,h],[0,h]]]),M)[0]
    x0,y0=np.floor(cs.min(0)).astype(int)-2; x1,y1=np.ceil(cs.max(0)).astype(int)+2
    cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(Wc,x1),min(Hc,y1)
    if cx1<=cx0 or cy1<=cy0: return
    M[0,2]-=cx0; M[1,2]-=cy0
    wp=cv2.warpAffine(rgba,M,(int(cx1-cx0),int(cy1-cy0)),flags=cv2.INTER_AREA if k<0.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    a=wp[:,:,3:4].astype(np.float32)/255; reg=canvas[cy0:cy1,cx0:cx1]; reg[:]=(reg*(1-a)+wp[:,:,:3]*a+0.5).astype(np.uint8)
def bgr(c): return (int(c[2]),int(c[1]),int(c[0]))
def P16(x,y): return (int(round((x*SS-0.5)*16)),int(round((y*SS-0.5)*16)))
def render(scene,t,station,skip=(),only=None,cam=None):
    Wd,Ht=scene['frame']; canvas=np.zeros((Ht*SS,Wd*SS,3),np.uint8); canvas[:]=bgr(scene['paper'])
    T=transforms(scene,t,station,cam); prims=scene['prims']
    order=sorted(T,key=lambda p:(scene['planes'][prims[p]['plane']]['order'],prims[p].get('z',0),p))
    for p in order:
        pr=prims[p]; tr=T[p]; ty=pr['type']; s=tr['s']
        if any(p.startswith(k) for k in skip) or (only and pr['plane'] not in only): continue
        if ty=='disc': cv2.circle(canvas,P16(tr['x'],tr['y']),int(round(pr['r']*s*SS*16)),bgr(pr['colour']),-1,cv2.LINE_AA,4)
        elif ty=='image': paste(canvas,asset(val(pr['asset'],t)),tr['x'],tr['y'],s,tr['rot'],val(pr['anchor'],t))
        elif ty=='segment': cv2.line(canvas,P16(tr['x'],tr['y']),P16(tr['x2'],tr['y2']),bgr(pr['colour']),int(round(pr['width']*s*SS)),cv2.LINE_AA,4)
        elif ty=='band': cv2.rectangle(canvas,(0,int(round(tr['y']*SS))),(Wd*SS,int(round((tr['y']+pr['thickness']*s)*SS))-1),bgr(pr['colour']),-1)
        elif ty=='polys':
            for poly in pr['polys']:
                xs=[tr['x']+s*v[0] for v in poly]
                if max(xs)<-5 or min(xs)>Wd+5: continue
                cv2.fillPoly(canvas,[np.int32([P16(tr['x']+s*v[0],tr['y']+s*v[1]) for v in poly])],bgr(pr['colour']),cv2.LINE_AA,4)
        elif ty=='dashes':
            per=pr['period']*s; dash=pr['dash']*s
            for a,b,sg in pr['spans']:
                ax,ay=tr['x']+s*a[0],tr['y']+s*a[1]; bx,by=tr['x']+s*b[0],tr['y']+s*b[1]; L=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/L,(by-ay)/L
                cv2.line(canvas,P16(ax,ay),P16(bx,by),bgr(pr['colour']),int(round(pr['core']*s*SS)),cv2.LINE_AA,4)
                d=(sg*tr['phase'])%per-per
                while d<L:
                    d0,d1=max(0.0,d),min(L,d+dash)
                    if d1>d0: cv2.line(canvas,P16(ax+ux*d0,ay+uy*d0),P16(ax+ux*d1,ay+uy*d1),bgr(pr['colour']),int(round(pr['width']*s*SS)),cv2.LINE_AA,4)
                    d+=per
    return cv2.resize(canvas,(Wd,Ht),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    args=[a for a in sys.argv[1:] if not a.startswith('--')]; opt={a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if a.startswith('--')}
    sp=args[0] if args else f'{CELL}/scene.json'; edit=args[1] if len(args)>1 else 'film'
    out=args[2] if len(args)>2 else os.path.join(CELL,'..','..','sources','turn','frames-render'); os.makedirs(out,exist_ok=True)
    scene=json.load(open(sp)); ticks=[int(x) for x in opt['--ticks'].split(',')] if '--ticks' in opt else range(scene['ticks'])
    skip=tuple(opt['--skip'].split(',')) if '--skip' in opt else (); only=opt['--only'].split(',') if '--only' in opt else None
    for t in ticks: cv2.imwrite(f'{out}/p{t:04d}.png',render(scene,t,station_at(scene,edit,t),skip,only))
    print('rendered',len(list(ticks)),'->',out)
