#!/usr/bin/env python3
"""render.py (repair r1): cell four-sheets of card 10. Run extract.sh, then cut.py, then this.
Writes clip.mp4, alt_scale_order.mp4, atlas/*.json (S120, S121, S046 state), sheet.jpg, reader/ (silent textless frame run).
Frames go to sources/four-sheets/frames-out (git-ignored)."""
import cv2, numpy as np, json, os, subprocess, math, wave, hashlib, glob
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','four-sheets')); LAY=CELL+'/layers'
AT=CELL+'/atlas'; os.makedirs(AT,exist_ok=True)
W=960; FPS=24
PAPER=(232,244,251); INK=(24,30,30)   # BGR of (251,244,232) and (30,30,24), sampled from ref/card.png
SRCFPS={'fire':29.97,'mark':29.97,'child':29.97,'halt':24.0}
CLIPID={'fire':'a1ae303e-48f4-5f26-b72f-95387e00539a','mark':'6022db06-27a3-55ab-a513-03d450c8e5d7','child':'cd47717f-5187-5c9f-a94b-4336c872ccf6','halt':'814e3e9c-8cee-567f-a8b8-63531e36fd1b'}
DOORID='46874a7c-ade8-50d9-bc08-229951262a4b'
cuts=json.load(open(LAY+'/cutouts.json'))
atlas=[c for c in cuts if c['set']=='atlas']; holds={w:[c for c in cuts if c['set']=='hold' and c['world']==w] for w in('halt','child')}
WO=['fire','mark','child','halt']
# ---- taggings (S046). touch: judged by eye from the gridded source frames; scale: measured from the cut.
def touch(c):
    w,f=c['world'],c['source_frame']
    if w=='fire': return 'on, still'              # boots on the ground line; the hands hold pistols, not a line
    if w=='mark': return 'on, moving'             # the tip is on the ink it is laying
    if w=='child': return 'off' if f<=26 else ('on, moving' if 106<=f<=137 else 'on, still')
    if w=='halt': return 'off' if f<=8 else 'on, still'
for c in atlas:
    c['tag_touch']=touch(c); c['tag_scale']=round(c['h']/(240*c['work_scale']),3)   # cut-out height / source frame height
PH=['off','on, still','on, moving']
def interleave(lst):
    by={w:sorted([c for c in lst if c['world']==w],key=lambda c:c['source_t']) for w in WO}; out=[]
    while any(by.values()):
        for w in WO:
            if by[w]: out.append(by[w].pop(0))
    return out
order_touch=sum([interleave([c for c in atlas if c['tag_touch']==p]) for p in PH],[])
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
        im=load(c); cache[k]=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_LANCZOS4 if z>1 else cv2.INTER_AREA)
        cache[k][...,3]=np.where(cache[k][...,3]>127,255,0)      # hard scissor edge
    return cache[k]
def ribbon(cv,pts,width,seed):
    """HANDMADE band: a centre line resampled every 3 px, its width and its path jittered by a fixed, smoothed random
    sequence (so it is the same uneven object in every frame), filled as one ink polygon. No shadow, no gradient."""
    P=np.array(pts,np.float64); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    if d[-1]<4: return
    n=max(4,int(d[-1]/3)); s=np.linspace(0,d[-1],n); Q=np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]
    r=np.random.RandomState(seed); k=np.ones(9)/9
    nw=np.convolve(r.randn(4000),k,'same')*3; nj=np.convolve(r.randn(4000),np.ones(25)/25,'same')*5
    i=(s/3).astype(int)%4000
    T=np.gradient(Q,axis=0); T/=np.maximum(1e-6,np.hypot(T[:,0],T[:,1]))[:,None]; Nn=np.c_[-T[:,1],T[:,0]]
    Q=Q+Nn*(nj[i]*width*0.22)[:,None]
    hw=(width/2)*(1+0.28*np.clip(nw[i],-1.6,1.6))
    poly=np.r_[Q+Nn*hw[:,None],(Q-Nn*hw[:,None])[::-1]]
    cv2.fillPoly(cv,[np.round(poly*8).astype(np.int32)],INK,cv2.LINE_AA,3)
def sheet(cv,rect,seed):
    x0,y0,x1,y1=rect; r=np.random.RandomState(seed); j=lambda:r.uniform(-6,6)
    P=np.array([(x0+j(),y0+j()),(x1+j(),y0+j()),(x1+j(),y1+j()),(x0+j(),y1+j())])
    cv2.fillPoly(cv,[np.round(P).astype(np.int32)],PAPER); cv2.polylines(cv,[np.round(P*8).astype(np.int32)],True,INK,2,cv2.LINE_AA,3)
