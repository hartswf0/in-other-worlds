#!/usr/bin/env python3
"""render.py: cell four-sheets, 0-11 s of card 10. Run cut.py first. Writes clip.mp4, alt_scale_order.mp4,
atlas/*.json (S120, S121, S046 state), sheet.jpg. Frames go to sources/four-sheets/frames-out (git-ignored)."""
import cv2, numpy as np, json, os, subprocess, math, wave, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','four-sheets')); LAY=CELL+'/layers'
AT=CELL+'/atlas'; os.makedirs(AT,exist_ok=True)
W=960; FPS=24; N=264
PAPER=(232,244,251); INK=(24,30,30)   # BGR of (251,244,232) and (30,30,24) sampled from ref/card.png
SRCFPS={'fire':29.97,'mark':29.97,'child':29.97,'halt':24.0}
CLIPID={'fire':'a1ae303e-48f4-5f26-b72f-95387e00539a','mark':'6022db06-27a3-55ab-a513-03d450c8e5d7','child':'cd47717f-5187-5c9f-a94b-4336c872ccf6','halt':'814e3e9c-8cee-567f-a8b8-63531e36fd1b'}
cuts=json.load(open(LAY+'/cutouts.json'))
atlas=[c for c in cuts if c['set']=='atlas']; holds={w:[c for c in cuts if c['set']=='hold' and c['world']==w] for w in('fire','child')}
# ---- taggings (S046). touch: judged by looking at each gridded frame; scale: measured from the matte.
def touch(c):
    w,f=c['world'],c['source_frame']
    if w=='fire': return 'grip'
    if w=='mark': return 'grip' if f<=21 else 'drag'
    if w=='child': return 'reach' if f<=106 else 'press'
    if w=='halt': return 'reach' if f<=6 else ('press' if f<=26 else 'drag')
for c in atlas:
    c['tag_touch']=touch(c); c['tag_scale']=round(c['h']/(240*c['work_scale']),3)   # cut-out height / source frame height
PH=['reach','press','grip','drag']; WO=['fire','mark','child','halt']
order_touch=sorted(atlas,key=lambda c:(PH.index(c['tag_touch']),c['source_frame']%7,WO.index(c['world']),c['source_t']))
order_touch=sorted(atlas,key=lambda c:(PH.index(c['tag_touch']),WO.index(c['world']),c['source_t']))
# within a touch phase interleave worlds (round robin) so no film runs unbroken
def interleave(lst):
    by={w:[c for c in lst if c['world']==w] for w in WO}; out=[]
    while any(by.values()):
        for w in WO:
            if by[w]: out.append(by[w].pop(0))
    return out
order_touch=sum([interleave([c for c in order_touch if c['tag_touch']==p]) for p in PH],[])
order_scale=sorted(atlas,key=lambda c:(-c['tag_scale'],c['id']))
# ---- helpers
def load(c): return cv2.imread(f"{LAY}/{c['id']}.png",-1)
def paste(cv,rgba,x,y):
    h,w=rgba.shape[:2]; x=int(round(x)); y=int(round(y))
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(W,y+h)
    if x1<=x0 or y1<=y0: return
    p=rgba[y0-y:y1-y,x0-x:x1-x]; a=p[...,3:4].astype(np.float32)/255
    cv[y0:y1,x0:x1]=(cv[y0:y1,x0:x1]*(1-a)+p[...,:3]*a).astype(np.uint8)
def zoomed(c,z,cache={}):
    k=(c['id'],round(z,3))
    if k not in cache:
        im=load(c); cache[k]=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC if z>1 else cv2.INTER_AREA)
    return cache[k]
def line(cv,pts,t):
    cv2.polylines(cv,[np.round(np.array(pts)*8).astype(np.int32)],False,INK,max(1,int(round(t))),cv2.LINE_AA,3)
def sheet(cv,rect,seed):
    x0,y0,x1,y1=rect; r=np.random.RandomState(seed); j=lambda:r.uniform(-7,7)
    P=np.array([(x0+j(),y0+j()),(x1+j(),y0+j()),(x1+j(),y1+j()),(x0+j(),y1+j())])
    cv2.fillPoly(cv,[np.round(P).astype(np.int32)],PAPER); cv2.polylines(cv,[np.round(P*8).astype(np.int32)],True,INK,2,cv2.LINE_AA,3)
