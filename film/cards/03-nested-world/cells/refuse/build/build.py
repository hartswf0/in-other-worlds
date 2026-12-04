"""Build cell 'refuse' in four separate processes (stage = argv[1]). Three stores kept apart (S226):
  world/   execution traces (commands, events, state hashes, one retained snapshot): runA, runB, trials -- no pixels, no camera
  edit/    edl.json: which run, which ticks, which camera station, in what order   -- no world state
  frames-render/  rendered frames (git-ignored) -> clip.mp4
stage twin   : run A executed and stored.
stage fork   : (new process) run A's stored trace is read back, its world after tick 7 restored and hash-checked, and the changed
               live command nest(ochre, black) issued into THAT world at tick 8; the continuation is run B. Instrument hash written.
stage trials : (new process) instrument hash compared with the file written by the fork stage, then the held-out trials and the table.
stage frames : (new process) frames from stored traces + edit; proofs; control composites."""
import os, sys, json, hashlib, math, subprocess, shutil
import numpy as np, cv2
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
CELL=os.path.dirname(HERE); CARD=os.path.dirname(os.path.dirname(CELL)); PUT=os.path.join(CARD,'cells','put')
fsha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
jsha=lambda o: hashlib.sha256(json.dumps(o,sort_keys=True).encode()).hexdigest()
INSTR=os.path.join(HERE,'nest.py'); DEPS=[os.path.join(PUT,'build',f) for f in ('law.py','rig.py','runtime.py')]+[os.path.join(PUT,'layers','hand_rig.json')]
def instr_hash(): return {'nest.py':fsha(INSTR),**{os.path.relpath(p,CARD):fsha(p) for p in DEPS}}
import nest, draw, things as TG
STAGE=sys.argv[1]
FR=os.path.join(CELL,'frames-render'); WD=os.path.join(CELL,'world'); ED=os.path.join(CELL,'edit'); CT=os.path.join(CELL,'frames-control')
B,O,TH,THINGS,IMAGES,WO,OBJ=TG.B,TG.O,TG.TH,TG.THINGS,TG.IMAGES,TG.WO,TG.OBJ
hs=lambda tr:[s['state_hash'] for s in tr['ticks']]
load=lambda k: json.load(open(os.path.join(WD,'run%s.trace.json'%k)))
trials=[('T1','ring','mirror'),('T2','ring','record'),('T3','cup','mirror')]
names=['black','ochre','cup','mirror','record','ring']
if STAGE=='twin':
    shutil.rmtree(WD,ignore_errors=True); os.makedirs(WD)
    runA=nest.nest(B,O,ticks=200,snapshot_at=(nest.T_FORK-1,30))
    json.dump(runA,open(os.path.join(WD,'runA.trace.json'),'w')); print('A',runA['outcome'],len(runA['ticks'])); sys.exit()
if STAGE=='fork':
    pa=os.path.join(WD,'runA.trace.json'); stored=json.load(open(pa)); F=nest.T_FORK; snap=stored['snapshots'][str(F-1)]
    W,S=nest.restore([B,O],snap)                                   # the retained event-world after tick 7, from the stored trace
    restored_hash=W.hash(); ok=restored_hash==stored['ticks'][F-1]['world_hash']; assert ok
    changed=['nest','ochre','black']; original=stored['ticks'][F]['commands'][0]
    cont=nest.run([B,O],{F:changed},126,resume=snap)               # the changed live command goes into that world
    runB=dict(cont); runB['ticks']=stored['ticks'][:F]+cont['ticks']; runB['forked_from']={'trace':'world/runA.trace.json','sha256':fsha(pa),'snapshot_tick':F-1,'command_tick':F,'original_command':original,'changed_command':changed}
    json.dump(runB,open(os.path.join(WD,'runB.trace.json'),'w'))
    same=nest.run([B,O],{F:original},200,resume=snap)              # the original command into the same restored world gives A again
    scratch=nest.nest(O,B,ticks=126)                               # control: a from-scratch execution with the changed command from the start
    late=nest.run([B,O],{30:changed},60,resume=stored['snapshots']['30'])   # the same command into A's world at tick 30: it is already bound; the queue entry is not taken
    res={'snapshot_tick':F-1,'restored_world_hash':restored_hash,'equals_stored_hash_at_tick':ok,'original_command':original,'changed_command':changed,
         'continuation_ticks':[cont['ticks'][0]['tick'],cont['ticks'][-1]['tick']],
         'original_command_into_restored_world_reproduces_A':hs(same)==hs(stored)[F:],
         'fork_equals_from_scratch_B':hs(runB)==hs(scratch),'fork_events_equal_from_scratch':cont['events']==scratch['events'],
         'late_command_at_30_changes_nothing':hs(late)==hs(stored)[31:60],'runA_sha256':fsha(pa)}
    json.dump(res,open(os.path.join(WD,'fork_result.json'),'w'),indent=1)
    json.dump({'when':'end of stage fork (twin complete), pid %d'%os.getpid(),'hash':instr_hash()},open(os.path.join(WD,'instrument_hash_twin.json'),'w'),indent=1)
    print(json.dumps(res,indent=1)); print('B',runB['outcome'],[(e['tick'],e['event']) for e in runB['events'] if e['object']=='black']); sys.exit()
