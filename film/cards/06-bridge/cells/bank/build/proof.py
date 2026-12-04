"""Measures the cell's proofs and writes proof.json, chain.json, ledger.json, sheet.jpg."""
import sys, os, json, subprocess, hashlib, numpy as np, cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import build as B
st=B.st; CELL=B.CELL; S=B.S
def fullsha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
P={}
# ---- format
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',CELL+'clip.mp4'],capture_output=True,text=True).stdout)
v=[s for s in pr['streams'] if s['codec_type']=='video'][0]; a=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
P['format']=dict(evidence='measured',width=v['width'],height=v['height'],fps=v['r_frame_rate'],frames=int(v['nb_frames']),vcodec=v['codec_name'],acodec=a['codec_name'],duration=float(pr['format']['duration']),bytes=int(pr['format']['size']))
# ---- decode the clip
os.makedirs(S+'dec',exist_ok=True); subprocess.run(['ffmpeg','-v','error','-y','-i',CELL+'clip.mp4','-fps_mode','passthrough','-start_number','0',S+'dec/%04d.png'],check=True)
# ---- B53
x,y=B.PRINT_XY; d=[]; dn=[]; dctl=[]
for n in range(72):
    o=cv2.imread(S+'dec/%04d.png'%n)[y:y+480,x:x+640].astype(float); s=cv2.imread(S+'log/%04d.png'%B.log_index(n)).astype(float)
    d.append(float(np.abs(o-s).mean())); s2=cv2.imread(S+'log/%04d.png'%(B.log_index(n)+6)).astype(float); dctl.append(float(np.abs(o-s2).mean()))
for n in (130,180,220):
    o=cv2.imread(S+'dec/%04d.png'%n)[y:y+480,x:x+640].astype(float); dn.append(min(float(np.abs(o-cv2.imread(S+'log/%04d.png'%i).astype(float)).mean()) for i in range(1010,1100,6)))
t0=B.LOG0/B.SRC_FPS; t1=B.log_index(71)/B.SRC_FPS
P['B53']=dict(evidence='measured',test='decoded clip.mp4 frames 0..71, print rectangle (640x480 at %s, scale 1.0, no resampling) vs the source frame it was taken from'%(list(B.PRINT_XY),),
  mean_abs_diff_levels=dict(mean=round(np.mean(d),3),max=round(max(d),3)),threshold=4.0,passed=bool(max(d)<4.0),
  control_wrong_source_frame_plus6=dict(mean=round(np.mean(dctl),2),min=round(min(dctl),2)),control_animation_frames_vs_nearest_source=[round(q,1) for q in dn],
  source_frames_0based=[B.LOG0,B.log_index(71)],clip_time_s=[round(t0,3),round(t1+1/B.SRC_FPS,3)],film_time_s=[round(347.28+t0,3),round(347.28+t1+1/B.SRC_FPS,3)],
  playback='true speed; 90 source frames at 29.97 fps shown as 72 frames at 24 fps by nearest-frame selection (18 source frames not shown); no retiming, no blending, no crop, no scale',
  rights='Rights as listed by movingimagearchive.com (largely public domain); not independently verified',
  not_done='No place or camera-location hypothesis: the archive record gives none and none is invented. No independent rights check. Independent documentary critic is run separately, not by this maker.')
# ---- S073
res={}
for k in 'LR':
    e=[abs(B.allrec[k][f]['low'][1]-B.FLOOR[k]) for f in B.HELD if B.planted(k,f)]; ef=[abs(B.allrec[k][f]['low'][1]-B.FLOOR[k]) for f in B.FIT if B.planted(k,f)]
    res[k]=dict(floor_y_src=B.FLOOR[k],fit_frames_planted=len(ef),heldout_frames_planted=len(e),heldout_abs_err_px=dict(mean=round(float(np.mean(e)),3),p95=round(float(np.percentile(e,95)),3),max=round(float(max(e)),3)),within_2px=bool(max(e)<=2.0),frac_within_2px=round(float(np.mean(np.array(e)<=2.0)),3))
