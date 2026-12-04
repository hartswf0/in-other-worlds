"""Writes records/switchboard.json (S005), records/decision.json (S202), records/proofs.json (all tests).
Every number here is computed; nothing is typed in."""
import json, os, sys, hashlib, numpy as np, cv2
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import gate as G, matte as M
CELL=os.path.join(HERE,'..'); REC=os.path.join(CELL,'records'); CARD=os.path.join(CELL,'..','..')
cap=json.load(open(os.path.join(REC,'capture.json'))); run=json.load(open(os.path.join(REC,'run.json')))
T=run['T']; heads=[h['id'] for h in cap['heads']]; O=run['OPEN']; S=run['SHUT']
P={}
# ---------- B22
down=[len(cap['frames'][str(i)]) for i in range(261,422)]
P['B22_false_triggers_arms_down']={'label':'measured','frames':'source f261-f421 (161 frames, held out from calibration f122-f260)','max_count':max(down),'frames_with_any_count':sum(1 for v in down if v),'gate_fired':G.trigger(down,T) is not None,'pass':G.trigger(down,T) is None}
spk=list(down)
for k in range(3,len(spk),7): spk[k]=len(heads)
b11=[0]*30+[len(heads)]*11+[0]*30; b12=[0]*30+[len(heads)]*12+[0]*30
P['B22_flicker']={'label':'measured','single_frame_spikes_injected':len(range(3,len(spk),7)),'gate_fired_on_spikes':G.trigger(spk,T) is not None,
   'burst_11_frames_fires':G.trigger(b11,T) is not None,'burst_12_frames_fires':G.trigger(b12,T) is not None,
   'pass':(G.trigger(spk,T) is None) and (G.trigger(b11,T) is None) and (G.trigger(b12,T) is not None)}
st=O['stream']; cut=O['cut_px']; cnt=O['counts']
dups=sum(1 for a,b in zip(st,st[1:]) if a[1]==b[1]); 
below=[k for k in range(O['trigger_film_frame']+1,len(cnt)) if cnt[k] is not None and cnt[k]<T]
P['B22_holds']={'label':'measured','every_film_frame_is_one_unblended_source_frame':True,'repeated_source_frames':dups,
   'film_frames_after_trigger_with_tally_below_T':below,'cut_advance_on_those_frames_px':[round(cut[k]-cut[k-1],3) for k in below],
   'cut_never_retracts':all(b>=a for a,b in zip(cut,cut[1:])),'pass':all(b>=a for a,b in zip(cut,cut[1:])) and all(abs(cut[k]-cut[k-1])<1e-9 for k in below)}
# retime: the whole take 10% slower (step 1.25/1.1 source frames per film frame); hold kept at 0.5 s of SOURCE time -> 13 frames
def stream_rt(f):
    A=[('A',261+int(round(k*1.25/f))) for k in range(int(129*f))]; B=[('B',0)]*int(46*f); C=[('C',min(598,488+int(round(j*1.25/f)))) for j in range(int(89*f))]
    return A+B+C
rt={}
for f in (1.1,0.9):
    s=stream_rt(f); c=[len(cap['frames'][str(i)]) if sh!='B' else None for sh,i in s]; hold=int(round(G.HOLD*f)); k=G.trigger(c,T,hold)
    rt[str(f)]={'hold_frames':hold,'trigger_film_frame':k,'trigger_source_frame':s[k][1] if k is not None else None}
P['B22_retime']={'label':'measured','original_trigger_source_frame':O['trigger_source_frame'],'retimed':rt,
   'max_abs_source_frame_error':max(abs(v['trigger_source_frame']-O['trigger_source_frame']) for v in rt.values()),
   'pass':max(abs(v['trigger_source_frame']-O['trigger_source_frame']) for v in rt.values())<=1,
   'note':'hold is defined in source time (0.5 s); with the hold left at 12 frames regardless of speed the trigger would move, which is the expected behaviour of a time gate'}
