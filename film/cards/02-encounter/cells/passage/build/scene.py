#!/usr/bin/env python3
"""scene.py - cell 4, passage (film 0:38-0:53, 360 frames at 24 fps).
  python3 build/scene.py trace            -> trace.json: acts, poses, the typed entity graph and its rewrites (B43), per frame
  python3 build/scene.py render           -> sources/passage/picture.mp4 + frames-pre/ + stats.json (lens rule applied)
  python3 build/scene.py control          -> sources/passage/control/ : the SAME first entry with a continuous VISIBLE crossing (S220 failing case)
  python3 build/scene.py endings          -> endings/{image_only,type_only,both}.png (S241 matched endings)
  python3 build/scene.py test 0,60 [name] -> sources/passage/test.jpg
Stepped: figure and object poses change on the 2-frame grid (12 poses/s); a RELEASED object moves on every frame until it is inside.
Everything is clipped last against O∩G (rig.OWN_O / OWN_G); type is clipped against both discs."""
import cv2, numpy as np, json, os, sys, subprocess
import rig
from rig import *
N=360; INTERVAL=18
LI=json.load(open(os.path.join(LAY,'index.json')))
# ------------------------------------------------------------------ keys (frame -> value, held until the next key)
def step(keys,f):
    v=None
    for k in sorted(keys):
        if k<=f: v=keys[k]
    return v
def lin(f0,f1,v0,v1,every=2):
    return {f:(v0+(v1-v0)*(f-f0)/(f1-f0)) for f in range(f0,f1+1,every)}
