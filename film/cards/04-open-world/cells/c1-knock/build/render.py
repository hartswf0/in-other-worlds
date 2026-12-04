"""render.py -- cell c1-knock: the closed wall refuses. Renders the live film and the broadcast control (input disconnected).
usage: python3 render.py            (needs sources/c1-knock/src, matte; run matte.py and measure.py first)
out:   ../clip.mp4 ../control.mp4 ../sheet.jpg trace.json measured.json timeline.json (also copied to card build/)"""
import cv2, numpy as np, json, os, sys, subprocess, hashlib, wave, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import wall as W, machine as M
CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'../..')); SRC=f'{CARD}/sources/c1-knock'
B=json.load(open(f'{HERE}/blows.json')); U=B['unique_src_frames']; BLOWS=B['blows']; HS=B['hand_series']
N=264; FPS=24; CELL_START_FRAME=72
SHOTS=[('A_wide',0,24),('B_close',24,48),('A2_wide',48,137),('C_plan',137,171),('D_wide',171,244),('E_plan',244,264)]
S_WIDE=2.0; SRC0_WIDE=(80.0,0.0)                      # screen=(src-SRC0)*S ; wall space == wide screen
# close camera: fixed, centred on where the fist works during the shot (measured hand points)
hp=np.array([h[:2] for h in HS[24:44] if h]); S_CLOSE=5.0
c=np.median(hp,0); SRC0_CLOSE=(float(np.clip(c[0]-100,0,640-192)),float(np.clip(c[1]-45,0,480-192)))
def s2w(p): return ((p[0]-SRC0_WIDE[0])*S_WIDE,(p[1]-SRC0_WIDE[1])*S_WIDE)
def man(u):
    i=U[u]; bgr=cv2.imread(f'{SRC}/src/f{i:04d}.png'); a=cv2.imread(f'{SRC}/matte/a{i:04d}.png',0)
    # drop stray pieces of his cast shadow: separate components lying right of x=455 (the hat is never there)
    n,lab,st,cen=cv2.connectedComponentsWithStats((a>40).astype(np.uint8),8)
    if n>2:
        big=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
        for k in range(1,n):
            hat=240<cen[k][0]<455 and 110<cen[k][1]<330 and st[k,cv2.CC_STAT_AREA]>=500
            if k!=big and not hat: a[lab==k]=0
    return bgr[...,::-1],a
def place(rgb,a,src0,s):
    Mx=np.array([[s,0,-src0[0]*s],[0,s,-src0[1]*s]],np.float32)
    r=cv2.warpAffine(rgb,Mx,(960,960),flags=cv2.INTER_CUBIC); al=cv2.warpAffine(a,Mx,(960,960),flags=cv2.INTER_CUBIC)
    return r,al.astype(np.float32)/255.
# ---- plan ring (from ref/geometry.json; closed: at this point of the film nothing has been cut)
G=json.load(open(f'{CARD}/ref/geometry.json')); RS=3.4
def ring_layer():
    n=960; ss=3; ys,xs=np.mgrid[0:n*ss,0:n*ss].astype(np.float32)/ss
    o=G['outer_ellipse']; i=G['inner_ellipse']
    ocx,ocy=(o['x0']+o['x1']+1)/2,(o['y0']+o['y1']+1)/2; oa,ob=(o['x1']-o['x0']+1)/2,(o['y1']-o['y0']+1)/2
    icx,icy=(i['x0']+i['x1']+1)/2,(i['y0']+i['y1']+1)/2; ia,ib=(i['x1']-i['x0']+1)/2,(i['y1']-i['y0']+1)/2
    X=(xs-480)/RS+ocx; Y=(ys-480)/RS+ocy
    m=(((X-ocx)/oa)**2+((Y-ocy)/ob)**2<=1)&(((X-icx)/ia)**2+((Y-icy)/ib)**2>1)
    a=cv2.resize(m.astype(np.float32),(n,n),interpolation=cv2.INTER_AREA)
    tex=W.wall_rgba(1.0)[...,:3]
    sh=cv2.GaussianBlur(np.roll(np.roll(a,2,0),2,1),(0,0),1.6)*0.22; sa=np.clip(sh*(1-a),0,1)
    out=np.zeros((n,n,4),np.float32); al=a+sa*(1-a)
    out[...,:3]=(tex*a[...,None]+np.array(W.INK,np.float32)/255.*(sa*(1-a))[...,None])/np.maximum(al,1e-6)[...,None]; out[...,3]=al
    return out
