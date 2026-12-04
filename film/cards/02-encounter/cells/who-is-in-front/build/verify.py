#!/usr/bin/env python3
"""verify.py - runs the proof tests of B45, S013, S214, S210 on trace.json, the pre-encode stats and the encoded clip.
Writes proof.json, coordination.json and sources/who-is-in-front/{replay_strip.jpg,double_description.png}."""
import json, os, sys, subprocess, copy, hashlib, numpy as np, cv2
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); sys.path.insert(0,HERE)
import render as R, sim
SRC=R.SRC
tr=json.load(open(os.path.join(CELL,'trace.json'))); rows=tr['frames']; stats=json.load(open(os.path.join(SRC,'stats.json')))
out={}
# ---------------- B45
exp={k:list(v) for k,v in R.FILL.items()}
bad_order=[s['f'] for s,r in zip(stats,rows) if s['lens_interior_px']>0 and (s['lens_rgb']!=exp[r['overlap']] or s['lens_unique_colours']!=1)]
changes=[r['f'] for r in rows if r['overlap_changed'] and r['f']>0]
unlogged=[f for f in changes if not any('SHOVE' in o['events'] for o in rows[f]['objects'])]
def has_cycle(edges):
    nodes={n for e in edges for n in e}; indeg={n:0 for n in nodes}
    for a,b in edges: indeg[b]+=1
    q=[n for n in nodes if indeg[n]==0]; seen=0
    while q:
        n=q.pop(); seen+=1
        for a,b in edges:
            if a==n:
                indeg[b]-=1
                if indeg[b]==0: q.append(b)
    return seen!=len(nodes)
orders=sorted({r['order'] for r in rows})
naive=[('paper','ochre_disc'),('paper','green_disc')]
if 'ochre_over_green' in orders or 'both_claim_front' in orders: naive.append(('green_disc','ochre_disc'))
if 'green_over_ochre' in orders or 'both_claim_front' in orders: naive.append(('ochre_disc','green_disc'))
# encoded clip: lens interior vs expected fill
clip=os.path.join(CELL,'clip.mp4'); enc_dev=[]; enc_vals={}
if os.path.exists(clip):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',clip,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for r in rows:
        buf=p.stdout.read(960*960*3)
        if len(buf)<960*960*3: break
        if r['lens_w']<12: continue
        fr=np.frombuffer(buf,np.uint8).reshape(960,960,3); M,B=r['objects']
        lens=R.disc_hard(M['disc_x'],M['disc_y'],214.1-4)&R.disc_hard(B['disc_x'],B['disc_y'],214.9-4)
        if lens.sum()==0: continue
        px=fr[lens].astype(int); enc_dev.append(int(np.abs(px-np.array(exp[r['overlap']])).max()))
        enc_vals.setdefault(r['overlap'],[]).append(np.median(px,axis=0))
    p.stdout.close(); p.wait()
out['B45']={'evidence':'measured (pre-encode frames and layer masks); DAG structurally verified',
 'frames':len(rows),'frames_where_lens_fill_differs_from_trace_or_is_not_one_flat_value':bad_order,
 'overlap_change_frames':changes,'changes_without_logged_SHOVE_on_same_frame':unlogged,
 'naive_disc_graph_edges':naive,'naive_graph_has_cycle':has_cycle(naive),'split_layer_dag':R.LAYER_DAG,'split_dag_has_cycle':has_cycle(R.LAYER_DAG),
 'alpha_valid_all_frames':all(s['alpha_valid'] for s in stats),
 'figure_or_photo_px_inside_lens_total':int(sum(s['fig_px_in_lens'] for s in stats)),
 'px_removed_by_holdout_total':{n:int(sum(s['held_out_px'][n] for s in stats)) for n in ('man','boy','mower')},
 'frames_with_holdout_active':int(sum(1 for s in stats if sum(s['held_out_px'].values())>0)),
 'encoded_clip_lens_interior_max_abs_dev_from_fill':(max(enc_dev) if enc_dev else None),
 'figure_height_px':{n:{'min':min(s[n+'_h'] for s in stats),'max':max(s[n+'_h'] for s in stats)} for n in ('man','boy','mower')},
 'visible_fraction_min':{n:round(min(1-(s['held_out_px'][n]+s['out_of_disc_px'][n])/max(s['pre_px'][n],1) for s in stats),3) for n in ('man','boy','mower')},
 'mean_luminance':{n:round(float(np.mean([s['lum'][n] for s in stats])),1) for n in ('man','boy','mower')},
 'disc_luminance':{'ochre':round(0.299*196+0.587*146+0.114*51,1),'green':round(0.299*30+0.587*75+0.114*64,1)},
 'not_done':'contact shadows (flat card, declared in plan.json not_enacted); independent spatial critic (left to the film critics)'}
