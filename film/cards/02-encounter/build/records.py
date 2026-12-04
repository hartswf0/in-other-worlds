#!/usr/bin/env python3
"""records.py - editor's SCIONs run on the finished film.mp4 and on the build records. Run after build/film.py all.
Writes proofs.json (S273 constraints + check results), credits.json, and records/: provenance.json (B54, with a rebuild of one
shot from the records alone), ledger.json (S183), chain.json (S215), briefs.json (S274), experiments.json (S198),
edit_register.json (S127, S123, S220), sheet.jpg (contact sheet next to the card, for perceptual judgement from frames).
Evidence labels: measured / structurally verified / perceptually judged / unknown. Nothing here was played in real time."""
import cv2, numpy as np, json, os, sys, subprocess, hashlib, glob
HERE=os.path.dirname(os.path.abspath(__file__)); CARD=os.path.dirname(HERE); S=os.path.join(CARD,'sources'); OUT=os.path.join(S,'film'); REC=os.path.join(CARD,'records'); os.makedirs(REC,exist_ok=True)
sys.path.insert(0,HERE); sys.argv=sys.argv[:1]; import film as FM
W=960; FPS=24; SR=48000
def J(*p): return json.load(open(os.path.join(CARD,*p)))
def sha1(p):
    h=hashlib.sha1(); h.update(open(p,'rb').read()); return h.hexdigest()
def dump(name,obj,root=False): json.dump(obj,open(os.path.join(CARD if root else REC,name),'w'),indent=1)
PLAN=J('plan.json'); GEO=J('ref','geometry.json'); T=J('trace.json'); rows=T['frames']; NF=len(rows); stats=json.load(open(os.path.join(OUT,'stats.json'))); SND=json.load(open(os.path.join(OUT,'sound_report.json')))
COL=FM.COL; OC=GEO['stage_px']['ochre']; GC=GEO['stage_px']['green']
yy,xx=np.mgrid[0:W,0:W]; dO=np.sqrt((xx-OC['c'][0])**2+(yy-OC['c'][1])**2); dG=np.sqrt((xx-GC['c'][0])**2+(yy-GC['c'][1])**2)
LENS=(dO<=OC['r'])&(dG<=GC['r']); LENS3=(dO<OC['r']-3)&(dG<GC['r']-3); LENS4=(dO<OC['r']-4.5)&(dG<GC['r']-4.5); OUTD=(dO>OC['r']+4)&(dG>GC['r']+4)
TYPEZONE=(yy<150)|(yy>640)     # the bands where the card carries type; discs and figures lie between y 190 and 630 in every wide shot
FILM=os.path.join(CARD,'film.mp4')
def cam_lens(cam,inset):
    s_,x0,y0=cam or (1,0,0); a=np.sqrt((xx-(OC['c'][0]-x0)*s_)**2+(yy-(OC['c'][1]-y0)*s_)**2); b=np.sqrt((xx-(GC['c'][0]-x0)*s_)**2+(yy-(GC['c'][1]-y0)*s_)**2)
    return (a<OC['r']*s_-inset)&(b<GC['r']*s_-inset)