r0={}; sw={}
dom2=B.domain(B.HELD)
for k in 'LR':
    e=[abs(B.allrec[k][f]['low'][1]-B.FLOOR[k]) for f in B.HELD if B.still(k,f)]; r0[k]=dict(n=len(e),max=float(max(e)),frac_within_2px=round(float(np.mean(np.array(e)<=2.0)),3))
    fl=float(np.median([B.allrec[k][f]['low'][1] for f in B.HELD if B.planted(k,f,dom2)])); e=[abs(B.allrec[k][f]['low'][1]-fl) for f in B.FIT if B.planted(k,f,dom2)]
    sw[k]=dict(floor_y_src=fl,n=len(e),max=float(max(e)),frac_within_2px=round(float(np.mean(np.array(e)<=2.0)),3),within_2px=bool(max(e)<=2.0))
    res[k]['excluded_heldout_still_frames']=[dict(frame=f,heel_rel=B.heel_rel(k,f),low_x=B.allrec[k][f]['low'][0],err_px=B.allrec[k][f]['low'][1]-B.FLOOR[k]) for f in B.HELD if B.still(k,f) and not B.planted(k,f)]
te=B.TR_EDGE; tn=B.TR_NOEDGE
P['S073']=dict(evidence='measured',reconstruction=dict(what='floor height under each shoe in source px, fitted on planted frames in alternate 30-frame blocks, tested on the other blocks (never used in the fit)',per_shoe=res,
     planted_rule='r1: still (lowest shoe pixel within 0.5 px over +-2 frames, sole-line angle within 4 deg of its median) AND heel height (heel-side lowest mask pixel minus lowest pixel) AND contact x both inside the range seen on still frames of the FIT blocks. None of the three uses the floor estimate; the ranges come from the fit blocks only.',
     flat_foot_domain_from_fit_blocks=B.DOM,all_heldout_within_2px=bool(all(v['within_2px'] for v in res.values())),
     disclosure='The FORM of the added criteria (heel height, contact x) was chosen after the r0 held-out failure was known, so the held-out set is no longer blind to the rule design; only the thresholds are blind (taken from fit blocks). The excluded held-out stills are listed per shoe with their errors.',
     r0_rule_on_heldout=r0,swapped_blocks_check=dict(what='same r1 rule with the roles of the blocks swapped (domain and floor from the former held-out blocks, tested on the former fit blocks); not asked by the bar',per_shoe=sw)),
  authored=dict(asset='bank edge at stage.CHORD_X=%.1f: support(x) is None for x > CHORD_X'%st.CHORD_X,status='ADDED, not recovered: the source floor has no edge anywhere in the 301 frames',
     same_commanded_motion=bool(all(a['toe_x']==b['toe_x'] for a,b in zip(te[:16],tn[:16]))),
     with_edge=dict(first_contact_after_reach=None if not any(q['contact'] for q in te[16:50]) else True,lowest_sole_y=max(q['sole_y'] for q in te),below_floor_world_px=round(max(q['sole_y'] for q in te)-st.FLOOR_Y,2),frames_hanging=sum(q['state']=='hang' for q in te),drop_screen_px=round(B.LIMIT*st.S0*B.SHOT3['zoom'],1),max_toe_pitch_deg=max(q['rot'] for q in te),settle_cue_frames_during_reach=sum(1 for d in B.CH[172:156+B.T_BACK] if d['Rage'] is not None and d['Rage']<=8),bank_heel_lift_deg_max=round(max(d['Lrot'] for d in B.CH[156:240]),2),lands_home_at_t=[q['t'] for q in te if q['state']=='home'][0]),
     without_edge=dict(lands_at_t=[q['t'] for q in tn if q['contact']][0],sole_y=[q['sole_y'] for q in tn if q['contact']][0],toe_x=[q['toe_x'] for q in tn if q['contact']][0],settle_cue_frames_during_reach=sum(1 for d in B.CH_NOEDGE[172:156+B.T_BACK] if d['Rage'] is not None and d['Rage']<=8),bank_heel_lift_deg_max=round(max(d['Lrot'] for d in B.CH_NOEDGE[156:240]),2)),
     contact_cue='settle: an 11 percent vertical compression about the sole, decaying over 8 frames, applied only on frames where sole_contact() has just returned True',
     traces='reach_traces.json; control frames frames-proof/control-noedge/'),
  not_done='No camera pose, radiance field or mesh (plan.json not_enacted). The floor is a per-shoe height in the image, not a plane in 3D. The walk and reach paths are authored; only the contact outcome is computed.')