# ---------------- S013
resp=[]; 
for r in rows:
    for o in r['objects']:
        if 'SHOVE' in o['events']:
            j='B' if o['id']=='M' else 'M'; nxt=next((q['f'] for q in rows[r['f']+1:] if 'SHOVE' in [e for x in q['objects'] if x['id']==j for e in x['events']]),None)
            oj=[x for x in r['objects'] if x['id']==j][0]; prev=[x for x in rows[max(0,r['f']-1)]['objects'] if x['id']==j][0]
            later=[x for x in rows[min(len(rows)-1,r['f']+5)]['objects'] if x['id']==j][0]
            resp.append({'f':r['f'],'shover':o['id'],'other_event':oj['events'],'frames_to_other_next_shove':(None if nxt is None else nxt-r['f']),
                         'other_fig_front_dx_on_impact':round((oj['fig_front_x']-prev['fig_front_x'])*(1 if j=='B' else -1),2),
                         'other_fig_front_dx_after_5f':round((later['fig_front_x']-prev['fig_front_x'])*(1 if j=='B' else -1),2)})
base=sim.run(672,sim.P); P2=copy.deepcopy(sim.P); P2['fatigue_rate']['B']=0.0; rep=sim.run(672,P2)
def runs(rr):
    o=[]
    for r in rr:
        if not o or o[-1][0]!=r['overlap']: o.append([r['overlap'],r['f'],r['f']])
        else: o[-1][2]=r['f']
    return o
first_diff=next((a['f'] for a,b in zip(base,rep) if json.dumps(a)!=json.dumps(b)),None)
first_state_diff=next((a['f'] for a,b in zip(base,rep) if a['overlap']!=b['overlap']),None)
long=sim.run(4800,P2)
json.dump({'params':P2,'intervention':'fatigue_rate.B = 0','frames':rep},open(os.path.join(SRC,'trace_replay.json'),'w'))
json.dump({'params':sim.P,'frames':base},open(os.path.join(SRC,'trace_baseline_ext.json'),'w'))
subprocess.check_call([sys.executable,os.path.join(HERE,'render.py'),'--strip',os.path.join(SRC,'trace_replay.json'),os.path.join(SRC,'replay_strip.jpg'),','.join(str(f) for f in range(336,672,14))])
subprocess.check_call([sys.executable,os.path.join(HERE,'render.py'),'--strip',os.path.join(SRC,'trace_baseline_ext.json'),os.path.join(SRC,'baseline_ext_strip.jpg'),','.join(str(f) for f in range(336,672,14))])
exch=[x for x in resp if x['f']>=168]
out['S013']={'evidence':'measured from the trace; replay structurally verified (simulated and rendered as a strip, not as a film)',
 'state_records':'per frame: object id, events, phase, push, fatigue, latency countdown, disc position, figure front, pose, offset; shared: coupling weight, tempo tau, overlap state, order',
 'response_timing':resp,'exchange_latencies_frames':[x['frames_to_other_next_shove'] for x in exch],
 'cross_object_effect':'a shove by one object moves the OTHER object: its disc arc is the stop for the other figure (15.05 px per advancing shove) and each impact knocks the other figure back 14 px (off), measured in other_fig_front_dx columns',
 'baseline_runs_0_671':runs(base),'replay_runs_0_671':runs(rep),'first_frame_traces_differ':first_diff,'first_frame_overlap_state_differs':first_state_diff,
 'replay_final_state_at_672':rep[-1]['overlap'],'replay_PAPER_frames_in_672':sum(1 for r in rep if r['overlap']=='PAPER'),'replay_PAPER_frames_in_4800':sum(1 for r in long if r['overlap']=='PAPER'),
 'baseline_first_PAPER_frame':next((r['f'] for r in base if r['overlap']=='PAPER'),None),
 'replay_leaves_BLACK':'yes, temporarily: the man tires and rests (GREEN), then returns (4 frames OCHRE wind-up state is his shove landing: BLACK). The replay never reaches PAPER. Its state at a given horizon depends on phase (BLACK about 72% of each cycle); 672 frames = two cell lengths was fixed as horizon and ends in BLACK.',
 'replay_strip':'sources/who-is-in-front/replay_strip.jpg (frames 336..658 step 14)','baseline_strip':'sources/who-is-in-front/baseline_ext_strip.jpg',
 'not_done':'no physical objects, sensors or spectator; one simulator only (no independent second model); timings are parameters set to the plan, not discoveries'}
# ---------------- S214
enact={'E_man':{'practice':'the man shoves with his camera: ochre laid over green','value':'OCHRE','rgb':exp['OCHRE']},
       'E_boy':{'practice':'the boy shoves with his mower: green laid over ochre','value':'GREEN','rgb':exp['GREEN']},
       'E_printer':{'practice':'the printer of the counterpart card (V059) overprints both inks','value':'BLACK','rgb':exp['BLACK']}}
cb=cv2.cvtColor(cv2.imread(os.path.abspath(os.path.join(CELL,'..','..','ref','card-b.png'))),cv2.COLOR_BGR2RGB).reshape(-1,3).astype(int)
dark=cb[cb.sum(axis=1)<150]; cardb=[int(v) for v in np.median(dark,axis=0)] if len(dark) else None
rr=runs(rows)
for k,e in enact.items(): e['held_frames']=[[a,b] for s,a,b in rr if s==e['value']]; e['total_frames']=sum(b-a+1 for a,b in e['held_frames'])
measured=sorted({tuple(s['lens_rgb']) for s in stats if s['lens_rgb'] and s['lens_px']>200})
conf=[{'f':f,'from':rows[f-1]['overlap'],'to':rows[f]['overlap'],'act':{o['id']:o['events'] for o in rows[f]['objects'] if o['events']},
       'kind':('both claim the front on one frame: neither description is used, the third practice is' if rows[f]['overlap']=='BLACK' else 'one enactment displaces the other')} for f in changes]
