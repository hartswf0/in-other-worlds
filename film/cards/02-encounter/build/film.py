#!/usr/bin/env python3
"""film.py - montage editor, card 02 The Encounter. One film from the four cells, not a reel.
REPAIR r1 (after the independent review of r0): the film is no longer one wide tableau. build/shots.py is a camera: close
shots (scale 2.2 on one crescent, its arc and the lens) are rendered again from the source cut-outs, never blown up from
frames; SHOTLIST below gives every camera cut. Also r1: the man's hinged rig is 6 % larger (KM) from F 648; the BLACK
deadlock has logged slips; the crane is smaller, hovers clear of the man's head and camera and rests with its wings as the
source frame has them; the sheet is turned over so its torn edge leads out of the arc, larger, held clear of the boy; the
folded camera is carried in front of the man so it is seen to cross the rim; the header arrives on a cut from a close shot.
The frame ranges below are unchanged; cells 2, 3 (from its frame 48) and 4 are all rendered here from their traces.
  python3 build/film.py picture   -> sources/film/pre.mkv (lossless, git-ignored), pre-encode checks in sources/film/stats.json, trace.json
  python3 build/film.py encode [crf] -> sources/film/picture.mp4 (silent H.264)
  python3 build/film.py sound     -> sources/film/*.wav (git-ignored) + sources/film/sound_report.json
  python3 build/film.py mux       -> film.mp4, poster.jpg
  python3 build/film.py all
Picture is assembled from the cells' lossless pre-encode frames, renderers and layers (never from their mp4s):
  0000-0263 two-shots         sources/two-shots/frames-scene (made by cells/two-shots/build.py)
  0264-0599 who-is-in-front   re-rendered here from its trace.json by its own compose() (lossless)
  0600-0911 the-third-opens   sources/the-third-opens/frames-pre
  0912-0923 passage, RE-STAGED by the editor: cell 4 was built on cell 3's first version; cell 3 was repaired and now ends in
            another pose. The first 12 frames are re-keyed here so the man walks his tripod back to the edge and the boy steps
            up, from cell 3's actual last trace row to cell 4's frame-12 state (logged acts; cell 4's rig and layers).
  0924-1271 passage           re-rendered here by the cell's own compose() from the CURRENT layers (cell 3's repair changed
            the tripod piece after cell 4 was rendered; the delivered cell-4 frames show the old piece)
  1272-1391 end hold (editor) cell 4's rig continued: header cut from ref/card.png in place on the cut; crane beats its wings on
            the man's arm and the sheet runs through its cut frames for 48 frames; then every layer holds for 72 frames.
Cuts are hard: frames are written one after another, nothing is blended.
Sound is one mix: the two foraged beds are laid once for the whole film from 0:07 (loop phase 0 at 0:11, as the cells
laid them), gains follow the film trace; the third sound is recomputed from the film's beds (product), not pasted."""
import cv2, numpy as np, json, os, sys, subprocess, wave, importlib.util, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); CARD=os.path.dirname(HERE); BRD=CARD; S=os.path.join(CARD,'sources')
OUT=os.path.join(S,'film'); os.makedirs(OUT,exist_ok=True)   # r2 (branch A promoted): normal output paths; BRD is kept as a name for the card folder
FPS=24; SR=48000; spf=SR//FPS; W=960
# BRANCH A (dosage): 60 frames leave the BLACK deadlock of cell 2 and go to the two yields of cell 3; the film's length and every frame from F 708 on are unchanged.
C2_KEEP=list(range(0,212))+list(range(228,248))+list(range(264,284))+list(range(302,326))    # cell 2 rows kept (the deadlock is static between the editor's slips; jumps fall on camera cuts)
SHIFT=336-len(C2_KEEP); C3_0=264+len(C2_KEEP); G_GREEN=82; G_PAPER=136; PAPER0=C3_0+G_PAPER
CELLS=[('two-shots',0,264),('who-is-in-front',264,len(C2_KEEP)),('the-third-opens',C3_0,312+SHIFT),('passage',912,360)]; END0=1272; NEND=120; NF=END0+NEND
COL={'paper':(251,243,234),'ochre':(196,146,51),'green':(30,75,64),'ink':(20,20,18),'black':(32,29,23)}
GEO=json.load(open(os.path.join(CARD,'ref','geometry.json')))
def load_mod(name,path):
    d=os.path.dirname(path)
    if d not in sys.path: sys.path.insert(0,d)
    sp=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(sp); sys.modules[name]=m; sp.loader.exec_module(m); return m
def J(*p): return json.load(open(os.path.join(CARD,*p)))
def rd(p):
    im=cv2.imread(p); assert im is not None,('missing pre-encode frame; run the cell build first',p); return cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
