#!/usr/bin/env python3
"""check.py - r2 (branch A promoted; paths below now mean the card folder, r1 stats in sources/superseded-r1/film). Measures the branch film against the frozen bar where a number can be had, and against r1.
Reads film.mp4, trace.json, sources/film/{stats,sound_report}.json and r1's stats.json (moved to sources/superseded-r1/film at promotion).
Writes checks.json. Nothing here was played in real time; picture numbers come from decoded frames, sound from samples."""
import cv2, numpy as np, json, os, sys, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); CARD=os.path.dirname(HERE); BRD=CARD; OUT=os.path.join(CARD,'sources','film')   # r2: normal output paths
sys.path.insert(0,HERE); sys.argv=sys.argv[:1]; import film as FM
W=960; SR=48000; FILM=os.path.join(BRD,'film.mp4')
T=json.load(open(os.path.join(BRD,'trace.json'))); rows=T['frames']; NF=len(rows); st=json.load(open(os.path.join(OUT,'stats.json'))); SND=json.load(open(os.path.join(OUT,'sound_report.json')))
r1=json.load(open(os.path.join(CARD,'sources','superseded-r1','film','stats.json'))); GEO=json.load(open(os.path.join(CARD,'ref','geometry.json')))
OC=GEO['stage_px']['ochre']; GC=GEO['stage_px']['green']; yy,xx=np.mgrid[0:W,0:W]; PAPER=np.array(FM.COL['paper'])
def cam_lens(cam,inset):
    s,x0,y0=cam or (1,0,0); a=np.sqrt((xx-(OC['c'][0]-x0)*s)**2+(yy-(OC['c'][1]-y0)*s)**2); b=np.sqrt((xx-(GC['c'][0]-x0)*s)**2+(yy-(GC['c'][1]-y0)*s)**2)
    return (a<OC['r']*s-inset)&(b<GC['r']*s-inset)
CAML={k:cam_lens(v,3) for k,v in FM.CAMS.items()}
R={}
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',FILM],capture_output=True,text=True).stdout)
vs=[s for s in pr['streams'] if s['codec_type']=='video'][0]; au=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
R['format']={'evidence':'measured','w':vs['width'],'h':vs['height'],'fps':vs['r_frame_rate'],'vcodec':vs['codec_name'],'acodec':au['codec_name'],'duration_s':float(pr['format']['duration']),'bytes':int(pr['format']['size'])}
# B2: overlap changes and the figure acts beside them
ch=[]
for e in T['overlap_changes']:
    fig=[a for a in e['acts_within_2_frames'] if a[1]['who'] in ('M','B')]
    ch.append({'F':e['F'],'from':e['from'],'to':e['to'],'figure_acts_within_2_frames':[[a[0],a[1]['who'],a[1]['act']] for a in fig],'ok':len(fig)>0})
