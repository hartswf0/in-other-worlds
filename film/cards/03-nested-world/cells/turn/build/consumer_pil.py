"""Consumer 2 (PIL), written separately from render.py: reads scene.json, places every prim, draws sampled ticks.
It interprets: prim type, plane ratio, translate/centre/anchor/scale/asset time samples, camera samples, edits, draw order.
It does not interpret (and could not): the law, the gear, the crank phase, the follow rule, the reserved rule, sound.
usage: python3 consumer_pil.py -> world/consumer_pil.json, sources/turn/frames-pil/"""
import json, os, sys
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); OUT=os.path.join(CELL,'..','..','sources','turn','frames-pil')
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else f'{CELL}/scene.json')); os.makedirs(OUT,exist_ok=True)
Wd,Ht=S['frame']; Ax,Ay=S['camera_reference']; K=2
def at(v,t): return v['timeSamples'][t] if isinstance(v,dict) else v
def station(t):
    return next((e['station'] for e in S['edits']['film'] if e['ticks'][0]<=t<e['ticks'][1]),S['edits']['film'][-1]['station'])
def place(plane,wx,wy,cam):
    rho=S['planes'][plane]['ratio']; cx,cy,z=cam
    return Wd/2+z*(wx-Ax)-z*rho*(cx-Ax), Ht/2+z*(wy-Ay)-z*rho*(cy-Ay)
imgs={}
def draw(t):
    cam=S['camera'][station(t)]['timeSamples'][t]; z=cam[2]
    im=Image.new('RGB',(Wd*K,Ht*K),tuple(S['paper'])); d=ImageDraw.Draw(im); rec={}
    names=sorted(S['prims'],key=lambda p:(S['planes'][S['prims'][p]['plane']]['order'],p) if 'plane' in S['prims'][p] else (-1,p))
    for name in names:
        P=S['prims'][name]; kind=P.get('type')
        if kind=='disc':
            x,y=place(P['plane'],*at(P['translate'],t),cam); r=P['r']*z; rec[name]=[x,y,z]
            d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K-1,(y+r)*K-1],fill=tuple(P['colour']))
        elif kind=='segment':
            a=place(P['plane'],*at(P['a'],t),cam); b=place(P['plane'],*at(P['b'],t),cam); rec[name]=[a[0],a[1],z,b[0],b[1]]
            d.line([a[0]*K,a[1]*K,b[0]*K,b[1]*K],fill=tuple(P['colour']),width=int(round(P['width']*z*K)))
        elif kind=='groundline':
            x,y=place(P['plane'],0.0,P['y'],cam); rec[name]=[x,y,z]
            d.rectangle([0,y*K,Wd*K,(y+P['thickness']*z)*K-1],fill=tuple(P['colour']))
            sp=P['notch_every']*z; k=int((0-x)//sp)-1
            while x+k*sp<Wd+sp:
                xx=x+k*sp; d.rectangle([(xx-2*z)*K,y*K,(xx+2*z)*K-1,(y+(P['thickness']+P['notch_len'])*z)*K-1],fill=tuple(P['colour'])); k+=1
        elif kind=='image':
            f=at(P['asset'],t)
            if f not in imgs: imgs[f]=Image.open(os.path.join(CELL,f)).convert('RGBA')
            if 'centre' in P:
                c=place(P['plane'],*P['centre'],cam); s=z*P['scale']; x=c[0]-P['anchor'][0]*s; y=c[1]-P['anchor'][1]*s
            else:
                x,y=place(P['plane'],*at(P['translate'],t),cam); s=z*P['scale']
            rec[name]=[x,y,s]
            src=imgs[f]; w,h=int(round(src.width*s*K)),int(round(src.height*s*K))
            if x*K<Wd*K and y*K<Ht*K and x*K+w>0 and y*K+h>0:
                r=src.resize((w,h),Image.BILINEAR); im.paste(r,(int(round(x*K)),int(round(y*K))),r)
    return im.resize((Wd,Ht),Image.BOX),rec
ticks=sorted(set(list(range(0,S['ticks'],12))+[S['command_tick'],S['edits']['film'][0]['ticks'][1]-1,S['edits']['film'][0]['ticks'][1],S['ticks']-1]))
res={}
for t in ticks:
    im,rec=draw(t); im.save(f'{OUT}/q{t:04d}.png'); res[t]=rec
json.dump(dict(consumer='PIL',ticks=ticks,transforms=res),open(f'{CELL}/world/consumer_pil.json','w'))
print('PIL consumer drew',len(ticks),'ticks')
