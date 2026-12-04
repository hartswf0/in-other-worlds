"""Measure the cell's proofs (repair r1) from the rendered frames and the run log. Writes records/proofs.json."""
import cv2,numpy as np,json,os,hashlib
from common import *
import wall as W, ring as R
run=json.load(open(os.path.join(CELL,'records','run_film.json'))); L=run['frames']; C=run['constants']
tmp=os.path.join(SRC,'frames-film'); PAPER=W.paper().astype(np.int32)
def fr(n): return cv2.imread(os.path.join(tmp,'%04d.png'%n))[...,::-1].astype(np.int32)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
P={}
wall=[l for l in L if l['shot']=='wall']; hold=[l for l in L if l['shot']=='hold']; plan=[l for l in L if l['shot']=='plan']; walk=[l for l in L if l['shot']=='walk']; ringf=[l for l in L if l['shot']=='ring']
c3=os.path.join(CARD,'cells','c3-slide','streams','push1.json'); pin=os.path.join(CELL,'streams','push1_pinned.json')
P['streams']={'push2_sha256':sha(os.path.join(CELL,'streams','push2.json')),'push1_pinned_sha256':sha(pin),'c3_push1_sha256_now':sha(c3) if os.path.exists(c3) else None,
  'pinned_equals_c3_now':os.path.exists(c3) and sha(pin)==sha(c3),'label':'measured'}
# ---- sync
P['sync']={'wall_film_frame_minus_stream_index':sorted(set(l['n']-l['stream_index'] for l in wall)),
           'plan_film_frame_minus_stream_index_minus_shot_start':sorted(set((l['n']-C['plan_first'])-(l['push2_src_frame']-C['plan_src'][0]) for l in plan)),'label':'structurally verified'}
wm=[];wt=[]
for l in wall:
    f=fr(l['n']); a=cv2.imread(os.path.join(tmp,'a%04d.png'%l['n']),0)
    x1=int(C['JX'])-2; reg=f[60:100,0:x1]; pap=(np.abs(reg-PAPER[60:100,0:x1]).max(2)<=6)&(a[60:100,0:x1]<5)
    wm.append(float(pap.sum(1).mean())); wt.append(l['travel_src_px']*C['K'])
wm=np.array(wm); wt=np.array(wt); k=np.polyfit(wt,wm,1)
P['wall_opening_vs_stream']={'r':float(np.corrcoef(wm,wt)[0,1]),'slope':float(k[0]),'max_abs_residual_px':float(np.abs(wm-np.polyval(k,wt)).max()),
   'lag_frames_best':int(np.argmax([np.corrcoef(wm[max(0,s):len(wm)+min(0,s)],wt[max(0,-s):len(wt)-max(0,s)])[0,1] for s in range(-3,4)])-3),'label':'measured'}
# ---- plan, on screen: left piece on push2. Its inner (right-hand) edge is read from the rendered pixels on EVERY frame in which any of it is visible.
x0,y0,x1,y1=R.gap_rect(C['P_WIDE'],'left'); rows=slice(int(y0)+4,int(y1)-4); d=[];t=[];ns=[]
for l in plan:
    g=(fr(l['n'])[rows,:300]); gm=(g[...,1]>g[...,0]+15).any(0); cols=np.where(gm)[0]
    if len(cols)==0: continue
    d.append(float(cols.max())); t.append(l['push2_travel']); ns.append(l['n'])
d=np.array(d); t=np.array(t); kk=np.polyfit(t,d,1); dd=np.diff(d)
P['plan_left_piece_on_push2']={'frames_measured_any_part_visible':len(d),'of_plan_frames':len(plan),'first':ns[0],'last':ns[-1],'r':float(np.corrcoef(d,t)[0,1]),'fitted_constant':float(-kk[0]),'constant_used':C['C_PLAN'],
  'max_abs_residual_px':float(np.abs(d-np.polyval(kk,t)).max()),'max_inward_step_px':float(max(dd.max(),0)) if len(dd) else 0.0,
  'stream_max_backward_step_src_px_in_range':float(max(0,-min(np.diff([l['push2_travel'] for l in plan])))),
  'visible_frames_contiguous_no_re_entry':bool(ns==list(range(ns[0],ns[-1]+1))),'label':'measured (pixels of the rendered frames, 1 px quantisation)'}
