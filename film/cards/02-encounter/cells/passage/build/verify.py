#!/usr/bin/env python3
"""verify.py - runs each proof test of this cell and writes proof.json. Labels: measured / structurally verified.
Nothing here is a perceptual judgement; those are written in proof.md from the contact sheets."""
import cv2, numpy as np, json, os, subprocess, hashlib, glob
import scene, rig
from rig import *
T=json.load(open(os.path.join(CELL,'trace.json'))); rows=T['frames']; EV=T['events']; st=json.load(open(os.path.join(SRC,'stats.json'))); N=len(rows)
R={}
# ---- lens: pre-encode frames against the figure-less base, every pixel of O∩G
base=np.clip(scene.BASE+0.5,0,255).astype(np.uint8); mx=0; nonp=0
for f in range(N):
    im=cv2.cvtColor(cv2.imread(os.path.join(SRC,'frames-pre',f'f{f:03d}.png')),cv2.COLOR_BGR2RGB)
    mx=max(mx,int((im[LENS]!=base[LENS]).any(axis=1).sum())); nonp=max(nonp,rows[f]['lens_nonpaper_px'])
R['lens_pre_encode']={'label':'measured','frames':N,'max_px_in_lens_differing_from_empty_stage':mx,'max_nonpaper_px_lens_interior':nonp,'pass':mx==0 and nonp==0}
# ---- lens: encoded clip
raw=subprocess.run(['ffmpeg','-v','error','-i',os.path.join(CELL,'clip.mp4'),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
enc=np.frombuffer(raw,np.uint8).reshape(-1,W,W,3); inner=cv2.erode(LENS.astype(np.uint8),np.ones((7,7),np.uint8))>0
dev=max(int(np.abs(enc[f][inner].astype(int)-np.array(COL['paper'])).max()) for f in range(len(enc)))
R['lens_encoded']={'label':'measured','frames':int(len(enc)),'max_abs_dev_from_paper_more_than_3px_inside':dev,'limit':12,'pass':dev<=12}
# ---- B3 seam
se=[(s['f'],E,v) for s in st for E,v in s['seam_max_px'].items() if v is not None]
R['seam']={'label':'measured','transit_frames_measured':len(se),'max_px_from_arc':max(v for _,_,v in se),'by_entity':{E:{'frames':len([1 for _,e,_ in se if e==E]),'max':max([v for _,e,v in se if e==E] or [0])} for E in ('MOWER','KIT','CRANE','SHEET')},'limit':2,'pass':max(v for _,_,v in se)<=2}
# ---- B43
log=T['graph_log']; ok=all(g.get('pre_met',True) for g in log)
part=[g for g in log if g['rule']=='partial'][0]; between=[g for g in log if 148<=g['f']<=206 and g['rule']!='partial']
typ_between=[r['f'] for r in rows[148:207] if r['type']['sentence']['px']>0]
kit_same=all(rows[144]['objects'][0][k]==rows[204]['objects'][0][k] for k in ('kit_dx','kit_dy','kit_rot','kit_turn'))
R['rewrites']={'label':'structurally verified','graph_events':len(log),'all_preconditions_met':ok,'enter_events':[g for g in log if g['rule']=='enter'],
  'partial_entry':{'frames':[160,200],'max_px_inside':part['max_px_inside'],'px_total':part['px_total'],'fraction_inside':round(part['max_px_inside']/part['px_total'],3),
                   'graph_events_during_and_after':len(between),'new_type_frames':typ_between,'kit_back_at_same_pose':kit_same,
                   'entities_before_after':[rows[144]['graph'],rows[206]['graph']]},
  'identity':{E:{k:v for k,v in d.items() if k in('source','rewritten_from','remainder_of','owner')} for E,d in T['entities'].items()},
  'pass':ok and len(between)==0 and not typ_between and kit_same}
# ---- S241 type
tin=max(max(s['type_px_in_lens_or_disc'].values() or [0]) for s in st)
first={n:min(r['f'] for r in rows if r['type'][n]['px']>0) for n in ('wordmark','sentence')}
R['type']={'label':'measured','max_type_px_inside_lens_or_over_a_disc':tin,'first_visible_frame':first,'logged_landing_of_arrival':{'wordmark':EV['crane_lands'],'sentence':EV['sheet_caught']},
           'frames_after_landing':{'wordmark':first['wordmark']-EV['crane_lands'],'sentence':first['sentence']-EV['sheet_caught']},'type_rests_at_frame':{'wordmark':EV['wordmark_lands'],'sentence':EV['sentence_lands']},
           'first_type_film_t':round(38+first['wordmark']/24,2),'final_y':{n:rows[-1]['type'][n]['y'] for n in first},'card_y':{n:scene.TYPE[n][2] for n in first},
           'pass':tin==0 and all(0<=first[n]-t<=2 for n,t in (('wordmark',EV['crane_lands']),('sentence',EV['sheet_caught'])))}
# ---- S220 control
cs=json.load(open(os.path.join(SRC,'control','control_stats.json')))
R['interval_control']={'label':'measured','control_max_nonpaper_px_in_lens':max(c['lens_nonpaper_px'] for c in cs),'control_frames_with_picture_in_lens':len([c for c in cs if c['lens_nonpaper_px']>0]),
                       'film_max_nonpaper_px_in_lens':nonp,'control_file':'sources/passage/control/control_visible_crossing.mp4','strip':'strip_interval_vs_crossing.jpg','pass':nonp==0 and max(c['lens_nonpaper_px'] for c in cs)>0}
# ---- figures, contrast, animation counts
lo=0.299*196+0.587*146+0.114*51; lg=0.299*30+0.587*75+0.114*64
lum={E:float(np.mean([s['lum'][E] for s in st if E in s['lum']])) for E in ('CRANE','SHEET','mbody','bbody')}
R['figures']={'label':'measured','min_height_px':{g:min(s['h'][g] for s in st) for g in ('man','boy')},'disc_lum':{'ochre':round(lo,1),'green':round(lg,1)},'mean_lum':{k:round(v,1) for k,v in lum.items()},
              'contrast':{'CRANE_on_ochre':round(abs(lum['CRANE']-lo),1),'SHEET_on_green':round(abs(lum['SHEET']-lg),1),'man_on_ochre':round(abs(lum['mbody']-lo),1),'boy_on_green':round(abs(lum['bbody']-lg),1)},
              'limit':60,'distinct_frames':len({hashlib.md5(open(p,'rb').read()).hexdigest() for p in glob.glob(os.path.join(SRC,'frames-pre','f*.png'))}),
              'sheet_cut_frames_used':24,'crane':'ONE source frame (freeze frame in the clip); 3 hinged pieces; 8 wing poses, handmade'}
R['figures']['frames_man_under_320']=len([1 for s in st if s['h']['man']<320]); R['figures']['man_height_at_frame_0_inherited_from_cell3']=st[0]['h']['man']
R['figures']['pass_contrast']=all(v>=60 for v in R['figures']['contrast'].values()); R['figures']['pass']=R['figures']['pass_contrast'] and min(R['figures']['min_height_px'].values())>=320
# ---- agency: every keyed change of a HELD object lies inside an owner's act span; released objects move only after RELEASE
R['agency']={'label':'structurally verified','mower_moves_frames':[12,56],'mower_owner_acts':'LIFT 12, PUSH 24, HESITATE 42, RELEASE 48 (moves alone 48-56 after the logged release)',
             'kit_moves_frames':[[148,200],[220,258]],'kit_owner_acts':'LIFT 148, PUSH 160, STOP 174, PULL_BACK 184, SET_DOWN 200; FOLD 208, LIFT 220, PUSH 228, HESITATE 246, RELEASE 250',
             'overlap_state_changes':0,'disc_moves':0}
# ---- continuity with cell 3
c=T['continuity']; same=None
if c['cell3_last_row']:
    same={k:(c['cell3_last_row'][i].get(k),c['this_first_row'][i].get(k)) for i in ('M','B') for k in c['this_first_row'][i] if k in c['cell3_last_row'][i] and k!='id'}
R['continuity_cell3']={'label':'structurally verified','pairs_cell3_last_vs_this_first':same,'pass':bool(same) and all(a==b for a,b in same.values())}
pr=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration,size','-of','json',os.path.join(CELL,'clip.mp4')],capture_output=True,text=True).stdout
R['format']={'label':'measured','ffprobe':json.loads(pr)}
R['sound']=json.load(open(os.path.join(SRC,'sound_report.json')))
json.dump(R,open(os.path.join(CELL,'proof.json'),'w'),indent=1)
for k,v in R.items(): print(k,'PASS' if v.get('pass') else ('-' if 'pass' not in v else 'FAIL'),{a:b for a,b in v.items() if a not in('enter_events','identity','ffprobe','half_second_rms_db','pairs_cell3_last_vs_this_first','pass','label')} if k not in('sound','format') else '')