def blank(): return np.full((W,W,3),PAPER,np.uint8)
SEED={'fire':11,'mark':12,'child':13,'halt':14}
SHEET_T={'fire':(20,110,940,850),'mark':(60,90,900,830),'child':(170,30,790,930),'halt':(30,60,930,900)}
# anchor on screen for the contact point, and enlargement of the cut (never above 4x of a 320x240 source)
ANCH={('fire','body'):((592,768),2.75),('mark','body'):((660,330),2.9),('mark','close'):((520,430),4.0),
      ('child','body'):((400,400),3.6),('child','close'):((440,480),4.0),('halt','body'):((640,330),1.45),('halt','close'):((470,470),2.4)}
def buckle(x0,x1,y,amp,n=60):
    # the stopped band: surplus length gathers in a wave just behind the stopped end
    xs=np.linspace(x0,x1,n); u=(xs-x0)/max(1,(x1-x0)); env=np.exp(-((xs-x0)/150.0))
    return [(x,y-amp*env_*math.sin((x-x0)/22.0)) for x,env_ in zip(xs,env)]
def torrent_frame(c):
    cv=blank(); w=c['world']; (a,z)=ANCH[(w,c['kind'])]; sheet(cv,SHEET_T[w],WO.index(w))
    hx,hy=c['hand_in_crop']; x0,y0=a[0]-hx*z,a[1]-hy*z
    if w=='fire':     # the men as they are: the band lies along the ground under the row of boots; no hand is on it
        paste(cv,zoomed(c,z),x0,y0); ribbon(cv,[(a[0]-560,a[1]+78),(a[0],a[1]),(a[0]+330,a[1]-27)],16,SEED[w])
    elif w=='mark':   # the line here is the real ink in the cut-out
        paste(cv,zoomed(c,z),x0,y0)
    elif w=='child':
        k=z/3.6
        if c['tag_touch']=='off':     # the band stands by itself where the palm will land; the hand is not on it yet
            ax=SHEET_T[w][0]+150; ribbon(cv,[(ax,150),(ax,560)],15,SEED[w]); paste(cv,zoomed(c,z),x0,y0)
        else:
            ribbon(cv,[(a[0],a[1]-230*k),(a[0],a[1]+180*k)],15,SEED[w]); paste(cv,zoomed(c,z),x0,y0)
    elif w=='halt':
        paste(cv,zoomed(c,z),x0,y0)
        if c['tag_touch']=='off': ribbon(cv,[(SHEET_T[w][0]+10,a[1]),(SHEET_T[w][2]-10,a[1])],15,SEED[w])   # arm down: the band runs straight past him
        else: ribbon(cv,buckle(a[0]+14*z/1.45,SHEET_T[w][2]-10,a[1],10),15,SEED[w])                          # palm up: it ends on the palm
    return cv
def child_hold(i):
    seq=holds['child']; c=seq[i]; c0=seq[0]; a,z=(400,430),4.0; w='child'
    cv=blank(); sheet(cv,SHEET_T[w],WO.index(w))
    ox=a[0]-(c0['bbox_work'][0]+c0['hand_in_crop'][0])*z; oy=a[1]-(c0['bbox_work'][1]+c0['hand_in_crop'][1])*z
    hs=((c['bbox_work'][0]+c['hand_in_crop'][0])*z+ox,(c['bbox_work'][1]+c['hand_in_crop'][1])*z+oy)
    ribbon(cv,[(hs[0],hs[1]-250),(hs[0],hs[1]+200)],16,SEED[w]); paste(cv,zoomed(c,z),c['bbox_work'][0]*z+ox,c['bbox_work'][1]*z+oy)
    return cv,hs
HZ=1.3; HOX=20; HOY=170; VB=20.0; VG=55.0     # halt hold: fixed camera on the 720x540 work frame; the band's end travels 20 px a frame (55 once nothing stops it)
def halt_state():
    seq=holds['halt']; st=[]; tip=1000.0; stopped=False; surplus=0.0
    for i,c in enumerate(seq):
        px=(c['bbox_work'][0]+c['hand_in_crop'][0])*HZ+HOX; py=(c['bbox_work'][1]+c['hand_in_crop'][1])*HZ+HOY
        free=tip-VB
        if (not stopped) and free<=px+16 and c['source_frame']>=10: stopped=True      # the end reaches the raised palm
        if stopped: surplus=min(26.0,surplus*0.8+ (6.0 if abs((px+16)-tip)>1 else 0)+4.0*(i%2)); tip=px+16   # it stays on the palm and is pushed where the palm goes
        else: tip=free
        st.append(dict(i=i,source_frame=c['source_frame'],palm=[round(px,1),round(py,1)],band_end_x=round(tip,1),stopped=stopped,buckle_px=round(surplus,1)))
    return st