# the four pieces of line, each as a function of an anchor point and a scale k (1 = wide card framing)
def piece(w,a,k):
    ax,ay=a
    if w=='fire':   # hose: long straight band, slightly off level, passes through the grip
        d=np.array([math.cos(math.radians(-6)),math.sin(math.radians(-6))]); return [np.array(a)-d*235*k, np.array(a)+d*125*k]
    if w=='mark':   # ink stroke: arc that ends at the marker tip
        R=70*k; cx,cy=ax-R*math.cos(math.radians(-50)),ay-R*math.sin(math.radians(-50))
        return [(cx+R*math.cos(math.radians(t)),cy+R*math.sin(math.radians(t))) for t in np.linspace(-160,-50,40)]
    if w=='child':  # door edge: upright
        return [(ax,ay-62*k),(ax,ay+48*k)]
    if w=='halt':   # kerb: level, stops at the palm
        return [(ax,ay),(ax+224*k,ay)]
SHEET_T={'fire':(30,60,930,900),'mark':(110,90,850,820),'child':(190,40,770,920),'halt':(70,140,890,880)}
ANCH={('fire','body'):((700,470),3.4),('fire','close'):((560,480),6.6),('mark','body'):((700,380),3.2),('mark','close'):((520,430),6.2),
      ('child','body'):((330,400),3.0),('child','close'):((430,480),6.0),('halt','body'):((720,330),2.2),('halt','close'):((520,470),4.4)}
LK={'fire':2.6,'mark':4.2,'child':5.5,'halt':2.4}   # line-piece scale in the torrent (own scale per sheet)
def torrent_frame(c):
    cv=np.full((W,W,3),PAPER,np.uint8); w=c['world']; (a,z)=ANCH[(w,c['kind'])]
    sheet(cv,SHEET_T[w],WO.index(w)); line(cv,piece(w,a,LK[w]),9)
    hx,hy=c['hand_in_crop']; paste(cv,zoomed(c,z),a[0]-hx*z,a[1]-hy*z); return cv
HOLDZ={'fire':((640,470),3.9),'child':((400,480),6.2)}
def hold_frame(w,i):
    seq=holds[w]; c=seq[i]; c0=seq[0]; (a,z)=HOLDZ[w]
    cv=np.full((W,W,3),PAPER,np.uint8); sheet(cv,SHEET_T[w],WO.index(w))
    # camera fixed on the source frame; the line passes through the tracked hand in every frame
    ox=a[0]-(c0['bbox_work'][0]+c0['hand_in_crop'][0])*z; oy=a[1]-(c0['bbox_work'][1]+c0['hand_in_crop'][1])*z
    hs=((c['bbox_work'][0]+c['hand_in_crop'][0])*z+ox,(c['bbox_work'][1]+c['hand_in_crop'][1])*z+oy)
    line(cv,piece(w,hs,LK[w]*1.5),14); paste(cv,zoomed(c,z),c['bbox_work'][0]*z+ox,c['bbox_work'][1]*z+oy)
    return cv,hs
# ---- S120: three arrangements of the same 32 cut-outs in the wide framing
HW={'fire':130.0,'halt':76.3,'mark':52.6,'child':36.5}   # heights in the ratio of the disc radii 23.5:13.8:9.5:6.6
def wsize(c): z=HW[c['world']]/c['h']; return (c['w']*z,HW[c['world']],z)
def flow(items,x0,y0,width,gap=6,rowgap=8,tried=None):
    pos={}; x=x0; y=y0; rh=0
    for c in items:
        w_,h_,_=wsize(c)
        if x+w_>x0+width and x>x0:
            if tried is not None: tried.append(dict(image=c['id'],rejected_xy=[round(x,1),round(y,1)],reason='would overrun the row width'))
            x=x0; y+=rh+rowgap; rh=0
        pos[c['id']]=(x,y); x+=w_+gap; rh=max(rh,h_)
    return pos,y+rh
