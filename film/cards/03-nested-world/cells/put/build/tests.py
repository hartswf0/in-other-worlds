"""Proofs for cell 'put' (B32, S144, S155). Writes ../logs/tests.json. Every number here is measured by this run."""
import json, os, math, hashlib, subprocess, copy, numpy as np, cv2
import stage as S, rig, law, render as R
from runtime import World, Rejected
from load_world import load
CELL=S.CELL; out={}
T=json.load(open(os.path.join(CELL,'logs','ticks.json'))); ticks=T['ticks']; ev=json.load(open(os.path.join(CELL,'logs','events.json')))
# ---------- B32 ----------
names=[b[0] for b in rig.BONES]
span={n:(min(r['bones'][n] for r in ticks),max(r['bones'][n] for r in ticks)) for n in names}
gaps={g:max(r['bones'][g] for r in ticks) for g in ('_wrist_gap','_knuckle_gap','_thumb_base_gap')}
rel=T['release_tick']
anch=[math.hypot(r['grip'][0]-r['disc_anchor'][0],r['grip'][1]-r['disc_anchor'][1]) for r in ticks if r['tick']<rel]
# independent pixel measure: ochre disc fitted in the rendered frame vs the FK grip
pix=[]
for r in ticks:
    if r['tick']<rel and r['ochre_measured']:
        m=r['ochre_measured']; pix.append((r['tick'],math.hypot(m[0]-r['ochre'][0],m[1]-r['ochre'][1]),abs(math.hypot(r['grip'][0]-m[0],r['grip'][1]-m[1])-S.RO)))
# one logged test pose: rotate the wrist by +10 deg at the hold pose
p0={'grip_target':list(R.G_HOLD),'root_angle':R.TH_HOLD,'wrist':0.0,'pinch':0.0}
M0,root=R.hand_mats(p0); M1=rig.matrices(root,R.TH_HOLD,math.radians(10),0.0)
j0,j1=rig.joints_world(M0),rig.joints_world(M1); d0=(M0['thumb']@R.DISC_LOCAL)[:2]; d1=(M1['thumb']@R.DISC_LOCAL)[:2]
w=j0['wrist']; rot=lambda p:(w+np.array([[math.cos(math.radians(10)),-math.sin(math.radians(10))],[math.sin(math.radians(10)),math.cos(math.radians(10))]])@(np.array(p)-w))
pred={'knuckle':rot(j0['knuckle']),'thumb_tip':rot(j0['thumb_tip']),'finger_tip':rot(j0['finger_tip']),'grip':rot(j0['grip']),'disc_centre':rot(d0)}
got={'knuckle':j1['knuckle'],'thumb_tip':j1['thumb_tip'],'finger_tip':j1['finger_tip'],'grip':j1['grip'],'disc_centre':d1}
out['B32']={'bone_length_px_min_max':{n:[round(a,5),round(b,5)] for n,(a,b) in span.items()},
 'bone_length_max_variation_px':round(max(b-a for a,b in span.values()),6),'joint_gap_max_px':{k:round(v,6) for k,v in gaps.items()},
 'anchor_vs_grip_max_px_until_release':round(max(anch),6),'ticks_checked':len(anch),
 'pixel_check':{'frames':len(pix),'max_centre_error_px_stage':round(max(p[1] for p in pix),3),'max_rim_to_grip_error_px_stage':round(max(p[2] for p in pix),3)},
 'test_pose_wrist_plus_10deg':{k:{'predicted':[round(float(x),3) for x in pred[k]],'fk':[round(float(x),3) for x in got[k]],'moved_px':round(float(np.linalg.norm(np.array(got[k])-np.array({'disc_centre':d0}.get(k,j0.get(k))))),2),'error_px':round(float(np.linalg.norm(pred[k]-got[k])),6)} for k in pred},
 'forearm_unmoved_px':round(float(np.linalg.norm(j1['wrist']-j0['wrist'])),6),
 'pass':bool(max(b-a for a,b in span.values())<0.5 and max(anch)<0.5)}
# ---------- S144 ----------
order=[(e['tick'],e['seq'],e['event']) for e in ev if e['object']=='ochre']
names_=[e[2] for e in order]; idx=lambda n:names_.index(n)
ordered=idx('grab')<idx('release')<idx('falling')<idx('contact')<idx('rest')
def fresh():
    M,_=R.hand_mats(R.hand_pose(0)); w=World(S.start_objects((M['thumb']@R.DISC_LOCAL)[:2])); return w
