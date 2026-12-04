"""The things of this cell as data for the instrument: the two paper discs (from cells/put/world.json) and the held-out cut-outs (layers/objects.json)."""
import os,json,math,cv2,numpy as np,draw
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); CARD=os.path.dirname(os.path.dirname(CELL)); PUT=os.path.join(CARD,'cells','put')
WO={o['id']:o for o in json.load(open(os.path.join(PUT,'world.json')))['objects']}
B={'id':'black','r':WO['black']['r'],'hollow_r':WO['hollow']['r'],'colour':WO['black']['colour'],'hollow_colour':WO['hollow']['colour']}
O={'id':'ochre','r':WO['ochre']['r'],'hollow_r':WO['middle']['r'],'colour':WO['ochre']['colour'],'hollow_colour':WO['middle']['colour']}
OBJ=json.load(open(os.path.join(CELL,'layers','objects.json')))
def thing(n):
    o=OBJ[n]; k=o['stage_scale']; m=o['measured']; cx,cy=m['centre_src']
    t={'id':n,'r':o['r_stage'],'r_ground':round((m['bbox'][3]-cy)*k,2),'r_rim':round((cy-m['bbox'][1])*k,2),'img':n,'img_scale':k,'img_c':o['centre_in_cutout'],'hollow_r':o['hollow_r_stage']}
    if 'hollow' in m: t['hollow_off']=[(m['hollow']['centre_src'][0]-cx)*k,(m['hollow']['centre_src'][1]-cy)*k]
    # where a pinching hand meets the thing: distance from its centre to the matte edge along the grip direction (measured)
    M=cv2.imread(os.path.join(CELL,o['matte']),0); nx,ny=math.sin(math.radians(-38)),-math.cos(math.radians(-38)); d=0.0
    while True:
        x,y=int(round(cx+nx*(d+1))),int(round(cy+ny*(d+1)))
        if not(0<=x<M.shape[1] and 0<=y<M.shape[0]) or (M[y,x]==0 and d>3 and not M[int(round(cy+ny*(d+6))) if 0<=int(round(cy+ny*(d+6)))<M.shape[0] else 0,min(M.shape[1]-1,max(0,int(round(cx+nx*(d+6)))))]): break
        d+=1
    t['r_grip']=round(min(d*k,t['r']),2)
    return t
TH={n:thing(n) for n in OBJ}; THINGS={'black':B,'ochre':O,**TH}
IMAGES={n:draw.load_rgba(os.path.join(CELL,'layers',n+'.png')) for n in OBJ}
HANDFILES={'hand_'+n:os.path.join(PUT,'layers','hand_%s.png'%n) for n in ('forearm','palm','thumb','fingers')}
for k,p in HANDFILES.items(): IMAGES[k]=draw.load_rgba(p)