HST=halt_state()
def halt_hold(i):
    c=holds['halt'][i]; s=HST[i]; w='halt'; cv=blank(); sheet(cv,SHEET_T[w],WO.index(w))
    paste(cv,zoomed(c,HZ),c['bbox_work'][0]*HZ+HOX,c['bbox_work'][1]*HZ+HOY)
    y=s['palm'][1] if s['stopped'] else HST[[k for k,q in enumerate(HST) if q['stopped']][0]]['palm'][1]
    if s['band_end_x']<SHEET_T[w][2]-12: ribbon(cv,buckle(s['band_end_x'],SHEET_T[w][2]-10,y,s['buckle_px']),15,SEED[w])
    return cv,s
GONE=14
def halt_gone(i):   # the same sheet with the policeman lifted off it: nothing stops the band and it runs on across and off the sheet
    w='halt'; cv=blank(); sheet(cv,SHEET_T[w],WO.index(w)); last=HST[-1]
    end=last['band_end_x']-VG*(i+1); x0=max(SHEET_T[w][0]+10,end)
    ribbon(cv,buckle(x0,SHEET_T[w][2]-10,last['palm'][1],max(0,last['buckle_px']*(1-i/4.0))),15,SEED[w]); return cv,dict(band_end_x=round(end,1))
# ---- S120: three arrangements of the same cut-outs, wide, whole frame
HW={'fire':200.0,'halt':117.4,'mark':80.9,'child':56.2}   # heights in the ratio of the disc radii 23.5:13.8:9.5:6.6
def size_card(c): z=HW[c['world']]/c['h']; return (c['w']*z,c['h']*z,z)
def size_scale(c): z=(190*c['tag_scale'])/c['h']; return (c['w']*z,c['h']*z,z)   # size on screen = share of its own source frame it fills
def flow(items,x0,y0,width,sz,rowgap=14,tried=None,name=''):
    """rows, bottom-aligned; a row that would overrun is fanned (pieces overlap each other) down to 45% steps, then wrapped"""
    rows=[]; row=[]; wsum=0
    for c in items:
        w_=sz(c)[0]
        if row and (wsum+w_)*0.66>width:
            if tried is not None: tried.append(dict(arrangement=name,image=c['id'],rejected=f'end of row {len(rows)}',reason='would overrun the row even fanned to two-thirds steps'))
            rows.append(row); row=[]; wsum=0
        row.append(c); wsum+=w_
    if row: rows.append(row)
    pos={}; y=y0
    for row in rows:
        ws=[sz(c)[0] for c in row]; rh=max(sz(c)[1] for c in row); tot=sum(ws)
        f=1.0 if tot<=width else max(0.6,(width-ws[-1])/max(1,(tot-ws[-1])))
        gap=min(26,(width-tot)/max(1,len(row)-1)) if tot<width else 0
        x=x0
        for c,w_ in zip(row,ws): pos[c['id']]=(x,y+rh-sz(c)[1]); x+=w_*f+gap
        y+=rh+rowgap
    return pos,y
rejected=[]; arr={}; SHEET_W={}
p={}; y=22
for w in WO if False else ['fire','halt','mark','child']:
    its=sorted([c for c in atlas if c['world']==w],key=lambda c:c['source_t']); q,y2=flow(its,34,y+12,892,size_card,tried=rejected,name='by_film'); p.update(q)
    SHEET_W[w]=(16,y,944,int(y2)); y=y2+14
arr['by_film']=p
p={}; y=30
for ph in PH:
    q,y=flow(sorted([c for c in atlas if c['tag_touch']==ph],key=lambda c:(-size_card(c)[1],c['source_t'])),30,y,900,size_card,rowgap=20,tried=rejected,name='by_touch'); p.update(q); y+=30