w=fresh(); h0=w.hash(); w.grab('hand','ochre'); rej=[]
before=list(w.o['ochre']['pos'])
try: w.move('intruder','ochre',(500,500)); rej.append('NOT REJECTED')
except Rejected as e: rej.append(json.loads(str(e)))
moved_by_intruder=w.o['ochre']['pos']!=before
# withheld: a larger radius offered to the hollow (the black disc's own radius, 240 > 189.6), and the ochre host offered to its own middle
w.o['big']={'id':'big','kind':'disc','r':S.RB,'colour':list(S.BLACK),'host':None,'owner':'stage','state':'idle','pos':list(w.o['hollow']['pos']),'prev':list(w.o['hollow']['pos']),'holder':None,'still':0,'taut':True,'tickprev':list(w.o['hollow']['pos'])}
w.grab('hand','big')
try: w.release('hand','big','hollow'); rej.append('NOT REJECTED')
except Rejected as e: rej.append(json.loads(str(e)))
big_state=w.o['big']['state']
# control: the same command with the smaller disc placed inside is accepted
w.move('hand','ochre',(S.CX,S.T[1]-S.RH)); 
try: w.release('hand','ochre','hollow'); ctrl='accepted'
except Rejected as e: ctrl='REJECTED '+str(e)
for _ in range(30): w.step()
h_mid=w.hash(); w.reset(); h_reset=w.hash()
# determinism: rerun the whole scene without writing and compare per-tick state hashes
w2,t2=R.run(write=False)
same=all(a['state_hash']==b['state_hash'] for a,b in zip(ticks,t2))
out['S144']={'ochre_event_order':order,'release<falling<contact<rest':bool(ordered),
 'withheld_non_holder_move':rej[0],'object_moved_by_non_holder':bool(moved_by_intruder),
 'withheld_larger_radius_into_hollow':rej[1],'larger_disc_state_after':big_state,'control_smaller_disc_release':ctrl,
 'reset':{'start_hash':h0,'hash_after_running':h_mid,'hash_after_reset':h_reset,'restored':bool(h0==h_reset and h_mid!=h0)},
 'replay_deterministic_all_ticks':bool(same),'n_objects':len(w.o),'n_events_logged':len(ev),
 'pass':bool(ordered and not moved_by_intruder and isinstance(rej[0],dict) and isinstance(rej[1],dict) and big_state=='held' and h0==h_reset and same)}
# ---------- S155 ----------
world,sha=load(); b=open(os.path.join(CELL,'world.json'),'rb').read()
p=subprocess.run(['python3','-c','import sys;sys.path.insert(0,%r);from load_world import load;w,h=load();print(h)'%os.path.dirname(os.path.abspath(__file__))],capture_output=True,text=True)
och=[o for o in world['objects'] if o['id']=='ochre'][0]; mid=[o for o in world['objects'] if o['id']=='middle'][0]
ideal_o=(S.CX,S.T[1]-S.RO); ideal_m=(S.CX,S.T[1]-S.RM)
err_o=math.hypot(och['pos'][0]-ideal_o[0],och['pos'][1]-ideal_o[1]); err_m=math.hypot(mid['pos'][0]-ideal_m[0],mid['pos'][1]-ideal_m[1])
tang=abs(math.hypot(och['pos'][0]-S.CX,och['pos'][1]-(S.T[1]-S.RH))-(S.RH-S.RO))
# rest measured from the decoded mp4's last frame (WIDE, stage px = screen px)
mp4=os.path.join(CELL,'clip.mp4'); pm=None
if os.path.exists(mp4):
    cap=cv2.VideoCapture(mp4); n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); cap.set(cv2.CAP_PROP_POS_FRAMES,n-1); ok,fr=cap.read()
    if ok:
        m=R.measure_ochre_loose(fr) if hasattr(R,'measure_ochre_loose') else None
        f=fr[...,::-1].astype(np.int16); mk=(np.abs(f-np.array(S.OCHRE,np.int16)).max(2)<30).astype(np.uint8)
        (x,y),r=cv2.minEnclosingCircle(cv2.findNonZero(mk)); pm={'centre':[round(x,2),round(y,2)],'r':round(r,2),'bottom_y':round(y+r,2),'error_vs_T_px':round(math.hypot(x-S.T[0],y+r-S.T[1]),2)}