SHEET_W={'fire':(392,24,950,318),'mark':(16,244,316,440),'child':(196,486,372,580),'halt':(536,500,884,676)}
GRIP={'fire':(616,224),'mark':(272,345),'child':(320,520),'halt':(636,516)}   # card grip positions (ref/geometry.json) at 960
rejected=[]
arr={}
p={}
for w in WO:
    r=SHEET_W[w]; q,yb=flow([c for c in atlas if c['world']==w],r[0]+10,r[1]+10,r[2]-r[0]-16,tried=rejected); p.update(q)
    SHEET_W[w]=(r[0],r[1],r[2],int(yb+10))   # the sheet is cut to fit what lies on it
arr['by_film']=p
p={}; y=150
for ph in PH:
    q,y2=flow(sorted([c for c in atlas if c['tag_touch']==ph],key=lambda c:-wsize(c)[1]),20,y,920,tried=rejected); p.update(q); y=y2+22
arr['by_touch']=p
q,_=flow(sorted(atlas,key=lambda c:-(wsize(c)[0]*wsize(c)[1])),20,170,920,tried=rejected); arr['by_size']=q
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def wide_frame(positions,sheets=True,lines=True,pieces=True):
    cv=np.full((W,W,3),PAPER,np.uint8)
    if sheets:
        for w in WO: sheet(cv,SHEET_W[w],10+WO.index(w))
    if lines:
        for w in WO: line(cv,piece(w,GRIP[w],1.0),5)
    if pieces:
        for c in sorted(atlas,key=lambda c:-wsize(c)[1]):
            x,y=positions[c['id']]; paste(cv,zoomed(c,wsize(c)[2]),x,y)
    return cv
# ---- timeline
T=[]   # per output frame: dict(kind,...)
for i,w in enumerate(WO):
    T+=[dict(kind='slap',n=i+1)]*2
def add_torrent(order,T):
    for c in order:
        T+=[dict(kind='img',c=c)]*(4 if c['kind']=='close' else 3)
        if c is last_of['press']: T+=[dict(kind='hold',w='child',i=i) for i in range(30)]
        if c is first_of['grip']: T+=[dict(kind='hold',w='fire',i=i) for i in range(30)]
first_of={p_:[c for c in order_touch if c['tag_touch']==p_][0] for p_ in PH}; last_of={p_:[c for c in order_touch if c['tag_touch']==p_][-1] for p_ in PH}
add_torrent(order_touch,T)
t_torrent_end=len(T)
T+=[dict(kind='arr',a='by_film',b='by_film',t=0)]*16
T+=[dict(kind='arr',a='by_film',b='by_touch',t=(i+1)/12) for i in range(12)]
T+=[dict(kind='arr',a='by_touch',b='by_touch',t=0)]*14
T+=[dict(kind='arr',a='by_touch',b='by_size',t=(i+1)/12) for i in range(12)]
T+=[dict(kind='arr',a='by_size',b='by_size',t=0)]*12
T+=[dict(kind='end')]*(N-len(T))
assert len(T)==N,len(T)
FR=SRC+'/frames-out'; os.makedirs(FR,exist_ok=True)
tracks=[]; shotlog=[]
def render(T,outdir,log=True):
    os.makedirs(outdir,exist_ok=True)
    for n,e in enumerate(T):
        if e['kind']=='slap':
            cv=np.full((W,W,3),PAPER,np.uint8)
            for w in WO[:e['n']]: sheet(cv,SHEET_W[w],10+WO.index(w))
        elif e['kind']=='img': cv=torrent_frame(e['c'])
        elif e['kind']=='hold': cv,hs=hold_frame(e['w'],e['i'])
        elif e['kind']=='arr':
            pos={}
            for k,c in enumerate(atlas):
                (xa,ya),(xb,yb)=arr[e['a']][c['id']],arr[e['b']][c['id']]
                u=ease(e['t']*1.5-0.5*k/len(atlas))   # staggered: each piece is pushed a little after the last
                pos[c['id']]=(xa+(xb-xa)*u,ya+(yb-ya)*u)
            cv=wide_frame(pos,lines=(e['a']=='by_film' and e['t']==0))
            if log: tracks.append(dict(frame=n,frm=e['a'],to=e['b'],xy={k:[round(v[0],1),round(v[1],1)] for k,v in pos.items()}))
        else: cv=wide_frame(None,sheets=False,pieces=False)
        cv2.imwrite(f'{outdir}/{n:04d}.png',cv)
        if log:
            d=dict(frame=n,kind=e['kind'])
            if e['kind']=='img': d.update(image=e['c']['id'])
            if e['kind']=='hold': d.update(image=holds[e['w']][e['i']]['id'],line_through_hand_px=[round(hs[0],1),round(hs[1],1)])
            if e['kind']=='arr': d.update(arr_from=e['a'],arr_to=e['b'])
            shotlog.append(d)
