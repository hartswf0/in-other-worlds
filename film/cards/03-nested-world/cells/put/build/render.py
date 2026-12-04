"""Render cell 'put' (clip frames 0..275). Frames 0..59: POTTERY source, full frame. Frames 60..275: the paper
stage run by runtime.World under law.py; the hand is the only authored motion (poses on twos, FK via rig.py).
Writes frames to ../frames-render/, logs to ../logs/, the rest state to ../world.json."""
import cv2, numpy as np, json, os, math, hashlib, sys
import stage as S, rig, law
from runtime import World, Rejected
CELL=S.CELL; SRCDIR=os.path.join(S.CARD,'sources','put')
OUT=os.path.join(CELL,'frames-render'); LOGS=os.path.join(CELL,'logs')
N_SRC=60; N_STAGE=216; CUT_WIDE=160; RELEASE_TICK=82
NH=(math.sin(math.radians(-38)),-math.cos(math.radians(-38)))      # outward normal at the hold point on the hollow wall
CH=(S.CX,S.T[1]-S.RH)
G_HOLD=(CH[0]+S.RH*NH[0],CH[1]+S.RH*NH[1])
G_START=(G_HOLD[0]-110.0,G_HOLD[1]-452.0)
TH_HOLD=math.radians(26.4)
def lerp(a,b,u): return a+(b-a)*u
def hand_pose(t):
    """authored performance; t is the scene tick. poses change only on even ticks (twos)."""
    t=t-(t%2)
    g=list(G_HOLD); th=TH_HOLD; wr=0.0; pinch=0.0
    if t<4: g=list(G_START); th=TH_HOLD-math.radians(7); wr=math.radians(-7)
    elif t<=48:
        u=(t-4)/44.0; s=u*u*(3-2*u); s=0.5*s+0.5*(1-(1-u)**2)*u+0.5*s*(1-u)   # slow in, heavier slow out
        g=[lerp(G_START[0],G_HOLD[0],s),lerp(G_START[1],G_HOLD[1],s)]
        th=TH_HOLD-math.radians(7)*(1-s); wr=math.radians(-7)*(1-s)+math.radians(3.5)*math.sin(math.pi*u)*u
    elif t<=78:
        back={56:5,58:10,60:13,62:14,64:14,66:11,68:6,70:2}.get(t,0)       # hesitation: draws the disc back, then commits
        g=[G_HOLD[0]+NH[0]*back,G_HOLD[1]+NH[1]*back]
        wr=math.radians({58:-1.5,60:-2.5,62:-3,64:-3,66:-2,68:-1}.get(t,0))
    elif t<96:
        pinch={80:0.0,82:0.9,84:1.05}.get(t,1.12); back={80:0,82:36,84:40,86:43}.get(t,44)   # lets go: springs open and off the rim
        g=[G_HOLD[0]+NH[0]*back,G_HOLD[1]+NH[1]*back]; wr=math.radians({84:-2,86:-4}.get(t,-5) if t>=84 else 0)
    else:
        u=min(1.0,(t-96)/30.0); s=u**1.8; pinch=1.12; wr=math.radians(-5-4*s)
        g=[G_HOLD[0]+NH[0]*44-0.50*s*700,G_HOLD[1]+NH[1]*44-0.866*s*700]; th=TH_HOLD-math.radians(6)*s
    return {'grip_target':g,'root_angle':th,'wrist':wr,'pinch':pinch}
def hand_mats(p):
    root=rig.root_for_grip(p['grip_target'],p['root_angle'],p['wrist'],p['pinch'])
    return rig.matrices(root,p['root_angle'],p['wrist'],p['pinch']),root
# the carried disc is a child of the thumb bone: its centre is one fixed point in the thumb's frame,
# chosen so that at the hold pose the disc lies inside the hollow, tangent to the wall at the grip.
_Mh,_=hand_mats({'grip_target':G_HOLD,'root_angle':TH_HOLD,'wrist':0.0,'pinch':0.0})
DISC_LOCAL=np.linalg.inv(_Mh['thumb'])@np.array([G_HOLD[0]-S.RO*NH[0],G_HOLD[1]-S.RO*NH[1],1.0])
def view_matrix(close):
    if not close: return np.eye(3)
    k=S.CLOSE_K; m=np.eye(3); m[0,0]=m[1,1]=k; m[0,2]=S.W/2-k*S.CLOSE_C[0]; m[1,2]=S.H/2-k*S.CLOSE_C[1]; return m