# ---- on-screen measurements
sw=st.SHOE_LEN*st.S0*B.SHOT3['zoom']
P['screen']=dict(evidence='measured',shoe_width_px_close=round(sw,1),frac_of_frame=round(sw/960,3),shots=[dict(frames=[0,71],zoom=3.29),dict(frames=[72,125],zoom=4.0),dict(frames=[126,B.WIDE0-1],zoom=B.SHOT3['zoom']),dict(frames=[B.WIDE0,263],zoom=1.0)],cuts='hard cuts at frames 72, 126, %d; no blended frame is rendered'%B.WIDE0,leg_height_px_wide=round((st.SHOE_LEN*0.27+22.7)*st.S0,1),paper_margin_px=dict(close=round(B.BORDER_W*st.S0*B.SHOT3['zoom'],1),walk=round(B.BORDER_W*st.S0*4,1),wide=round(B.BORDER_W*st.S0,1)),reserved_neck_clearance_world_px_min=min(c['min_clearance_world_px'] for c in json.load(open(CELL+'clearance.json'))),reserved_neck_clearance_note='smallest distance, over frames 126..%d, from any leg pixel (paper margin included) right of the bank edge up to the card top line; stage mask inset is 1.2'%(B.WIDE0-1),
   distinct_source_frames=len({p['src_frame'] for p in json.load(open(CELL+'placed.json'))['placed']}))
# paper right of the edge untouched except by the shoe: frames 126..227, region right of chord, count pixels neither paper nor shoe-dark
last=cv2.imread(S+'dec/0263.png'); nm=st.neck_interior_mask(); yy,xx=np.mgrid[0:960,0:960]
oc=st.cam(st.OC); inoch=np.hypot(xx-oc[0],yy-oc[1])<=st.OR_*st.S0+1.5; chordcol=np.abs(xx-st.cam((st.CHORD_X,0))[0])<=1.0
nonp=np.abs(last.astype(int)-np.array(st.PAPER[::-1])).max(2)>18
P['screen']['wide_end_span_absent']=dict(neck_interior_nonpaper_frac_raw=round(float(nonp[nm].mean()),5),of_which_inside_ochre_disc_or_on_chord_edge=round(float((nonp&(inoch|chordcol))[nm].mean()),5),
  neck_interior_nonpaper_frac_excluding_those=round(float((nonp&~inoch&~chordcol)[nm].mean()),5),
  note='no lines are drawn in this cell. stage.neck_interior_mask with stage.TOP/BOT reaches x=226, which is 6.5 world px inside the ochre rim (rim at 219.5), so the raw figure counts ochre disc as non-paper; this is a property of the frozen mask, reported for the editor, not changed here')
# ---- audio
subprocess.run(['ffmpeg','-v','error','-y','-i',CELL+'clip.mp4','-vn','-ac','1','-ar','44100','-f','s16le',S+'dec.raw'],check=True)
au=np.fromfile(S+'dec.raw',np.int16).astype(float)/32768; w=22050; db=[20*np.log10(max(1e-9,np.sqrt(np.mean(au[i:i+w]**2)))) for i in range(0,len(au)-w+1,w)]
P['audio']=dict(evidence='measured',half_second_rms_dbfs_min=round(min(db),1),all_above_minus50=bool(min(db)>-50),windows=[round(q,1) for q in db],
  made_of='0-3 s: Health: Your Posture clip sound at clip 33.70-36.70 s; 3-11 s: Platform Posture clip sound, clip 0-6.41 s resampled by 24/29.97 (numpy linear interpolation, pitch falls 3.85 semitones, no time-stretch) so that the sound under output frame n is the source sound of lead-leg source frame n-71; 12 handmade footfalls (noise burst + 90 Hz thump) on landing frames %s'%B.audio())
# ---- S215
r=subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'verify_chain.py')],capture_output=True,text=True)
P['S215']=dict(evidence='structurally verified',verifier='build/verify_chain.py',exit_code=r.returncode,result=json.load(open(CELL+'chain_verify.json')) if r.returncode in (0,1) and os.path.exists(CELL+'chain_verify.json') else r.stderr[-400:])
sz=sum(os.path.getsize(os.path.join(dp,f)) for dp,dn_,fn in os.walk(CELL) for f in fn if 'frames-' not in dp and '__pycache__' not in dp)
P['committed_bytes']=sz
json.dump(P,open(CELL+'proof.json','w'),indent=1); print(json.dumps(P,indent=1)[:6000])
# ---- sheet
ns=list(range(0,264,11)); ims=[cv2.resize(cv2.imread(S+'dec/%04d.png'%n),(320,320),interpolation=cv2.INTER_AREA) for n in ns]
cv2.imwrite(CELL+'sheet.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(0,24,6)]),[cv2.IMWRITE_JPEG_QUALITY,85])