if STAGE=='trials':
    rec=json.load(open(os.path.join(WD,'instrument_hash_twin.json'))); now=instr_hash(); same=rec['hash']==now
    if not same: raise SystemExit('instrument changed since the twin: '+json.dumps([rec['hash'],now]))
    TR={tid:nest.nest(TH[h],TH[g],ticks=130) for tid,h,g in trials}
    for k,tr in TR.items(): json.dump(tr,open(os.path.join(WD,'run%s.trace.json'%k),'w'))
    table=[]
    for h in names:
        for g in names:
            if h==g: continue
            tr=nest.nest(THINGS[h],THINGS[g],ticks=80); table.append({'host':h,'guest':g,'guest_r':THINGS[g]['r'],'host_hollow_r':THINGS[h].get('hollow_r'),'outcome':tr['outcome'],
              'reason':(tr['rejections'][0]['reason'] if tr['rejections'] else 'released at tick %d'%[e['tick'] for e in tr['events'] if e['event']=='release'][0])})
    json.dump({'twin_record':rec,'hash_in_this_process':now,'pid':os.getpid(),'unchanged_since_twin':same,'hash_after_trials':instr_hash(),'outcome_table':table},open(os.path.join(WD,'trials_result.json'),'w'),indent=1)
    for tid,h,g in trials: print(tid,h,'<-',g,TR[tid]['outcome'],[(e['tick'],e['event']) for e in TR[tid]['events'] if e['object']==g])
    for r in table: print(r['host'],'<-',r['guest'],r['guest_r'],r['host_hollow_r'],r['outcome'])
    sys.exit()
assert STAGE=='frames'
for d in (FR,ED,CT): shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
runA=load('A'); runB=load('B'); TR={tid:load(tid) for tid,h,g in trials}; runs={'A':runA,'B':runB,**TR}
TRES=json.load(open(os.path.join(WD,'trials_result.json'))); FRES=json.load(open(os.path.join(WD,'fork_result.json'))); table=TRES['outcome_table']
# ---------------- the edit (camera and order only) ----------------
ST={'W0':{'k':1.0,'c':[620,300]},'A_CLOSE':{'k':1.5,'c':[440,400]},'PRESS':{'k':1.2,'c':[800,225]},'WIDE':{'k':0.9,'c':[790,270]},
    'RING':{'k':1.05,'c':[450,360]},'LID':{'k':0.85,'c':[560,250]},'CUP':{'k':1.9,'c':[590,440]}}
EDL=[{'shot':'A1','run':'A','ticks':[0,36],'station':'W0'},{'shot':'A2','run':'A','ticks':[36,68],'station':'A_CLOSE'},
     {'shot':'B1','run':'B','ticks':[0,44],'station':'W0'},{'shot':'B2','run':'B','ticks':[44,70],'station':'PRESS'},{'shot':'B3','run':'B','ticks':[70,124],'station':'WIDE'},
     {'shot':'T1','run':'T1','ticks':[46,75],'station':'RING'},{'shot':'T2','run':'T2','ticks':[62,91],'station':'LID'},{'shot':'T3','run':'T3','ticks':[56,94],'station':'CUP'}]
json.dump({'fps':24,'transitions':'hard cuts only','stations':ST,'shots':EDL},open(os.path.join(ED,'edl.json'),'w'),indent=1)
# ---------------- frames ----------------
fi=0; framemap=[]; shotframes={}
for sh in EDL:
    tr=runs[sh['run']]; V=draw.view(ST[sh['station']]['k'],ST[sh['station']]['c']); shotframes[sh['shot']]=[]
    for t in range(*sh['ticks']):
        ops=nest.display_list(tr,THINGS,t); im=draw.render(ops,V,IMAGES)
        cv2.imwrite(os.path.join(FR,'%04d.png'%fi),im); framemap.append({'frame':fi,'shot':sh['shot'],'run':sh['run'],'tick':t,'station':sh['station'],'sha256':hashlib.sha256(im.tobytes()).hexdigest()})
        shotframes[sh['shot']].append(fi); fi+=1