E_MOW_REL,E_MOW_IN=48,56           # release; all pixels inside (asserted against the masks in make_trace)
E_CRANE_OUT=E_MOW_IN+INTERVAL      # 74
E_CRANE_LAND=112
E_KIT_REL,E_KIT_IN=250,258
E_SHEET_OUT=E_KIT_IN+INTERVAL      # 276
E_SHEET_CATCH=312
K={
 # ---- the boy
 'b_pose':{0:15, 12:14,16:15,20:16, 24:15,28:16,32:15,36:16,40:15, 42:16, 48:14,50:13,52:13, 60:14, 76:13,80:14, 92:15,100:16,108:15,120:14, 150:15,160:16,176:15,186:14, 228:15,240:16, 244:15, 262:14, 278:15,282:16, 300:15,306:16,312:14,316:13,320:14, 336:14},
 'b_dx':  {0:-3, 12:0, 16:-2, 20:-6, 24:-10,28:-14,32:-18,36:-22,40:-24, 44:-22, 48:-12,50:0,52:10,54:13, 76:20,80:13, 92:8,100:4,108:8, 150:4,160:0,176:6,186:13, 228:6,240:2, 278:22,280:34,282:46,284:54, 300:50,304:46,308:42,312:46,316:52,320:50},
 'bhead': {0:17, 8:8, 12:4, 42:10,44:14, 48:6, 56:2,60:-8,66:-14,72:-6, 76:12,84:16, 112:10,120:16, 150:18, 176:12,186:16, 210:14, 244:10,250:16,262:12, 276:4,282:0, 312:-10,320:-4, 332:8,336:14,340:18},
 'mow_rot':{0:42},
 # the mower, from frame 12 on its own stage transform (lifted by the boy while HELD; free after RELEASE)
 'mow_turn':{0:0, **lin(12,22,0,-30)},
 'mow_dx': {0:0, **lin(12,22,0,-14), **lin(24,40,-18,-62), 42:-60, 44:-60, **lin(48,56,-64,-92,1)},
 'mow_dy': {0:0, **lin(12,22,0,-70), **lin(24,40,-74,-92)},
 # ---- the man
 'm_dx':  {0:-10, 76:-22,78:-34,80:-42, 96:-36,100:-32,104:-30, 144:-14,148:-8, 160:-2,164:4,168:8,172:10, 184:6,188:0,192:-6,196:-10,200:-12,
           214:-8, 228:-2,232:4,236:8,240:12,244:14, 250:8,252:0,254:-8,256:-14, 286:-12},
 'm_dy':  {0:0, 78:-6,80:-3,82:0},
 'm_rot': {0:5, 14:2,30:0,44:3, 76:-4,78:-9,80:-12, 96:-6,104:0, 144:3,148:5, 160:8,168:11,172:12, 184:8,192:4,200:2, 214:5, 228:8,236:11,244:13, 250:6,254:0,256:-3, 286:0},
 'arm':   {0:-48, 14:-30,30:-20,44:-36,56:-10,66:-30, 76:-90,78:-120,80:-130, 96:-100,104:-70,112:-60, 144:-48,148:-40, 160:-46,168:-52,172:-55, 184:-50,192:-46,200:-44,206:-10,
           214:-40, 228:-46,236:-52,244:-55, 250:-70,252:-20,256:20,260:30, 284:-20,286:-60,288:-74},
 'mhead': {0:-12, 6:-4,12:0, 76:-14,80:-20, 96:-16,104:-18,116:-22,124:-18, 144:0,148:4, 176:8,184:4, 200:-4,206:-14, 214:2, 244:8,250:-4,256:-10,262:-14, 276:0, 296:-18, 320:-6, 332:2,336:8,340:12},
 # the camera and tripod ("kit"): standing at kit_dx 9 (cell 3 TOUCH); carried = lifted and pushed
 'kit_dx': {0:9, **lin(148,158,9,14), **lin(160,172,22,112), 174:112, **lin(184,198,104,12), 200:9,
            **lin(220,226,9,14), **lin(228,244,24,104), 246:102, **lin(250,258,108,142,1)},
 'kit_dy': {0:0, **lin(148,158,0,-14), 160:-14, **lin(184,198,-12,-2), 200:0, **lin(220,226,0,-10), **lin(228,244,-8,8), **lin(250,258,8,11,1)},
 'kit_rot':{0:5, 148:3,152:0, 200:5},
 'kit_turn':{0:0, **lin(220,244,0,15)},
 'cam_fold':{0:0, 208:0.25,210:0.5,212:0.75,214:1.0},          # second try only: he folds the camera down onto the legs
 # ---- the crane (three-piece puppet): body position keys and mode
 'cr_mode':{0:None, E_CRANE_OUT:'FLY', E_CRANE_LAND:'PERCH_CAM', 146:'FLY', 156:'PERCH_HEAD', 280:'FLY', 290:'PERCH_ARM'},
 'cr_xy': {**{E_CRANE_OUT+2*i:(int(470-106*min(1,i/15)), int(336-128*np.sin(min(1,i/15)*np.pi/2)+ (10 if i in (5,6,13,14) else 0))) for i in range(19)},
           146:(352,200),148:(338,196),150:(324,198),152:(312,202),154:(304,204), 280:(306,208),282:(316,218),284:(326,232),286:(334,246),288:(338,256)},
 # ---- the sheet: top-left of its cut-out on stage, and which of the 24 cut frames
 'sh_xy': {**{E_SHEET_OUT+2*i:(446+int(5.6*i),318-int(22*np.sin(i/18*np.pi))+(i*i)//12) for i in range(19)}, 312:(548,352),314:(550,362),316:(552,368),318:(552,364),320:(552,366)},
}
# state continuity: frame 0 takes cell 3's last trace row (read at build time) for every parameter both cells have
_c3=os.path.join(CARD,'cells','the-third-opens','trace.json')
if os.path.exists(_c3):
    for _o in json.load(open(_c3))['frames'][-1]['objects']:
        for _k,_v in _o.items():
            if _k in K and 0 in K[_k] and isinstance(_v,(int,float)): K[_k][0]=_v
K['kit_dx'][200]=K['kit_dx'][0]      # set down where it stood: the partial entry returns it unchanged
def wing(f,mode):
    """HANDMADE wing beat, degrees about each shoulder hinge (positive = tip down). 8-pose cycle at 12 poses/s when flying;
    perched: wings folded down and held, one settling beat after touch-down."""
    cyc=[-34,-22,-4,16,34,24,6,-16]
    if mode=='FLY': return cyc[(f//2)%8]
    return 58
def flap_frames():
    return [f for f in range(N) if step(K['cr_mode'],f)=='FLY' and f%2==0 and (f//2)%8==2]     # start of each down-stroke
ACTS={0:[('B','LOOK_AT_PAPER'),('M','LOOK_AT_PAPER')],8:[('B','TURN_TO_MOWER')],12:[('B','LIFT_MOWER')],24:[('B','PUSH_MOWER_IN')],42:[('B','HESITATE')],
 E_MOW_REL:[('B','RELEASE_MOWER')],50:[('B','STEP_BACK_EMPTY_HANDS')],60:[('B','LOOK_AT_HANDS')],
 76:[('M','RECOIL')],96:[('M','STRAIGHTEN')],116:[('M','LOOK_AT_CRANE')],
 144:[('M','GRIP_KIT')],148:[('M','LIFT_KIT')],160:[('M','PUSH_KIT_IN')],174:[('M','STOP')],184:[('M','PULL_KIT_BACK')],200:[('M','SET_KIT_DOWN_KEEP')],
 208:[('M','FOLD_CAMERA')],214:[('M','GRIP_KIT')],220:[('M','LIFT_KIT')],228:[('M','PUSH_KIT_IN')],246:[('M','HESITATE')],
 E_KIT_REL:[('M','RELEASE_KIT')],252:[('M','STEP_BACK_EMPTY_HANDS')],286:[('M','HOLD_OUT_ARM')],
 278:[('B','REACH_BOTH_ARMS')],E_SHEET_CATCH:[('B','CATCH_SHEET')],332:[('B','LOOK_AT_PAPER'),('M','LOOK_AT_PAPER')]}
# ------------------------------------------------------------------ B43: typed entity graph and rules
ENT={'MOWER':{'type':'tool','world':'G','owner':'BOY','source':'F2 Health: Your Posture (1953) 0f8a091e, matte mower_058','motifs':['reel','handle','spokes']},
     'KIT':{'type':'tool','world':'O','owner':'MAN','source':'F1 THE PHOTOGRAPHER (1948) b51dad21, pieces kit+cam of man_050','motifs':['cloth','legs','box']},
     'CRANE':{'type':'animal','world':'O','owner':None,'source':'F5 Bosque del Apache NWR (2005) ad58742c, frame c136','motifs':['wings','legs'],'rewritten_from':'MOWER'},
     'SHEET':{'type':'cloth','world':'G','owner':None,'source':'F2 Health: Your Posture (1953) 0f8a091e, frames s037-s060','motifs':['cloth','fold'],'rewritten_from':'KIT'},
     'WORDMARK':{'type':'type','world':'PAPER','source':'ref/card.png ink mask','text':'in other worlds','remainder_of':'MOWER->CRANE'},
     'SENTENCE':{'type':'type','world':'PAPER','source':'ref/card.png ink mask','text':'Two worlds make a third.','remainder_of':'KIT->SHEET'}}
RULES={'enter':{'pre':['overlap == PAPER','entity.state == RELEASED (owner logged RELEASE_*)','entity.px_outside_lens == 0 (measured on the masks, 2 px margin)'],
                'effect':'entity.state = IN_TRANSIT; entity is not drawn; interval counter starts'},
       'replace':{'pre':['entity.state == IN_TRANSIT','interval == 18 frames elapsed'],
                  'effect':'entity is removed from the graph; REWRITE[entity] is added with rewritten_from = entity; world = the FAR world'},
       'exit':{'pre':['new entity created by replace','exit arc = far arc of the lens (the near world\'s own edge inside the far disc)'],
               'effect':'new entity is drawn only in (far disc minus lens): it appears at the arc'},
       'remainder':{'pre':['the exited entity is taken into the far world (lands on / is caught by its inhabitant)'],
                    'effect':'one line of the card\'s type leaves the lower cusp and falls to its card position on the paper'},
       'partial':{'pre':['entity.state == HELD','0 < entity.px_inside_lens < entity.px_total','owner pulls back'],
                  'effect':'none: entity.state stays HELD, no interval, no replace, no exit, no type'}}
REWRITE={'MOWER':'CRANE','KIT':'SHEET'}; FAR={'G':'O','O':'G'}
# ------------------------------------------------------------------ params per frame
C3T=os.path.join(CARD,'cells','the-third-opens','trace.json')
def params(f):
    P={k:step(v,f) for k,v in K.items()}
    P['present']=set()
    if f<E_MOW_IN: P['present'].add('mower')
    if f<E_KIT_IN: P['present'].add('kit')
    if f>=12: P['mow_free']={'pose':15,'b_dx':-3}
    return P
def sprites2(P,f):
    rig.CAM_SET=(14+16*P['cam_fold'],30+40*P['cam_fold'])
    out=rig.sprites(P); d={n:(w,g,a) for n,w,g,a in out}
    # crane
    if P['cr_mode']:
        c=LI['crane']; s=2.4; HL,HR,feet=c['hinge_left'],c['hinge_right'],c['feet']
        if P['cr_mode']=='FLY': bx,by=P['cr_xy']                                  # body point = between the shoulders
        else:
            if P['cr_mode']=='PERCH_CAM': m=(d['cam'][2]>0.5); col=slice(352,372)
            elif P['cr_mode']=='PERCH_HEAD': m=(d['mhead'][2]>0.5); xs=np.where(m.any(axis=0))[0]; cx=int(xs.mean()); col=slice(cx-8,cx+8)
            else: m=(d['marm'][2]>0.5); xs=np.where(m.any(axis=0))[0]; cx=int(xs.max()-22); col=slice(cx-8,cx+8)
            ys=np.where(m[:,col].any(axis=1))[0]; px=(col.start+col.stop)//2; py=int(ys.min())+2 if len(ys) else 290
            bx=px; by=py-s*(feet[1]-(HL[1]+HR[1])/2)
        mid=((HL[0]+HR[0])/2,(HL[1]+HR[1])/2); Mb=T(bx,by)@S(s)@T(-mid[0],-mid[1])
        w=wing(f,P['cr_mode'])
        land=[fr for fr in (E_CRANE_LAND,156,290) if 0<=f-fr<8]
        if land: w=[20,20,-10,-10,30,30,50,50][f-land[0]]                          # settling beat on touch-down
        for n,M in (('wl',Mb@R(HL,-w)),('wr',Mb@R(HR,w)),('body',Mb)):
            g,a=rig.piece('crane_'+n,LAY); out.append(('crane_'+n,'O',)+rig.place(g,a,M))
    # sheet
    if f>=E_SHEET_OUT:
        k=((f-E_SHEET_OUT)//2)%24 if f<E_SHEET_CATCH else (12+((f-E_SHEET_CATCH)//3)%12)   # 12 poses/s out of the lens; 8 poses/s once caught
        r=LI['sheet'][k]; g,a=rig.piece(r['file'][:-4],LAY); s=0.46; x,y=P['sh_xy']
        M=T(x,y)@S(s)@T(-(r['x0']+r['w']),0)@T(r['x0'],0)                             # anchored on its right (scissor) edge, top
        M=T(x+110,y)@S(s)@T(-r['w'],0)
        out.append(('sheet','G',)+rig.place(g,a,M))
    return out
# ------------------------------------------------------------------ type (S241)
def type_layer(name):
    p=cv2.imread(os.path.join(LAY,f'type_{name}.png'),cv2.IMREAD_UNCHANGED); r=LI['type_'+name]; s=960/361
    a=cv2.resize(p[:,:,3],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC).astype(np.float32)/255.
    return a,int(round(r['stage_px_origin'][0])),int(round(r['stage_px_origin'][1]))
TYPE={n:type_layer(n) for n in ('wordmark','sentence')}; CUSP_Y=583
def type_y(name,f):
    """top of the line's layer on stage at frame f, or None. It leaves the cusp (its bottom edge at the cusp), falls with
    gravity (2.4 px/frame^2), lands, is held 2 frames, rebounds 5 px for 2 frames and settles."""
    a,x0,y1=TYPE[name]; t0=E_CRANE_LAND if name=='wordmark' else E_SHEET_CATCH
    if f<t0: return None
    y0=CUSP_Y-a.shape[0]+16; k=f-t0; d=1.2*k*k; D=y1-y0
    if d<D: return int(round(y0+d))
    kl=int(np.ceil(np.sqrt(D/1.2))); j=k-kl
    return y1 if j<2 else (y1-5 if j<4 else y1)
def type_land_frame(name):
    a,x0,y1=TYPE[name]; t0=E_CRANE_LAND if name=='wordmark' else E_SHEET_CATCH; return t0+int(np.ceil(np.sqrt((y1-(CUSP_Y-a.shape[0]+16))/1.2)))
_u=np.where(DISCS_D.any(axis=0),W-1-np.argmax(DISCS_D[::-1],axis=0),0); _u[_u==0]=int(_u.max())
UNDER=(yy>_u[None,:])&((np.abs(xx-477)<110)|(yy>int(_u.max())))   # only in the notch under the cusp, or below both discs
_UNUSED=yy>_u[None,:]          # below the lower outline of the discs; beside the discs: below their lowest point
WM_BAND=(TYPE['wordmark'][2]-6,TYPE['wordmark'][2]+TYPE['wordmark'][0].shape[0]+6)
def draw_type(img,f,st=None,only=None):
    for name in ('wordmark','sentence'):
        if only and name not in only: continue
        y=type_y(name,f)
        if y is None: continue
        a,x0,_=TYPE[name]; L=np.zeros((W,W),np.float32); h=min(a.shape[0],W-y); L[y:y+h,x0:x0+a.shape[1]]=a[:h]
        L[DISCS_D]=0                                                    # never over a disc or the lens
        if y!=TYPE[name][2] and y!=TYPE[name][2]-5: L[~UNDER]=0          # while falling it shows only below the discs' lower outline: it comes out under the cusp
        if name=='sentence' and y!=TYPE[name][2]: L[WM_BAND[0]:WM_BAND[1]]=0   # passes behind the wordmark already lying on the paper
        img[:]=img*(1-L[...,None])+np.array(COL['ink'],np.float32)*L[...,None]
        if st is not None:
            st['type_px'][name]=int((L>0.5).sum()); st['type_px_in_lens_or_disc'][name]=int(((L>0)&((aO>0)|(aG>0))).sum()); st['type_y'][name]=y
# ------------------------------------------------------------------ compose
P3=lambda c: np.array(c,np.float32)
BASE=P3(COL['paper'])*(1-aO[...,None])*(1-aG[...,None])+P3(COL['ochre'])*aO[...,None]*(1-aG[...,None])+P3(COL['green'])*aG[...,None]*(1-aO[...,None])+P3(COL['paper'])*aO[...,None]*aG[...,None]
GROUP={'mower':'MOWER','kit':'KIT','cam':'KIT','crane_wl':'CRANE','crane_wr':'CRANE','crane_body':'CRANE','sheet':'SHEET'}
def seam_err(pre,vis,world):
    """B3: where the object is cut (pre-holdout pixel present, visible pixel absent, neighbours), distance of the visible
    boundary pixel to the arc that cuts it (the OTHER disc's circle). Returns max |distance| in px, and count."""
    cutaway=pre&~vis&LENS_D
    if not cutaway.any() or not vis.any(): return None,0
    edge=vis&(cv2.dilate(cutaway.astype(np.uint8),np.ones((3,3),np.uint8))>0)
    if not edge.any(): return None,0
    d=(dG-GC[2]) if world=='O' else (dO-OC[2])            # ochre-world things are cut by the green circle, and the reverse
    return float(np.abs(d[edge]).max()),int(edge.sum())
def compose(f,holdout=True,with_type=True,figures=True,only_type=None):
    P=params(f); img=BASE.copy()
    st={'f':f,'px':{},'px_in_lens_pre':{},'px_out_lens_pre':{},'seam_max_px':{},'lum':{},'type_px':{},'type_px_in_lens_or_disc':{},'type_y':{},'h':{}}
    pre_g={}; vis_g={}; lum_n={}; vis_n={}
    if figures:
        for n,w,g,a in sprites2(P,f):
            own=OWN_O if w=='O' else OWN_G; pre=a>0.5
            a2=a*own if holdout else a
            img=img*(1-a2[...,None])+g.astype(np.float32)[...,None]*a2[...,None]
            G=GROUP.get(n,n); pre_g[G]=pre_g.get(G,np.zeros((W,W),bool))|pre; vis_g[G]=vis_g.get(G,np.zeros((W,W),bool))|(a2>0.5); vis_n[n]=a2>0.5
            lum_n.setdefault(G,[0.,0.]); lum_n[G][0]+=float((g*a).sum()); lum_n[G][1]+=float(a.sum())
        for G in pre_g:
            st['px'][G]=int(vis_g[G].sum()); st['px_in_lens_pre'][G]=int((pre_g[G]&LENS_IN).sum()); st['px_out_lens_pre'][G]=int((pre_g[G]&~LENS_IN).sum())
            st['lum'][G]=round(lum_n[G][0]/max(lum_n[G][1],1),1)
            if G in ENT:
                e,c=seam_err(pre_g[G],vis_g[G],ENT[G]['world']); st['seam_max_px'][G]=e
        for grp,ns in (('man',('mbody','mhead','marm')),('boy',('bbody','bhead'))):
            m=np.zeros((W,W),bool)
            for n in ns: m|=vis_n[n]
            ys=np.where(m.any(axis=1))[0]; st['h'][grp]=int(ys.max()-ys.min()+1) if len(ys) else 0
    if with_type: draw_type(img,f,st,only_type)
    out=np.clip(img+0.5,0,255).astype(np.uint8)
    st['lens_nonpaper_px']=int((np.abs(out.astype(int)-np.array(COL['paper'])).max(axis=2)>0)[LENS_IN].sum())
    return out,st
# ------------------------------------------------------------------ trace
def make_trace():
    rows=[]; state={'MOWER':'HELD','KIT':'STANDING'}; log=[]; graph=['MAN','BOY','MOWER','KIT']
    for f in range(N):
        P=params(f); _,st=compose(f,with_type=True)
        ev={'M':[],'B':[]}
        for who,act in ACTS.get(f,[]): ev[who].append(act)
        gev=[]
        for E,rel,inn,owner in (('MOWER',E_MOW_REL,E_MOW_IN,'B'),('KIT',E_KIT_REL,E_KIT_IN,'M')):
            if f==rel: state[E]='RELEASED'; gev.append({'rule':'release','entity':E,'by':owner})
            if E=='KIT' and f in (148,220): state[E]='HELD'
            if E=='KIT' and f==200:
                state[E]='STANDING'; gev.append({'rule':'partial','entity':'KIT','max_px_inside':max(r['entities']['KIT']['px_inside_lens'] for r in rows[148:200]),
                                               'px_total':rows[150]['entities']['KIT']['px_total'],'effect':'none'})
            if f==inn-1:   # last frame before the keyed entry: every pre-holdout pixel must already be inside
                pass
            if f==inn:
                Q=params(f-1); Q['present']=Q['present']|{E.lower() if E=='MOWER' else 'kit'}
                # measure the object at the entry frame as if still present
                P2=params(f); P2['present']=P2['present']|{'mower' if E=='MOWER' else 'kit'}
                rig.CAM_SET=(14+16*P2['cam_fold'],30+40*P2['cam_fold'])
                m=np.zeros((W,W),bool)
                for n,w,g,a in rig.sprites(P2):
                    if GROUP.get(n)==E: m|=a>0.5
                outside=int((m&~LENS_IN).sum())
                pre={'overlap_is_PAPER':True,'released':state[E]=='RELEASED','px_outside_lens':outside,'px_total':int(m.sum())}
                ok=pre['released'] and outside==0
                gev.append({'rule':'enter','entity':E,'pre':pre,'pre_met':ok}); assert ok,(E,pre)
                state[E]='IN_TRANSIT'
            if f==inn+INTERVAL:
                Nn=REWRITE[E]; pre={'state_IN_TRANSIT':state[E]=='IN_TRANSIT','interval_frames':f-inn}
                gev.append({'rule':'replace','entity':E,'becomes':Nn,'pre':pre,'pre_met':pre['state_IN_TRANSIT'] and pre['interval_frames']==INTERVAL})
                gev.append({'rule':'exit','entity':Nn,'world':FAR[ENT[E]['world']],'arc':'green circle inside ochre disc' if Nn=='CRANE' else 'ochre circle inside green disc','rewritten_from':E})
                state[E]='REWRITTEN'; state[Nn]='EXITING'; graph=[g for g in graph if g!=E]+[Nn]
        for Nn,fr,by,line in (('CRANE',E_CRANE_LAND,'MAN','WORDMARK'),('SHEET',E_SHEET_CATCH,'BOY','SENTENCE')):
            if f==fr:
                state[Nn]='TAKEN_IN'; gev.append({'rule':'remainder','entity':line,'of':Nn,'landing':'lands on the camera' if Nn=='CRANE' else 'caught over both arms','pre_met':True}); graph=graph+[line]
        if state.get('CRANE')=='EXITING' and st['px_out_lens_pre'].get('CRANE',0)>0 and st['px_in_lens_pre'].get('CRANE',0)==0: state['CRANE']='OUT'
        if state.get('SHEET')=='EXITING' and st['px_in_lens_pre'].get('SHEET',0)==0: state['SHEET']='OUT'
        ents={}
        for E in ('MOWER','KIT','CRANE','SHEET'):
            if E in state:
                ents[E]={'state':state[E],'px_visible':st['px'].get(E,0),'px_inside_lens':st['px_in_lens_pre'].get(E,0),
                         'px_total':st['px_in_lens_pre'].get(E,0)+st['px_out_lens_pre'].get(E,0),'seam_max_px':st['seam_max_px'].get(E)}
        for g in gev: log.append({'f':f,**g})
        rows.append({'f':f,'film_t':round(38+f/24,4),'overlap':'PAPER','discs':{'ochre':OC,'green':GC},'graph':list(graph),
                     'objects':[{'id':'M','events':ev['M'],**{k:P[k] for k in ('m_dx','m_dy','m_rot','arm','mhead','kit_dx','kit_dy','kit_rot','kit_turn','cam_fold')}},
                                {'id':'B','events':ev['B'],**{k:P[k] for k in ('b_pose','b_dx','bhead','mow_rot','mow_turn','mow_dx','mow_dy')}}],
                     'entities':ents,'graph_events':gev,'crane_mode':P['cr_mode'],'wing_deg':wing(f,P['cr_mode']) if P['cr_mode'] else None,
                     'type':{n:{'y':st['type_y'].get(n),'px':st['type_px'].get(n,0)} for n in ('wordmark','sentence')},
                     'lens_nonpaper_px':st['lens_nonpaper_px'],'third_gain':1.0,
                     'third_swell':1.0 if (E_MOW_IN<=f<E_CRANE_OUT or E_KIT_IN<=f<E_SHEET_OUT) else 0.0})
    c3=None
    if os.path.exists(C3T):
        l=json.load(open(C3T))['frames'][-1]; c3={o['id']:{k:v for k,v in o.items() if k not in ('events','push')} for o in l['objects']}
    json.dump({'fps':24,'cell':'passage','film_frames':[912,1271],'interval_frames':INTERVAL,'entities':ENT,'rules':RULES,'rewrite':REWRITE,
               'events':{'mower_release':E_MOW_REL,'mower_inside':E_MOW_IN,'crane_exit':E_CRANE_OUT,'crane_lands':E_CRANE_LAND,'wordmark_lands':type_land_frame('wordmark'),
                         'kit_partial':[160,200],'kit_release':E_KIT_REL,'kit_inside':E_KIT_IN,'sheet_exit':E_SHEET_OUT,'sheet_caught':E_SHEET_CATCH,'sentence_lands':type_land_frame('sentence'),
                         'wing_downstrokes':flap_frames()},
               'continuity':{'cell3_last_row':c3,'this_first_row':{o['id']:{k:v for k,v in o.items() if k!='events'} for o in rows[0]['objects']}},
               'graph_log':log,'frames':rows},open(os.path.join(CELL,'trace.json'),'w'))
    print('trace ok;',len(log),'graph events'); [print(' ',l) for l in log]
def enc(path):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x960','-r','24','-i','-','-an','-c:v','libx264','-crf','10','-preset','slow','-pix_fmt','yuv420p','-r','24',path],stdin=subprocess.PIPE)
def control_frame(f):
    """S220 control: the same entry, but the mower is DRAWN while it crosses (no holdout for it), slides on through the lens
    for the same 18 frames and is swapped for the crane at mid-lens. This is the continuous, visible crossing."""
    img,st=compose(f)
    if E_MOW_REL<=f<E_CRANE_OUT+8:
        P=params(min(f,E_MOW_IN)); P['present']=P['present']|{'mower'}
        if f>=E_MOW_IN: P['mow_dx']=-92-(f-E_MOW_IN)*1.0
        im=img.astype(np.float32)
        if f<E_MOW_IN+INTERVAL//2:
            for n,w,g,a in rig.sprites(P):
                if n=='mower': im=im*(1-a[...,None])+g.astype(np.float32)[...,None]*a[...,None]
        else:
            Q=params(max(f,E_CRANE_OUT)); Q['cr_mode']='FLY'; Q['cr_xy']=(452+(E_CRANE_OUT-f)*1.5,318)
            for n,w,g,a in sprites2(Q,f):
                if n.startswith('crane'): im=im*(1-a[...,None])+g.astype(np.float32)[...,None]*a[...,None]
        img=np.clip(im+0.5,0,255).astype(np.uint8)
        st['lens_nonpaper_px']=int((np.abs(img.astype(int)-np.array(COL['paper'])).max(axis=2)>0)[LENS_IN].sum())
    return img,st
def tiles(fs,fn,cols=4,size=480,path=None):
    t=[]
    for f in fs:
        im=cv2.resize(fn(f)[0],(size,size),interpolation=cv2.INTER_AREA); cv2.putText(im,str(f),(6,18),0,0.5,(120,120,120),1); t.append(im)
    while len(t)%cols: t.append(np.full((size,size,3),255,np.uint8))
    out=np.vstack([np.hstack(t[i:i+cols]) for i in range(0,len(t),cols)])
    if path: cv2.imwrite(path,cv2.cvtColor(out,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,82])
    return out
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='trace': make_trace()
    elif cmd=='test':
        fs=[int(x) for x in sys.argv[2].split(',')]; tiles(fs,compose,path=os.path.join(SRC,sys.argv[3] if len(sys.argv)>3 else 'test.jpg'))
    elif cmd=='render':
        fd=os.path.join(SRC,'frames-pre'); os.makedirs(fd,exist_ok=True); p=enc(os.path.join(SRC,'picture.mp4')); stats=[]
        for f in range(N):
            img,st=compose(f); stats.append(st); p.stdin.write(img.tobytes()); cv2.imwrite(os.path.join(fd,f'f{f:03d}.png'),cv2.cvtColor(img,cv2.COLOR_RGB2BGR))
        p.stdin.close(); p.wait(); json.dump(stats,open(os.path.join(SRC,'stats.json'),'w')); print('rendered',N)
    elif cmd=='control':
        cd=os.path.join(SRC,'control'); os.makedirs(cd,exist_ok=True); p=enc(os.path.join(cd,'control_visible_crossing.mp4')); cs=[]
        for f in range(36,100):
            img,st=control_frame(f); cs.append({'f':f,'lens_nonpaper_px':st['lens_nonpaper_px']}); p.stdin.write(img.tobytes())
        p.stdin.close(); p.wait(); json.dump(cs,open(os.path.join(cd,'control_stats.json'),'w'))
        fs=[44,50,54,58,62,66,70,74,78,82]
        a=tiles(fs,compose,cols=10,size=192); b=tiles(fs,control_frame,cols=10,size=192)
        gap=np.full((6,a.shape[1],3),200,np.uint8)
        cv2.imwrite(os.path.join(CELL,'strip_interval_vs_crossing.jpg'),cv2.cvtColor(np.vstack([a,gap,b]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85])
        print('control max lens px',max(c['lens_nonpaper_px'] for c in cs))
    elif cmd=='endings':
        ed=os.path.join(CELL,'endings'); os.makedirs(ed,exist_ok=True); f=N-1; res={}
        for name,kw in (('image_only',dict(with_type=False)),('type_only',dict(figures=False)),('both',dict())):
            img,st=compose(f,**kw); cv2.imwrite(os.path.join(ed,name+'.png'),cv2.cvtColor(cv2.resize(img,(640,640),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
            res[name]={'lens_nonpaper_px':st['lens_nonpaper_px'],'type_px':st['type_px'],'entity_px':{k:v for k,v in st['px'].items() if k in ENT}}
        json.dump(res,open(os.path.join(ed,'endings.json'),'w'),indent=1); print(res)