R['B2_overlap_changes']={'evidence':'structurally verified','n':len(ch),'all_within_2_frames_of_a_figure_act':all(c['ok'] for c in ch),'states_seen':sorted(set(r['overlap'] for r in rows)),'changes':ch}
# B3: lens, pre-encode and encoded
P0=FM.PAPER0
R['B3_pre_encode']={'evidence':'measured','frames_with_lens_pixels_not_the_flat_fill':int(sum(1 for s in st if s.get('lens_px_not_flat_fill',0)>0)),'note':'film.py also asserts fig_px_in_lens == 0 on every rendered frame'}
p=subprocess.Popen(['ffmpeg','-v','error','-i',FILM,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); dev=[]; n=0; prev=prev2=None; cutm={}; cuts=T['cuts']; last=None; keep={}
while True:
    b=p.stdout.read(W*W*3)
    if len(b)<W*W*3: break
    f=np.frombuffer(b,np.uint8).reshape(W,W,3)
    if n>=P0: dev.append(int(np.abs(f[CAML[rows[n]['cam']]].astype(int)-PAPER).max()))
    if prev is not None and (n-1) in cuts and prev2 is not None:
        a_=prev2.astype(np.float32); b_=prev.astype(np.float32); c_=f.astype(np.float32); d=float(np.abs(b_-a_).mean()); res=float(np.abs(b_-(a_+c_)/2).mean()); nx=float(np.abs(c_-b_).mean())
        cutm[n-1]={'change_across_cut':round(d,2),'change_next_frame':round(nx,2),'blend_residual':round(res,2),'is_blend':bool(res<0.25*d and nx>0.25*d)}
    if n in (NF-48,NF-1): keep[n]=f.copy()
    prev2=prev; prev=f.copy(); n+=1
p.wait()
R['B3_encoded']={'evidence':'measured','paper_from_F':P0,'frames_checked':len(dev),'frames_decoded':n,'max_deviation_from_paper_over_lens_pixels_more_than_3px_inside':max(dev),'limit':12}
R['B4_cuts']={'evidence':'measured','n_cuts':len(cutm),'blends':[c for c,v in cutm.items() if v['is_blend']],'new_or_moved_cuts':{str(c):cutm[c] for c in (476,496,516,FM.C3_0,FM.C3_0+48,FM.C3_0+100,FM.C3_0+156) if c in cutm}}
# identical to r1 before encode?
s1={s['F']:s['sha1'] for s in r1}; same=[s['F'] for s in st if s1.get(s['F'])==s['sha1']]
R['against_r1_pre_encode']={'evidence':'measured','frames_byte_identical_to_r1_at_the_same_F':len(same),'identical_ranges':[[0,475] if all(F in same for F in range(0,476)) else 'see list',[708,NF-1] if all(F in same for F in range(708,NF)) else 'not all'],
   'first_differing_F':min(F for F in range(NF) if F not in same),'last_differing_F':max(F for F in range(NF) if F not in same),
   'consequence':'B5 (end frame beside the card) and everything from F 708 are r1\'s pre-encode pictures unchanged; r1 measured the end geometry within 0.3 px'}
# figure heights in the re-timed stretch
hs={}
for s in st:
    if 466<=s['F']<708 and 'h' in s:
        k='close' if s['cam']!='W' else 'wide'
        for w,v in s['h'].items():
            if s['cam']=='W' or (w=='man' and s['cam'] in ('O','OY')) or (w=='boy' and s['cam']=='G'): hs.setdefault(k+'_'+w,[]).append(v)
R['B4_heights_F466_707']={'evidence':'measured','min_px':{k:min(v) for k,v in hs.items()},'note':'in a close shot only the figure the shot is on is counted (the other is mostly out of frame)'}
# the two yields: what the frames hold
def run_same(a,b): return sum(1 for F in range(a+1,b+1) if st[F]['sha1']==st[F-1]['sha1'])
C=FM.C3_0; YM=FM.YM; YB=FM.YB
R['yields']={'evidence':'measured (from the trace keys and frame hashes)',
  'man':{'shot':[C+48,C+99],'shot_frames':52,'camera':'OY scale 2.0, whole ochre disc and whole lens','hand_on_camera':[C+52,C+55],'hand_comes_off':[C+56,C+61],'held_before_step':{'F':[C+62,C+69],'frames_with_no_key_of_his_changing':8,'identical_whole_frames_longest_run_note':'the boy strains at F %d in the corner of this shot, so whole frames are not all identical'%(C+66)},
         'step_frames':[C+70,C+82],'displacement_px_stage':abs(YM['m_dx'][82]),'displacement_px_at_close_scale':abs(YM['m_dx'][82])*2.0,'flip_F':C+82,'frames_in_shot_after_flip':C+99-(C+82)+1,'identical_frames_at_end_of_shot':run_same(C+86,C+99)+1},
  'boy':{'shot':[C+100,C+155],'shot_frames':56,'camera':'G scale 2.2','look':[C+108,C+113],'held_before_step':{'F':[C+114,C+123],'identical_frames':run_same(C+114,C+123)+1},
         'step_frames':[C+124,C+136],'displacement_px_stage':YB['b_dx'][136],'displacement_px_at_close_scale':round(YB['b_dx'][136]*2.2,1),'flip_F':C+136,'frames_in_shot_after_flip':C+155-(C+136)+1,'identical_frames_at_end_of_shot':run_same(C+148,C+155)+1},
  'black_F':[466,C+81],'black_frames':C+82-466,'black_frames_r1':660-466}
# sound
raw=subprocess.run(['ffmpeg','-v','error','-i',FILM,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; A=np.frombuffer(raw,np.float32).astype(np.float64)
win=SR//2; lv=[float(20*np.log10(np.sqrt(np.mean(A[i:i+win]**2))+1e-12)) for i in range(0,len(A)-win+1,win)]
R['B6_sound']={'evidence':'measured (decoded AAC)','min_half_second_rms_dbfs_before_last_half_second':round(min(lv[:-1]),1),'at_s':round(0.5*int(np.argmin(lv[:-1])),1),'limit':-45,
   'third_rms_db_with_ochre_bed_muted':SND['third']['control_ochre_bed_muted_rms_db'],'third_rms_db_with_green_bed_muted':SND['third']['control_green_bed_muted_rms_db'],'third_rms_db_before_PAPER':SND['third']['rms_db_before_PAPER'],
   'A3_sum_or_difference_components':len(SND['third']['sum_or_difference_components_not_in_either_top10']),'mix_rms_db':SND['mix_rms_db'],'mix_peak_dbfs':SND['mix_peak_dbfs'],
   'cell3_acts_laid':SND['cell3_acts_laid_from_film_trace'][:14]}
R['not_re_measured_here']=['B5 geometry fit on decoded frames (r1 records.py; pictures unchanged before encode)','B4 luminance contrast (pieces unchanged)','replay that never reaches PAPER (cell 2 record, unchanged)','cell proof.json files (describe the cells as delivered)']
json.dump(R,open(os.path.join(BRD,'checks.json'),'w'),indent=1)
print(json.dumps({k:R[k] for k in ('format','B3_encoded','B3_pre_encode','against_r1_pre_encode','B4_heights_F466_707','yields')},indent=1)); print(json.dumps(R['B2_overlap_changes']['changes'][-3:])); print(R['B4_cuts']); print({k:v for k,v in R['B6_sound'].items() if k!='cell3_acts_laid'})