# ------------------------------------------------------------------ cell 4 re-staging and the end hold
BRIDGE=12
def passage():
    sc=load_mod('passage_scene',os.path.join(CARD,'cells','passage','build','scene.py'))
    last=J('cells','the-third-opens','trace.json')['frames'][-1]; c3={}
    for o in last['objects']:
        for k,v in o.items():
            if k in sc.K and isinstance(v,(int,float)): c3[k]=v
    # scene.py read cell 3's CURRENT last row into its frame-0 keys at import; cell 4 as delivered was rendered with the values
    # recorded in its own trace (first row). Restore those, so that frames from 12 on are exactly the cell's frames.
    for o in J('cells','passage','trace.json')['frames'][0]['objects']:
        for k,v in o.items():
            if k in sc.K and 0 in sc.K[k] and isinstance(v,(int,float)): sc.K[k][0]=v
    sc.K['kit_dx'][200]=sc.K['kit_dx'][0]
    c3={k:v for k,v in c3.items() if 0 in sc.K[k]}
    orig={k:{f:sc.step(sc.K[k],f) for f in range(0,BRIDGE+1,2)} for k in c3}
    bridge={}
    for k,v3 in c3.items():
        if k=='b_pose':        # discrete cut-out index: the boy steps up through his poses
            seq={0:int(v3),4:14,8:15}; seq[BRIDGE]=orig[k][BRIDGE]
        else:
            seq={f:(v3+(orig[k][f]-v3)*f/BRIDGE) for f in range(0,BRIDGE,2)}; seq[BRIDGE]=orig[k][BRIDGE]
            if k in ('kit_dx','kit_dy','kit_rot'):      # he carries the tripod: lifted 8 px in mid-step, set down on frame 10
                pass
        for f,v in seq.items(): sc.K[k][f]=v
        bridge[k]={'cell3_last':v3,'cell4_frame12':orig[k][BRIDGE],'keys':{str(f):v for f,v in seq.items()}}
    lift={2:-8,4:-12,6:-12,8:-6}
    for f,d in lift.items(): sc.K['kit_dy'][f]=sc.K['kit_dy'].get(f,0)+d
    # end hold: wings beat for 44 frames on the arm, then fold; sheet continues through its cut frames
    w0=sc.wing
    def wing(f,mode):
        if 360<=f<404: return [-34,-22,-4,16,34,24,6,-16][(f//2)%8]
        if 404<=f<408: return 30
        return w0(f,mode)
    sc.wing=wing
    film_restage(sc)
    return sc,bridge
# ------------------------------------------------------------------ repair r1: the editor re-stages inside the cells
KM=1.06                      # the man's hinged rig, 6 % larger about his body pivot (cells 3 and 4), entered across a cut
CAM_O=(2.2,125,190); CAM_G=(2.2,399,188)      # close shots: (scale, stage x0, stage y0); one crescent, its arc and the empty lens
CR_S=1.7
def crane_home(f):
    """HANDMADE hover: a slow figure of eight in the open ochre between the man and the arc, then low in front of his legs while he handles the camera"""
    g=(f//2)*2; u=min(1,max(0,(g-140)/8)); x0,y0=300+(250-300)*u,318+(435-318)*u      # f<140: in the gap by the arc; then low, before his legs, clear of head and camera
    return x0+(26-14*u)*np.sin(2*np.pi*g/96), y0+16*np.sin(2*np.pi*g/48)
def crane_xy(f,perch=None):
    """HANDMADE path of the crane's shoulder point on stage: out of the arc (hidden while in the lens), to its hover; from
    f280 down to the man's held-out arm (perch = point found on the arm cut-out), where it stays."""
    if f<112:
        u=min(1,max(0,(f-74)//2/18)); hx,hy=crane_home(112); return 470+(hx-470)*u, 336+(hy-336)*u-46*np.sin(u*np.pi)
    if f<280: return crane_home(f)
    if f<292:
        u=((f-280)//2+1)/6; hx,hy=crane_home(280); return hx+(perch[0]-hx)*u, hy+(perch[1]-hy)*u
    if 360<=f<404: return perch[0], perch[1]+[-4,-10,-14,-12,-8,-4,-2,0][((f-360)//2)%8]
    return perch
def crane_fly(f): return 74<=f<292 or 360<=f<404
def crane_wing(f):
    if crane_fly(f): return [-34,-22,-4,16,34,24,6,-16][(f//2)%8]
    for a in (292,404):
        if 0<=f-a<8: return [22,22,-12,-12,10,10,0,0][f-a]
    return 0                                   # at rest: the wings exactly as the source frame has them
def film_restage(sc):
    rig=sc.rig; R0=rig.R
    def R1(p,deg):
        M=R0(p,deg)
        if tuple(p)==tuple(rig.PIV['mbody']): M=M@np.array([[KM,0,p[0]*(1-KM)],[0,KM,p[1]*(1-KM)],[0,0,1.]])
        return M
    rig.R=R1
    # the boy stands 14 px further back once he reaches for the sheet, so that it hangs clear of his shirt
    for f in list(sc.K['b_dx']):
        if f>=284: sc.K['b_dx'][f]+=20
    # after setting the camera down unchanged (f200) the man looks at the paper and waits: a pause before he folds it
    sc.K['mhead'].update({200:-16,204:-20,208:-4}); sc.K['arm'].update({200:-44,204:-8,208:-30})
    # release: one held pose with the hands open and empty
    sc.K['arm'].update({250:-70,252:-96,254:-96,256:-96,258:-60,260:30,284:-20,286:-40,288:-46})
    LI=sc.LI
    def sprites_film(P,f):
        rig.CAM_SET=(14+16*P['cam_fold'],30+40*P['cam_fold'])
        out=rig.sprites(P)
        if 220<=f<sc.E_KIT_IN:                 # he carries the folded camera in FRONT of himself: it is seen to cross the rim
            kit=[o for o in out if o[0] in('kit','cam')]; out=[o for o in out if o[0] not in('kit','cam')]
            i=[o[0] for o in out].index('mbody')+1; out=out[:i]+kit+out[i:]
        if f>=sc.E_CRANE_OUT:
            c=LI['crane']; HL,HR,feet=c['hinge_left'],c['hinge_right'],c['feet']; mid=((HL[0]+HR[0])/2,(HL[1]+HR[1])/2)
            m=[o for o in out if o[0]=='marm'][0][3]>0.5; xs=np.where(m.any(axis=0))[0]; cx=int(xs.max()-22); ys=np.where(m[:,cx-8:cx+8].any(axis=1))[0]
            perch=(cx,(int(ys.min())+2 if len(ys) else 290)-CR_S*(feet[1]-mid[1])); bx,by=crane_xy(f,perch)
            Mb=rig.T(bx,by)@rig.S(CR_S)@rig.T(-mid[0],-mid[1]); w=crane_wing(f); cr=[]
            for n,M in (('wl',Mb@R0(HL,-w)),('wr',Mb@R0(HR,w)),('body',Mb)):
                g,a=rig.piece('crane_'+n,rig.LAY); cr.append(('crane_'+n,'O',)+rig.place(g,a,M))
            out=out+cr                                       # always in front: grey on ochre and grey on the dark man both read
        if f>=sc.E_SHEET_OUT:
            k=((f-sc.E_SHEET_OUT)//2)%24 if f<sc.E_SHEET_CATCH else (12+((f-sc.E_SHEET_CATCH)//3)%12)
            r=LI['sheet'][k]; g,a=rig.piece(r['file'][:-4],rig.LAY); s=0.62; i=min(18,(f-sc.E_SHEET_OUT)//2)
            x=440+7.1*i; y=268-int(16*np.sin(i/18*np.pi))+[0,4,8,5,2][min(4,max(0,(f-sc.E_SHEET_CATCH)//2))]
            M=rig.T(x,y)@rig.S(s)@np.array([[-1,0,r['w']],[0,1,0],[0,0,1.]])      # mirrored: the torn edge leads out of the arc, the scissor edge trails
            out.append(('sheet','G',)+rig.place(g,a,M))
        return out
    sc.sprites2=sprites_film
def slips(c2):
    """repair r1: the BLACK deadlock is not a loop. Each figure loses his footing and recovers (editor's keys on cell 2's
    rows; logged acts). Returns {cell frame: [(who, act)]}."""
    acts={}
    def slip(i,f0,offs,poses):
        for j,(o,p) in enumerate(zip(offs,poses)):
            for f in (f0+2*j,f0+2*j+1):
                ob=c2[f]['objects'][i]; ob['off']=o; ob['pose']=p; ob['fig_front_x']=(386.4+o) if i==0 else (567.0-o)
        acts.setdefault(f0,[]).append(('MB'[i],'SLIP')); acts.setdefault(f0+2*(len(offs)-2),[]).append(('MB'[i],'RECOVER'))
    slip(0,232,[-6,-16,-24,-20,-10,0,8],[18,16,15,17,19,21,24]); slip(1,268,[-6,-18,-26,-20,-10,0,8],[11,9,8,10,12,13,16])
    # branch A: the two short slips at 290 (man) and 244 (boy) fell in rows that are no longer in the film; removed
    slip(1,304,[-8,-20,-12,-2,8],[10,8,11,13,16]); slip(0,314,[-8,-20,-14,-4,6],[17,15,18,21,24])
    return acts
def stepk(keys,g):
    v=None
    for k in sorted(keys):
        if k<=g: v=keys[k]
    return v
# BRANCH A: the two yields re-timed (cell 3 local frames g = F - C3_0). Same pieces, same mattes, same one-frame flip on the footfall.
# man, close O from g48: camera set down (52), hand comes off and drops (56-61), he stands and looks (62-69), one long step back (70-82), footfall and flip (82), held (82-99)
YM={'cam_off':{48:0,50:0.5,52:1.0},
    'arm_front':{48:0,52:1,86:0},
    'arm':{48:40,52:-52,56:-24,58:6,60:34,62:44,86:40},      # hand on the camera as it is set down (52-55); it comes off and drops to his side (56-61); held 62-69
    'mhead':{48:0,58:-6,60:-12,70:-6,74:0,82:-8,86:-14},      # he lifts his head from the camera and looks at the overlap (60-69); again after the footfall
    'm_dx':{48:0,70:-6,72:-16,74:-26,76:-36,78:-42,80:-46,82:-48},
    'm_dy':{48:0,70:-5,72:-8,74:-9,76:-7,78:-5,80:-2,82:0},
    'm_rot':{48:0,60:-2,70:-4,74:-6,78:-5,82:-2,86:-3}}
# boy, close G from g100: last strain (100), looks up (108-112), stops pushing and holds (112-123), walks back with the mower (124-136), footfall and flip (136), held (136-155)
YB={'b_pose':{48:16,124:15,128:14,132:13},
    'b_dx':{48:0,114:3,124:9,126:15,128:21,130:26,132:30,134:33,136:35},
    'bhead':{48:0,108:5,110:10,112:14,124:10,136:14,148:8},
    'mow_rot':{48:42}}
Y_STRAIN=[54,66,78,90,100]
YACTS={52:[('M','HANDS_OFF')],56:[('M','TAKE_HAND_OFF_CAMERA')],62:[('M','STAND_AND_LOOK')],70:[('M','STEP_BACK')],82:[('M','FOOTFALL_YIELD')],
       108:[('B','LOOK')],112:[('B','STOP_PUSH')],114:[('B','HOLD')],124:[('B','PULL_BACK')],136:[('B','FOOTFALL_YIELD')]}
for g_ in Y_STRAIN: YACTS.setdefault(g_,[]).append(('B','STRAIN'))
def yield_rows(old):
    import copy; rows=[]; full=old[100]['lens_area_px']
    for g in range(len(old)+SHIFT):
        if g<48: r=copy.deepcopy(old[g]); src=g
        elif g>=108+SHIFT: r=copy.deepcopy(old[g-SHIFT]); src=g-SHIFT
        else:
            r=copy.deepcopy(old[100]); src=None; M,B=r['objects']; M['events']=[]; B['events']=[]
            for k,v in YM.items(): M[k]=stepk(v,g)
            for k,v in YB.items(): B[k]=stepk(v,g)
            B['b_off']=-3 if any(0<=g-s<6 for s in Y_STRAIN) else 0
            for w,a in YACTS.get(g,[]): (M if w=='M' else B)['events'].append(a)
            M['push']=g<52; B['push']=g<112
            r['overlap']='BLACK' if g<G_GREEN else ('GREEN' if g<G_PAPER else 'PAPER'); r['overlap_changed']=g in (G_GREEN,G_PAPER)
            r['lens_area_px']=full if g>=G_PAPER else 0; r['third_gain']=1.0 if g>=G_PAPER else 0.0
        r['f']=g; r['src_f']=src; r['film_t']=round((C3_0+g)/FPS,4); rows.append(r)
    return rows
def header_layer():
    """HANDMADE cut of FORAGED type: ink mask of the card's header line from ref/card.png (same rule as cells/passage/build/cut.py)."""
    card=cv2.imread(os.path.join(CARD,'ref','card.png')); g=cv2.cvtColor(card,cv2.COLOR_BGR2GRAY).astype(np.float32); paper=np.median(g)
    x0,y0,x1,y1=GEO['type_card_px']['header']; x0-=3; y0-=3; x1+=3; y1+=3
    a=np.clip((paper-g[y0:y1,x0:x1])/(paper-40),0,1); a[a<0.12]=0; s=960/361
    a=cv2.resize((a*255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC).astype(np.float32)/255.
    L=np.zeros((W,W),np.float32); X=int(round(x0*s)); Y=int(round(y0*s)); L[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    cv2.imwrite(os.path.join(OUT,'type_header.png'),(L*255).astype(np.uint8)); return L
# ------------------------------------------------------------------ picture
import shots as SH
CAMS={'W':None,'O':CAM_O,'G':CAM_G,'OY':(2.0,100,175),'O1':(2.2,50,190),'G1':(2.2,446,188)}
SHOTLIST=[(0,'W'),(276,'O1'),(300,'W'),(366,'G1'),(390,'W'),(476,'O'),(496,'G'),(516,'W'),
          (C3_0+48,'OY'),(C3_0+100,'G'),(C3_0+156,'W'),(712,'O'),(784,'G'),(812,'O'),(828,'W'),(836,'G'),(852,'W'),
          (936,'G'),(976,'W'),(984,'O'),(1032,'W'),(1068,'O'),(1120,'W'),(1132,'O'),(1176,'W'),(1188,'G'),(1232,'W'),(1248,'G'),(1260,'O'),(1272,'W')]
def camof(F):
    n='W'
    for a,c in SHOTLIST:
        if a<=F: n=c
    return n
SLIP_F=[]
def lens_masks(oc,gc,cam=None):
    s,x0,y0=cam or (1,0,0); yy,xx=np.mgrid[0:W,0:W]
    l=((xx-(oc[0]-x0)*s)**2+(yy-(oc[1]-y0)*s)**2<=(214.1*s)**2)&((xx-(gc[0]-x0)*s)**2+(yy-(gc[1]-y0)*s)**2<=(214.9*s)**2)
    return l,(cv2.erode(l.astype(np.uint8),np.ones((5,5),np.uint8))>0)
def picture(only=None):
    c1=J('cells','two-shots','trace.json'); c2=J('cells','who-is-in-front','trace.json'); c3=J('cells','the-third-opens','trace.json'); c4=J('cells','passage','trace.json')
    r2=load_mod('c2_render',os.path.join(CARD,'cells','who-is-in-front','build','render.py')); sc,bridge=passage(); HL=header_layer()
    sc3=load_mod('c3_scene',os.path.join(CARD,'cells','the-third-opens','build','scene.py')); sc3.RIG_SCALE=KM
    rec2=SH.Rec(r2); rec3=SH.Rec(sc3); rec4=SH.Rec(sc.rig)
    sl=slips(c2['frames'])
    entry={}
    for E,inn,nm in (('MOWER',sc.E_MOW_IN,'mower'),('KIT',sc.E_KIT_IN,'kit')):
        P2=sc.params(inn); P2['present']=P2['present']|{nm}; sc.rig.CAM_SET=(14+16*P2['cam_fold'],30+40*P2['cam_fold']); m=np.zeros((W,W),bool)
        for n_,w_,g_,a_ in sc.rig.sprites(P2):
            if sc.GROUP.get(n_)==E: m|=a_>0.5
        entry[E]={'frame':inn,'px_total':int(m.sum()),'px_outside_lens':int((m&~sc.LENS_IN).sum())}; assert entry[E]['px_outside_lens']==0,entry
    json.dump(entry,open(os.path.join(OUT,'cell4_entry_recheck.json'),'w'))
    p=None
    if only is None:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x960','-r','24','-i','-','-an','-c:v','ffv1','-pix_fmt','bgr0',os.path.join(OUT,'pre.mkv')],stdin=subprocess.PIPE)
    rows=[]; stats=[]; reg=(GEO['stage_px']['ochre']['c'],GEO['stage_px']['green']['c']); got={}
    def emit(img,row,h=None):
        F=row['F']; row['t']=round(F/FPS,4); st={'F':F,'cam':row['cam']}; cam=CAMS[row['cam']]
        if F>0 and camof(F-1)!=row['cam']: row['acts']=row['acts']+[{'who':'EDITOR','act':'HARD_CUT camera '+camof(F-1)+' -> '+row['cam']}]
        if row.get('overlap') in ('OCHRE','GREEN','BLACK','PAPER'):
            l,li=lens_masks(row['discs'][0],row['discs'][1],cam)
            fill={'OCHRE':COL['ochre'],'GREEN':COL['green'],'BLACK':COL['black'],'PAPER':COL['paper']}[row['overlap']]
            st['lens_interior_px']=int(li.sum()); st['lens_px_not_flat_fill']=int((np.abs(img.astype(int)-np.array(fill)).max(axis=2)>0)[li].sum()) if li.any() else 0
        if h: st['h']=h
        if only is not None: got[F]=img; rows.append(row); return
        if F in (263,264,C3_0-1,C3_0,911,912,923,924,1271,1272,1319,1320,NF-1) or F%12==0: cv2.imwrite(os.path.join(OUT,f'pre_{F:04d}.png'),cv2.cvtColor(img,cv2.COLOR_RGB2BGR))
        st['sha1']=hashlib.sha1(img.tobytes()).hexdigest(); rows.append(row); stats.append(st); p.stdin.write(img.tobytes())
    want=lambda F: only is None or F in only
    GR={'man':('man','mbody','mhead','marm'),'boy':('boy','bbody','bhead')}
    # cell 1
    for r in c1['rows']:
        F=r['frame']
        if not want(F): continue
        img=rd(os.path.join(S,'two-shots','frames-scene',f"{r['frame']:04d}.png"))
        emit(img,{'F':F,'cam':'W','cell':'two-shots','f':r['frame'],'shot':r['shot'],'overlap':'NONE','discs':[r['ochre_c'],r['green_c']],'acts':[{'who':a['who'],'act':a['act']} for a in r['acts']]})
    # cell 2 (lossless from its trace; the editor's slips keyed in; close shots through the camera)
    c2k=[c2['frames'][f] for f in C2_KEEP]; sl={k:v for k,v in sl.items() if k in C2_KEEP}
    for j,r in enumerate(c2k):
        F=264+j
        if not want(F): continue
        M,B=r['objects']; cn=camof(F); rec2.clear()
        if CAMS[cn] is None:
            img,st=r2.compose(r); assert st['fig_px_in_lens']==0; h={'man':st['man_h'],'boy':st['boy_h']}
        else:
            gm,am=r2.man_layer(M,M['disc_x']); (gb,ab),(gw,aw)=r2.boy_layers(B,B['disc_x'])
            sprs=[('man','O')+rec2.src(gm),('mower','G')+rec2.src(gw),('boy','G')+rec2.src(gb)]
            img,st=SH.shot(sprs,(M['disc_x'],M['disc_y'],214.1),(B['disc_x'],B['disc_y'],214.9),r2.FILL[r['overlap']],CAMS[cn],COL,groups=GR); assert st['fig_px_in_lens']==0; h=st['h']
        acts=[{'who':o['id'],'act':e} for o in r['objects'] for e in o['events']]+[{'who':w,'act':a} for w,a in sl.get(r['f'],[])]
        emit(img,{'F':F,'cam':cn,'cell':'who-is-in-front','f':r['f'],'shot':'C2','overlap':r['overlap'],'discs':[[M['disc_x'],M['disc_y']],[B['disc_x'],B['disc_y']]],'acts':acts},h)
    # cell 3: frames 0-47 are the cell's frame-by-frame mattes as delivered; from 48 (hinged rig) rendered here from its trace
    for r in yield_rows(c3['frames']):
        F=C3_0+r['f']
        if not want(F): continue
        cn=camof(F); rec3.clear()
        if r['f']<48: img=rd(os.path.join(S,'the-third-opens','frames-pre',f"f{r['f']:03d}.png")); h=None
        elif CAMS[cn] is None:
            img,st,_=sc3.compose(r); assert st['fig_px_in_lens']==0; h=st['h']
        else:
            sprs=[(n,w)+rec3.src(g) for n,w,g,a in sc3.sprites(sc3.row_params(r))]
            img,st=SH.shot(sprs,sc3.OC,sc3.GC,sc3.FILL[r['overlap']],CAMS[cn],COL,groups=GR); assert st['fig_px_in_lens']==0; h=st['h']
        emit(img,{'F':F,'cam':cn,'cell':'the-third-opens','f':r['f'],'src_f':r['src_f'],'third_gain':r['third_gain'],'shot':'C3','overlap':r['overlap'],'discs':[r['discs']['ochre'][:2],r['discs']['green'][:2]],'acts':[{'who':o['id'],'act':e} for o in r['objects'] for e in o['events']]},h)
    # cell 4 and the end hold
    BR={0:[('M','GRIP_KIT'),('B','STEP_UP')],2:[('M','CARRY_KIT_TO_EDGE')],4:[('B','STEP_UP')],8:[('B','STEP_UP')],10:[('M','SET_KIT_DOWN')]}
    XA={204:[('M','LOOK_AT_PAPER_AND_WAIT')],252:[('M','OPEN_HANDS_HELD')],112:[('CRANE','REACHES_MAN_AND_HOVERS')],280:[('CRANE','FLY_TO_ARM')],292:[('CRANE','LAND_ON_ARM')]}
    def c4frame(f,F,e=None):
        cn=camof(F); rec4.clear()
        if CAMS[cn] is None:
            img,st=sc.compose(f); assert st['lens_nonpaper_px']==0 and sum(st['type_px_in_lens_or_disc'].values())==0; h=st['h']
            if e is not None: img=np.clip(img.astype(np.float32)*(1-HL[...,None])+np.array(COL['ink'],np.float32)*HL[...,None]+0.5,0,255).astype(np.uint8)
        else:
            sprs=[(n,w)+rec4.src(g) for n,w,g,a in sc.sprites2(sc.params(f),f)]
            t0=np.full((W,W,3),255,np.float32); sc.draw_type(t0,f); ta=(255-t0[...,0])/(255-COL['ink'][0])
            img,st=SH.shot(sprs,sc.OC,sc.GC,COL['paper'],CAMS[cn],COL,type_alpha=ta,groups=GR); assert st['fig_px_in_lens']==0; h=st['h']
        return img,cn,h
    for r in c4['frames']:
        f=r['f']; F=912+f
        if not want(F): continue
        img,cn,h=c4frame(f,F)
        if f<BRIDGE: acts=[{'who':w,'act':a} for w,a in BR.get(f,[])]
        else: acts=[{'who':o['id'],'act':e} for o in r['objects'] for e in o['events']]+[{'who':g.get('by') or g.get('entity'),'act':'GRAPH:'+g['rule']+':'+str(g.get('entity'))} for g in r['graph_events']]
        acts+=[{'who':w,'act':a} for w,a in XA.get(f,[])]
        emit(img,{'F':F,'cam':cn,'cell':'passage','f':f,'shot':'C4','overlap':'PAPER','discs':[r['discs']['ochre'][:2],r['discs']['green'][:2]],'acts':acts,'restaged_by_editor':f<BRIDGE},h)
    for e in range(NEND):
        F=END0+e
        if not want(F): continue
        fe=360+min(e,47); img,cn,h=c4frame(fe,F,e); acts=[]
        if e==0: acts=[{'who':'EDITOR','act':'header in place on this cut'},{'who':'CRANE','act':'BEAT_WINGS'},{'who':'B','act':'HOLD_SHEET (sheet runs through its cut frames)'}]
        if e==44: acts=[{'who':'CRANE','act':'SETTLE'}]
        if e==48: acts=[{'who':'ALL','act':'HOLD'}]
        emit(img,{'F':F,'cam':cn,'cell':'end','f':e,'shot':'END','overlap':'PAPER','discs':[list(reg[0]),list(reg[1])],'acts':acts,'rig_frame':fe},h)
    if only is not None: return got
    p.stdin.close(); p.wait(); assert len(rows)==NF
    ev=[]
    for i in range(1,NF):
        if rows[i]['overlap']!=rows[i-1]['overlap']:
            near=[(rows[j]['F'],a) for j in range(max(0,i-2),min(NF,i+3)) for a in rows[j]['acts']]
            ev.append({'F':i,'from':rows[i-1]['overlap'],'to':rows[i]['overlap'],'acts_within_2_frames':near})
    camcuts=[a for a,c in SHOTLIST if a>0]
    json.dump({'fps':FPS,'frames_total':NF,'cells':[{'name':n,'F0':a,'n':k} for n,a,k in CELLS]+[{'name':'end','F0':END0,'n':NEND}],
               'cuts':sorted(set([60,108,144,168,264,C3_0,912,1272]+camcuts)),'cuts_between_cells':[264,C3_0,912,1272],'cell2_rows_kept':C2_KEEP,'yield_keys':{'man':{k:{str(a):b for a,b in v.items()} for k,v in YM.items()},'boy':{k:{str(a):b for a,b in v.items()} for k,v in YB.items()}},'camera_cuts':camcuts,
               'cameras':{k:(None if v is None else {'scale':v[0],'stage_x0':v[1],'stage_y0':v[2]}) for k,v in CAMS.items()},'shotlist':SHOTLIST,'man_rig_scale':KM,
               'editor_slips_cell2':{str(264+C2_KEEP.index(k)):v for k,v in sl.items()},
               'bridge_cell4_first_12_frames':bridge,'overlap_changes':ev,'frames':rows},open(os.path.join(BRD,'trace.json'),'w'))
    json.dump(stats,open(os.path.join(OUT,'stats.json'),'w')); print('picture',NF,'frames; overlap changes',[(e['F'],e['to']) for e in ev])
def look(fs,name):
    got=picture(only=set(fs)); t=[]
    for F in fs:
        im=cv2.resize(got[F],(480,480),interpolation=cv2.INTER_AREA); cv2.putText(im,str(F),(6,18),0,0.6,(255,0,0),2); t.append(im)
    while len(t)%4: t.append(np.full((480,480,3),255,np.uint8))
    cv2.imwrite(os.path.join(OUT,name),cv2.cvtColor(np.vstack([np.hstack(t[i:i+4]) for i in range(0,len(t),4)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85])
# ------------------------------------------------------------------ sound
L='/home/user/hartswf0/cineosis-lab/lab/clips/'
CL={'bed_ochre':'51ce11f9-30c6-5cf7-8f5e-9e7acf92fd2e','bed_green':'497f7a8c-b3f6-50c3-bae0-ee81a2cf6824','hits':'3e715a85-7f0d-5329-8ec7-7779de3b270a'}
def aload(cid):
    raw=subprocess.run(['ffmpeg','-v','error','-i',L+cid+'.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(np.float64)
def rms_db(x): return float(20*np.log10(np.sqrt(np.mean(np.square(x)))+1e-12))
def rwav(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768.; assert w.getframerate()==SR and w.getnchannels()==1; return x
def wwav(p,x):
    w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
def sound():
    T=json.load(open(os.path.join(BRD,'trace.json'))); rows=T['frames']; n=NF*spf; BED0=168; PH0=264
    def bed(cid,target=-20.0):       # same cut and level as the cells; loop phase 0 at film frame 264 (0:11); laid from 0:07 to the end
        x=aload(cid); x=x[int(0.15*SR):len(x)-int(0.15*SR)]; x=x*10**((target-rms_db(x))/20); Lx=len(x)
        idx=(np.arange(BED0*spf,n)-PH0*spf)%Lx; out=np.zeros(n); out[BED0*spf:]=x[idx]; return out,Lx/SR
    BO,lo=bed(CL['bed_ochre']); BG,lg=bed(CL['bed_green'])
    def ramp(g,k=2):
        s=np.repeat(np.asarray(g,float),spf); kk=k*spf; return np.convolve(np.pad(s,(kk//2,kk-kk//2-1),mode='edge'),np.ones(kk)/kk,mode='valid')[:n]
    IMP=248   # cell 1's logged IMPACT frame: both beds come up to full on it
    def g_bed(duck):
        g=[]
        for r in rows:
            F=r['F']; o=r['overlap']
            if F<BED0: g.append(0.0)
            elif F<IMP: g.append(0.5)
            elif o==duck: g.append(10**(-12/20))
            elif o=='PAPER': g.append(10**(-6/20))
            else: g.append(1.0)
        return ramp(g)
    gO=g_bed('GREEN'); gG=g_bed('OCHRE')
    # stems delivered by the cells (wav, git-ignored), cell mix scalings undone
    def lay(buf,F0,x,k=1.0):
        s=F0*spf; e=min(n,s+len(x)); buf[s:e]+=k*x[:e-s]
    own_o=np.zeros(n); own_g=np.zeros(n); act_m=np.zeros(n); act_b=np.zeros(n); act4=np.zeros(n); hand=np.zeros(n)
    lay(own_o,0,rwav(os.path.join(S,'two-shots','stem_ochre_scene.wav'))); lay(own_g,0,rwav(os.path.join(S,'two-shots','stem_green_scene.wav')))
    # branch A: cell 2's act stems are re-laid in the runs of rows that are kept (5 ms fades at each splice)
    runs=[]; 
    for j,f in enumerate(C2_KEEP):
        if runs and runs[-1][1]+runs[-1][2]==f: runs[-1][2]+=1
        else: runs.append([264+j,f,1])
    for buf,nm in ((act_m,'act_man.wav'),(act_b,'act_boy.wav')):
        x=rwav(os.path.join(S,'who-is-in-front','stems',nm))
        for F0,f0,k in runs:
            y=x[f0*spf:(f0+k)*spf].copy(); e=240; y[:e]*=np.linspace(0,1,e); y[-e:]*=np.linspace(1,0,e); lay(buf,F0,y)
    k4=1/J('sources','passage','sound_report.json')['mix_scale']
    # branch A: cell 3's act tracks are rebuilt from the FILM trace by the cell's own rule (cells/the-third-opens/build/sound.py:
    # the two foraged blows, one level per logged act), so every blow sits on the act as re-timed
    h=aload(CL['hits']); env=np.sqrt(np.convolve(h**2,np.ones(480)/480,mode='same')); d=np.diff(env,prepend=0); ons=[]
    for _ in range(2):
        i=int(np.argmax(d)); ons.append(i); d[max(0,i-SR//2):i+SR//2]=0
    def hit3(i,dur=0.30):
        x=h[max(0,i-240):i+int(dur*SR)].copy(); f=np.ones(len(x)); t=int(0.06*SR); f[-t:]=np.linspace(1,0,t); f[:120]=np.linspace(0,1,120); x*=f
        return x*(0.5/(np.abs(x).max()+1e-9))
    HM3,HB3=hit3(ons[0]),hit3(ons[1])
    LEVEL={'STRAIN':0.45,'EASE_OFF':0.35,'HANDS_OFF':0.4,'FOOTFALL_YIELD':0.6,'RAP':1.0,'BUMP':1.0,'PUSH_TRIPOD_IN':0.3,'PULL_TRIPOD_BACK':0.3,'PUSH_MOWER_IN':0.3,'PULL_MOWER_BACK':0.3}
    c3acts=[]
    for r in rows:
        if r['cell']!='the-third-opens': continue
        for a in r['acts']:
            if a['act'] in LEVEL and a['who'] in ('M','B'):
                lay(act_m if a['who']=='M' else act_b,r['F'],(HM3 if a['who']=='M' else HB3),LEVEL[a['act']]); c3acts.append([r['F'],a['who'],a['act']])
    lay(act4,912,rwav(os.path.join(S,'passage','stems','act_foraged.wav')),k4); lay(hand,912,rwav(os.path.join(S,'passage','stems','act_handmade.wav')),k4)
    # editor's additions: one foraged blow when the tripod is set down again (F 922); handmade wing and cloth bursts in the end hold
    h=aload(CL['hits']); env=np.sqrt(np.convolve(h**2,np.ones(480)/480,mode='same')); d=np.diff(env,prepend=0); on=[]
    for _ in range(3):
        i=int(np.argmax(d)); on.append(i); d[max(0,i-SR//2):i+SR//2]=0
    x=h[max(0,on[2]-240):on[2]+int(0.30*SR)].copy(); f=np.ones(len(x)); t=int(0.06*SR); f[-t:]=np.linspace(1,0,t); f[:120]=np.linspace(0,1,120); x*=f; x*=0.35/(np.abs(x).max()+1e-9)
    lay(act4,922,x)
    # repair r1: one foraged blow (the same slice, quieter) on each logged SLIP of the deadlock; handmade wing bursts wherever the crane flies
    for F,acts in T.get('editor_slips_cell2',{}).items():
        for w,a in acts:
            if a=='SLIP': lay(act_m if w=='M' else act_b,int(F),x*0.6)
    rng=np.random.default_rng(5)
    def burst(dur,lo_,hi,amp):
        m=int(dur*SR); x=rng.standard_normal(m); X=np.fft.rfft(x); fq=np.fft.rfftfreq(m,1/SR); X[(fq<lo_)|(fq>hi)]=0; x=np.fft.irfft(X,m)
        x*=np.minimum(np.linspace(0,1,m)*12,1)*np.linspace(1,0,m)**2; return x*(amp/(np.abs(x).max()+1e-9))
    wings=[END0+e for e in range(0,44) if ((360+e)%2==0 and ((360+e)//2)%8==2)]+[912+f for f in range(112,280) if not (146<=f<156) and f%2==0 and (f//2)%8==2]; cloth=[END0+e for e in range(3,48,18)]
    for F in wings: lay(hand,F,burst(0.11,250,2600,0.22 if F>=END0 else 0.12))
    for F in cloth: lay(hand,F,burst(0.30,150,1000,0.07))
    # third sound, recomputed for the film from the film's beds
    def g3(F,r):
        if r['cell']=='the-third-opens': return r['third_gain']
        if r['cell']=='passage': return 1.0+0.8*c4s[r['f']]
        if r['cell']=='end': return 1.0
        return 0.0
    c4s=[x['third_swell'] for x in J('cells','passage','trace.json')['frames']]
    gT=ramp([g3(r['F'],r) for r in rows],k=4); gT=np.concatenate([np.zeros(spf),gT[:-spf]]); gT[:PAPER0*spf]=0   # nothing before the frame the overlap is PAPER
    paper=np.zeros(n,bool); paper[PAPER0*spf:]=True
    # editor: the bed product sits at -22 dBFS at gain 1 (cell 3 used -17; its peaks cost the whole film 5 dB of level)
    PB=BO*BG; C=np.sqrt(np.mean(PB[paper]**2))/10**(-22/20); PA=act_m*act_b; C2=np.abs(PA[C3_0*spf:912*spf]).max()/0.5
    def third(mo=False,mg=False):
        return ((BO*(0 if mo else 1))*(BG*(0 if mg else 1))/C+(act_m*(0 if mo else 1))*(act_b*(0 if mg else 1))/C2*(np.arange(n)<912*spf))*gT
    TH=third()
    stems={'own_ochre_cell1':own_o,'own_green_cell1':own_g,'bed_ochre':BO*gO,'bed_green':BG*gG,'act_man':act_m,'act_boy':act_b,'act_foraged_cell4':act4,'act_handmade':hand,'third':TH}
    mix=sum(stems.values()); fade=np.ones(n); fade[-12*spf:]=np.linspace(1,0,12*spf); mix*=fade
    pk=float(np.abs(mix).max()); sc=10**(-2.0/20)/pk; mix*=sc
    for k,v in stems.items(): wwav(os.path.join(OUT,k+'.wav'),v*sc)
    wwav(os.path.join(OUT,'mix.wav'),mix)
    win=SR//2; lv=[rms_db(mix[i:i+win]) for i in range(0,n-win+1,win)]
    def peaks(x,k=10,lo_=60,hi=6000,sep=12):
        nf=1<<15; Sx=np.mean([np.abs(np.fft.rfft(x[i:i+nf]*np.hanning(nf))) for i in range(0,len(x)-nf,nf//2)],axis=0); fr=np.fft.rfftfreq(nf,1/SR); Sx[(fr<lo_)|(fr>hi)]=0; out=[]; S2=Sx.copy()
        while len(out)<k:
            i=int(np.argmax(S2))
            if S2[i]<=0: break
            out.append(round(float(fr[i]),1)); S2[(fr>fr[i]-sep)&(fr<fr[i]+sep)]=0
        return out
    pO=peaks(BO[paper]); pG=peaks(BG[paper]); p3=peaks(TH[paper],k=24); new=[]
    for f3 in p3:
        if min(abs(f3-q) for q in pO+pG)<=6: continue
        for a in pO:
            for b in pG:
                for kind,v in (('sum',a+b),('difference',abs(a-b))):
                    if abs(f3-v)<=3: new.append({'hz':f3,'kind':kind,'ochre_peak_hz':a,'green_peak_hz':b})
    def seg(x,a,b): return round(rms_db(x[a*spf:b*spf]),1)
    rep={'evidence':'measured','sr':SR,'dur_s':n/SR,'bed_loop_s':{'ochre':lo,'green':lg},'beds_laid_from_frame':BED0,'loop_phase_zero_at_frame':PH0,
         'mix_scale':sc,'mix_scale_db':round(20*np.log10(sc),2),'mix_peak_dbfs':round(20*np.log10(np.abs(mix).max()),2),'mix_rms_db':round(rms_db(mix),1),
         'half_second_rms_db':[round(v,1) for v in lv],'min_half_second_rms_db_before_last_half_second':round(min(lv[:-1]),1),
         'bed_rms_db_at_cuts_12_frames_each_side':{str(c):{'ochre':[seg(BO*gO*sc,c-12,c),seg(BO*gO*sc,c,c+12)],'green':[seg(BG*gG*sc,c-12,c),seg(BG*gG*sc,c,c+12)]} for c in (264,C3_0,912,1272)},
         'third':{'rms_db_over_PAPER_as_mixed':round(rms_db(TH[paper]*sc),1),'rms_db_before_PAPER':round(rms_db(TH[~paper]),1),
                  'control_ochre_bed_muted_rms_db':round(rms_db(third(mo=True)[paper]),1),'control_green_bed_muted_rms_db':round(rms_db(third(mg=True)[paper]),1),
                  'rms_db_each_side_of_cut_912':[seg(TH*sc,900,912),seg(TH*sc,912,924)],'rms_db_each_side_of_cut_1272':[seg(TH*sc,1260,1272),seg(TH*sc,1272,1284)],
                  'burst_F864_peak_as_mixed':round(float(np.abs(TH[864*spf:872*spf]).max()*sc),3),'C':C,'C2':C2,
                  'peaks_ochre_bed_top10_hz':pO,'peaks_green_bed_top10_hz':pG,'peaks_third_top24_hz':p3,'sum_or_difference_components_not_in_either_top10':new},
         'cell3_acts_laid_from_film_trace':c3acts,'cell2_stem_runs':runs,'longest_gain_ramp_frames':4,'last_fade_frames':12,'editor_added':{'foraged_blow_F':922,'handmade_wing_bursts_F':wings,'handmade_cloth_bursts_F':cloth},
         'stems':{k:round(rms_db(v*sc),1) for k,v in stems.items()}}
    json.dump(rep,open(os.path.join(OUT,'sound_report.json'),'w'),indent=1)
    print(json.dumps({k:rep[k] for k in ('mix_rms_db','mix_peak_dbfs','min_half_second_rms_db_before_last_half_second')}),rep['third']['rms_db_over_PAPER_as_mixed'],len(new))
def encode(crf='12'):   # r1: close shots carry more detail; crf 11 went over 8 MB
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(OUT,'pre.mkv'),'-an','-c:v','libx264','-crf',crf,'-preset','slow','-tune','animation','-pix_fmt','yuv420p','-r','24',os.path.join(OUT,'picture.mp4')])
    print('picture.mp4',os.path.getsize(os.path.join(OUT,'picture.mp4')))
def mux():
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(OUT,'picture.mp4'),'-i',os.path.join(OUT,'mix.wav'),'-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',os.path.join(BRD,'film.mp4')])
    im=cv2.imread(os.path.join(OUT,f'pre_{NF-1:04d}.png')); cv2.imwrite(os.path.join(BRD,'poster.jpg'),im,[cv2.IMWRITE_JPEG_QUALITY,90])
    print('film.mp4',os.path.getsize(os.path.join(BRD,'film.mp4')))
if __name__=='__main__':
    cmd=sys.argv[1] if len(sys.argv)>1 else 'all'
    if cmd=='look': look([int(x) for x in sys.argv[2].split(',')],sys.argv[3])
    if cmd in ('picture','all'): picture()
    if cmd in ('encode','all'): encode(*sys.argv[2:3])
    if cmd in ('sound','all'): sound()
    if cmd in ('mux','all'): mux()