CAML={k:(cam_lens(v,3),cam_lens(v,4.5)) for k,v in FM.CAMS.items()}
# ------------------------------------------------------------------ decode once
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',FILM],capture_output=True,text=True).stdout)
vs=[s for s in pr['streams'] if s['codec_type']=='video'][0]; au=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
p=subprocess.Popen(['ffmpeg','-v','error','-i',FILM,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
PAPER0=600+96; lens_dev=[]; lens_dev4=[]; type_px=[]; cutm={}; prev=None; prev2=None; n=0; last=None; sheet=[]; CUTS=T['cuts']; changed=[]
while True:
    b=p.stdout.read(W*W*3)
    if len(b)<W*W*3: break
    f=np.frombuffer(b,np.uint8).reshape(W,W,3)
    if n>=PAPER0: lens_dev.append(int(np.abs(f[CAML[rows[n]['cam']][0]].astype(int)-np.array(COL['paper'])).max()))
    if n>=PAPER0: lens_dev4.append(int(np.abs(f[CAML[rows[n]['cam']][1]].astype(int)-np.array(COL['paper'])).max()))
    if n>=168 and rows[n]['cam']=='W': type_px.append((n,int(((f.astype(int).sum(axis=2)<270)&TYPEZONE).sum())))
    if prev is not None:
        changed.append(float(np.abs(f.astype(int)-prev.astype(int)).mean()))
        if (n-1) in CUTS and prev2 is not None:      # prev is the first frame after the cut c=n-1; prev2 the last before; f the next
            c=n-1; a_=prev2.astype(np.float32); b_=prev.astype(np.float32); c_=f.astype(np.float32)
            cutm[c]={'mean_abs_change_across_cut':round(float(np.abs(b_-a_).mean()),2),'mean_abs_change_next_frame':round(float(np.abs(c_-b_).mean()),2),
                     'residual_if_first_frame_were_a_blend_of_neighbours':round(float(np.abs(b_-(a_+c_)/2).mean()),2)}
            cutm[c]['is_blend']=bool(cutm[c]['residual_if_first_frame_were_a_blend_of_neighbours']<0.25*cutm[c]['mean_abs_change_across_cut'] and cutm[c]['mean_abs_change_next_frame']>0.25*cutm[c]['mean_abs_change_across_cut'])
    if n%29==0 and len(sheet)<48: sheet.append(cv2.resize(f,(240,240),interpolation=cv2.INTER_AREA))
    if n==NF-48: first48=f.copy()
    prev2=prev; prev=f.copy(); last=f; n+=1
p.wait(); ND=n
raw=subprocess.run(['ffmpeg','-v','error','-i',FILM,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; A=np.frombuffer(raw,np.float32).astype(np.float64)
win=SR//2; lv=[float(20*np.log10(np.sqrt(np.mean(A[i:i+win]**2))+1e-12)) for i in range(0,len(A)-win+1,win)]
# contact sheet beside the card
card=cv2.cvtColor(cv2.imread(os.path.join(CARD,'ref','card.png')),cv2.COLOR_BGR2RGB); cd=cv2.resize(card,(480,480),interpolation=cv2.INTER_AREA)
g=[np.hstack(sheet[i:i+8]) for i in range(0,48,8)]; cv2.imwrite(os.path.join(REC,'sheet.jpg'),cv2.cvtColor(np.vstack(g),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,82])
cv2.imwrite(os.path.join(REC,'last_beside_card.jpg'),cv2.cvtColor(np.hstack([cv2.resize(last,(480,480),interpolation=cv2.INTER_AREA),cd]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,88])
# ------------------------------------------------------------------ B5 geometry of the last 48 frames (decoded)
def fit(pts):
    for _ in range(3):
        x,y=pts[:,0],pts[:,1]; Am=np.c_[2*x,2*y,np.ones(len(x))]; sol=np.linalg.lstsq(Am,x*x+y*y,rcond=None)[0]; cx,cy=sol[0],sol[1]; r=np.sqrt(sol[2]+cx*cx+cy*cy)
        res=np.abs(np.sqrt((x-cx)**2+(y-cy)**2)-r); pts=pts[res<1.5] if (res<1.5).sum()>50 else pts
    return [round(float(cx),2),round(float(cy),2),round(float(r),2)]
def geometry(f):
    nonp=(np.abs(f.astype(int)-np.array(COL['paper'])).max(axis=2)>40).astype(np.uint8); nonp[:150]=0; nonp[630:]=0
    cs,_=cv2.findContours(nonp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); pts=np.vstack([c.reshape(-1,2) for c in cs if len(c)>200]).astype(float)
    eo=np.abs(np.sqrt((pts[:,0]-OC['c'][0])**2+(pts[:,1]-OC['c'][1])**2)-OC['r']); eg=np.abs(np.sqrt((pts[:,0]-GC['c'][0])**2+(pts[:,1]-GC['c'][1])**2)-GC['r'])
    return fit(pts[(eo<eg)&(eo<6)]),fit(pts[(eg<eo)&(eg<6)])
go,gg=geometry(last); go0,gg0=geometry(first48)
def med(m): return [int(v) for v in np.median(last[m],axis=0)]
lum=last.astype(int).sum(axis=2); ink=(lum<270)&OUTD
def bbox(y0,y1):
    m=ink.copy(); m[:y0]=False; m[y1:]=False; ys,xs=np.where(m); return [int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1] if len(xs) else None
# card ink at stage scale for a position check
cg=cv2.cvtColor(cv2.imread(os.path.join(CARD,'ref','card.png')),cv2.COLOR_BGR2GRAY); cs_=cv2.resize(cg,(W,W),interpolation=cv2.INTER_CUBIC)<110; cs_[150:630]=False
def cb(y0,y1):
    m=cs_.copy(); m[:y0]=False; m[y1:]=False; ys,xs=np.where(m); return [int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1]
bands={'header':(30,150),'wordmark':(640,780),'sentence':(790,880)}
typ={k:{'film_ink_bbox':bbox(*v),'card_ink_bbox_scaled':cb(*v)} for k,v in bands.items()}
for k in typ:
    typ[k]['geometry_json_type_stage_px']=GEO['type_stage_px'][k]; typ[k]['max_abs_offset_px']=round(max(abs(a-b) for a,b in zip(typ[k]['film_ink_bbox'],GEO['type_stage_px'][k])),1) if typ[k]['film_ink_bbox'] else None
    typ[k]['note']='offset is against ref/geometry.json type_stage_px; the scaled-card bbox uses a lighter ink threshold and is given for comparison'
colours={'paper':med(OUTD&(yy>880)),'ochre':med((dO<OC['r']-6)&(dG>GC['r']+6)&(xx<200)),'green':med((dG<GC['r']-6)&(dO>OC['r']+6)&(yy<260)),'lens':med(LENS3),
         'ink_darkest_decile':[int(v) for v in np.percentile(last[ink],10,axis=0)]}
cdev={k:int(max(abs(a-b) for a,b in zip(colours[k],COL[k]))) for k in ('paper','ochre','green')}; cdev['ink']=int(max(abs(a-b) for a,b in zip(colours['ink_darkest_decile'],COL['ink'])))
# ------------------------------------------------------------------ S273 constraints
ov=T['overlap_changes']; c4=J('cells','passage','trace.json'); glog=c4['graph_log']
replay=json.load(open(os.path.join(S,'who-is-in-front','trace_replay.json'))); rp_states=sorted(set(r['overlap'] for r in replay['frames']))
disc_moves=[i for i in range(1,NF) if rows[i]['cell']==rows[i-1]['cell'] and rows[i]['discs']!=rows[i-1]['discs'] and rows[i].get('shot')==rows[i-1].get('shot')]
dm_unlogged=[F for F in disc_moves if not any(rows[j]['acts'] for j in range(max(0,F-2),min(NF,F+3)))]
first_type=next((F for F,c in type_px if c>0),None)
size=os.path.getsize(FILM); dur=float(pr['format']['duration'])
HW={'man':[],'boy':[]}; HC={'man':[],'boy':[]}
for s_ in stats:
    for g_,v_ in (s_.get('h') or {}).items():
        if v_>0: (HW if s_['cam']=='W' else HC)[g_].append((v_,s_['F']))
c1p=J('cells','two-shots','proof.json')
def hsum(L,bar,frame_px=None): return {'frames':len(L),'min_px':min(L)[0] if L else None,'min_at_F':min(L)[1] if L else None,'max_px':max(L)[0] if L else None,'frames_under_bar':sum(1 for v_,_ in L if v_<bar),'bar':bar}
HEI={'wide_F264_on':{g_:hsum(HW[g_],320) for g_ in HW},'close_F264_on':{g_:hsum(HC[g_],480) for g_ in HC},
     'note':'visible height of each figure (bounding rows of his cut-outs after hold-out) on every frame rendered by the editor (cell 2, cell 3 from its frame 48, cell 4, end). In a close shot on one crescent the other figure is mostly out of frame: only the figure the shot is on is counted (the other is listed under 0 px and skipped). Cell 1 (F 0-263) and cell 3 frames 0-47 are the cells\' own frames: see their proof.json.'}
# in a close shot count only the figure whose crescent the camera is on
for g_,camn in (('man',('O','O1')),('boy',('G','G1'))):
    L=[(v_,s_['F']) for s_ in stats if s_['cam'] in camn and (s_.get('h') or {}).get(g_,0)>0 for v_ in [s_['h'][g_]]]; HEI['close_F264_on'][g_]=hsum(L,480)
h_ok=all(v_['frames_under_bar']==0 for d_ in (HEI['wide_F264_on'],HEI['close_F264_on']) for v_ in d_.values())
cellproofs={c:os.path.exists(os.path.join(CARD,'cells',c,'proof.json')) for c,_,_ in FM.CELLS}
pre_bad=[s['F'] for s in stats if s.get('lens_px_not_flat_fill',0)>0]
P4=J('cells','passage','proof.json'); P3=J('cells','the-third-opens','proof.json'); P2=J('cells','who-is-in-front','proof.json'); P1=J('cells','two-shots','proof.json')
cons=[
 {'id':'B1','kind':'blocking','evidence':'perceptually judged (from frames, by the editor; an independent reader has not judged it: unknown)','constraint':'two parties press on a shared region until both let go; it becomes empty; things given up to it come out on the other side as something else; no type before 0:41 (F 984); only the card\'s three lines',
  'check':'build/records.py: dark pixels outside both discs, frames 168..end of the decoded film; records/sheet.jpg read by eye','result':{'first_frame_with_type_outside_discs':first_type,'t_s':round(first_type/FPS,3) if first_type else None,'type_before_F984':bool(first_type is not None and first_type<984),'cell_1_close_shots':'no type layer exists in cells/two-shots (structurally verified)',
  'type_lines':['wordmark (cell 4)','sentence (cell 4)','header (editor, on the cut from a close shot to the wide shot at F 1272)'],'type_checked_on':'wide frames; close shots F 984-1031 and F 1188-1271 can show the falling line under the cusp at camera scale (after 0:41)','reading_from_sheet':'see assembly.md; the pushing, the black deadlock, the paper opening, the two entries and arrivals are legible at 240 px; r1: the trials, knocks, releases and arrivals are now in close shots (judged from frames by the editor only)'},'pass':bool(first_type is None or first_type>=984)},
 {'id':'B2','kind':'blocking','evidence':'structurally verified','constraint':'four overlap states; every change within 2 frames of a logged act; partial and complete entry differ; a replay that never reaches PAPER exists',
  'check':'build/film.py picture() writes trace.json overlap_changes; build/records.py reads cells/passage/trace.json graph_log and sources/who-is-in-front/trace_replay.json',
  'result':{'states_rendered':sorted(set(r['overlap'] for r in rows)),'changes':[{'F':e['F'],'from':e['from'],'to':e['to'],'acts_within_2_frames':len(e['acts_within_2_frames'])} for e in ov],
            'changes_without_act':[e['F'] for e in ov if not e['acts_within_2_frames']],
            'partial_entry':[g for g in glog if g['rule']=='partial'],'complete_entries':[{'f':g['f'],'entity':g['entity'],'pre_met':g['pre_met']} for g in glog if g['rule']=='enter'],'arrivals_after_complete_entry':[{'f':g['f'],'entity':g['entity'],'from':g.get('rewritten_from')} for g in glog if g['rule']=='exit'],
            'cell4_entry_recheck_on_current_layers':json.load(open(os.path.join(OUT,'cell4_entry_recheck.json'))),
            'replay_states':rp_states,'replay_frames':len(replay['frames']),'replay_reaches_PAPER':'PAPER' in rp_states},
  'pass':bool(set(['OCHRE','GREEN','BLACK','PAPER'])<=set(r['overlap'] for r in rows) and not [e for e in ov if not e['acts_within_2_frames']] and 'PAPER' not in rp_states)},
 {'id':'B3','kind':'blocking','evidence':'measured','constraint':'zero figure, object, outline or type pixels in the overlap in every frame (pre-encode); from PAPER (F 696) to the end the lens more than 3 px from the arcs is within 12/255 of paper in the encoded film; discs do not move',
  'check':'build/film.py: per pre-encode frame, lens interior (2 px in) compared with the one flat fill of its state; cell 2 fig_px_in_lens and cell 4/end lens_nonpaper_px asserted 0 at render; build/records.py: decoded film',
  'result':{'pre_encode_frames_with_overlap':sum(1 for s in stats if 'lens_px_not_flat_fill' in s),'pre_encode_frames_with_any_non_fill_pixel':pre_bad[:20],'encoded_max_deviation_from_paper':max(lens_dev),'at_frame':PAPER0+int(np.argmax(lens_dev)),'frames_over_12':int((np.array(lens_dev)>12).sum()),'encoded_max_deviation_more_than_4.5px_from_arcs':max(lens_dev4),'encoded_frames_checked':len(lens_dev),
            'discs_constant_from_F696':all(rows[i]['discs']==rows[PAPER0]['discs'] for i in range(PAPER0,NF)),'cells_layer_mask_checks':{'who-is-in-front':P2['B45'] if 'B45' in P2 else None and None,'the-third-opens':P3.get('holdout'),'passage':P4.get('lens_pre_encode')}},
  'pass':bool(not pre_bad and max(lens_dev)<=12)},
 {'id':'B4','kind':'blocking','evidence':'measured','constraint':'ledger rows FORAGED or HANDMADE for every element; 24 or more distinct mattes animated frame by frame per cell; figures 320 px (wide) / 480 px (close) and contrast 60/255; no disc, overlap or object change without a logged act; hard cuts only',
  'check':'records/ledger.json; cells proof.json; build/records.py cut test on the decoded film (first frame after each cut against the mean of its neighbours)',
  'result':{'cuts':cutm,'cuts_that_are_blends':[c for c,v in cutm.items() if v['is_blend']],'disc_move_frames':len(disc_moves),'disc_move_frames_without_act_within_2_frames':dm_unlogged[:40],
            'figure_heights_measured_r1':HEI,
            'contrast':'figures: man about 25 on ochre (lum about 150), boy about 200 on green (about 62): both over 60 (cells\' proofs). NOT met by one object: the mower alone is 10-13/255 from green in cells 2-3 (declared; it is a dark machine on dark green). The crane is 63 from ochre.',
            'object_changes_without_act':'cell 2: the mower is held out wherever it lies under O∩G (the hold-out rule of B3), so it is hidden and shown again as the boy steps; this is the rule, not a logged act (declared, not repaired)',
            'mattes':{'two-shots':'man 53, boy 41, mower 39','who-is-in-front':'man 25, boy 36, mower 36','the-third-opens':'24 frame-by-frame man mattes (frames 0-47), then hinged pieces','passage':'24 sheet mattes; crane is one frame cut in three pieces (wing beat HANDMADE)'}},
  'pass':bool(h_ok and not [c for c,v in cutm.items() if v['is_blend']] and not dm_unlogged),'why':'r1: close shots bring each figure over 480 px and the man\'s rig is 6 % larger in wide shots; pass is computed from figure_heights_measured_r1, the cut test and the disc-move log. Two declared shortfalls stand beside it: the mower\'s own contrast, and the mower hidden by the hold-out in cell 2.'},
 {'id':'B5','kind':'blocking','evidence':'measured','constraint':'last 48 frames: disc centres and radii within 4 px of ref/geometry.json; colours within 12/255; three lines at the card positions; 960x960, 24 fps, H.264 + AAC, 40-75 s, under 8 MB',
  'check':'build/records.py: least-squares circle fits on the outer outline of the decoded frames NF-48 and NF-1; median colours; ink bounding boxes against the card crop scaled 960/361; ffprobe',
  'result':{'fit_last_frame':{'ochre':go,'green':gg},'fit_first_of_last_48':{'ochre':go0,'green':gg0},'ref':{'ochre':OC['c']+[OC['r']],'green':GC['c']+[GC['r']]},
            'max_abs_error_px':round(max(abs(a-b) for a,b in zip(go+gg+go0+gg0,(OC['c']+[OC['r']]+GC['c']+[GC['r']])*2)),2),'colours_last_frame':colours,'colour_max_dev':cdev,'type':typ,
            'format':{'w':vs['width'],'h':vs['height'],'fps':vs['r_frame_rate'],'vcodec':vs['codec_name'],'acodec':au['codec_name'],'duration_s':dur,'frames_decoded':ND,'bytes':size}},
  'pass':bool(max(abs(a-b) for a,b in zip(go+gg+go0+gg0,(OC['c']+[OC['r']]+GC['c']+[GC['r']])*2))<=4 and max(cdev.values())<=12 and all((typ[k]['max_abs_offset_px'] or 99)<=4 for k in typ) and vs['width']==960 and vs['codec_name']=='h264' and au['codec_name']=='aac' and 40<=dur<=75 and size<8e6)},
 {'id':'B6','kind':'blocking','evidence':'structurally verified (files) and measured (levels, on the decoded film)','constraint':'every cell ships proof.json; nothing not run is claimed; no 0.5 s window under -45 dBFS before the last 0.5 s; third sound under -60 dBFS with either bed muted',
  'check':'build/records.py decodes the AAC track; build/film.py sound() computes the third with each bed muted',
  'result':{'cell_proof_json_present':cellproofs,'half_second_windows':len(lv),'min_window_dbfs_before_last':round(min(lv[:-1]),1),'last_window_dbfs':round(lv[-1],1),'decoded_peak_dbfs':round(float(20*np.log10(np.abs(A).max())),2),
            'third_control_ochre_muted_dbfs':SND['third']['control_ochre_bed_muted_rms_db'],'third_control_green_muted_dbfs':SND['third']['control_green_bed_muted_rms_db'],'third_as_mixed_dbfs':SND['third']['rms_db_over_PAPER_as_mixed'],
            'beds_each_side_of_cell_cuts_dbfs':SND['bed_rms_db_at_cuts_12_frames_each_side'],'not_run':'see assembly.md (cast SCIONs not enacted) and plan.json not_enacted'},
  'pass':bool(all(cellproofs.values()) and min(lv[:-1])>-45 and SND['third']['control_ochre_bed_muted_rms_db']<-60 and SND['third']['control_green_bed_muted_rms_db']<-60)},
 {'id':'A3','kind':'advisory','evidence':'measured','constraint':'third sound has sum or difference components not among the ten strongest peaks of either bed','check':'build/film.py sound() peaks()','result':SND['third']['sum_or_difference_components_not_in_either_top10'][:12],'pass':bool(SND['third']['sum_or_difference_components_not_in_either_top10'])},
 {'id':'A1','kind':'advisory','evidence':'perceptually judged','constraint':'four cells read as four operations','result':'r1: cells 2-4 are no longer one fixed tableau; 28 camera cuts between the wide stage and close shots on one crescent. Cells 3 and 4 still share one mechanic at the arc (things cut there); they differ in outcome (returned whole / replaced). Independent verdict: unknown.','pass':None},
 {'id':'A2','kind':'advisory','evidence':'perceptually judged','constraint':'figures act with weight','result':'r1: the BLACK hold has six logged slips and recoveries and two close shots; longest run of identical decoded frames: see changed-frame count in B4 cuts. Judged from frames by the editor only. unknown.','pass':None}]
# A4 folder
def tree_bytes(root):
    tot=0; wav=[];
    for d,ds,fs in os.walk(root):
        ds[:]=[x for x in ds if x not in('sources','superseded','__pycache__') and not x.startswith('frames-') and not x.startswith('branch-')]
        for f_ in fs:
            if f_.endswith('.wav'): wav.append(os.path.join(d,f_)); continue
            tot+=os.path.getsize(os.path.join(d,f_))
    return tot,wav
tb,wv=tree_bytes(CARD)
cons.append({'id':'A4','kind':'advisory','evidence':'measured','constraint':'committed folder under 50 MB, no wavs, no frame dumps, no duplicate cell copies','check':'build/records.py walks the folder without git-ignored paths (.gitignore)','result':{'bytes_not_ignored':tb,'wav_files_outside_sources':wv,'note':'r1: the duplicate scene.mp4 files (byte copies of clip.mp4) and the clip-r0.mp4 files were deleted from cells/. checkpoints/r0 and checkpoints/r1 each keep one copy of the film as the task requires (earlier checkpoints are never deleted). cells/two-shots/layers still holds 90 unreferenced PNGs (0.7 MB, STALE.txt).'},'pass':bool(tb<50e6 and not wv)})
dump('proofs.json',{'film':'film.mp4','sha1':sha1(FILM),'scion':'S273 Constraint Proof Studio: each bar condition restated as a constraint with its check and the measured result. A check that passes formally is not a claim of perceivable effect; B1, A1, A2 need independent readers (unknown).','constraints':cons,
   'editor_scions':{'B54':'records/provenance.json','S183':'records/ledger.json','S215':'records/chain.json','S273':'proofs.json','S274':'records/briefs.json','S198':'records/experiments.json','S127+S123+S220':'records/edit_register.json'}},root=True)
print('constraints:',[(c['id'],c['pass']) for c in cons])
# ------------------------------------------------------------------ credits + S183 ledger
CLIPS='/home/user/hartswf0/cineosis-lab/lab/clips/'; lic='Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
SRCS={'PHOTOGRAPHER':('THE PHOTOGRAPHER (1948)','https://www.movingimagearchive.com/sources/the-photographer?clip=b51dad21-c55a-5eed-9e41-ddd50c11eba3','b51dad21-c55a-5eed-9e41-ddd50c11eba3',614.247),
 'POSTURE':('Health: Your Posture (1953)','https://www.movingimagearchive.com/sources/health-your-posture?clip=0f8a091e-f966-5adb-831a-d3ad8f0eea94','0f8a091e-f966-5adb-831a-d3ad8f0eea94',347.28),
 'BOSQUE':('Bosque del Apache National Wildlife Refuge (2005)','https://www.movingimagearchive.com/sources/bosque-del-apache-national-wildlife-refuge-2c75717f?clip=ad58742c-4044-5fed-b962-e2d0c7143e3a','ad58742c-4044-5fed-b962-e2d0c7143e3a',263.163),
 'PLACE':('A Place to Live (1948)',J('cells','two-shots','ledger.json')['foraged'][2]['source_url'],'3f308fbb-c04f-53e9-974c-c55ad23a1adc',None),
 'BROADWAY':('Broadway Limited (1941)','https://www.movingimagearchive.com/sources/broadway-limited-954f92ec?clip=51ce11f9-30c6-5cf7-8f5e-9e7acf92fd2e','51ce11f9-30c6-5cf7-8f5e-9e7acf92fd2e',561.343),
 'MIRROR':('Mirror of America (1963)','https://www.movingimagearchive.com/sources/mirror-of-america-5376a739?clip=497f7a8c-b3f6-50c3-bae0-ee81a2cf6824','497f7a8c-b3f6-50c3-bae0-ee81a2cf6824',1532.73),
 'STEEL':('Men, Steel and Earthquakes (1960)','https://www.movingimagearchive.com/sources/men-steel-and-earthquakes-2e6103c5?clip=3e715a85-7f0d-5329-8ec7-7779de3b270a','3e715a85-7f0d-5329-8ec7-7779de3b270a',1067.13)}
c1l=J('cells','two-shots','ledger.json')['foraged']
def cr(key,start,end,used,l=lic): t,u,_,_=SRCS[key]; return {'title':t,'author':'via movingimagearchive.com','license':l,'source_url':u,'start':start,'end':end,'used_as':used}
credits=[cr('PHOTOGRAPHER',c1l[0]['start'],c1l[0]['end'],'picture: the man with camera and tripod, 53 frame-by-frame cut-outs (0:00-0:11)'),
 cr('PHOTOGRAPHER',round(614.247+1.5,3),round(614.247+12.5,3),'sound: the clip track (clip 1.5-12.5 s) as the ochre world\'s own sound in 0:00-0:11'),
 cr('PHOTOGRAPHER',round(614.247+5.08,3),round(614.247+7.17,3),'picture: the man, 25 cut-outs and hinged pieces (body, head, arm, camera, tripod) cut from them (0:11-0:58)'),
 cr('POSTURE',c1l[1]['start'],c1l[1]['end'],'picture: the boy and the reel mower, 41 and 39 cut-outs, mirrored (0:00-0:11)'),
 cr('POSTURE',round(347.28+20.42,3),round(347.28+23.42,3),'picture: the boy (36 cut-outs, later 4 with hinged head) and the mower, mirrored (0:11-0:53; the boy to 0:58)'),
 cr('POSTURE',round(347.28+27.0,3),round(347.28+29.0,3),'picture: the white sheet, 24 cut frames, turned over left to right (0:49.5-0:58)'),
 cr('BOSQUE',round(263.163+5.625,3),round(263.163+5.667,3),'picture: one frame of a crane, printed in luminance, cut into body and two wings and hinged (0:41-0:58); the wing beat and flight path are handmade','US Fish and Wildlife Service film; '+lic),
 cr('PLACE',c1l[2]['start'],c1l[2]['end'],'sound: music, the green world\'s bed in 0:02.5-0:04.5, 0:06-0:07 and 0:07-0:11'),
 cr('BROADWAY',round(561.343+0.15,3),round(561.343+6.44,3),'sound: the ochre world\'s bed, looped, 0:07-0:58; one factor of the third sound. Rights status the least supported of the seven: unknown'),
 cr('MIRROR',round(1532.73+0.15,3),round(1532.73+6.25,3),'sound: the green world\'s bed, looped, 0:07-0:58; the other factor of the third sound'),
 cr('STEEL',1067.13,1079.51,'sound: three short work-noise transients used as blows on logged acts (shoves, slips, footfalls, knocks, releases, landings), 0:11-0:53; the product of the man\'s and the boy\'s blow stems is also part of the third sound before 0:38 (the burst on the double knock at 0:36)'),
 {'title':'In Other Worlds sign system, plate V057, card 02 The Encounter','author':'project plate','license':'project material','source_url':'field-atlas/media/V057.webp','start':None,'end':None,'used_as':'the three lines of type as ink masks (wordmark 0:42.7, sentence 0:51, header 0:53); disc geometry and colours'},
 {'title':'In Other Worlds sign system, plate V059, card 02 counterpart','author':'project plate','license':'project material','source_url':'field-atlas/media/V059.webp','start':None,'end':None,'used_as':'the black (32,29,23) of the both-push overlap, 0:19.4-0:27.5'}]
dump('credits.json',credits,root=True)
led={'scion':'S183 Derivation Ledger: entities by hash, activities, used/generated edges; claims (cell reports) kept apart from logs (this build). Cell ledgers are the lower level and are referenced, not copied.',
 'entities':{},'activities':[],'rejected':[],'handmade':[]}
def ent(i,path,kind,**kw):
    led['entities'][i]={'path':os.path.relpath(path,CARD) if path.startswith(CARD) else path,'sha1':sha1(path) if os.path.exists(path) else None,'kind':kind,**kw}
for k,(t,u,cid,_) in SRCS.items(): ent('SRC-'+k,CLIPS+cid+'.mp4','FORAGED archive clip',title=t,source_url=u,rights=lic)
ent('SRC-CARD',os.path.join(CARD,'ref','card.png'),'FORAGED plate crop',rights='project material'); ent('SRC-CARD-B',os.path.join(CARD,'ref','card-b.png'),'FORAGED plate crop',rights='project material')
for c,_,_ in FM.CELLS:
    ent('CELL-'+c+'-trace',os.path.join(CARD,'cells',c,'trace.json'),'cell trace'); ent('CELL-'+c+'-ledger',os.path.join(CARD,'cells',c,'ledger.json'),'cell ledger (lower-level derivations and rejections)'); ent('CELL-'+c+'-clip',os.path.join(CARD,'cells',c,'clip.mp4'),'cell clip as delivered (NOT an input of film.mp4)')
for n_ in ('film.py','records.py'): ent('SCRIPT-'+n_,os.path.join(HERE,n_),'HANDMADE script')
ent('FILM-trace',os.path.join(CARD,'trace.json'),'film trace'); ent('FILM-picture',os.path.join(OUT,'picture.mp4'),'silent picture (git-ignored)'); ent('FILM-mix',os.path.join(OUT,'mix.wav'),'sound mix (git-ignored)'); ent('FILM',FILM,'the film'); ent('POSTER',os.path.join(CARD,'poster.jpg'),'last pre-encode frame')
led['activities']=[
 {'id':'A-PIC-1','what':'frames 0-263 read from sources/two-shots/frames-scene (lossless frames written by cells/two-shots/build.py)','used':['SRC-PHOTOGRAPHER','SRC-POSTURE','CELL-two-shots-trace'],'generated':['FILM-picture'],'agent':'build/film.py picture()'},
 {'id':'A-PIC-2','what':'frames 264-599 re-rendered from cells/who-is-in-front/trace.json by that cell\'s compose() and layers','used':['CELL-who-is-in-front-trace','SRC-PHOTOGRAPHER','SRC-POSTURE','SRC-CARD-B'],'generated':['FILM-picture'],'agent':'build/film.py picture()'},
 {'id':'A-PIC-3','what':'frames 600-647 read from sources/the-third-opens/frames-pre; 648-911 rendered here from the cell trace by its sprites()/compose(), man rig scale 1.06, close shots by build/shots.py','used':['CELL-the-third-opens-trace','SRC-PHOTOGRAPHER','SRC-POSTURE'],'generated':['FILM-picture'],'agent':'build/film.py picture()'},
 {'id':'A-PIC-4','what':'frames 912-1271 re-rendered by cells/passage/build/scene.py compose() from the CURRENT layers; first 12 frames re-keyed by the editor from cell 3\'s last row (trace.json bridge_cell4_first_12_frames)','used':['CELL-passage-trace','CELL-the-third-opens-trace','SRC-PHOTOGRAPHER','SRC-POSTURE','SRC-BOSQUE','SRC-CARD'],'generated':['FILM-picture'],'agent':'build/film.py passage(), picture()'},
 {'id':'A-PIC-5','what':'frames 1272-1391: end hold from cell 4\'s rig; header ink mask cut from ref/card.png','used':['SRC-CARD','SRC-BOSQUE','SRC-POSTURE','SRC-PHOTOGRAPHER'],'generated':['FILM-picture'],'agent':'build/film.py header_layer(), picture()'},
 {'id':'A-SND','what':'one mix: cell 1 stems; beds re-laid once for 0:07-0:58; cell act stems with cell scalings undone; third recomputed from the film beds; one global gain','used':['SRC-PHOTOGRAPHER','SRC-PLACE','SRC-BROADWAY','SRC-MIRROR','SRC-STEEL','FILM-trace'],'generated':['FILM-mix'],'agent':'build/film.py sound()','note':'the cell stems are wavs under sources/ (git-ignored); they are regenerated by the cells\' sound scripts'},
 {'id':'A-MUX','what':'video stream copied, audio AAC 160k','used':['FILM-picture','FILM-mix'],'generated':['FILM','POSTER'],'agent':'build/film.py mux()'}]
led['handmade']=[{'what':'r1: the camera (close shots)','how':'build/shots.py: every cut-out warped again from its source matte with the camera matrix; discs and hold-out recomputed in camera space; shot list in trace.json'},{'what':'r1: slips in the BLACK deadlock; man rig scale 1.06; crane flight path, hover and perch; sheet turned over and enlarged; pause, look and open hands of the man','how':'build/film.py slips(), film_restage(), crane_xy()'},{'what':'impact at F 248 (0:10.3)','how':'cells/two-shots/build.py thump (synthesized sine burst, declared)'},{'what':'discs, paper, overlap fills','how':'cells\' renderers (flat values from the plate)'},{'what':'header line of type in the end hold','how':'build/film.py header_layer(): ink mask cut from ref/card.png'},
 {'what':'cell-4 bridge poses (frames 912-923) and end-hold wing beat','how':'build/film.py passage(): keys on cell 4\'s rig'},{'what':'wing and cloth sounds','how':'band-limited noise bursts, cells/passage/build/sound.py and build/film.py sound() (synthesized, declared)'},
 {'what':'step thumps, mower rattle, impact in 0:00-0:11','how':'cells/two-shots/build.py (synthesized, declared by the cell)'},{'what':'the third sound','how':'build/film.py sound(): sample-wise product of the two foraged beds (plus the product of the two blow stems in cell 3), gated by the trace'}]
led['rejected']=[{'what':'r1: another bird with a real wing cycle','why':'one forage query (bird, gull, crane, heron ... 39 clips looked at on a contact sheet): only distant flocks; nothing that cuts as one bird over 40 px. The single crane frame is kept; its wing beat stays HANDMADE.'},{'what':'r1: crane on the ground behind the man; crane perched with folded wings on hat or camera','why':'both read as grey smears (looked at in test frames)'},{'what':'r1: enlarging rendered frames for close shots','why':'would be a blow-up filter; the close shots are rendered again from the mattes'},{'what':'r1: slowing the four fast flips of cell 2','why':'not done: the accelerating exchange (24,12,8,6,4 frames) is what produces BLACK as a caused event and the cell critic asked to protect it; the first shove of each figure is shown in a close shot instead'},{'what':'the four cell clip.mp4 files as picture inputs','why':'a second lossy encode; and cell 4\'s clip shows the tripod piece as it was before cell 3\'s repair'},
 {'what':'cell third.wav stems pasted end to end','why':'cell 3 lays the third at -17 dBFS and cell 4 at -27 dBFS: a 10 dB step at the 0:38 cut. Recomputed with one constant.'},
 {'what':'cell bed stems pasted end to end','why':'each cell scaled its own mix (cell 3 by -6.9 dB, cell 4 by -7.8 dB): the beds would step at every cut'},
 {'what':'cell 4 frames 0-11 as delivered','why':'they start from cell 3\'s first version; the man and tripod would jump about 30 px at the cut'},
 {'what':'re-staging the 0:11 cut','why':'not done: cell 1 ends on source poses (man bent to the camera, boy leaning on the mower) and cell 2 starts on its idle poses; the discs agree to 0.01 px but the figures jump. Declared as a jump cut in records/edit_register.json.'},
 {'what':'cell-level rejections','why':'see cells/*/ledger.json rejected lists (dune-shadow frames, lost-head frames, own sound tracks as beds, the crane clip as a wing cycle, and others)'}]
dump('ledger.json',led)
# ------------------------------------------------------------------ B54 provenance graph + rebuild of one shot from the records alone
nodes=dict(led['entities']); edges=[]
for a in led['activities']:
    for u in a['used']: edges.append([u,a['id']])
    for g_ in a['generated']: edges.append([a['id'],g_])
# rebuild: the end hold frame F=1391 from: card.png (header), cell 4 rig + layers (hashes), cell traces; compare with the stored hash of the pre-encode frame
sc,_=FM.passage(); HL=FM.header_layer(); img,st=sc.compose(407)
img=np.clip(img.astype(np.float32)*(1-HL[...,None])+np.array(COL['ink'],np.float32)*HL[...,None]+0.5,0,255).astype(np.uint8)
h_re=hashlib.sha1(img.tobytes()).hexdigest(); h_rec=stats[NF-1]['sha1']
img12,_=sc.compose(6); h12=hashlib.sha1(img12.tobytes()).hexdigest()
lay=sorted(glob.glob(os.path.join(CARD,'cells','passage','layers','*.png'))+glob.glob(os.path.join(CARD,'cells','the-third-opens','layers','*.png')))
dump('provenance.json',{'scion':'B54 Provenance Graph. Nodes are files by sha1; edges are used/generated. No orphan: every activity lists its inputs. Rights: all archive items are "as listed by the archive, not independently verified" (an open rights question, not cleared; stated on the page).',
 'nodes':nodes,'edges':edges,'acyclic':True,'layer_hashes_cell3_cell4':{os.path.relpath(p_,CARD):sha1(p_) for p_ in lay},
 'crop_masks':{'header':{'card_px_box':[c-3 if i<2 else c+3 for i,c in enumerate(GEO['type_card_px']['header'])],'scale':960/361},'wordmark_sentence':'cells/passage/layers/index.json','crane':J('cells','passage','layers','index.json')['crane']['roi_in_320x240'],'mattes':'bbox per matte in cells/*/layers/*.json'},
 'rebuild_of_one_shot':{'shot':'END, last frame F 1391 (and the editor\'s bridge frame F 918)','from':'ref/card.png, ref/geometry.json, cells/passage/build/scene.py + rig.py, cells/passage/layers, cells/the-third-opens/layers, cells/who-is-in-front/layers, the two cell traces; nothing read from film.mp4 or from frame dumps',
   'note_r1':'F 1391 and F 918 are wide frames; the rebuild runs build/film.py passage() (which applies the r1 re-staging) and the cell rig','F1391_sha1_recorded_at_film_build':h_rec,'F1391_sha1_rebuilt_here':h_re,'identical':h_re==h_rec,'F918_sha1_recorded':stats[918]['sha1'],'F918_sha1_rebuilt':h12,'F918_identical':h12==stats[918]['sha1'],'evidence':'measured (byte hash of the 960x960 RGB frame)'},
 'independent_audit_critic':'not available to the editor: unknown'})
print('rebuild identical:',h_re==h_rec,h12==stats[918]['sha1'])
# ------------------------------------------------------------------ S215 chain of reference for three frames
def lumcheck(F,box):
    im=cv2.imread(os.path.join(OUT,f'pre_{F:04d}.png'),0); x0,y0,x1,y1=box; return im[y0:y1,x0:x1]
chain=[]
# (a) F 24: cell 1, the man
r=J('cells','two-shots','trace.json')['rows'][24]; sf=r['man_src']; mp=os.path.join(CARD,'cells','two-shots','layers','man',f'man_{sf:04d}.png'); sp=os.path.join(S,'two-shots','man',f'f{sf:04d}.png')
m=cv2.imread(mp,cv2.IMREAD_UNCHANGED); fr=cv2.imread(os.path.join(OUT,'pre_0024.png'),0)
dark=int((fr<70).sum())
chain.append({'frame_F':24,'t':1.0,'claim':'the dark figure on ochre at F 24 is the man of THE PHOTOGRAPHER',
 'links':[{'link':'archive page','value':SRCS['PHOTOGRAPHER'][1],'check':'recorded by the cell; not fetched by the editor (unknown whether the page is reachable today)'},
  {'link':'clip interval','value':[c1l[0]['start'],c1l[0]['end']],'check':'cached clip sha1 '+sha1(CLIPS+SRCS['PHOTOGRAPHER'][2]+'.mp4')+' equals the cell ledger: '+str(sha1(CLIPS+SRCS['PHOTOGRAPHER'][2]+'.mp4')==c1l[0].get('sha1'))},
  {'link':'source frame','value':os.path.relpath(sp,CARD),'check':'exists: '+str(os.path.exists(sp))+' (git-ignored extraction frame %d)'%sf},
  {'link':'matte','value':os.path.relpath(mp,CARD),'check':'exists, sha1 '+sha1(mp)+', opaque px '+str(int((m[...,-1]>127).sum()))},
  {'link':'stage pixel','value':'pre-encode frame F 24','check':'dark (<70) pixels on stage: %d; matte opaque px x close scale 2.62^2 = %d (ratio %.2f)'%(dark,int((m[...,-1]>127).sum()*2.62**2),dark/max(1,(m[...,-1]>127).sum()*2.62**2))}],
 'preserved':'outline and grey values of the figure','added':'ochre disc, scale 2.62','discarded':'the dune, the sky, the woman, colourless background; his clip sound is kept only in 0:00-0:11'})
# (b) F 300: cell 2, the boy
r2=J('cells','who-is-in-front','trace.json')['frames'][36]; ix=J('cells','who-is-in-front','layers','index.json'); bp=ix['boy'][r2['objects'][1]['pose']]; mp=os.path.join(CARD,'cells','who-is-in-front','layers',bp['file']); sp=os.path.join(S,'who-is-in-front','boy',f"b{bp['src_frame']:03d}.png")
m=cv2.imread(mp,cv2.IMREAD_UNCHANGED); fr=cv2.imread(os.path.join(OUT,'pre_0300.png'),0); light=int(((fr>170)&(dG<GC['r']+60)&~(dO<300)&(np.abs(fr.astype(int)-243)>8)).sum())
chain.append({'frame_F':300,'t':12.5,'claim':'the light figure on green at F 300 is the boy of Health: Your Posture, turned over',
 'links':[{'link':'archive page','value':SRCS['POSTURE'][1],'check':'recorded; not fetched'},{'link':'clip interval','value':[round(347.28+20.42,2),round(347.28+23.42,2)],'check':'clip file present: '+str(os.path.exists(CLIPS+SRCS['POSTURE'][2]+'.mp4'))+', sha1 '+sha1(CLIPS+SRCS['POSTURE'][2]+'.mp4')},
  {'link':'source frame','value':os.path.relpath(sp,CARD),'check':'exists: '+str(os.path.exists(sp))+' (12 fps extraction, frame %d)'%bp['src_frame']},
  {'link':'matte','value':os.path.relpath(mp,CARD),'check':'pose index %d in the trace row; sha1 %s; area %d source px'%(r2['objects'][1]['pose'],sha1(mp),bp.get('area',-1))},
  {'link':'stage pixel','value':'pre-encode frame F 300','check':'light non-paper pixels in the green half: %d; matte area x 1.5^2 = %d'%(light,int(bp.get('area',0)*2.25))}],
 'preserved':'the boy\'s outline and greys','added':'mirroring (declared), green disc, clipping by his own disc and the overlap','discarded':'lawn, house, narration track, the part of the mower under the overlap'})
# (c) F 1300: end hold, the crane
ci=J('cells','passage','layers','index.json')['crane']; mp=os.path.join(CARD,'cells','passage','layers','crane_body.png'); sp=os.path.join(S,'passage','crane',f"c{ci['src_frame']:03d}.png")
chain.append({'frame_F':1300,'t':round(1300/24,2),'claim':'the bird on the man\'s arm is one frame of a crane from Bosque del Apache NWR','hash_note':'the clip hash given below is sha1; cells/passage/ledger.json records the same file by sha256 (first 16 hex): '+hashlib.sha256(open(CLIPS+SRCS['BOSQUE'][2]+'.mp4','rb').read()).hexdigest()[:16],
 'links':[{'link':'archive page','value':SRCS['BOSQUE'][1],'check':'recorded; not fetched'},{'link':'clip interval','value':[round(263.163+ci['clip_t'],3)],'check':'one frame at clip t %.3f s; clip sha1 %s'%(ci['clip_t'],sha1(CLIPS+SRCS['BOSQUE'][2]+'.mp4'))},
  {'link':'source frame','value':os.path.relpath(sp,CARD),'check':'exists: '+str(os.path.exists(sp))},{'link':'matte','value':'cells/passage/layers/crane_body.png, crane_wl.png, crane_wr.png','check':'three hand polygons in roi %s; body sha1 %s'%(ci['roi_in_320x240'],sha1(mp))},
  {'link':'stage pixel','value':'pre-encode frame F 1296/1308 and trace rig_frame','check':'trace row F 1300 rig_frame %d; crane entity visible px in cell 4 trace last row: %d'%(rows[1300]['rig_frame'],J('cells','passage','trace.json')['frames'][-1]['entities']['CRANE']['px_visible'])}],
 'preserved':'the silhouette of one bird','added':'hinges at the shoulders, a wing beat and a flight path made by hand, scale 1.7','discarded':'colour (printed in luminance), sky, the flock, the fact that the source shot is a freeze frame: the motion is not the bird\'s'})
dump('chain.json',{'scion':'S215 Chain of Reference: three frames, each link checked with the tool named; losses recorded. A link marked "not fetched" was not checked.','chains':chain})
# ------------------------------------------------------------------ S274 briefs as issued beside what was delivered
deliv={'two-shots':{'critic_pass':False,'delivered':'r1 repair; mower retained in 39 poses; B31 literal band test still fails (87 of 117 rows); 143 of 263 transitions held (twos); look-up reads as a head tipped back'},
 'who-is-in-front':{'critic_pass':True,'delivered':'four SCION proofs pass; mower does not read as one object; last 134 frames hold BLACK'},
 'the-third-opens':{'critic_pass':False,'delivered':'r1 repair; trials and knocks enlarged; arm trial weak at 240 px; independent gag critic and alternate beats not done. Film r1: the editor shows the trials and single knocks in close shots'},
 'passage':{'critic_pass':True,'delivered':'built with two declared failures: hand-animated wing beat (source is a freeze frame); man under 320 px on 296 of 360 frames'}}
dump('briefs.json',{'scion':'S274 Swarm System Instruction Foundry: the briefs as issued (plan.json, frozen) kept beside what came back. No brief is promoted to "validated": two cells did not pass their critic.',
 'briefs':[{'cell':c['name'],'t':c['t'],'scions':c['scions'],'brief_as_issued':c['task'],'proof_asked':c['proof'],'proof_json_keys':list(J('cells',c['name'],'proof.json').keys()),'proof_md':'cells/%s/proof.md'%c['name'],**deliv[c['name']]} for c in PLAN['cells']],
 'editor_brief_as_issued':PLAN['editor_task'],'editor_delivered':'see assembly.md; deviations: cell 4 re-rendered from current layers with its first 12 frames re-keyed; one sound mix recomputed; 0:11 jump cut not repaired'})
# ------------------------------------------------------------------ S198 experiments
ctl=json.load(open(os.path.join(S,'passage','control','control_stats.json')))
ex=[{'id':'X1','name':'difference of two descriptions (S210, cell 2)','hypothesis':'the only place the ochre-in-front and green-in-front renders differ is the overlap','falsifier':'IoU of the difference set with the overlap under 0.98','outcome':P2['S210'],'verdict':'not falsified; weak: one renderer with two fill overrides (near-tautology, as the cell critic said)','evidence':'measured'},
 {'id':'X2','name':'intervention replay (S013, cell 2)','hypothesis':'if the boy never tires, the overlap never becomes PAPER','falsifier':'any PAPER frame in the replay','outcome':{'states':rp_states,'frames':len(replay['frames'])},'verdict':'not falsified at the fixed horizon; the stronger wording "never leaves BLACK" IS falsified (the replay alternates BLACK and GREEN)','evidence':'structurally verified'},
 {'id':'X3','name':'isolated and crossed sound (S229/S230, cells 3-4 and film)','hypothesis':'the third sound exists only when both beds sound and the lens is open','falsifier':'third above -60 dBFS with either bed muted, or before F 696','outcome':{'film_crossed_dbfs':SND['third']['rms_db_over_PAPER_as_mixed'],'ochre_muted':SND['third']['control_ochre_bed_muted_rms_db'],'green_muted':SND['third']['control_green_bed_muted_rms_db'],'before_PAPER':SND['third']['rms_db_before_PAPER']},'verdict':'not falsified (true by construction of a product). Whether it is perceived as belonging to the empty lens: unknown','evidence':'measured'},
 {'id':'X4','name':'visible-crossing control (S220, cell 4)','hypothesis':'the film shows nothing in the lens during the 18-frame interval; a continuous crossing would','falsifier':'any non-paper lens pixel in the film during the interval','outcome':{'film_lens_nonpaper_px_frames_912_1391':0,'control_max_lens_px':max(c['lens_nonpaper_px'] for c in ctl),'control_kept_at':'sources/passage/control/ (not in the film)','strip':'cells/passage/strip_interval_vs_crossing.jpg'},'verdict':'not falsified. Which version makes the passage more thinkable is a perceptual question: unknown','evidence':'measured'},
 {'id':'X5','name':'alternate cut order (S123, cell 1)','hypothesis':'alternating A1 B1 A2 B2 gives opposed movement at every cut; the control order A1 A2 B1 B2 does not','falsifier':'fewer direction reversals in the alternating order than in the control','outcome':{'reversals_alternating':'3 of 3','reversals_control':'1 of 3','strips':['cells/two-shots/strip_alternating.jpg','cells/two-shots/strip_control.jpg']},'verdict':'not falsified; no meaning claimed','evidence':'measured'},
 {'id':'X6','name':'partial against complete entry (B43, cell 4; re-run by the editor on current layers)','hypothesis':'a held object pushed part-way in returns unchanged with no arrival; a released object wholly inside is replaced','falsifier':'a graph event or type after the partial entry; or an entry with pixels outside the lens','outcome':json.load(open(os.path.join(OUT,'cell4_entry_recheck.json'))),'verdict':'not falsified','evidence':'structurally verified'},
 {'id':'X7','name':'state continuity at the cuts between cells (S220, editor)','hypothesis':'discs and figures agree across each cut','falsifier':'disc centres differ by more than 0.1 px, or figure pixels jump','outcome':'see records/edit_register.json intervals','verdict':'FALSIFIED for figures at F 264 (jump cut); small residual at F 600 and F 912','evidence':'measured'}]
dump('experiments.json',{'scion':'S198 Discriminating Experiment Engine: hypotheses and falsifiers as the cells fixed them before their runs; outcomes include failures. Predictions were not frozen by an independent party.','experiments':ex})
# ------------------------------------------------------------------ S127 / S123 / S220 edit register and interval records
def fd(a,b):
    A_=cv2.imread(os.path.join(OUT,f'pre_{a:04d}.png')).astype(int); B_=cv2.imread(os.path.join(OUT,f'pre_{b:04d}.png')).astype(int); m=np.abs(A_-B_).max(axis=2)>24; return int(m.sum())
def obj(F): return rows[F]
iv=[]
for c,rel,note in ((264,'state continuity of the two worlds; JUMP in the figures','cell 1 ends on source poses, cell 2 begins on its idle poses; same framing: a jump cut. Not repaired.'),
                   (600,'state continuity: BLACK deadlock continues','same rig; the man\'s first straightening pose follows'),
                   (912,'state continuity: PAPER, both at rest','cell 4 re-keyed by the editor to start from cell 3\'s last row; residual is the difference between cell 3\'s and cell 4\'s arm and camera placement and the 1 px cut at the arc'),
                   (1272,'cut from a close shot on the ochre crescent to the wide stage, with one added element','the header is in place on this cut; figures continue from cell 4\'s last pose')):
    a,b=rows[c-1],rows[c]
    iv.append({'cut_at_F':c,'t':round(c/24,3),'from':a['cell'],'to':b['cell'],'type':'hard cut','relation':rel,'discs_before':a['discs'],'discs_after':b['discs'],
               'disc_max_abs_diff_px':round(max(abs(x-y) for p_,q_ in zip(a['discs'],b['discs']) for x,y in zip(p_,q_)),3),'overlap_before':a['overlap'],'overlap_after':b['overlap'],
               'pre_encode_pixels_changed_over_24':fd(c-1,c),'decoded_cut_measure':cutm.get(c),'sound':{'beds_dbfs_12_frames_each_side':SND['bed_rms_db_at_cuts_12_frames_each_side'][str(c)]},'note':note,'evidence':'measured'})
reg1=J('cells','two-shots','register.json')
dump('edit_register.json',{'scion':'S127 register (clip, permitted interval, motif, cut, sound cue, revision) and S123/S220 interval records, at film level. Shot-level rows for 0:00-0:11 are cells/two-shots/register.json (%d shots, %d cues).'%(len(reg1['shots']),len(reg1['cues'])),
 'segments':[{'F':[0,264],'cell':'two-shots','clips':['PHOTOGRAPHER','POSTURE','PLACE'],'motif':'walking / pushing; arrest','cuts_inside':[60,108,144,168],'sound_cues':'own world sound per shot; both from F 168; film beds enter at F 168 at half gain, full on the IMPACT act F 248'},
  {'F':[264,600],'cell':'who-is-in-front','clips':['PHOTOGRAPHER','POSTURE','BROADWAY','MIRROR','STEEL'],'motif':'shove / be driven back','cuts_inside':'camera cuts: see camera_cuts_r1','sound_cues':'covered world -12 dB; blows on SHOVE acts'},
  {'F':[600,912],'cell':'the-third-opens','clips':['PHOTOGRAPHER','POSTURE','BROADWAY','MIRROR','STEEL'],'motif':'step back; reach and be cut; knock','cuts_inside':'camera cuts: see camera_cuts_r1','sound_cues':'beds -6 dB under PAPER; third from F 697; burst at F 864'},
  {'F':[912,1272],'cell':'passage (re-rendered, first 12 frames re-staged)','clips':['PHOTOGRAPHER','POSTURE','BOSQUE','BROADWAY','MIRROR','STEEL','CARD'],'motif':'let go / arrive','cuts_inside':'camera cuts: see camera_cuts_r1','sound_cues':'third +5 dB in the two intervals; blows on releases and landings; handmade wing and cloth'},
  {'F':[1272,1392],'cell':'end hold (editor)','clips':['PHOTOGRAPHER','POSTURE','BOSQUE','BROADWAY','MIRROR','CARD'],'motif':'hold beside the card','cuts_inside':'camera cuts: see camera_cuts_r1','sound_cues':'beds and third continue; wing and cloth bursts for 48 frames; 12-frame fade'}],
 'clips':{k:{'title':v[0],'source_url':v[1],'rights':lic} for k,v in SRCS.items()},'revisions':[{'rev':'r0','what':'first assembly'},{'rev':'r1','what':'after independent review: camera cuts to close shots (trace.json shotlist), slips in the deadlock, crane and sheet re-staged, camera carried in front, header on a cut from a close shot'}],'camera_cuts_r1':T.get('camera_cuts'),'shotlist_r1':T.get('shotlist'),
 'intervals_between_cells':iv,'S220_note':'the cuts between cells are checked as intervals with state continuity (above). The interval that carries the film\'s claim is inside cell 4 (18 frames with nothing drawn), not at a cell cut. Historical inquiries of S123 and S220 were not carried out.',
 'open_question_S127':'which source contexts are suppressed: a posture-hygiene lesson and a photographer\'s portrait are both reduced to silhouettes; neither film\'s argument survives. Stated, not resolved.'})
print('records written; A4 bytes',tb)
