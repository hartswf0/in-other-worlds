"""Render cell c5-second-gap. Nothing here tracks anything: the two streams are the performance.
  shot A 'wall'  inside, the boy's second push (source f150-252, one source frame per film frame), paper panel on streams/push2.json
  shot B 'plan'  the ring from above: right piece on push1 (c3's stream, f56-113), left piece on push2 (f183-240), same constant, no hands
  shot C 'walk'  tight plan at the first (right) gap: the man from above walks in through it and out of frame
  shot D 'ring'  the ring, two gaps, nobody
usage: python3 render.py [--silent] [--out clip.mp4]"""
import cv2,numpy as np,json,os,sys,subprocess,argparse
from common import *
import wall as W, ring as R
ap=argparse.ArgumentParser(); ap.add_argument('--out',default=os.path.join(CELL,'clip.mp4')); ap.add_argument('--silent',action='store_true'); A=ap.parse_args()
S2=json.load(open(os.path.join(CELL,'streams','push2.json'))); F2={f['src_frame']:f for f in S2['frames']}
S1=json.load(open(os.path.join(CELL,'streams','push1_pinned.json')))   # pinned copy of c3's stream; its sha256 is in records/proofs.json; F1s={f['src_frame']:f for f in S1['frames']}
REST=S2['rest_edge_src_px']; TMAX=S2['track_stop_travel_src_px']
K=3.2; X0=0.0; Y0=240-930/K-(240-238)      # boy camera: screen=((x_src-X0)*K,(y_src-Y0)*K); his feet (src y 238) at screen y 930
JX=(REST-X0)*K; PW=K*TMAX; SW=PW/280.0; YB=900.0   # jamb, panel width (= full measured travel), wall px -> screen px, wall foot
C_PLAN=1.6                               # plan: screen px of piece displacement per source px of stream travel (both streams, one constant)
P_WIDE=4.4; P_TIGHT=16.0; FOCUS=((R.I['x1']+1+R.O['x1']+1)/2.0,(R.BAND[0]+R.BAND[1])/2.0); CEN_T=(330,480)
PAPER=W.paper(); MATTE=os.path.join(SRC,'matte')
# ---------- the boy
def boy(f):
    img=cv2.imread(src(f)); m=cv2.imread(os.path.join(MATTE,'m%04d.png'%f),0).copy()
    # r1: the flatness rule is gone; slabs are removed by the hand-stated rules in matte.py (handrules)
    M=np.array([[K,0,-X0*K],[0,K,-Y0*K]],np.float32)
    rgb=cv2.warpAffine(img[...,::-1],M,(960,960),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    M3=np.array([[K/3,0,-X0*K],[0,K/3,-Y0*K]],np.float32)
    a=cv2.warpAffine(m,M3,(960,960),flags=cv2.INTER_LINEAR).astype(np.float32)/255.
    a=np.clip((cv2.GaussianBlur(a,(0,0),0.9)-0.35)/0.4,0,1)
    return rgb,a
# ---------- the wall, inside camera (mirror of c1's wall.py), second slot = inside wall x 600..880
PAD=700; LS=1.8; WALL_IN=W.mirror(W.wall_rgba(LS))
def wall_layers():
    wx0=880-JX/SW; wy0=880-YB/SW; kk=SW/LS
    M=np.array([[kk,0,-wx0*SW+PAD],[0,kk,-wy0*SW]],np.float32)
    full=cv2.warpAffine(WALL_IN,M,(960+2*PAD,960),flags=cv2.INTER_AREA if kk<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    xs=np.arange(960+2*PAD)[None,:].astype(np.float32)-PAD
    inhole=np.clip(np.minimum(xs-(JX-PW),JX-xs)+0.5,0,1)*np.ones((960,1),np.float32)
    stand=full.copy(); stand[...,3]*=(1-inhole)
    pan=full.copy(); pan[...,3]*=np.clip(np.minimum(xs-(JX-PW)-1.2,JX-1.2-xs)+0.5,0,1)
    return stand,pan,full
STAND,PAN,FULL=wall_layers()
LEAF_W=150.0; LEAD0=(F2[150]['lead_src_px']-X0)*K
def shift(layer,dx):
    return cv2.warpAffine(layer,np.array([[1,0,dx],[0,1,0]],np.float32),(layer.shape[1],layer.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def wall_shot(f,with_boy=True):
    t=F2[f]['travel_src_px']; dx=K*t
    p=(shift(PAN,-dx) if dx else PAN)[:,PAD:PAD+960]; stand=STAND[:,PAD:PAD+960]
    fr=W.over(PAPER,stand)
    sh=cv2.GaussianBlur(shift(p[...,3],-5),(0,0),4)*0.38*stand[...,3]*(1-p[...,3])   # panel's contact shadow on standing wall only
    fr=(fr.astype(np.float32)*(1-sh[...,None])).astype(np.uint8); fr=W.over(fr,p)
    # r1: the leaf his hand is on. In the footage the panel is two leaves: he holds the leading pole (stream field lead_src_px) and the trailing
    # leaf runs in under it. Paper version: a 150 px leaf of the same green whose right-hand cut edge is AT the tracked pole, sliding over the wall.
    lead=(F2[f]['lead_src_px']-X0)*K; xs=np.arange(960,dtype=np.float32)[None,:]; ys=np.arange(960,dtype=np.float32)[:,None]
    onwall=(ys>=YB-830*SW)&(ys<YB)
    la=np.clip(np.minimum(xs-(lead-LEAF_W),lead-xs)+0.5,0,1)*onwall
    leaf=shift(FULL,lead-LEAD0)[:,PAD:PAD+960].copy(); leaf[...,3]=la
    sh2=np.clip(1-np.abs(xs-(lead+4))/6.0,0,1)*0.42*onwall*(xs>lead)+np.clip(1-np.abs(xs-(lead-LEAF_W-3))/5.0,0,1)*0.25*onwall*(xs<lead-LEAF_W)
    grn=(fr[...,1].astype(np.int32)>fr[...,0].astype(np.int32)+15)          # the leaf's shadow falls on green only, never on the opening
    fr=(fr.astype(np.float32)*(1-(sh2*grn)[...,None])).astype(np.uint8); fr=W.over(fr,leaf)
    info={'travel_src_px':t,'edge_x':JX-dx,'opening':[JX-dx,JX],'lead_x':float(lead)}
    x0,x1=int(np.ceil(JX-dx+2)),int(np.floor(JX-2))
    if x1>x0:
        reg=fr[0:int(YB)-2,x0:x1].astype(np.int32); pp=PAPER[0:int(YB)-2,x0:x1].astype(np.int32)
        info['opening_px']=int(reg.shape[0]*reg.shape[1]); info['opening_nonpaper_px_bare']=int((np.abs(reg-pp).max(2)>6).sum())
    if with_boy:
        rgb,a=boy(f); bare=fr.copy()
        fr=np.clip(fr*(1-a[...,None])+rgb*a[...,None],0,255).astype(np.uint8); info['a']=a
        # measurements: the opening (2 px inside its edges, above the wall foot)
        if x1>x0:
            reg=fr[0:int(YB)-2,x0:x1].astype(np.int32); pp=PAPER[0:int(YB)-2,x0:x1].astype(np.int32); aa=a[0:int(YB)-2,x0:x1]
            info['opening_nonpaper_px_off_boy']=int(((np.abs(reg-pp).max(2)>6)&(aa<0.02)).sum()); info['opening_boy_px']=int((aa>=0.02).sum())
        # contact, r1: HAND = the leading 45 screen px (14 source px) of his matte in the arm rows (source rows 100-146), i.e. the fist at the end of
        # his forward arm. Distance from the drawn leaf edge (x=lead) to that span; 0 when the edge passes under the hand.
        r0,r1=int((100-Y0)*K),int((146-Y0)*K); cols=np.where((a[r0:r1]>0.5).any(0))[0]
        if len(cols):
            tip=float(cols.min()); info['hand_tip_x']=tip; info['hand_to_leaf_edge_px']=float(max(tip-lead,lead-(tip+45),0.0))
            info['body_to_trailing_edge_px']=float(np.abs(cols-(JX-dx)).min())
    return fr,info
# ---------- plan
def plan_shot(t2,t1=None):
    """the ring from above. t1=None: the right (first) gap is already open and its piece is gone, as it is by now in the film; only the left piece moves, on push2."""
    dxl=-C_PLAN*t2; dxr=5000.0 if t1 is None else C_PLAN*t1
    m=R.pieces(P_WIDE,dx_left=dxl,dx_right=dxr); fr=R.draw(PAPER,m)
    gl=R.gap_rect(P_WIDE,'left'); x0,y0,x1,y1=[int(round(v)) for v in gl]
    reg=fr[y0+2:y1-2,x0+2:x1-2].astype(np.int32); pp=PAPER[y0+2:y1-2,x0+2:x1-2].astype(np.int32)
    gr=R.gap_rect(P_WIDE,'right'); a0,b0,a1,b1=[int(round(v)) for v in gr]
    regr=fr[b0+2:b1-2,a0+2:a1-2].astype(np.int32); ppr=PAPER[b0+2:b1-2,a0+2:a1-2].astype(np.int32)
    def edge(a,side):
        cols=np.where((a>0.5).any(0))[0]
        return (float(cols.max()) if side=='left' else float(cols.min())) if len(cols) else None
    return fr,{'dx_right':None if t1 is None else dxr,'dx_left':dxl,'left_px':float(m['left'].sum()),'right_px':float(m['right'].sum()),
               'left_inner_edge_x':edge(m['left'],'left'),'right_inner_edge_x':edge(m['right'],'right'),
               'left_gap_nonpaper_px':int((np.abs(reg-pp).max(2)>6).sum()),'right_gap_nonpaper_px':int((np.abs(regr-ppr).max(2)>6).sum())}
# ---------- walker
WA=json.load(open(os.path.join(CELL,'layers','walker','anchors.json'))); WS=1.9; NW=24     # one measured stride cycle, source frames 0-23
WCUT=[cv2.imread(os.path.join(CELL,'layers','walker','w%02d.png'%i),-1) for i in range(NW)]
WMAN=[cv2.imread(os.path.join(CELL,'layers','walker','man%02d.png'%i),0) for i in range(NW)]
V_MEAS=WA['ground_speed_src_px_per_frame']*WS; V_TABLE=V_MEAS          # r1: he is slid at exactly his measured walking speed
X_START=690.0; X_END=-400.0; NWALK=int(np.ceil((X_START-X_END)/V_TABLE))
YOFF=float(np.median([WA['frames'][i]['size'][1]/2.0-WA['frames'][i]['anchor_xy'][1] for i in range(NW)]))*WS   # cut-out (man + shadow) centred in the gap
TIGHT=R.pieces(P_TIGHT,centre=CEN_T,focus=FOCUS,dx_right=5000.0,dx_left=-5000.0); TIGHT_BG=R.draw(PAPER,TIGHT,order=('upper','lower'))
GAPR=R.gap_rect(P_TIGHT,'right',centre=CEN_T,focus=FOCUS)
def walk_shot(n):
    i=n%NW; cut=WCUT[i]; ax,ay=WA['frames'][i]['anchor_xy']; x=X_START-V_TABLE*n
    M=np.array([[WS,0,x-ax*WS],[0,WS,480-YOFF-ay*WS]],np.float32)
    lay=cv2.warpAffine(cut,M,(960,960),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    man=cv2.warpAffine(WMAN[i],M,(960,960),flags=cv2.INTER_LINEAR)>127
    a=np.clip(lay[...,3:4].astype(np.float32)/255.,0,1); fr=np.clip(TIGHT_BG*(1-a)+lay[...,2::-1].astype(np.float32)*a,0,255).astype(np.uint8)
    x0,y0,x1,y1=[int(round(v)) for v in GAPR]; am=a[...,0]>0.5
    green=(TIGHT['upper']+TIGHT['lower'])>0.5
    cols=np.where(man.any(0))[0]
    return fr,{'walker_src_frame':i,'walker_x':x,'gap_overlap_px':int(man[y0:y1,max(x0,0):x1].sum()),'walker_on_green_px':int((man&green).sum()),'shadow_on_green_px':int((am&~man&green).sum()),
               'walker_px_in_frame':int(am.sum()),'walker_len_px':int(cols.max()-cols.min()+1) if len(cols) else 0}
# ---------- edit
NHOLD=52; PA,PB=172,232
E=[('wall',f,None) for f in range(F0,F1+1)]+[('hold',F1,None)]*NHOLD+[('plan',f,None) for f in range(PA,PB+1)]+[('walk',n,None) for n in range(NWALK)]+[('ring',None,None)]*24
HOLD_CROP=(120,300,660)     # x0,y0,size of the closer framing of the same bare wall (same render, with_boy=False)
tmp=os.path.join(SRC,'frames-film'); os.makedirs(tmp,exist_ok=True)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x960','-r','24','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow',os.path.join(tmp,'v.mp4')],stdin=subprocess.PIPE)
log=[]; RING_END=R.draw(PAPER,R.pieces(P_WIDE),order=('upper','lower'))
N_WALL=F1-F0+1; N_PLAN0=N_WALL+NHOLD; N_WALK0=N_PLAN0+(PB-PA+1)
for n,(shot,a1,a2) in enumerate(E):
    if shot=='wall': fr,info=wall_shot(a1); info['src_frame']=a1; info['stream']='push2'; info['stream_index']=a1-150
    elif shot=='hold':
        bare,info=wall_shot(a1,with_boy=False); cx,cy,cs=HOLD_CROP
        fr=cv2.resize(bare[cy:cy+cs,cx:cx+cs],(960,960),interpolation=cv2.INTER_CUBIC); k=960.0/cs
        ox0,ox1=int(np.ceil((info['edge_x']+2-cx)*k)),int(np.floor((JX-2-cx)*k)); oy1=int((YB-2-cy)*k); pp=cv2.resize(PAPER[cy:cy+cs,cx:cx+cs],(960,960),interpolation=cv2.INTER_CUBIC)
        info.update({'src_frame':a1,'opening_rect_screen':[ox0,0,ox1,oy1],'opening_nonpaper_px':int((np.abs(fr[0:oy1,ox0:ox1].astype(np.int32)-pp[0:oy1,ox0:ox1].astype(np.int32)).max(2)>6).sum()),'opening_px':int(oy1*(ox1-ox0))})
    elif shot=='plan':
        fr,info=plan_shot(F2[a1]['travel_src_px']); info.update({'push2_src_frame':a1,'stream_index':a1-150,'push2_travel':F2[a1]['travel_src_px']})
    elif shot=='walk': fr,info=walk_shot(a1)
    else:
        fr=RING_END; gl=R.gap_rect(P_WIDE,'left'); x0,y0,x1,y1=[int(round(v)) for v in gl]
        info={'left_gap_nonpaper_px':int((np.abs(fr[y0+2:y1-2,x0+2:x1-2].astype(np.int32)-PAPER[y0+2:y1-2,x0+2:x1-2].astype(np.int32)).max(2)>6).sum())}
    a=info.pop('a',None)
    if a is not None and n%1==0: cv2.imwrite(os.path.join(tmp,'a%04d.png'%n),(a*255).astype(np.uint8))
    ff.stdin.write(np.ascontiguousarray(fr).tobytes()); cv2.imwrite(os.path.join(tmp,'%04d.png'%n),fr[...,::-1])
    info.update({'n':n,'shot':shot}); log.append(info)
ff.stdin.close(); ff.wait()
os.makedirs(os.path.join(CELL,'records'),exist_ok=True)
json.dump({'constants':{'K':K,'JX':JX,'PW':PW,'SW':SW,'C_PLAN':C_PLAN,'P_WIDE':P_WIDE,'P_TIGHT':P_TIGHT,'walker_scale':WS,'walker_table_speed_px_per_frame':V_TABLE,'walker_measured_speed_px_per_frame':V_MEAS,
   'gap_rect_tight':GAPR,'n_wall':N_WALL,'n_hold':NHOLD,'plan_first':N_PLAN0,'plan_src':[PA,PB],'walk_first':N_WALK0,'n_walk':NWALK,'hold_crop':HOLD_CROP,'leaf_w':LEAF_W,'left_gap_rect_wide':R.gap_rect(P_WIDE,'left'),'frame_left_edge_in_wall_px':880-JX/SW},'frames':log},open(os.path.join(CELL,'records','run_film.json'),'w'))
# ---------- sound: all FORAGED. Sync sound of each push travels with its stream frames; street = the walker's own clip.
if A.silent:
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(tmp,'v.mp4'),'-c','copy',A.out]); sys.exit()
SR=48000; spf=SR//24
def pcm(path):
    r=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar',str(SR),'-'],stdout=subprocess.PIPE,check=True); return np.frombuffer(r.stdout,np.float32)
boy_a=pcm(BOY); el_a=pcm(EL)
def sync(f0,f1,nframes):
    a0,a1=f0/29.97*SR,f1/29.97*SR; seg=np.interp(np.linspace(a0,a1,nframes*spf,endpoint=False),np.arange(len(boy_a)),boy_a).astype(np.float32)
    fade=int(0.01*SR); seg[:fade]*=np.linspace(0,1,fade); seg[-fade:]*=np.linspace(1,0,fade); return seg
out=np.zeros(len(E)*spf,np.float32)
out[:N_WALL*spf]=sync(150,253,N_WALL)
out[N_PLAN0*spf:N_WALK0*spf]=0.6*sync(PA,PB+1,PB-PA+1)       # the same push is replayed in the plan, so its own sound goes with it
xf=int(0.25*SR); pos=0; bed=np.zeros(len(out)+len(el_a),np.float32)
while pos<len(out):
    s_=el_a.copy(); s_[:xf]*=np.linspace(0,1,xf); s_[-xf:]*=np.linspace(1,0,xf); bed[pos:pos+len(s_)]+=s_; pos+=len(s_)-xf
bed=bed[:len(out)]
frac=np.array([min(l.get('travel_src_px',TMAX)/TMAX,1.0) if l['shot']=='wall' else 1.0 for l in log],np.float32)
gain=np.interp(np.arange(len(out)),np.arange(len(E))*spf,0.45+0.55*frac)    # street rises as the second opening widens
# r1: carry the street up as the sync falls, so the level does not drop at the cut. Measured: 0.5 s RMS of each track; the bed is raised where
# the sync is absent so that the mix RMS there equals the RMS of the mix over the wall shot. One smooth gain curve (0.4 s ramps), no compression.
pre=0.9*out+0.8*bed*gain; win=SR//2; nwin=len(pre)//win+1
target=float(np.sqrt((pre[:N_WALL*spf]**2).mean())); g2=np.ones(nwin,np.float32)
for wdx in range(nwin):
    seg=slice(wdx*win,(wdx+1)*win); so=float(np.sqrt((0.9*out[seg]**2).mean())) if len(out[seg]) else 0; sb=float(np.sqrt(((0.8*bed*gain)[seg]**2).mean())) if len(out[seg]) else 0
    if sb>1e-6: g2[wdx]=float(np.clip(np.sqrt(max(target**2-so**2,0))/sb,1.0,3.5)) if so<target else 1.0
g2s=np.interp(np.arange(len(out)),(np.arange(nwin)+0.5)*win,g2); kk=int(0.4*SR); g2s=np.convolve(np.pad(g2s,kk//2,mode='edge'),np.ones(kk)/kk,mode='same')[kk//2:kk//2+len(out)]
mix=0.9*out+0.8*bed*gain*g2s; mix=mix/max(1e-6,np.abs(mix).max())*0.8
wav=os.path.join(tmp,'a.raw'); mix.astype(np.float32).tofile(wav)
subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(tmp,'v.mp4'),'-f','f32le','-ar',str(SR),'-ac','1','-i',wav,'-c:v','copy','-c:a','aac','-b:a','128k','-shortest',A.out])
json.dump({'sr':SR,'boy_sync_rms':float(np.sqrt((out**2).mean())),'street_rms':float(np.sqrt((bed[:len(out)]**2).mean())),'bed_gain_curve_per_half_second':[float(x) for x in g2],'el_clip_s':len(el_a)/SR,
  'per_second_rms_mix':[float(np.sqrt((mix[i:i+SR]**2).mean())) for i in range(0,len(mix),SR)]},open(os.path.join(CELL,'records','audio_film.json'),'w'),indent=0)
print('frames',len(E),'dur',len(E)/24.0)