# ---- plan, records only: push1 (pinned) on the right piece and push2 on the left, both rasterised with ring.py; never shown in this cell (c3 shows push1 in its own plan shot)
S1=json.load(open(pin)); F1s={f['src_frame']:f for f in S1['frames']}; S2=json.load(open(os.path.join(CELL,'streams','push2.json'))); F2={f['src_frame']:f for f in S2['frames']}
rr=[];rt=[];lc=[];rc=[]
for n in range(58):
    t1=F1s[56+n]['travel_src_px']; t2=F2[183+n]['travel_src_px']
    m=R.pieces(C['P_WIDE'],dx_left=-C['C_PLAN']*t2,dx_right=C['C_PLAN']*t1)
    cr=np.where((m['right']>0.5).any(0))[0]; cl=np.where((m['left']>0.5).any(0))[0]
    if len(cr): rr.append(float(cr.min())); rt.append(t1); rc.append(float(cr.mean()))
    if len(cl): lc.append(float(cl.mean()))
rr=np.array(rr); rt=np.array(rt); k1=np.polyfit(rt,rr,1)
P['plan_both_streams_records_only']={'right_on_push1_pinned':{'frames_any_part_visible':len(rr),'r':float(np.corrcoef(rr,rt)[0,1]),'fitted_constant':float(k1[0]),'max_abs_residual_px':float(np.abs(rr-np.polyval(k1,rt)).max()),
   'max_backward_step_px':float(max(0,-np.diff(rr).min())),'stream_max_backward_step_src_px':float(max(0,-min(np.diff([F1s[56+n]['travel_src_px'] for n in range(58)]))))},
   'ids':{'left_always_left_of_480':bool(max(lc)<480),'right_always_right_of_480':bool(min(rc)>480)},'shown_on_screen':False,'label':'measured (masks from build/ring.py)'}
# what went wrong in r0: compare the stream r0 was rendered from, if its log survives -> not available; state the pinned stream's own backward steps
st=[F1s[f]['travel_src_px'] for f in range(56,114)]; P['r0_backward_steps']={'pinned_push1_frames_with_backward_travel':[56+i+1 for i,v in enumerate(np.diff(st)) if v<-0.05],'max_backward_src_px':float(max(0,-np.diff(st).min())),
  'note':'r0 rendered the right piece from an earlier push1.json that c3 then rewrote. The backward jerks at r0 cell frames 124,129,134,139 came from that older stream (its interpolated telecine frames), not from frame-edge clipping as r0 proof.md said. r1 does not show push1 at all; the pinned copy is hashed above.','label':'measured for the pinned stream; the cause in r0 is inferred, the older file was overwritten'}
GREEN=np.array(W.GREEN,np.float32); PP=np.array(W.PAPER,np.float32); ax=GREEN-PP; bad=0
for l in plan+ringf:
    f=fr(l['n']).astype(np.float32); v=f-PP; tt=(v@ax)/(ax@ax); r=np.linalg.norm(v-tt[...,None]*ax,axis=2); bad=max(bad,int(((r>22)|(tt<-0.12)|(tt>1.2)).sum()))
P['plan_no_body_pixels']={'frames':len(plan)+len(ringf),'max_pixels_off_the_paper_green_line':bad,'label':'measured'}
P['plan_right_gap_open_throughout']={'max_nonpaper_px_in_right_gap':max(l['right_gap_nonpaper_px'] for l in plan),'right_piece_px_max':max(l['right_px'] for l in plan),'label':'measured'}
# ---- wall contact: hand on the leaf edge
push=[l for l in wall if 174<=l['src_frame']<=252 and 'hand_to_leaf_edge_px' in l]; v=np.array([l['hand_to_leaf_edge_px'] for l in push])
P['wall_contact_hand_to_leaf_edge']={'definition':'hand = leading 45 screen px of his matte in source rows 100-146; distance to the drawn leaf edge at x=lead (0 = the edge passes under the hand)',
  'frames_f174_252':len(push),'within_6px':int((v<=6).sum()),'median_px':float(np.median(v)),'max_px':float(v.max()),'frames_over_6px':[(l['src_frame'],round(l['hand_to_leaf_edge_px'],1)) for l in push if l['hand_to_leaf_edge_px']>6],
  'before_f174':'he is not holding it: he stands, looks and reaches (f150-173); not counted',
  'trailing_edge_to_body_px_median':float(np.median([l['body_to_trailing_edge_px'] for l in push])),'label':'measured'}