json.dump(framemap,open(os.path.join(ED,'framemap.json'),'w'))
N=fi
# ---------------- proofs ----------------
P={'instrument':{'twin_record_file':'world/instrument_hash_twin.json','twin_record':TRES['twin_record'],'trials_process_pid':TRES['pid'],'unchanged_since_twin_checked_in_trials_process':TRES['unchanged_since_twin'],
   'hash_in_frames_process':instr_hash(),'unchanged_in_frames_process':instr_hash()==TRES['twin_record']['hash']}}
fa=cv2.imread(os.path.join(FR,'%04d.png'%shotframes['A1'][0])).astype(float); fb=cv2.imread(os.path.join(FR,'%04d.png'%shotframes['B1'][0])).astype(float)
P['first_frames_mad']=float(np.abs(fa-fb).mean())
same=[x['state_hash']==y['state_hash'] for x,y in zip(runA['ticks'],runB['ticks'])]
P['fork']={'fork_tick':nest.T_FORK,'identical_before':all(same[:nest.T_FORK]),'n_before':nest.T_FORK,'first_differing_tick':same.index(False),'any_equal_after':any(same[nest.T_FORK:]),
           'world_hash_first_differs':[x['world_hash']==y['world_hash'] for x,y in zip(runA['ticks'],runB['ticks'])].index(False),
           'commandA':runA['ticks'][nest.T_FORK]['commands'],'commandB':runB['ticks'][nest.T_FORK]['commands'],'fork_stage_result':FRES,'runB_forked_from':runB['forked_from']}
P['fork']['end_states']={'A':runA['ticks'][-1]['objects'],'B_at_125':runB['ticks'][125]['objects'],'A_outcome':runA['outcome'],'B_outcome':runB['outcome'],'B_rejection':runB['rejections']}
ev=lambda tr:[e['seq'] for e in tr['events']]
P['event_order']={k:{'seq_strictly_increasing':all(b>a for a,b in zip(ev(tr),ev(tr)[1:])),'ticks_nondecreasing':all(b['tick']>=a['tick'] for a,b in zip(tr['events'],tr['events'][1:])),'n':len(tr['events'])} for k,tr in runs.items()}
# run A against the put: same release point, and tick-for-tick the put's logged trajectory after release; final state = world.json
try:
    pt=json.load(open(os.path.join(PUT,'logs','ticks.json'))); rel=pt['release_tick']; d=[]
    for i in range(0,100):
        a=runA['ticks'][nest.T_TRY+i]['objects']['ochre']; b=pt['ticks'][rel+i]['ochre']; d.append(math.hypot(a[0]-b[0],a[1]-b[1]))
    P['replay_vs_put']={'max_px_diff_100_ticks_after_release':max(d),'put_world_sha256':fsha(os.path.join(PUT,'world.json')),
      'final_vs_world_json_px':{i:math.hypot(runA['ticks'][-1]['objects'][j][0]-WO[i]['pos'][0],runA['ticks'][-1]['objects'][j][1]-WO[i]['pos'][1]) for i,j in (('black','black'),('hollow','black.hollow'),('ochre','ochre'),('middle','ochre.hollow'))},
      'event_kinds_put':[e['event'] for e in json.load(open(os.path.join(PUT,'logs','events.json')))],'event_kinds_A_guest':[e['event'] for e in runA['events'] if e['object']=='ochre']}
except Exception as e: P['replay_vs_put']={'error':repr(e)}
# press and refusal measures (run B)
bt=runB['ticks']; bear=[s['tick'] for s in bt if s['mode']=='bearing']
P['runB']={'bearing_ticks':[bear[0],bear[-1]],'press_frames':len(bear),'max_wrist_flex_deg':max(abs(math.degrees(s['pose']['wrist'])) for s in bt if s['mode']=='bearing'),
  'rock_x_range_px':[min(s['objects']['black'][0] for s in bt if s['mode']=='bearing'),max(s['objects']['black'][0] for s in bt if s['mode']=='bearing')],
  'events':[(e['tick'],e['event'],e.get('side')) for e in runB['events'] if e['object']=='black'],'black_x_at_125':bt[125]['objects']['black'][0],'lift_px':max(0.0,max((375.2-math.hypot(s['objects']['black'][0]-s['objects']['ochre'][0],s['objects']['black'][1]-s['objects']['ochre'][1]))*-1 for s in bt if s['mode']=='bearing'))}
