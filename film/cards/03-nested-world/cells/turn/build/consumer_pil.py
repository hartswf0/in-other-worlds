"""Consumer 2 (PIL), written separately from render.py: reads scene.json, places every prim, draws sampled ticks.
Placement is derived differently from consumer 1: it never reads planes[].ratio. It treats each plane as a card at its declared DEPTH in front of
a pinhole camera that slides sideways: a camera move of d shifts a card at depth D by d/D on the picture plane (similar triangles).
It interprets: prim type, plane depth and order, z, translate/anchor/scale/rotate/asset samples, spans/phase, polys, camera samples, edits.
It does not interpret (and could not): the law, the chain ratio, the crank phase, the follow rule, the reserved rule, sound.
usage: python3 consumer_pil.py -> world/consumer_pil.json, sources/turn/frames-pil/"""
import json, os, sys, math
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); OUT=os.path.join(CELL,'..','..','sources','turn','frames-pil')
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else f'{CELL}/scene.json')); os.makedirs(OUT,exist_ok=True)
Wd,Ht=S['frame']; Ax,Ay=S['camera_reference']; K=4
def at(v,t): return v['timeSamples'][t] if isinstance(v,dict) else v
def station(t):
    return next((e['station'] for e in S['edits']['film'] if e['ticks'][0]<=t<e['ticks'][1]),S['edits']['film'][-1]['station'])
def place(plane,wx,wy,cam):
    D=S['planes'][plane]['depth']; cx,cy,z=cam
    px=(wx-Ax)-(cx-Ax)/D; py=(wy-Ay)-(cy-Ay)/D          # picture-plane position of the card point after the camera slide
    return Wd/2+z*px, Ht/2+z*py
imgs={}
def draw(t):
    cam=S['camera'][station(t)]['timeSamples'][t]; z=cam[2]
    im=Image.new('RGB',(Wd*K,Ht*K),tuple(S['paper'])); d=ImageDraw.Draw(im); rec={}
    drawn=[p for p in S['prims'] if 'plane' in S['prims'][p]]
    for name in sorted(drawn,key=lambda p:(S['planes'][S['prims'][p]['plane']]['order'],S['prims'][p].get('z',0),p)):
        P=S['prims'][name]; kind=P.get('type'); col=tuple(P['colour']) if 'colour' in P else None
        if kind=='disc':
            x,y=place(P['plane'],*at(P['translate'],t),cam); r=P['r']*z; rec[name]=[x,y,z]
            d.ellipse([(x-r)*K-0.5,(y-r)*K-0.5,(x+r)*K-0.5,(y+r)*K-0.5],fill=col)
        elif kind=='segment':
            a=place(P['plane'],*at(P['a'],t),cam); b=place(P['plane'],*at(P['b'],t),cam); rec[name]=[a[0],a[1],z,b[0],b[1]]
            d.line([a[0]*K,a[1]*K,b[0]*K,b[1]*K],fill=col,width=int(round(P['width']*z*K)))
        elif kind=='band':
            x,y=place(P['plane'],0.0,P['y'],cam); rec[name]=[x,y,z]; d.rectangle([0,y*K,Wd*K,(y+P['thickness']*z)*K-1],fill=col)
        elif kind=='polys':
            x,y=place(P['plane'],0.0,0.0,cam); rec[name]=[x,y,z]
            for poly in P['polys']:
                pts=[((x+z*v[0])*K,(y+z*v[1])*K) for v in poly]
                if max(p[0] for p in pts)>0 and min(p[0] for p in pts)<Wd*K: d.polygon(pts,fill=col)
        elif kind=='dashes':
            x,y=place(P['plane'],*at(P['translate'],t),cam); ph=at(P['phase'],t)*z; rec[name]=[x,y,z,ph]; per=P['period']*z
            for a,b,sg in P['spans']:
                a=(x+z*a[0],y+z*a[1]); b=(x+z*b[0],y+z*b[1]); L=math.dist(a,b); u=((b[0]-a[0])/L,(b[1]-a[1])/L)
                d.line([a[0]*K,a[1]*K,b[0]*K,b[1]*K],fill=col,width=int(round(P['core']*z*K)))
                q=(sg*ph)%per-per
                while q<L:
                    q0,q1=max(0.0,q),min(L,q+P['dash']*z)
                    if q1>q0: d.line([(a[0]+u[0]*q0)*K,(a[1]+u[1]*q0)*K,(a[0]+u[0]*q1)*K,(a[1]+u[1]*q1)*K],fill=col,width=int(round(P['width']*z*K)))
                    q+=per
        elif kind=='image':
            f=at(P['asset'],t)
            if f not in imgs: imgs[f]=Image.open(os.path.join(CELL,f)).convert('RGBA')
            x,y=place(P['plane'],*at(P['translate'],t),cam); s=z*P['scale']; rot=at(P.get('rotate',0.0),t); an=at(P['anchor'],t); rec[name]=[x,y,s,rot]
            # inverse map: output px (X,Y) -> source px; source = R(-rot)/(s*K) * (out - anchor_screen*K) + anchor
            k=s*K; c,sn=math.cos(rot)/k,math.sin(rot)/k
            co=(c,sn,an[0]-(c*x*K+sn*y*K), -sn,c,an[1]-(-sn*x*K+c*y*K))
            lay=imgs[f].transform((Wd*K,Ht*K),Image.AFFINE,co,resample=Image.BILINEAR); im.paste(lay,(0,0),lay)
    return im.resize((Wd,Ht),Image.BOX),rec
ct=S['edits']['film'][0]['ticks'][1]
ticks=sorted(set(list(range(0,S['ticks'],19))+[S['command_tick'],ct-1,ct,S['ticks']-1]))
res={}
for t in ticks:
    im,rec=draw(t); im.save(f'{OUT}/q{t:04d}.png'); res[t]=rec
json.dump(dict(consumer='PIL',placement='pinhole, from plane depth (planes[].ratio not read)',ticks=ticks,transforms=res),open(f'{CELL}/world/consumer_pil.json','w'))
print('PIL consumer drew',len(ticks),'ticks')