def load_parts():
    parts={}
    for n in ('forearm','palm','thumb','fingers'):
        im=cv2.imread(os.path.join(CELL,'layers','hand_%s.png'%n),cv2.IMREAD_UNCHANGED).astype(np.float32)
        a=im[...,3:4]/255.0; parts[n]=np.dstack([im[...,:3]*a,a])
    return parts
def circle(img,c,r,col,V):
    p=V@np.array([c[0],c[1],1.0]); k=V[0,0]
    cv2.circle(img,(int(round(p[0]*16)),int(round(p[1]*16))),int(round(r*k*16)),(col[2],col[1],col[0]),-1,cv2.LINE_AA,4)
def over(img,part,M):
    w=cv2.warpAffine(part,M[:2],(S.W,S.H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    a=w[...,3:4]; img[:]=w[...,:3]+img*(1-a); return a[...,0]
def draw(world,mats,close,parts,hand=True):
    V=view_matrix(close); img=np.empty((S.H,S.W,3),np.float32); img[:]=(S.PAPER[2],S.PAPER[1],S.PAPER[0])
    o=world.o
    circle(img,o['black']['pos'],S.RB,S.BLACK,V); circle(img,o['hollow']['pos'],S.RH,S.PAPER,V)
    ha=np.zeros((S.H,S.W),np.float32)
    if hand and mats: ha=np.maximum(ha,over(img,parts['fingers'],V@mats['fingers']))
    circle(img,o['ochre']['pos'],S.RO,S.OCHRE,V); circle(img,o['middle']['pos'],S.RM,S.INNER,V)
    if hand and mats:
        for n in ('forearm','palm','thumb'): ha=np.maximum(ha,over(img,parts[n],V@mats[n]))
    return np.clip(img+0.5,0,255).astype(np.uint8),ha
def reserved_audit(frame,world,close,edge=2):
    """B3 on one frame: the paper crescent (hollow minus ochre) and the middle hold only paper (6 levels, 2 px edge)."""
    V=view_matrix(close); k=V[0,0]; yy,xx=np.mgrid[0:S.H,0:S.W].astype(np.float32)
    def d(oid): p=V@np.array([*world.o[oid]['pos'],1.0]); return np.hypot(xx-p[0],yy-p[1])
    cres=(d('hollow')<S.RH*k-edge)&(d('ochre')>S.RO*k+edge); mid=d('middle')<S.RM*k-edge
    f=frame[...,::-1].astype(np.int16)
    bad=lambda m,col: int(((np.abs(f-np.array(col,np.int16)).max(2)>6)&m).sum())
    return {'crescent_px':int(cres.sum()),'crescent_bad':bad(cres,S.PAPER),'middle_px':int(mid.sum()),'middle_bad':bad(mid,S.PAPER)}
def measure_ochre(frame,close):
    f=frame[...,::-1].astype(np.int16); m=(np.abs(f-np.array(S.OCHRE,np.int16)).max(2)<14).astype(np.uint8)
    if m.sum()<2000: return None
    pts=cv2.findNonZero(m); (x,y),r=cv2.minEnclosingCircle(pts)
    V=view_matrix(close); k=V[0,0]
    if x-r<2 or y-r<2 or x+r>S.W-3 or y+r>S.H-3: return None
    return [(x-V[0,2])/k,(y-V[1,2])/k,r/k]
def source_frames():
    out=[]
    for i in range(N_SRC):
        idx=int(round((0.07+i/24.0)*59.94))+1
        im=cv2.imread(os.path.join(SRCDIR,'pot','%04d.png'%idx))
        out.append((idx,cv2.resize(im[:,45:285],(S.W,S.H),interpolation=cv2.INTER_LANCZOS4)))
    return out
def run(write=True, script=None):
    os.makedirs(OUT,exist_ok=True); os.makedirs(LOGS,exist_ok=True)
    parts=load_parts()
    M0,_=hand_mats(hand_pose(0)); c0=(M0['thumb']@DISC_LOCAL)[:2]
    world=World(S.start_objects(c0)); world.grab('hand','ochre')
    start_hash=world.hash(); ticks=[]; srcidx=[]
    if write:
        for i,(idx,im) in enumerate(source_frames()):
            cv2.imwrite(os.path.join(OUT,'%04d.png'%i),im); srcidx.append(idx)
    for t in range(N_STAGE):
        pose=hand_pose(t); mats,root=hand_mats(pose); jw=rig.joints_world(mats)
        rec={'tick':t,'frame':N_SRC+t,'pose':{k:(v if not isinstance(v,list) else [round(x,3) for x in v]) for k,v in pose.items()},
             'root':[round(root[0],3),round(root[1],3)],'grip':[round(float(x),4) for x in jw['grip']],
             'bones':{k:round(v,5) for k,v in rig.bone_lengths(mats).items()}}
        if world.o['ochre']['state']=='held':
            if t==RELEASE_TICK: world.release('hand','ochre','hollow')     # the fingers part: the disc is no longer the hand's
            else:
                c=(mats['thumb']@DISC_LOCAL)[:2]; world.move('hand','ochre',c)
        world.step()
        close=t<CUT_WIDE; hand_on=close
        frame,ha=draw(world,mats,close,parts,hand=hand_on)
        oc=world.o['ochre']
        rec.update({'station':'CLOSE' if close else 'WIDE','ochre':[round(oc['pos'][0],4),round(oc['pos'][1],4)],'ochre_state':oc['state'],
                    'middle':[round(x,4) for x in world.o['middle']['pos']],'state_hash':world.hash(),
                    'hand_px':int((ha>0.5).sum()),'reserved':reserved_audit(frame,world,close),'ochre_measured':measure_ochre(frame,close)})
        # the disc's own anchor: the point of its rim that was under the grip at the hold pose, carried rigidly
        ang=pose['root_angle']+pose['wrist']+rig.A_CLOSED*(1-pose['pinch'])-(TH_HOLD+rig.A_CLOSED)
        ax=-S.RO*NH[0]; ay=-S.RO*NH[1]; ca,sa=math.cos(ang),math.sin(ang)
        rec['disc_anchor']=[round(oc['pos'][0]-(ca*ax-sa*ay),4),round(oc['pos'][1]-(sa*ax+ca*ay),4)] if t<RELEASE_TICK else None
        ticks.append(rec)
        if write: cv2.imwrite(os.path.join(OUT,'%04d.png'%(N_SRC+t)),frame)
    if write:
        json.dump({'n_src':N_SRC,'src_png_index':srcidx,'cut_wide_tick':CUT_WIDE,'release_tick':RELEASE_TICK,'start_hash':start_hash,'ticks':ticks},open(os.path.join(LOGS,'ticks.json'),'w'))
        json.dump(world.log,open(os.path.join(LOGS,'events.json'),'w'),indent=1)
        final={'schema':'iow-card03-world/1','written_by':'cells/put/build/render.py','tick':world.tick,'fps':S.FPS,
               'stage':{'frame':[S.W,S.H],'tangent_point':list(S.T),'paper':list(S.PAPER)},
               'law':{'module':'cells/put/build/law.py','G':law.G,'SUB':law.SUB,'AIR':law.AIR,'WALL':law.WALL,'contact':'one-sided: |c - host| <= R_host - r'},
               'objects':[o for o in world.public() if o['id']!='hand'],
               'events_sha256':hashlib.sha256(open(os.path.join(LOGS,'events.json'),'rb').read()).hexdigest()}
        for o in final['objects']:
            if o['id']=='ochre': o['holder']=None
        b=(json.dumps(final,indent=1,sort_keys=True)+'\n').encode()
        open(os.path.join(CELL,'world.json'),'wb').write(b)
        open(os.path.join(CELL,'world.sha256'),'w').write(hashlib.sha256(b).hexdigest()+'  world.json\n')
    return world,ticks
if __name__=='__main__':
    w,t=run()
    for e in w.log: print(e)
    print('final',w.public())