# reserved zones, measured on rendered frames of the twin
def audit(frame,rec):
    tr=runs[rec['run']]; ob=tr['ticks'][rec['tick']]['objects']; V=draw.view(ST[rec['station']]['k'],ST[rec['station']]['c']); k=V[0,0]
    yy,xx=np.mgrid[0:960,0:960].astype(np.float32); f=frame[...,::-1].astype(np.int16)
    def d(p): q=V@np.array([p[0],p[1],1.0]); return np.hypot(xx-q[0],yy-q[1])
    bad=lambda m,col:int(((np.abs(f-np.array(col,np.int16)).max(2)>6)&m).sum())
    mid=d(ob['ochre.hollow'])<O['hollow_r']*k-2; bm=(np.abs(f-np.array(O['hollow_colour'],np.int16)).max(2)>6)&mid; ys,xs=np.nonzero(bm)
    out={'middle_bad':int(bm.sum()),'middle_px':int(mid.sum()),'where':[[rec['frame'],rec['shot'],rec['tick'],int(x),int(y),[int(v) for v in f[y,x]],round(float(O['hollow_r']*k-d(ob['ochre.hollow'])[y,x]),1)] for x,y in zip(xs[:6],ys[:6])]}
    if ob['ochre'][2] in('falling','rocking','resting'):
        cres=(d(ob['black.hollow'])<B['hollow_r']*k-2)&(d(ob['ochre'])>O['r']*k+2); out['crescent_bad']=bad(cres,B['hollow_colour']); out['crescent_px']=int(cres.sum())
    return out
aud=[audit(cv2.imread(os.path.join(FR,'%04d.png'%r['frame'])),r) for r in framemap if r['run'] in('A','B')]
P['reserved']={'located':[w for a in aud for w in a['where']][:40],'located_format':'frame, shot, tick, x, y, rgb, px inside the zone edge','frames_with_bad':sum(a['middle_bad']>0 for a in aud),'frames':len(aud),'middle_bad_total':sum(a['middle_bad'] for a in aud),'middle_px_min':min(a['middle_px'] for a in aud),'crescent_frames':sum('crescent_bad' in a for a in aud),'crescent_bad_total':sum(a.get('crescent_bad',0) for a in aud)}
# objects' share of frame in trials
P['trials']=[{'trial':tid,'host':h,'guest':g,'guest_r':TH[g]['r'],'host_hollow_r':TH[h]['hollow_r'],'outcome':TR[tid]['outcome'],'frames':len(shotframes[tid]),'seconds':len(shotframes[tid])/24,
   'largest_object_px_on_screen':round(2*max(TH[h]['r'],TH[g]['r'])*ST[[s for s in EDL if s['shot']==tid][0]['station']]['k'],1),'guest_px_on_screen':round(2*TH[g]['r']*ST[[s for s in EDL if s['shot']==tid][0]['station']]['k'],1),
   'rejections':TR[tid]['rejections'],'events':[(e['tick'],e['event'],e['object']) for e in TR[tid]['events'] if '.hollow' not in e['object']]} for tid,h,g in trials]
P['outcome_table']=table
# control: the same things composited at hand-set positions (guest centred on host opening), no instrument
ctl=[]
for tid,h,g in trials:
    hp=TR[tid]['layout'][h]; ho=TH[h].get('hollow_off') or [0,0]; gp=[hp[0]+ho[0],hp[1]+ho[1]]
    ops=[['img',h,[[TH[h]['img_scale'],0,hp[0]-TH[h]['img_scale']*TH[h]['img_c'][0]],[0,TH[h]['img_scale'],hp[1]-TH[h]['img_scale']*TH[h]['img_c'][1]]]],
         ['img',g,[[TH[g]['img_scale'],0,gp[0]-TH[g]['img_scale']*TH[g]['img_c'][0]],[0,TH[g]['img_scale'],gp[1]-TH[g]['img_scale']*TH[g]['img_c'][1]]]]]
    st=[s for s in EDL if s['shot']==tid][0]['station']; cv2.imwrite(os.path.join(CT,tid+'_control.png'),draw.render(ops,draw.view(ST[st]['k'],ST[st]['c']),IMAGES))
    ctl.append({'trial':tid,'hand_set_guest_pos':gp,'control_says':'inside (placed there)','instrument_says':TR[tid]['outcome'],'guest_r':TH[g]['r'],'hollow_r':TH[h]['hollow_r'],'control_physically_impossible':TH[g]['r']>=TH[h]['hollow_r']})
P['control']=ctl
json.dump(P,open(os.path.join(CELL,'proof_results.json'),'w'),indent=1)
json.dump({'trials':trials,'shotframes':shotframes,'N':N},open(os.path.join(ED,'index.json'),'w'))
print(json.dumps({k:P[k] for k in ('first_frames_mad','event_order','replay_vs_put','runB','reserved','trials')},indent=1)[:7000])
for r in table: print(r['host'],'<-',r['guest'],r['guest_r'],r['host_hollow_r'],r['outcome'])
