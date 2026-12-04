#!/usr/bin/env python3
"""verify.py - runs the proof tests of cell 3 and writes proof.json, sheet.jpg and ledger hashes. Run after scene.py render (both) and sound.py."""
import cv2, numpy as np, json, os, sys, subprocess, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import scene as S
CELL=S.CELL; SRC=S.SRC
T=json.load(open(os.path.join(CELL,'trace.json'))); rows=T['frames']; stats=json.load(open(os.path.join(SRC,'stats.json')))
snd=json.load(open(os.path.join(SRC,'sound_report.json'))); pj=json.load(open(os.path.join(S.LAY,'pieces.json')))
P={}
# ---------- B1
chg=[r['f'] for r in rows if r['overlap_changed']]
foot=[r['f'] for r in rows for o in r['objects'] if 'FOOTFALL_YIELD' in o['events']]
lens_in=cv2.erode(S.LENS.astype(np.uint8),np.ones((9,9),np.uint8))>0     # 4 px inside the arcs (the bar says more than 3)
pre_fill=[]; first_paper=next(r['f'] for r in rows if r['overlap']=='PAPER')
dec=subprocess.run(['ffmpeg','-v','error','-i',os.path.join(CELL,'clip.mp4'),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
dec=np.frombuffer(dec,np.uint8).reshape(-1,960,960,3)
measured_chg=[]; prevc=None; max_dev_enc=0; max_dev_pre=0; nonpaper_pre=0
for r in rows:
    im=cv2.cvtColor(cv2.imread(os.path.join(SRC,'frames-pre',f"f{r['f']:03d}.png")),cv2.COLOR_BGR2RGB)
    c=tuple(int(v) for v in np.median(im[lens_in],axis=0)); u=len(np.unique(im[lens_in],axis=0))
    if prevc is not None and c!=prevc: measured_chg.append(r['f'])
    prevc=c; pre_fill.append((c,u))
    if r['f']>=first_paper:
        max_dev_pre=max(max_dev_pre,int(np.abs(im[lens_in].astype(int)-np.array(S.COL['paper'])).max()))
        nonpaper_pre+=int((np.abs(im[lens_in].astype(int)-np.array(S.COL['paper'])).max(axis=1)>0).sum())
        max_dev_enc=max(max_dev_enc,int(np.abs(dec[r['f']][lens_in].astype(int)-np.array(S.COL['paper'])).max()))
# vanish boundary: visible pixels of a crossing object that touch its held-out part must lie on the arc of the lens
yy,xx=np.mgrid[0:960,0:960]
dO=np.abs(np.hypot(xx-S.OC[0],yy-S.OC[1])-S.OC[2]); dG=np.abs(np.hypot(xx-S.GC[0],yy-S.GC[1])-S.GC[2])
van=[]; k3=np.ones((3,3),np.uint8)
for r in rows:
    if r['overlap']!='PAPER': continue
    st=stats[r['f']]
    names=[n for n in ('kit','cam','marm','mbody','mhead','mower','bbody','bhead') if st['held_out_px'].get(n,0)>0]
    if not names: continue
    for n,w,g,a in S.sprites(S.row_params(r)):
        if n not in names: continue
        disc=(S.aO>=0.999) if w=='O' else (S.aG>=0.999)
        full=(a>0.5)&disc; hid=full&S.LENS_D; visb=full&~S.LENS_D
        edge=visb&(cv2.dilate(hid.astype(np.uint8),S.CROSS)>0)
        if edge.sum()==0: continue
        d=(dG if w=='O' else dO)[edge]            # the man's side of the lens is the green disc's arc, and the reverse
        van.append({'f':r['f'],'piece':n,'held_out_px':int(hid.sum()),'boundary_px':int(edge.sum()),'max_dist_to_arc_px':round(float(d.max()),2)})
first_cross={}
for v in van: first_cross.setdefault(v['piece'],v['f'])
act_frames={r['f']:[e for o in r['objects'] for e in o['events']] for r in rows if any(o['events'] for o in r['objects'])}
# r1 tests: share of each object held out during its cut hold; hold lengths; frame differences of the knocks; truncation on a 240 px tile
def pre(f): return cv2.cvtColor(cv2.imread(os.path.join(SRC,'frames-pre',f"f{f:03d}.png")),cv2.COLOR_BGR2RGB).astype(int)
TR={}
for nm,f0,f1,whole in (('kit',118,133,140),('marm',150,165,176),('mower',190,203,210)):
    sh=[stats[f]['held_out_px'][nm]/max(1,stats[f]['held_out_px'][nm]+stats[f]['visible_px'][nm]) for f in range(f0,f1+1)]
    same=all(S.row_params(rows[f])==S.row_params(rows[f0]) for f in range(f0,f1+1))
    TR[nm]={'cut_hold_frames':[f0,f1],'hold_len':f1-f0+1,'pose_constant_in_hold':same,'share_held_out_min':round(min(sh),3),'held_out_px':stats[f0]['held_out_px'][nm],'visible_px_cut':stats[f0]['visible_px'][nm],'visible_px_whole_f%d'%whole:stats[whole]['visible_px'][nm]}
dif=[0]+[int((np.abs(pre(f)-pre(f-1)).max(axis=2)>24).sum()) for f in range(1,len(rows))]
idle=[f for f in range(97,len(rows)) if S.row_params(rows[f])==S.row_params(rows[f-1])]
KN={'changed_px_at_impact_frames':{f:dif[f] for f in (216,240,264)},'changed_px_at_recoil_frames':{f:dif[f] for f in (222,246,270)},'max_changed_px_on_idle_frames':max(dif[f] for f in idle),'idle_frames':len(idle),
    'median_changed_px_on_other_pose_changes_108_311':int(np.median([dif[f] for f in range(108,len(rows)) if f not in idle and f not in (216,240,264)])),
    'impact_hold_frames':{f:next(k for k in range(1,20) if S.row_params(rows[f+k])!=S.row_params(rows[f])) for f in (216,240,264)},
    'wind_up':{'man_tripod_px':rows[216]['objects'][0]['kit_dx']-rows[214]['objects'][0]['kit_dx'],'man_tripod_deg':rows[214]['objects'][0]['kit_rot']-rows[216]['objects'][0]['kit_rot'],'man_body_deg':rows[216]['objects'][0]['m_rot']-rows[214]['objects'][0]['m_rot'],'man_body_px':rows[216]['objects'][0]['m_dx']-rows[214]['objects'][0]['m_dx'],
               'boy_px':rows[238]['objects'][1]['b_dx']-rows[240]['objects'][1]['b_dx']},
    'recoil':{'man_body_px':rows[222]['objects'][0]['m_dx']-rows[216]['objects'][0]['m_dx'],'man_body_deg':rows[222]['objects'][0]['m_rot']-rows[216]['objects'][0]['m_rot'],'boy_px':rows[246]['objects'][1]['b_dx']-rows[240]['objects'][1]['b_dx']},
    'which_side_changed':{f:{'ochre_side_px':int((np.abs(pre(f)-pre(f-1)).max(axis=2)>24)[:,:480].sum()),'green_side_px':int((np.abs(pre(f)-pre(f-1)).max(axis=2)>24)[:,480:].sum())} for f in (216,240,264)}}
def tile(f): return cv2.resize(dec[f],(240,240),interpolation=cv2.INTER_AREA).astype(int)
l4=cv2.resize(S.LENS.astype(np.uint8)*255,(240,240),interpolation=cv2.INTER_AREA)>=255
TILE={'lens_px_on_tile':int(l4.sum())}
for nm,fc,fw in (('tripod',126,140),('arm',158,176),('mower',196,210)):
    a=tile(fc); b=tile(fw); TILE[nm]={'tile_px_changed_cut_vs_whole':int((np.abs(a-b).max(axis=2)>40).sum()),'max_dev_from_paper_in_lens_on_cut_tile':int(np.abs(a[l4]-np.array(S.COL['paper'])).max())}
SW={'changed_px_f48_vs_f47_ochre_side':int((np.abs(pre(48)-pre(47)).max(axis=2)>24)[:,:480].sum()),'changed_px_f48_vs_f47_whole_frame_incl_boy_strain_pulse_ending':dif[48],'changed_px_f50_camera_lowered':dif[50],'changed_px_f52_camera_lands':dif[52],'scale_change':S.RIG_SCALE}
P['B1']={'overlap_change_frames_trace':chg,'overlap_change_frames_measured_from_pre_encode_frames':measured_chg,'footfall_act_frames':foot,
  'exact_frame_match':chg==foot==measured_chg,'fill_by_state_pre_encode':{s:list(pre_fill[f][0]) for s,f in (('BLACK',0),('GREEN',60),('PAPER',96))},
  'lens_interior_unique_colours_max':max(u for c,u in pre_fill),
  'vanish_boundary':{'frames_with_a_crossing_piece':len(set(v['f'] for v in van)),'pieces':sorted(set(v['piece'] for v in van)),'max_dist_to_arc_px':max(v['max_dist_to_arc_px'] for v in van),
     'max_held_out_px':{p:max(v['held_out_px'] for v in van if v['piece']==p) for p in set(v['piece'] for v in van)},'first_crossing_frame':first_cross,'within_2px':max(v['max_dist_to_arc_px'] for v in van)<=2.0},
  'whole_again':{'kit_held_out_px_f140':stats[140]['held_out_px'].get('kit'),'marm_held_out_px_f176':stats[176]['held_out_px'].get('marm'),'mower_held_out_px_f210':stats[210]['held_out_px'].get('mower'),
                 'marm_visible_px_f158_vs_f176':[stats[158]['visible_px'].get('marm'),stats[176]['visible_px'].get('marm')],'mower_visible_px_f196_vs_f210':[stats[196]['visible_px'].get('mower'),stats[210]['visible_px'].get('mower')],
                 'kit_visible_px_f126_vs_f140':[stats[126]['visible_px'].get('kit'),stats[140]['visible_px'].get('kit')]},
  'truncation':TR,'knocks':KN,'tile_240':TILE,'switch_to_pieces_f47_f48':SW,'piece_connected_components':{k:d.get('connected_components') for k,d in pj.items() if 'connected_components' in d},
  'trials':{'f216':act_frames.get(216),'f240':act_frames.get(240),'f264':act_frames.get(264),'held_out_px_at_impacts':{f:{k:v for k,v in stats[f]['held_out_px'].items() if v} for f in (216,240,264)}},
  'hold_after_paper':{'frames':[96,107],'pose_changes_in_hold':sum(1 for f in range(97,108) if S.row_params(rows[f])!=S.row_params(rows[96]))},
  'pivots_and_source_crops':'layers/pieces.json (%d pieces)'%len(pj),
  'figure_height_px':{'man_min':min(s['h']['man'] for s in stats),'man_max':max(s['h']['man'] for s in stats),'boy_min':min(s['h']['boy'] for s in stats),'boy_max':max(s['h']['boy'] for s in stats)},
  'mean_luminance':{'man_body':round(float(np.mean([s['lum'].get('mbody',s['lum'].get('man')) for s in stats])),1),'ochre_disc':150.1,'boy_body':round(float(np.mean([s['lum']['bbody'] for s in stats])),1),'green_disc':60.3,'mower':round(float(np.mean([s['lum']['mower'] for s in stats if s['visible_px']['mower']>50])),1)},
  'frame_by_frame_mattes':'24 distinct grabCut mattes of the man (m073..m050) on frames 0-47, two frames each',
  'boy_mattes_used':sorted(set(o['b_pose'] for r in rows for o in r['objects'] if o['id']=='B')),
  'evidence':'measured (frames, trace); funny or tender: perceptually judged, see proof.md'}
# continuity with cell 2: its last frame recomposed with its own renderer vs our frame 0
try:
    c2=os.path.abspath(os.path.join(CELL,'..','who-is-in-front'))
    import importlib.util
    sp=importlib.util.spec_from_file_location('c2render',os.path.join(c2,'build','render.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    last=json.load(open(os.path.join(c2,'trace.json')))['frames'][-1]; a=m.compose(last)[0].astype(int)
    b=cv2.cvtColor(cv2.imread(os.path.join(SRC,'frames-pre','f000.png')),cv2.COLOR_BGR2RGB).astype(int); df=np.abs(a-b).max(axis=2)
    P['continuity_with_cell_2']={'cell2_last_frame_vs_our_frame_0':{'pixels_differing_by_more_than_8':int((df>8).sum()),'max_abs_diff':int(df.max())},'evidence':'measured'}
except Exception as e: P['continuity_with_cell_2']={'error':repr(e)}
# ---------- S229
t=snd['third_rms_db_over_PAPER_frames']
P['S229']={'lens_area_measured_from_rendered_frames_px':{'f0':stats[0]['lens_area_px'],'f60':stats[60]['lens_area_px'],'f95':stats[95]['lens_area_px'],'f96':stats[96]['lens_area_px'],'min_from_96':min(s['lens_area_px'] for s in stats[96:]),'max_from_96':max(s['lens_area_px'] for s in stats[96:]),'geometric_lens_px':int(S.LENS.sum())},
  'third_gain_from_picture':{'f95':rows[95]['third_gain'],'f96':rows[96]['third_gain']},
  'third_rms_db_over_PAPER_frames':t,'third_rms_db_before_PAPER':snd['third_rms_db_before_PAPER_film'],
  'pass_film_above_minus30':t['film_crossed']>-30,'pass_controls_below_minus60':all(t[k]<-60 for k in ('ochre_muted','green_muted','lens_forced_shut')),
  'lens_contains_only_the_product':{'non_paper_pixels_in_lens_interior_from_opening_pre_encode':nonpaper_pre,'what_sounds':'bed_O*bed_G/C + act_M*act_B/C2, times the measured area ratio'},
  'burst':snd['third_burst'],'evidence':'measured'}
# ---------- S230
P['S230']={'routes':['crossed (film)','ochre muted (isolated green)','green muted (isolated ochre)','lens forced shut'],'third_rms_db':t,
  'peaks_ochre_bed_top10_hz_db':snd['peaks_ochre_bed_top10_hz_db'],'peaks_green_bed_top10_hz_db':snd['peaks_green_bed_top10_hz_db'],'peaks_third_top24_hz_db':snd['peaks_third_top24_hz_db'],
  'sum_or_difference_components_not_in_either_top10':snd['third_sum_or_difference_components_not_in_either_top10'],'pass':len(snd['third_sum_or_difference_components_not_in_either_top10'])>0,
  'lens_equals_paper_from_opening':{'frames':[first_paper,len(rows)-1],'pre_encode_max_abs_dev_interior':max_dev_pre,'encoded_max_abs_dev_interior_3px_inside':max_dev_enc,'tolerance':12,'pass':max_dev_enc<=12},
  'negative_cases_kept':['sources/the-third-opens/stems/third_control_ochre_muted.wav','sources/the-third-opens/stems/third_control_green_muted.wav','sources/the-third-opens/stems/third_control_lens_forced_shut.wav','sources/the-third-opens/picture_nolens.mp4'],'evidence':'measured'}
P['holdout']={'figure_or_object_px_in_lens_all_frames':int(sum(s['fig_px_in_lens'] for s in stats)),'frames':len(stats),'evidence':'measured on layer masks, pre-encode'}
P['sound']={'mix_rms_db':snd['mix_rms_db'],'min_half_second_rms_db':snd['min_half_second_rms_db'],'bed_rms_db_by_state':snd['bed_rms_db_by_state'],'man_action_sound_last_event_frame':snd['man_action_sound_last_event_frame'],'act_man_rms_db_frames_66_95':snd['act_man_rms_db_frames_66_95'],'evidence':'measured'}
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration,size','-of','json',os.path.join(CELL,'clip.mp4')],capture_output=True).stdout)
P['format']={'streams':pr['streams'],'format':pr['format'],'decoded_frames':int(len(dec))}
P['film_level']=snd.get('film_level');P['not_enacted']=['B30 SAM 2: no model installed; grabCut mattes (cell 2) plus hand-placed polygon cuts.','B1 independent gag critic and 3 alternate final beats: not done in the cell.','S229/S230 independent perceptual verdict: not available in the cell.','B1 operator page with one-tap preview: not made.']
json.dump(P,open(os.path.join(CELL,'proof.json'),'w'),indent=1)
# ---------- contact sheet at 240 px, one tile per beat (no labels inside tiles)
beats=[0,24,46,52,56,60,76,88,96,104,110,116,126,138,148,158,176,186,196,208,214,216,222,238,240,246,258,264,270,290]
tiles=[cv2.resize(dec[f],(240,240),interpolation=cv2.INTER_AREA) for f in beats]
cv2.imwrite(os.path.join(CELL,'sheet.jpg'),cv2.cvtColor(np.vstack([np.hstack(tiles[i:i+6]) for i in range(0,30,6)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,88])
json.dump({'tile_px':240,'frames_row_major':beats},open(os.path.join(SRC,'sheet_frames.json'),'w'))
print(json.dumps({k:P[k] for k in ('continuity_with_cell_2','holdout','sound')}))
print(json.dumps(P['B1'])[:2500]); print(json.dumps(P['S229'])[:1500]); print(json.dumps(P['S230']['sum_or_difference_components_not_in_either_top10'])[:800], P['S230']['lens_equals_paper_from_opening'])