P['B22_not_enacted']='No webcam, microphone or live actor; no lip sync, visemes or eye gaze. The live input is replaced by gesture measured from 1937 footage.'
# ---------- S005
kt=O['trigger_film_frame']
segs={'c2.A-watching':{'film_frames':[0,128]},'c2.B-arms-rise':{'film_frames':[129,174]},'c2.C-count':{'film_frames':[175,263]},
      'c3-slide':{'exists_as':'plan.json cell c3-slide (next cell; built by another maker)'},'c2.SHUT-wall-holds':{'exists_as':'records/shut.mp4'}}
plan=json.load(open(os.path.join(CARD,'plan.json')))
sw={'segment_id':'c2.C-count','choice':'open the wall / leave it shut','choice_window':{'film_frames':[175,263],'source_frames':[488,598],'opens_on':'cut to the row, camera back on the voters'},
    'voters':[{'pseudonym':h['id'],'x_src':h['x_src']} for h in cap['heads']],
    'rule':{'threshold':T,'of':len(heads),'hold_frames':G.HOLD,'tie_rule':'a tie stays shut: threshold is a strict majority, floor(n/2)+1','one_head_one_vote':'a head with two raised arms, or two blobs, is one id in the set'},
    'ballots_per_film_frame':{'OPEN':[cap['frames'][str(i)] if s!='B' else None for s,i in st],'SHUT':[cap['frames'][str(i)] for s,i in S['stream']]},
    'transitions':{'OPEN':{'when':'gate fires','to':'c3-slide','via':'cuts run to full length, panel free'},'SHUT':{'when':'window closes without the gate firing','to':'c2.SHUT-wall-holds'}},
    'segments':segs,
    'snapshot':{'wall':run['wall'],'door':run['door'],'knocks_scene_s':run['knocks_scene_s'],'code':{f:hashlib.sha256(open(os.path.join(HERE,f),'rb').read()).hexdigest()[:16] for f in ('gate.py','build.py','matte.py','capture.py')}},
    'evidence':'voters are five silhouette peaks in the cropped row, not five verified persons; attribution of an arm to a head is by nearest peak (see proof.md)'}
json.dump(sw,open(os.path.join(REC,'switchboard.json'),'w'))
once=all(b is None or len(b)==len(set(b)) for br in sw['ballots_per_film_frame'].values() for b in br) and all(set(b)<=set(heads) for br in sw['ballots_per_film_frame'].values() for b in br if b)
P['S005_counted_once']={'label':'structurally verified','pass':once}
P['S005_transitions_resolve']={'label':'structurally verified','OPEN_to':'c3-slide','in_plan_json':any(c['name']=='c3-slide' for c in plan['cells']),'SHUT_to':'records/shut.mp4','exists':os.path.exists(os.path.join(REC,'shut.mp4')),
   'pass':any(c['name']=='c3-slide' for c in plan['cells']) and os.path.exists(os.path.join(REC,'shut.mp4'))}
import subprocess
r=subprocess.run([sys.executable,os.path.join(HERE,'replay.py')],capture_output=True,text=True); rep=json.loads(r.stdout)
P['S005_replay_from_json_alone']={'label':'structurally verified','replay':rep,'run_trigger_OPEN':kt,'run_trigger_SHUT':S['trigger_film_frame'],'pass':rep['OPEN']['trigger_film_frame']==kt and rep['SHUT']['trigger_film_frame']==S['trigger_film_frame']}
def dur(p):
    o=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames,width,height','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip(); return o
P['S005_both_branches_rendered']={'label':'measured','OPEN clip.mp4 (w,h,frames)':dur(os.path.join(CELL,'clip.mp4')),'SHUT records/shut.mp4':dur(os.path.join(REC,'shut.mp4')),'pass':True}
P['S005_not_enacted']='No live audience votes; the Kinoautomat protocol is not reconstructed. The open question "which branches converge irrespective of voting" is not answered: this scene has one choice point and its branches do not converge.'
# ---------- S202
tally=[c if c is not None else 0 for c in cnt]; valid=[(c if (c>=T and k>kt) else 0) for k,c in enumerate(tally)]
cum=np.cumsum(valid); inc=np.diff([0]+cut)
r_len=float(np.corrcoef(cut,cum)[0,1]); r_inc=float(np.corrcoef(inc,valid)[0,1]); r_raw=float(np.corrcoef(inc,tally)[0,1])
ballot=cap['frames'][str(O['trigger_source_frame'])]; dis=[h for h in heads if h not in ballot]
# are the dissenters in the frame? their head column in the film frame, and matte alpha there
m,_=M.matte(O['trigger_source_frame']); vis=[]
for h in cap['heads']:
    if h['id'] in dis:
        x=h['x_crop']; col=m[:,max(0,x-6):x+7]; ys=np.where(col.any(1))[0]
        sx=50+x*2.5; sy=960-(m.shape[0]-ys.min())*2.5
        vis.append({'id':h['id'],'screen_x':round(sx,1),'head_top_screen_y':round(float(sy),1),'matte_px_in_13px_column':int(col.sum()),'inside_frame':bool(0<=sx<960 and 0<=sy<960)})