# ---- second opening
ex=[l for l in wall if 'opening_boy_px' in l]; tmax=max(x['travel_src_px'] for x in wall); half=[l for l in wall if l['travel_src_px']>=0.5*tmax]
P['second_opening']={'first_film_frame_with_opening':ex[0]['n'],
   'wall_shot_boy_in_frame':{'frames':len(ex),'max_nonpaper_px_in_opening_away_from_boy':max(l['opening_nonpaper_px_off_boy'] for l in ex),'boy_px_in_front_of_opening_max':max(l['opening_boy_px'] for l in ex),
       'boy_fraction_of_opening_last_frame':ex[-1]['opening_boy_px']/ex[-1]['opening_px'],'frames_at_least_half_open':len(half),'seconds_at_least_half_open':len(half)/24.0,'seconds_opening_present':len(ex)/24.0},
   'empty_hold_wall_level':{'frames':len(hold),'seconds':len(hold)/24.0,'first':hold[0]['n'],'max_nonpaper_px_in_opening':max(l['opening_nonpaper_px'] for l in hold),'opening_px':hold[0]['opening_px'],
       'identical_frames':len(set(hashlib.md5(fr(l['n']).tobytes()).hexdigest() for l in hold))==1},
   'final_opening_width_px_wall_shot':C['JX']-wall[-1]['edge_x'],
   'plan_left_gap_nonpaper_px_by_frame':[l['left_gap_nonpaper_px'] for l in plan],
   'plan_left_gap_clear_from_film_frame':next(l['n'] for l in plan if l['left_gap_nonpaper_px']==0),
   'plan_and_end_after_clear_max_nonpaper':max(l['left_gap_nonpaper_px'] for l in plan+ringf if l['n']>=next(q['n'] for q in plan if q['left_gap_nonpaper_px']==0)),
   'tight_shot':'the left (second) gap is out of frame in the tight shot at the right gap','label':'measured'}
# ---- S243 crossing
ov=[l['gap_overlap_px'] for l in walk]; on=[i for i,v_ in enumerate(ov) if v_>0]
P['crossing']={'frames_with_man_matte_in_gap_rect':len(on),'first':walk[on[0]]['n'],'last':walk[on[-1]]['n'],'frames_after_with_overlap':int(sum(1 for v_ in ov[on[-1]+1:] if v_>0)),'frames_after':len(ov)-on[-1]-1,
   'cutout_px_in_frame_last_frame':walk[-1]['walker_px_in_frame'],'man_on_green_px_max':max(l['walker_on_green_px'] for l in walk),'shadow_on_green_px_max':max(l['shadow_on_green_px'] for l in walk),
   'man_length_px_max':max(l['walker_len_px'] for l in walk),'distinct_walker_frames':len(set(hashlib.md5(open(os.path.join(CELL,'layers','walker','w%02d.png'%i),'rb').read()).hexdigest() for i in range(24))),
   'loop':'24 source frames (0-23), repeated %.2f times'%(len(walk)/24.0),'table_speed_over_measured_walk_speed':C['walker_table_speed_px_per_frame']/C['walker_measured_speed_px_per_frame'],'label':'measured'}
# loop seam: mean abs difference of consecutive registered cut-outs, seam (23->0) against the ordinary steps
def regd(i):
    w=cv2.imread(os.path.join(CELL,'layers','walker','w%02d.png'%i),-1); A=json.load(open(os.path.join(CELL,'layers','walker','anchors.json')))['frames'][i]['anchor_xy']
    M=np.array([[1,0,220-A[0]],[0,1,150-A[1]]],np.float32); return cv2.warpAffine(w,M,(520,300)).astype(np.float32)
ds=[float(np.abs(regd(i)-regd(i+1)).mean()) for i in range(23)]; seam=float(np.abs(regd(23)-regd(0)).mean())
P['walker_loop_seam']={'mean_abs_diff_ordinary_steps_median':float(np.median(ds)),'max':float(max(ds)),'seam_23_to_0':seam,'label':'measured'}
P['end_frame']={'ring_frames':len(ringf),'identical':len(set(hashlib.md5(fr(l['n']).tobytes()).hexdigest() for l in ringf))==1,'label':'measured'}
json.dump(P,open(os.path.join(CELL,'records','proofs.json'),'w'),indent=1)
q=json.loads(json.dumps(P)); q['second_opening'].pop('plan_left_gap_nonpaper_px_by_frame')
print(json.dumps(q,indent=1))