coord={'object_hypothesis':'the overlap O∩G is one object','enactments':enact,'coordination_edges':conf,
 'authority':'none: every enactment in this cell is ended by an act of a figure or is still contested when the cell ends; none persists unopposed (see held_frames), and BLACK holds only while both keep pushing',
 'open_question':'Which version has authority when the versions disagree? Not answered here; cell 3 answers by both withdrawing (PAPER), which is a fourth version and not one of these three.',
 'card_b_black_sampled_from_ref':cardb,'evidence':'structurally verified (record from trace); colours measured'}
json.dump(coord,open(os.path.join(CELL,'coordination.json'),'w'),indent=1)
out['S214']={'evidence':'measured','coordination_record':'coordination.json','distinct_lens_values_pre_encode':[list(m) for m in measured],
 'distinct_lens_values_encoded_median':{k:[int(x) for x in np.median(np.array(v),axis=0)] for k,v in enc_vals.items()},
 'enactment_frames':{k:e['held_frames'] for k,e in enact.items()},'conflicts':len(conf),'card_b_black_sampled_from_ref_card_b_png':cardb,
 'not_done':'no independent visual/geometric/behavioural/experiential realisations by separate builders; a film analogue, not ethnography'}
# ---------------- S210
ious=[]; 
for r in rows:
    if r['lens_w']<=0.05 or r['f']%3: continue
    dO,_,L=R.compose(r,True,R.COL['ochre'],False); dG,_,_=R.compose(r,True,R.COL['green'],False)
    dis=(np.abs(dO.astype(int)-dG.astype(int)).max(axis=2)>83); geo=L['lens']
    ious.append({'f':r['f'],'lens_px':int(geo.sum()),'iou':float((dis&geo).sum()/max((dis|geo).sum(),1))})
r=rows[240]; dO,_,L=R.compose(r,True,R.COL['ochre'],False); dG,_,_=R.compose(r,True,R.COL['green'],False); film,_=R.compose(r)
dis=(np.abs(dO.astype(int)-dG.astype(int)).max(axis=2)>83)
r2=copy.deepcopy(r); r2['objects'][1]['disc_x']+=20; dO2,_,L2=R.compose(r2,True,R.COL['ochre'],False); dG2,_,_=R.compose(r2,True,R.COL['green'],False)
dis2=(np.abs(dO2.astype(int)-dG2.astype(int)).max(axis=2)>83)
iou=lambda a,b: float((a&b).sum()/max((a|b).sum(),1))
cv2.imwrite(os.path.join(SRC,'double_description.png'),cv2.cvtColor(np.hstack([dO,dG,np.dstack([dis*255]*3).astype(np.uint8),film]),cv2.COLOR_RGB2BGR))
big=[x for x in ious if x['lens_px']>=2000]
out['S210']={'evidence':'measured','artifact_pair':'D_O = ochre disc drawn over green disc; D_G = green over ochre; same trace row, figure layers excluded',
 'comparison_method':'per-pixel max channel difference > 83 (half of the full ochre/green difference of 166)','frames_tested':len(ious),'min_iou_all':min(x['iou'] for x in ious),'min_iou_lens_over_2000px':min(x['iou'] for x in big),
 'frames_below_0.98':[x for x in ious if x['iou']<0.98],
 'intervention_control':{'what':'green disc moved +20 px at frame 240','iou_difference_set_vs_new_overlap':iou(dis2,L2['lens']),'iou_new_difference_set_vs_old_overlap':iou(dis2,L['lens'])},
 'third_in_neither':{'frame':240,'film_lens_rgb':[int(v) for v in np.median(film[L['lens']],axis=0)],'D_O_lens_rgb':[int(v) for v in np.median(dO[L['lens']],axis=0)],'D_G_lens_rgb':[int(v) for v in np.median(dG[L['lens']],axis=0)]},
 'picture':'sources/who-is-in-front/double_description.png (D_O | D_G | difference | film frame)',
 'not_done':'no independent film/code/perceptual paths: both descriptions come from one renderer; the perceptual path is left to the critics'}
out['_backbone']={'B29':'cv2.grabCut seeded by luminance key (man) and temporal-median background difference (boy, mower); failure masks in sources/who-is-in-front/fail/',
 'B30':'not enacted: no SAM model installed','B31':'partial: key ramp in a 1 px boundary band, no matting solver','layers':R.ix['note'],
 'mattes':{k:len(R.ix[k]) for k in ('man','boy','mower')}}
json.dump(out,open(os.path.join(CELL,'proof.json'),'w'),indent=1)
print(json.dumps({k:{a:b for a,b in v.items() if a not in('response_timing','split_layer_dag','coordination_record')} for k,v in out.items()},indent=0)[:6000])