arr['by_touch']=p
q,_=flow(order_scale,24,40,912,size_scale,rowgap=18,tried=rejected,name='by_size'); arr['by_size']=q
ARRSZ={'by_film':size_card,'by_touch':size_card,'by_size':size_scale}
def wide_frame(name,lift=0):
    cv=blank(); sz=ARRSZ[name]
    if name=='by_film':
        for w in WO: sheet(cv,SHEET_W[w],10+WO.index(w))
    its=[c for c in atlas]
    for c in sorted(its,key=lambda c:(arr[name][c['id']][1]+sz(c)[1],arr[name][c['id']][0])):
        x,y=arr[name][c['id']]; paste(cv,zoomed(c,sz(c)[2]),x,y)
    return cv
INKC=[c for c in cuts if c['id']=='mark_0100_ink'][0]
def end_frame():
    cv=blank()
    ribbon(cv,[(330,214),(890,150)],16,SEED['fire'])                 # the ground line the men stood on
    paste(cv,zoomed(INKC,5.0),70,330)                                # the real ink the marker left
    ribbon(cv,[(330,560),(330,900)],15,SEED['child'])                # the upright the palm was on
    ribbon(cv,buckle(520,900,700,22),15,SEED['halt'])                # the band the palm stopped, still gathered at its end
    return cv
# ---- timeline
T=[]
first_of={p_:[c for c in order_touch if c['tag_touch']==p_][0] for p_ in PH}; last_of={p_:[c for c in order_touch if c['tag_touch']==p_][-1] for p_ in PH}
def add_torrent(order,T,holds_on=True):
    for c in order:
        T+=[dict(kind='img',c=c)]*(5 if c['kind']=='close' else 4)
        if holds_on and c is last_of['off']: T+=[dict(kind='hold',w='halt',i=i) for i in range(len(holds['halt']))]+[dict(kind='gone',i=i) for i in range(GONE)]
        if holds_on and c is last_of['on, still']: T+=[dict(kind='hold',w='child',i=i) for i in range(30)]
add_torrent(order_touch,T)
t_torrent_end=len(T)
for a_ in ('by_film','by_touch','by_size'): T+=[dict(kind='arr',a=a_)]*18
T+=[dict(kind='end')]*24
N=len(T)
FR=SRC+'/frames-out'; os.makedirs(FR,exist_ok=True)
for f in glob.glob(FR+'/*.png'): os.remove(f)
shotlog=[]
def render(T,outdir,log=True):
    os.makedirs(outdir,exist_ok=True); prev=None; prevkey=None
    for n,e in enumerate(T):
        key=(e['kind'],id(e.get('c')),e.get('w'),e.get('i'),e.get('a'))
        if key==prevkey: cv=prev
        else:
            d=dict(frame=n,kind=e['kind'])
            if e['kind']=='img': cv=torrent_frame(e['c']); d.update(image=e['c']['id'])
            elif e['kind']=='hold' and e['w']=='child': cv,hs=child_hold(e['i']); d.update(image=holds['child'][e['i']]['id'],band_through_palm_px=[round(hs[0],1),round(hs[1],1)])
            elif e['kind']=='hold': cv,s=halt_hold(e['i']); d.update(image=holds['halt'][e['i']]['id'],**{k:s[k] for k in('palm','band_end_x','stopped','buckle_px')})
            elif e['kind']=='gone': cv,s=halt_gone(e['i']); d.update(**s)
            elif e['kind']=='arr': cv=wide_frame(e['a']); d.update(arrangement=e['a'])
            else: cv=end_frame()
            if log: shotlog.append(d)
        cv2.imwrite(f'{outdir}/{n:04d}.png',cv); prev=cv; prevkey=key
render(T,FR)
T2=[]
for c in order_scale: T2+=[dict(kind='img',c=c)]*(5 if c['kind']=='close' else 4)
for f in glob.glob(SRC+'/frames-alt/*.png'): os.remove(f)
render(T2,SRC+'/frames-alt',log=False)
# ---- sound: foraged clip sound cut with the picture; handmade paper taps and a low room tone
SR=48000
def rd(name):
    f=wave.open(f'{SRC}/{name}.wav'); return np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