out['S155']={'world_sha256':sha,'second_process_load_sha256':p.stdout.strip(),'byte_identical_reload':bool(p.stdout.strip()==sha==hashlib.sha256(b).hexdigest()),
 'downstream_cells_loading_it':'not verified here: cells refuse and turn are built by other makers; the loader and the hash are what this cell can prove',
 'rest_error_px':{'ochre_vs_card_rest':round(err_o,3),'middle_vs_card_rest':round(err_m,3),'ochre_tangency_gap':round(tang,4)},
 'rest_measured_from_decoded_last_frame':pm,'final_states':{o['id']:o['state'] for o in world['objects']},'pass':bool(p.stdout.strip()==sha and err_o<1.5 and err_m<1.5)}
# ---------- frames ----------
fr=[cv2.imread(os.path.join(CELL,'frames-render','%04d.png'%i)) for i in range(R.N_SRC+R.N_STAGE)]
dif=[float(np.abs(fr[i].astype(np.int16)-fr[i-1]).mean()) for i in range(1,len(fr))]
contact=[e['tick'] for e in ev if e['event']=='contact' and e['object']=='ochre'][0]; rest=[e['tick'] for e in ev if e['event']=='rest'][0]
relrec=ticks[rel]
out['frames']={'source_shot_distinct_frames':1+sum(1 for d in dif[:R.N_SRC-1] if d>0.2),'source_png_indices_unique':len(set(T['src_png_index'])),
 'fall_and_rock_distinct_frames_release_to_rest':sum(1 for i in range(R.N_SRC+rel,R.N_SRC+rest) if dif[i-1]>0.01),
 'release_tick':rel,'contact_tick':contact,'rest_tick':rest,'cut_wide_tick':T['cut_wide_tick'],
 'max_ochre_step_px_per_tick_after_release':round(max(math.hypot(ticks[i]['ochre'][0]-ticks[i-1]['ochre'][0],ticks[i]['ochre'][1]-ticks[i-1]['ochre'][1]) for i in range(rel+1,len(ticks))),2),
 'hand_px_at_release':relrec['hand_px'],'hand_fraction_of_frame_area_at_release':round(relrec['hand_px']/(S.W*S.H),3),
 'ochre_disc_diameter_fraction_of_frame_width_CLOSE':round(2*S.RO*S.CLOSE_K/S.W,3),
 'reserved_zone_bad_px_total_rendered':sum(r['reserved']['crescent_bad']+r['reserved']['middle_bad'] for r in ticks)}
# reserved audit on the decoded mp4
if os.path.exists(mp4):
    cap=cv2.VideoCapture(mp4); bad=0; worst=0; i=0; bad3=0; bad4=0
    class W_: pass
    while True:
        ok,f=cap.read()
        if not ok: break
        if i>=R.N_SRC:
            r=ticks[i-R.N_SRC]; ww=W_(); ww.o={'hollow':{'pos':[S.CX,S.T[1]-S.RH]},'ochre':{'pos':r['ochre']},'middle':{'pos':r['middle']}}
            a=R.reserved_audit(f,ww,r['station']=='CLOSE'); b_=a['crescent_bad']+a['middle_bad']; bad+=b_; worst=max(worst,b_)
            a3=R.reserved_audit(f,ww,r['station']=='CLOSE',3); bad3+=a3['crescent_bad']+a3['middle_bad']; a4=R.reserved_audit(f,ww,r['station']=='CLOSE',4); bad4+=a4['crescent_bad']+a4['middle_bad']
        i+=1
    pr=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-of','json',mp4],capture_output=True,text=True)
    out['mp4']={'frames_decoded':i,'reserved_zone_bad_px_total_decoded':bad,'worst_frame_bad_px':worst,'bad_px_total_with_3px_edge':bad3,'bad_px_total_with_4px_edge':bad4,'bytes':os.path.getsize(mp4),'streams':json.loads(pr.stdout)['streams']}
json.dump(out,open(os.path.join(CELL,'logs','tests.json'),'w'),indent=1,default=str)
print(json.dumps(out,indent=1,default=str))