render(T,FR)
# alternate cutting order (scale tagging): torrent only, silent
first_of={'press':None,'grip':None}; last_of={'press':None,'grip':None}
T2=[]; 
for c in order_scale: T2+=[dict(kind='img',c=c)]*(4 if c['kind']=='close' else 3)
render(T2,SRC+'/frames-alt',log=False)
# ---- sound: foraged clip sound cut with the picture; handmade taps, slaps, swishes, bed
SR=48000
def rd(w):
    f=wave.open(f'{SRC}/{w}.wav'); a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768; return a
WAV={}
for w in WO:
    try: WAV[w]=rd(w)
    except Exception: WAV[w]=None
rs=np.random.RandomState(7); out=np.zeros(int(N/FPS*SR)+SR,np.float32); spans=[]
def put(t,x,g=1.0):
    n=len(x); f=min(240,n//2); x=x.copy(); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    i=int(t*SR); out[i:i+n]+=g*x
def tap(dur,f0,g):   # handmade: palm or paper on wood = decaying noise + low sine
    n=int(dur*SR); t=np.arange(n)/SR; x=rs.randn(n)*np.exp(-t*60)*0.5+np.sin(2*np.pi*f0*t)*np.exp(-t*25); return g*x.astype(np.float32)
def swish(dur,g):
    n=int(dur*SR); x=rs.randn(n); x=np.convolve(x,np.ones(24)/24,'same'); x=x-np.convolve(x,np.ones(400)/400,'same'); return (g*x*np.hanning(n)).astype(np.float32)
n=0
while n<N:
    e=T[n]; m=n
    while m<N and T[m] is e or (m<N and e['kind']=='hold' and T[m]['kind']=='hold' and T[m]['w']==e['w']) or (m<N and e['kind']=='arr' and T[m]['kind']=='arr' and T[m]['a']==e['a'] and T[m]['b']==e['b']): m+=1
    t0=n/FPS; dur=(m-n)/FPS
    if e['kind']=='slap': put(t0,tap(0.08,140+30*e['n'],0.5))
    elif e['kind'] in('img','hold'):
        c=e['c'] if e['kind']=='img' else holds[e['w']][0]; w=c['world']; a=WAV[w]
        if a is not None and np.abs(a).max()>1e-3:
            s0=int(c['source_t']*SR); seg=a[s0:s0+int(dur*SR)]
            if len(seg)>100:
                g=0.25/max(0.05,float(np.sqrt((a**2).mean()))); put(t0,seg,min(g,4.0)*0.6)
                spans.append(dict(out_t=round(t0,3),world=w,clip=CLIPID[w],src_start=round(c['source_t'],3),src_end=round(c['source_t']+dur,3),picture=c['id']))
        else:
            if e['kind']=='img': put(t0,tap(0.1,95 if c['kind']=='body' else 120,0.55))
            else:
                put(t0,swish(dur,0.5))
                put(t0+12/FPS,tap(0.22,80,0.9))   # palm lands on the door (tracked hand reaches the panel near hold frame 12)
    elif e['kind']=='arr':
        if e['a']!=e['b']: put(t0,swish(dur,1.6))
        else: put(t0,tap(0.09,170,0.6))
    else: put(t0,tap(0.12,110,0.5))
    n=m
bed=rs.randn(len(out)).astype(np.float32); bed=np.convolve(bed,np.ones(64)/64,'same')*0.035   # handmade room tone, about -45 dBFS
out=out+bed; out=out[:int(N/FPS*SR)]; out=np.tanh(out*1.0)*0.9
wf=wave.open(SRC+'/mix.wav','w'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((out*32767).astype(np.int16).tobytes()); wf.close()
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',FR+'/%04d.png','-i',SRC+'/mix.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-g','12','-c:a','aac','-b:a','128k','-shortest',CELL+'/clip.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',SRC+'/frames-alt/%04d.png','-vf','scale=480:480','-c:v','libx264','-pix_fmt','yuv420p','-crf','28',CELL+'/alt_scale_order.mp4'],check=True)
# ---- state files
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
images=[dict(image_id=c['id'],sha256_16=sha(f"{LAY}/{c['id']}.png"),world=c['world'],crop=c['kind'],fragment=c['id'],wide_height_px=HW[c['world']],tag_touch=c['tag_touch'],tag_scale=c['tag_scale']) for c in atlas]
json.dump(images,open(AT+'/images.json','w'),indent=1)
aband=[]
for c in atlas:
    for a_,b_,fr in (('by_film','by_touch',[t['frame'] for t in tracks if t['frm']=='by_film' and t['to']=='by_touch'][0]),('by_touch','by_size',[t['frame'] for t in tracks if t['frm']=='by_touch' and t['to']=='by_size'][0])):
        aband.append(dict(image=c['id'],arrangement=a_,xy=[round(v,1) for v in arr[a_][c['id']]],abandoned_at_frame=fr,moved_to=b_,distance_px=round(float(np.hypot(*(np.array(arr[b_][c['id']])-np.array(arr[a_][c['id']])))),1)))
json.dump(dict(note='Arrangements hold image IDs and positions only; source spans live in fragments.json.',
  arrangements={k:dict(rule={'by_film':'one sheet per source film, flow inside the sheet in source-time order','by_touch':'rows reach/press/grip/drag (touch tag), tallest first','by_size':'one flow, on-screen area descending'}[k],placements={i:[round(v[0],1),round(v[1],1)] for i,v in p_.items()}) for k,p_ in arr.items()},
  abandoned_placements=aband,rejected_during_layout=rejected,tracks_per_frame=tracks),open(AT+'/arrangements.json','w'))
frag=[dict(fragment_id=c['id'],clip=CLIPID[c['world']],source_frame=c['source_frame'],source_span_s=[c['source_t'],round(c['source_t']+1/SRCFPS[c['world']],3)],bbox_in_work_frame=c['bbox_work'],work_scale=c['work_scale'],matte_method=c['method'],set=c['set']) for c in cuts]
used=set(i['image_id'] for i in images)
json.dump(dict(fragments=frag,unassigned_to_any_arrangement=[f['fragment_id'] for f in frag if f['fragment_id'] not in used],
  note='Unassigned fragments are the 60 hold frames: cut, shown in the two holds, placed in none of the three arrangements.'),open(AT+'/fragments.json','w'),indent=1)
ot=[c['id'] for c in order_touch]; osc=[c['id'] for c in order_scale]
json.dump(dict(intervals=[dict(id=c['id'],clip=CLIPID[c['world']],t=c['source_t'],tag_touch=c['tag_touch'],tag_scale=c['tag_scale']) for c in atlas],
  rule_touch='sort by touch phase reach<press<grip<drag; inside a phase round-robin over films fire,mark,child,halt in source-time order; child-palm hold after the last press, fire-grip hold after the first grip',
  rule_scale='sort by cut-out height / source frame height, descending; ties by id',
  order_touch=ot,order_scale=osc,same_set=sorted(ot)==sorted(osc),positions_that_differ=sum(1 for a_,b_ in zip(ot,osc) if a_!=b_),used='order_touch (clip.mp4)',alternate='alt_scale_order.mp4'),open(AT+'/montage_audit.json','w'),indent=1)
json.dump(dict(shots=shotlog,audio_spans=spans,torrent_frames=[8,t_torrent_end]),open(AT+'/timeline.json','w'))
# contact sheet
idx=[int(i*(N-1)/35) for i in range(36)]; S=np.zeros((6*240,6*240,3),np.uint8)
for k,i in enumerate(idx):
    im=cv2.resize(cv2.imread(f'{FR}/{i:04d}.png'),(240,240),interpolation=cv2.INTER_AREA); cv2.putText(im,str(i),(4,14),0,0.45,(0,0,255),1); S[(k//6)*240:(k//6)*240+240,(k%6)*240:(k%6)*240+240]=im
cv2.imwrite(CELL+'/sheet.jpg',S,[cv2.IMWRITE_JPEG_QUALITY,82])
print('frames',N,'torrent end',t_torrent_end,'differ',sum(1 for a_,b_ in zip(ot,osc) if a_!=b_),'audio spans',len(spans))