PLAN_GAIN=0.9
def ring_tremble(layer,d):
    if abs(d)<1e-4: return layer
    h,w=layer.shape[:2]; ys,xs=np.mgrid[0:h,0:w].astype(np.float32)
    k=np.clip((xs-560)/120,0,1); k=k*k*(3-2*k)
    sx=xs+PLAN_GAIN*d*k*np.exp(-((ys-480)/170.0)**2)        # right flank pushed inward (toward the centre)
    return cv2.remap(layer,sx,ys,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def render(live,outdir):
    os.makedirs(outdir,exist_ok=True)
    w=M.Wall(M.Table(f'{HERE}/permissions.json')); ev=M.knock_events(BLOWS)
    paper=W.paper(); L1=W.wall_rgba(1.0); L25=W.wall_rgba(2.5); RING=ring_layer()
    contact=W.CONTACT; xs=[]; states=[]
    for u in range(N):
        e=ev.get(u,[])
        for b in BLOWS:
            if b['contact_u']==u and b['hand_src_px']: contact=s2w(b['hand_src_px'])
        x=w.feed(e); xs.append(x); states.append(w.state)
        d=x if live else 0.0                         # broadcast control: the same machine runs, its output is not wired to the picture
        shot=[s for s in SHOTS if s[1]<=u<s[2]][0][0]
        rgb,a=man(u)
        if shot.endswith('wide'):
            fr=W.over(paper,W.flex(L1,d,contact,1.0)); r,al=place(rgb,a,SRC0_WIDE,S_WIDE)
            fr=(fr*(1-al[...,None])+r*al[...,None]).astype(np.uint8)
        elif shot=='B_close':
            cam=((SRC0_CLOSE[0]-SRC0_WIDE[0])*S_WIDE,(SRC0_CLOSE[1]-SRC0_WIDE[1])*S_WIDE,S_CLOSE/S_WIDE)
            lay=W.view(W.flex(L25,d,contact,2.5),cam,960,2.5)
            fr=W.over(W.paper(),lay); r,al=place(rgb,a,SRC0_CLOSE,S_CLOSE)
            fr=(fr*(1-al[...,None])+r*al[...,None]).astype(np.uint8)
        else:
            fr=W.over(paper,ring_tremble(RING,d))
        cv2.imwrite(f'{outdir}/f{u:04d}.png',fr[...,::-1])
    return w,xs,states
# ---- sound: hand-made knocks on the measured contacts, over the hall of clip 07a81b62 heard through the wall
def sound(xs,path):
    sr=48000; n=int(N/FPS*sr)
    wv=wave.open(f'{SRC}/aud/hall.wav'); raw=np.frombuffer(wv.readframes(wv.getnframes()),np.int16).astype(np.float32)/32768
    t0=int(3.0*sr); hall=raw[t0:t0+n].copy()          # film clock 3-14 s of the bed = clip seconds 3-14, so the editor's bed lines up
    F=np.fft.rfft(hall); f=np.fft.rfftfreq(n,1/sr); F*=1/(1+(f/380.0)**4)   # through a wall: 4th-order low-pass at 380 Hz
    hall=np.fft.irfft(F,n).astype(np.float32); hall*=0.5/max(1e-6,np.percentile(np.abs(hall),99.5))*0.55
    out=hall.copy(); r=np.random.RandomState(7)
    for b in BLOWS:
        u=b['contact_u']
        if u>=N: continue
        amp=min(1.0,b['hand_speed_px_per_frame']/15.0); L=int(0.28*sr); t=np.arange(L)/sr
        palm=u<81 or 129<=u<171                         # open palm at u<81 and u 129-170, fist otherwise (seen in the frames)
        body=(np.sin(2*np.pi*(84 if not palm else 110)*t*(1-0.25*np.minimum(t/0.08,1)))*np.exp(-t/0.055)
              +0.5*np.sin(2*np.pi*171*t)*np.exp(-t/0.03)+0.25*np.sin(2*np.pi*263*t)*np.exp(-t/0.02))
        nz=r.randn(L).astype(np.float32); nz=np.convolve(nz,np.ones(24 if not palm else 8)/ (24 if not palm else 8),'same')*np.exp(-t/(0.012 if not palm else 0.03))
        k=(0.55*body+(0.5 if not palm else 1.1)*nz)*amp*0.8
        s=int(u/FPS*sr); out[s:s+L]+=k[:max(0,min(L,n-s))].astype(np.float32)
    # the paper sheet's own flutter: noise shaped by the measured-and-rendered deflection speed
    xv=np.abs(np.diff(np.array([0]+list(xs)))); env=np.interp(np.arange(n)/sr*FPS,np.arange(N),xv)
    fl=r.randn(n).astype(np.float32); Ff=np.fft.rfft(fl); Ff*=(f>300)*(f<2500)/(1+(f/1200.0)**2); fl=np.fft.irfft(Ff,n)
    out+=fl/np.abs(fl).max()*np.minimum(env/8.0,1.0)*0.10
    out*=min(1.0,0.70/float(np.abs(out).max()))      # r1: peak held at -3.1 dBFS before encoding (no clipping of the knock transients)
    ww=wave.open(path,'w'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr)
    ww.writeframes((out*32767).astype(np.int16).tobytes()); ww.close()
def enc(frames,wav,out):
    cmd=['ffmpeg','-v','error','-y','-framerate','24','-i',f'{frames}/f%04d.png']+(['-i',wav] if wav else [])+\
        ['-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','slow','-r','24']+(['-c:a','aac','-b:a','128k','-shortest'] if wav else [])+[out]
    subprocess.run(cmd,check=True)
if __name__=='__main__':
    FL=f'{SRC}/frames-live'; FC=f'{SRC}/frames-control'
    w,xs,states=render(True,FL); wc,_,_=render(False,FC)
    json.dump({'table':w.t.id,'table_sha256':w.t.sha,'digest':w.digest(),'events':w.trace,'deflection_px':[round(v,4) for v in xs],'state_per_frame':states},open(f'{HERE}/trace.json','w'),indent=0)
    sound(xs,f'{SRC}/aud/c1.wav'); enc(FL,f'{SRC}/aud/c1.wav',f'{CELL}/clip.mp4'); enc(FC,None,f'{CELL}/control.mp4')
    # timeline for every cell
    states=json.load(open(f'{HERE}/trace.json'))['state_per_frame']
    tl={'written_by':'c1-knock','fps':24,'frame_size':[960,960],
        'cells_s':{'prologue':[0,3],'c1-knock':[3,14],'c2-show-of-hands':[14,25],'c3-slide':[25,36],'c4-another-comes-in':[36,49],'c5-second-gap':[49,59],'end':[59,62]},
        'c1_shots_film_frames':[[n_,CELL_START_FRAME+a,CELL_START_FRAME+b] for n_,a,b in SHOTS],
        'knocks':[{'film_frame':CELL_START_FRAME+b['contact_u'],'t_s':round((CELL_START_FRAME+b['contact_u'])/24,4),'hand_speed_px_per_frame':b['hand_speed_px_per_frame'],
                   'src_frame':b['contact_src_frame'],'wall_xy':[round(v,1) for v in s2w(b['hand_src_px'])],'evidence':b.get('evidence','measured'),'hand_marked':b.get('hand_marked',False)} for b in BLOWS if b['contact_u']<N],
        'knocks_heard_inside_c2':{'note':'The source clip ends (fades) at 14 s of film time. For the knocks heard from inside during cell 2, replay the measured pattern of 3-14 s shifted by 264 frames; this is a replayed measurement, not new footage.',
                   'events':[{'film_frame':CELL_START_FRAME+264+b['contact_u'],'hand_speed_px_per_frame':b['hand_speed_px_per_frame'],'wall_xy':[round(v,1) for v in s2w(b['hand_src_px'])]} for b in BLOWS if b['contact_u']<N]},
        'knock_source':{'clip':'9199c819','mapping':'film frame = 72 + u; u indexes the unique source frames (24 fps film in a 29.97 fps file, repeats dropped): no retiming','unique_src_frames':U},
        'wall':{'module':'build/wall.py','WALL':W.WALL,'PANEL':W.PANEL,'inside_camera':'mirror: x_inside = 959 - x_outside','spring':{'period_frames':6,'zeta':W.Spring.Z,'gain_px_per_speed':W.FLEX_GAIN}},
        'c1_last_blow_film_frame':CELL_START_FRAME+max(b['contact_u'] for b in BLOWS),'c1_wall_SHUT_from_film_frame':CELL_START_FRAME+max(i for i,s_ in enumerate(states) if s_!='SHUT')+1,'vote_trigger_frame':None,'vote_trigger_note':'measured and owned by c2-show-of-hands (its gate); c1 cannot know it. Proposed in amendments.md that c2 reports it and the editor records it here.',
        'slide_streams':{'push1':'cells/c3-slide/streams/push1.json','push2':'cells/c5-second-gap/streams/push2.json'},
        'bed':{'clip':'07a81b62','rule':'film clock t maps to clip second t for 0-14 s (c1 uses clip seconds 3-14, low-passed at 380 Hz as heard through the wall)'}}
    json.dump(tl,open(f'{HERE}/timeline.json','w'),indent=1)
    os.makedirs(f'{CARD}/build',exist_ok=True)
    for fn in ('timeline.json','wall.py'): shutil.copy(f'{HERE}/{fn}',f'{CARD}/build/{fn}')
    print('rendered',w.digest()[:16],'states',{s:states.count(s) for s in set(states)},'close cam',SRC0_CLOSE)