WAV={w:rd(w) for w in ('fire','mark','halt')}; WAV['child']=rd('door')   # the 1938 child clip's own track is empty (-56 dB mean): a boy at a door (1940) is laid under the child instead
AUDID=dict(CLIPID); AUDID['child']=DOORID
rs=np.random.RandomState(7); out=np.zeros(int(N/FPS*SR)+SR,np.float32); spans=[]
def put(t,x,g=1.0):
    n=len(x); f=min(240,n//2); x=x.copy(); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); i=int(t*SR); out[i:i+n]+=g*x
def tap(dur,f0,g):
    n=int(dur*SR); t=np.arange(n)/SR; x=rs.randn(n)*np.exp(-t*60)*0.5+np.sin(2*np.pi*f0*t)*np.exp(-t*25); return g*x.astype(np.float32)
door_cursor=[0.4]
def clip_sound(w,t0,dur,src_t,pic):
    a=WAV[w]
    if w=='child': src_t=door_cursor[0]; door_cursor[0]+=dur+0.31     # walk forward through the door clip; no stretch is used twice
    s0=int(src_t*SR); seg=a[s0:s0+int(dur*SR)]
    if len(seg)<100: return
    g=0.22/max(0.03,float(np.sqrt((a**2).mean()))); put(t0,seg,min(g,5.0)*0.6)
    spans.append(dict(out_t=round(t0,3),world=w,clip=AUDID[w],src_start=round(src_t,3),src_end=round(src_t+dur,3),picture=pic))
n=0
while n<N:
    e=T[n]; m=n
    same=lambda x:(x is e) or (e['kind']=='hold' and x['kind']=='hold' and x['w']==e['w']) or (e['kind'] in('gone','arr','end') and x['kind']==e['kind'] and x.get('a')==e.get('a'))
    while m<N and same(T[m]): m+=1
    t0=n/FPS; dur=(m-n)/FPS
    if e['kind']=='img': clip_sound(e['c']['world'],t0,dur,e['c']['source_t'],e['c']['id'])
    elif e['kind']=='hold':
        c=holds[e['w']][0]; clip_sound(e['w'],t0,dur,c['source_t'],c['id']+' (hold)')
        if e['w']=='halt':
            k=[q['i'] for q in HST if q['stopped']][0]; put(t0+k/FPS,tap(0.16,90,0.8))        # handmade: the band's end lands on the palm
    elif e['kind']=='gone': clip_sound('halt',t0,dur,holds['halt'][-1]['source_t']+1/24,'halt sheet, policeman lifted off')
    elif e['kind']=='arr': put(t0,tap(0.1,150,0.7)); clip_sound('halt',t0,dur,2.6+{'by_film':0,'by_touch':0.9,'by_size':1.8}[e['a']],'wide '+e['a'])
    else: put(t0,tap(0.14,105,0.6)); clip_sound('mark',t0,dur,3.3,'last shot')
    n=m
bed=rs.randn(len(out)).astype(np.float32); bed=np.convolve(bed,np.ones(64)/64,'same')*0.03
out=(out+bed)[:int(N/FPS*SR)]; out=np.tanh(out)*0.9
wf=wave.open(SRC+'/mix.wav','w'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((out*32767).astype(np.int16).tobytes()); wf.close()
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',FR+'/%04d.png','-i',SRC+'/mix.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-g','12','-c:a','aac','-b:a','128k','-shortest',CELL+'/clip.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',SRC+'/frames-alt/%04d.png','-vf','scale=480:480','-c:v','libx264','-pix_fmt','yuv420p','-crf','28',CELL+'/alt_scale_order.mp4'],check=True)
# ---- state files
sha=lambda p_:hashlib.sha256(open(p_,'rb').read()).hexdigest()[:16]
images=[dict(image_id=c['id'],sha256_16=sha(f"{LAY}/{c['id']}.png"),world=c['world'],crop=c['kind'],fragment=c['id'],tag_touch=c['tag_touch'],tag_scale=c['tag_scale']) for c in atlas]
json.dump(images,open(AT+'/images.json','w'),indent=1)
first={a_:[d['frame'] for d in shotlog if d.get('arrangement')==a_][0] for a_ in arr}
aband=[]
for c in atlas:
    for a_,b_ in (('by_film','by_touch'),('by_touch','by_size')):
        aband.append(dict(image=c['id'],arrangement=a_,xy=[round(v,1) for v in arr[a_][c['id']]],abandoned_at_frame=first[b_],moved_to=b_,new_xy=[round(v,1) for v in arr[b_][c['id']]],distance_px=round(float(np.hypot(*(np.array(arr[b_][c['id']])-np.array(arr[a_][c['id']])))),1)))
json.dump(dict(note='Arrangements hold image IDs, positions and drawn sizes only; source spans live in fragments.json. The three are shown by hard cut; each piece is tracked by ID from one to the next.',
  arrangements={k:dict(first_frame=first[k],rule={'by_film':'one sheet per source film, source-time order, sizes in the ratio of the card disc radii','by_touch':'three bands: off / on, still / on, moving (touch tag); sheets taken away','by_size':'one run, largest share of its own source frame first; drawn size = that share'}[k],
     placements={i:dict(xy=[round(v[0],1),round(v[1],1)],wh=[round(ARRSZ[k]([c for c in atlas if c['id']==i][0])[0],1),round(ARRSZ[k]([c for c in atlas if c['id']==i][0])[1],1)]) for i,v in p_.items()}) for k,p_ in arr.items()},
  abandoned_placements=aband,rejected_during_layout=rejected),open(AT+'/arrangements.json','w'),indent=1)
frag=[dict(fragment_id=c['id'],clip=CLIPID[c['world']],source_frame=c['source_frame'],source_span_s=[c['source_t'],round(c['source_t']+1/SRCFPS[c['world']],3)],bbox_in_work_frame=c['bbox_work'],work_scale=c['work_scale'],matte_method=c['method'],set=c['set']) for c in cuts]
used=set(i['image_id'] for i in images)
json.dump(dict(fragments=frag,unassigned_to_any_arrangement=[f['fragment_id'] for f in frag if f['fragment_id'] not in used],
  note='Unassigned fragments: the hold frames (shown in the two holds only) and the ink left on the board (shown in the last shot only).'),open(AT+'/fragments.json','w'),indent=1)
ot=[c['id'] for c in order_touch]; osc=[c['id'] for c in order_scale]
json.dump(dict(intervals=[dict(id=c['id'],clip=CLIPID[c['world']],t=c['source_t'],tag_touch=c['tag_touch'],tag_scale=c['tag_scale']) for c in atlas],
  rule_touch='sort by touch tag off < on, still < on, moving; inside a tag round-robin over films fire, mark, child, halt in source-time order; policeman hold after the last off, child hold after the last on, still',
  rule_scale='sort by cut-out height / source frame height, descending; ties by id',
  order_touch=ot,order_scale=osc,same_set=sorted(ot)==sorted(osc),positions_that_differ=sum(1 for a_,b_ in zip(ot,osc) if a_!=b_),used='order_touch (clip.mp4)',alternate='alt_scale_order.mp4'),open(AT+'/montage_audit.json','w'),indent=1)
json.dump(dict(frames=N,shots=shotlog,audio_spans=spans,torrent_frames=[0,t_torrent_end],halt_hold_state=HST),open(AT+'/timeline.json','w'),indent=1)
# contact sheet and the silent, textless frame run for a blind reader (every 2nd frame, in order, no numbers)
idx=[int(i*(N-1)/35) for i in range(36)]; S=np.zeros((6*240,6*240,3),np.uint8)
for k,i in enumerate(idx):
    im=cv2.resize(cv2.imread(f'{FR}/{i:04d}.png'),(240,240),interpolation=cv2.INTER_AREA); cv2.putText(im,str(i),(4,14),0,0.45,(0,0,255),1); S[(k//6)*240:(k//6)*240+240,(k%6)*240:(k%6)*240+240]=im
cv2.imwrite(CELL+'/sheet.jpg',S,[cv2.IMWRITE_JPEG_QUALITY,82])
RD=SRC+'/frames-reader'; os.makedirs(RD,exist_ok=True); fr=list(range(0,N,2)); per=48
for k in range(0,len(fr),per):
    S=np.full((6*200,8*200,3),128,np.uint8)
    for j,i in enumerate(fr[k:k+per]): S[(j//8)*200:(j//8)*200+200,(j%8)*200:(j%8)*200+200]=cv2.resize(cv2.imread(f'{FR}/{i:04d}.png'),(200,200),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{RD}/run_{k//per:02d}.jpg',S,[cv2.IMWRITE_JPEG_QUALITY,80])
distinct=len(set(hashlib.md5(open(f,'rb').read()).hexdigest() for f in glob.glob(FR+'/*.png')))
print('frames',N,'=',round(N/FPS,2),'s; torrent',t_torrent_end,'=',round(t_torrent_end/FPS,2),'s; images',len(atlas),'; differ',sum(1 for a_,b_ in zip(ot,osc) if a_!=b_),'; audio spans',len(spans),'; distinct frames',distinct,'; rejected',len(rejected))
print('halt contact at hold frame',[q['i'] for q in HST if q['stopped']][:1],'tags',{p_:sum(1 for c in atlas if c['tag_touch']==p_) for p_ in PH})