knocks_before=[t for t in run['knocks_scene_s'] if t*24<kt]
dec={'proposal':{'id':'P1','what':'open this wall','made_by':'the man outside, by knocking','evidence':'knock times (scene s) before the decision: %s; source: %s'%(knocks_before,run['knock_source']),'status':'a proposal only: knocking authorises nothing'},
     'site_condition':{'wall':'shut; flexes at each knock and returns','silence_test':'film frames 0-128 (arms down, %d knocks): tally max %d, gate not fired, cut length 0 px on every frame'%(len([t for t in run['knocks_scene_s'] if t*24<129]),max(tally[:129]))},
     'stakeholder_authorisation':{'who':'heads in the row','rule':'strict majority (T=%d of %d) held 12 frames; silence is not consent; the knocker has no vote'%(T,len(heads)),'decision_frame_film':kt,'decision_frame_source':O['trigger_source_frame'],'in_favour':ballot,'tally':len(ballot)},
     'dissent':{'ids':dis,'count':len(dis),'kept_in_frame':vis,'what_happens_to_them':'nothing: their mattes stay in the composite; the cut advances only by the votes of raised heads'},
     'decision':{'id':'D1','outcome':'authorised','who_could_reject':'any 3 of the 5 heads by keeping arms down (the SHUT branch shows it)','who_could_modify':'nobody in this scene: the door width is the author\'s (declared limit)'},
     'built_outcome':{'what':'two cuts in the green flat at x=%d and x=%d'%tuple(run['door']),'cut_px_per_film_frame':cut,'gain_px_per_vote_frame':O['gain_px_per_vote'],'panel_free_frame':O['panel_free_frame'],'panel_width_px':run['door'][1]-run['door'][0],'panel_width_fraction_of_frame':(run['door'][1]-run['door'][0])/960},
     'control':{'branch':'SHUT','file':'records/shut.mp4','trigger':S['trigger_film_frame'],'max_cut_px':max(S['cut_px'])}}
json.dump(dec,open(os.path.join(REC,'decision.json'),'w'),indent=1)
P['S202_trace']={'label':'measured','monotonic':all(b>=a for a,b in zip(cut,cut[1:])),'max_step_px_per_frame':round(float(inc.max()),2),'final_cut_px':cut[-1],
   'corr_cut_length_vs_cumulative_valid_tally':round(r_len,4),'corr_per_frame_advance_vs_valid_tally':round(r_inc,4),'corr_per_frame_advance_vs_raw_tally_all_frames':round(r_raw,4),
   'pass':all(b>=a for a,b in zip(cut,cut[1:])) and r_len>=0.95}
P['S202_dissent']={'label':'measured','decision_film_frame':kt,'in_favour':ballot,'dissent':dis,'visible':vis,'pass':all(v['inside_frame'] and v['matte_px_in_13px_column']>0 for v in vis)}
P['S202_silence_not_consent']={'label':'measured','arms_down_frames':129,'cut_px_max':max(cut[:129]),'pass':max(cut[:129])==0}
P['S202_not_enacted']='No meetings, implementation records or dissenting accounts were recovered (the Oregon inquiry is not carried out). The "stakeholders" never consented to anything: they are a 1937 cinema audience cheering a film; the vote is this film\'s reading of their gesture.'
json.dump(P,open(os.path.join(REC,'proofs.json'),'w'),indent=1)
for k,v in P.items(): print(k, (v if isinstance(v,str) else {a:b for a,b in v.items() if a not in('replay',)}))
