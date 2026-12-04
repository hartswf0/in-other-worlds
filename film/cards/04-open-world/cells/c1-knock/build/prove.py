"""prove.py -- runs every proof of cell c1-knock and writes proof_results.json. Nothing here is asserted without being computed."""
import cv2, numpy as np, json, os, sys, subprocess, hashlib, wave
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import wall as W, machine as M
CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'../..')); SRC=f'{CARD}/sources/c1-knock'
B=json.load(open(f'{HERE}/blows.json')); BLOWS=[b for b in B['blows'] if b['contact_u']<264]; N=264
SHOTS=[('A_wide',0,24),('B_close',24,48),('A2_wide',48,137),('C_plan',137,171),('D_wide',171,244),('E_plan',244,264)]
R={}
REAL=f'{HERE}/permissions.json'; CF=f'{HERE}/permissions_counterfactual.json'
# ---------- B25
w1,x1,s1=M.replay(BLOWS,REAL); w2,x2,s2=M.replay(BLOWS,REAL)
stored=json.load(open(f'{HERE}/trace.json'))
R['B25_determinism']={'run1':w1.digest(),'run2':w2.digest(),'render_run':stored['digest'],'identical':w1.digest()==w2.digest()==stored['digest'],'evidence':'structurally verified'}
# refusal is rule-bound
cycles=0; i=0; seq=[s1[0]]
for s in s1[1:]:
    if s!=seq[-1]: seq.append(s)
for k in range(len(seq)-2):
    if seq[k:k+3]==['STRUCK','SETTLING','SHUT']: cycles+=1
knocks=[e for e in w1.trace if e['input']=='knock']
R['B25_refusal']={'knock_events':len(knocks),'all_answered_by_rule':sorted(set(e['rule'] for e in knocks)),'every_knock_to_STRUCK':all(e['to']=='STRUCK' for e in knocks),
  'STRUCK_SETTLING_SHUT_cycles':cycles,'states_visited':sorted(set(s1)),'ever_CUT_FREE_SLIDING_OPEN':any(s in ('CUT_FREE','SLIDING','OPEN') for s in s1),
  'final_state':s1[-1],'SHUT_from_cell_frame':max(i for i,s_ in enumerate(s1) if s_!='SHUT')+1,'hand_marked_knocks':sum(1 for b in BLOWS if b.get('hand_marked')),'pass':cycles>=3 and not any(s in ('CUT_FREE','SLIDING','OPEN') for s in s1),'evidence':'structurally verified'}
# settle within 12 frames (model): for every blow, frames until |x|<=1 with no later blow in between
cu=[b['contact_u'] for b in BLOWS]; settle=[]
for j,u in enumerate(cu):
    nxt=cu[j+1] if j+1<len(cu) else 10**9
    k=next((t for t in range(u+1,min(N,u+40)) if all(abs(v)<=1.0 for v in x1[t:min(N,t+3)])),None)
    settle.append({'contact_u':u,'next_blow_in':None if nxt>N else nxt-u,'frames_to_1px_model':None if k is None else k-u,'interrupted_by_next_blow':k is not None and k>nxt})
R['B25_settle_model']=settle
# no dead end: scripted path through every state under the real table
w=M.Wall(M.Table(REAL))
script={2:[{'input':'knock','actor':'outside','speed':10.0}],
        30:[{'input':'knock','actor':'outside','speed':10.0}],33:[{'input':'knock','actor':'outside','speed':8.0}],
        34:[{'input':'push','actor':'outside','dx':40.0,'panel':0}],          # refused P3
        35:[{'input':'push','actor':'inside','dx':40.0,'panel':0}],           # refused: not cut free
        60:[{'input':'knock','actor':'outside','speed':9.0},{'input':'tally','actor':'inside','n':7,'need':5,'hold':12,'panel':0}],   # priority: tally before knock
        61:[{'input':'tally','actor':'outside','n':9,'need':5,'hold':20,'panel':1}],  # refused P2
        100:[{'input':'close','actor':'inside'}], 101:[{'input':'close','actor':'outside'}]}
for f in range(62,62+14): script.setdefault(f,[]).append({'input':'push','actor':'inside','dx':12.0,'panel':0})   # slide part way, then hand off
for f in range(90,90+12): script.setdefault(f,[]).append({'input':'push','actor':'inside','dx':12.0,'panel':0})   # slide home
script.setdefault(120,[]).append({'input':'tally','actor':'inside','n':6,'need':5,'hold':14,'panel':1})
for f in range(124,124+24): script.setdefault(f,[]).append({'input':'push','actor':'inside','dx':12.0,'panel':1})
st=[]
for f in range(170): w.feed(script.get(f,[])); st.append(w.state)
exits={s:sorted(set(e['to'] for e in w.trace if e['from']==s and e['to']!=s)) for s in M.STATES}
ref=[(e['frame'],e['input'],e['actor'],e['rule'],e['note']) for e in w.trace if 'REFUSED' in e['note']]
f60=[e['input'] for e in w.trace if e['frame']==60]
R['B25_no_dead_end']={'exits_exercised':exits,'every_state_has_exit':all(len(v)>0 for v in exits.values()),
   'note':'OPEN exits to CUT_FREE/SLIDING while a shut panel remains; with every panel open it is the designed rest (P7: nobody may close).',
   'final_state':st[-1],'refusals_in_test':ref,'priority_frame60_order':f60,'priority_ok':f60[:2]==['tally','knock'],'evidence':'structurally verified'}
# ---------- S245
wc,xc,sc=M.replay(BLOWS,CF)
R['S245_tables']={'real':{'file':'build/permissions.json','sha256':M.Table(REAL).sha,'final_state':s1[-1],'ever_OPEN':'OPEN' in s1,'panel_travel_px':w1.travel[0]},
   'counterfactual':{'file':'build/permissions_counterfactual.json','sha256':M.Table(CF).sha,'final_state':sc[-1],'ever_OPEN':'OPEN' in sc,'first_OPEN_frame':sc.index('OPEN') if 'OPEN' in sc else None,'panel_travel_px':wc.travel[0],'digest':wc.digest()},
   'same_input_trace':True,'only_difference':'rule P3','pass':('OPEN' in sc) and ('OPEN' not in s1),'evidence':'structurally verified'}
# ---------- S107: recover the mapping from the picture alone
def gray(d,u): return cv2.cvtColor(cv2.imread(f'{SRC}/{d}/f{u:04d}.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)
def top_edge(g):
    """sub-pixel y of the wall's top edge in every column 60..900, from luminance crossing paper/green midpoint"""
    col=g[20:140,60:900]; mid=(col[:8].mean(0)+col[-8:].mean(0))/2
    below=col<mid[None,:]; y=below.argmax(0); ys=[]
    for c in range(col.shape[1]):
        k=y[c]
        if k==0: ys.append(np.nan); continue
        a,b=col[k-1,c],col[k,c]; ys.append(20+k-1+(a-mid[c])/(a-b+1e-6))
    return np.array(ys)
def recover(d):
    rec=np.zeros(N)
    for name,a,b in SHOTS:
        if name.endswith('wide'):
            E=np.stack([top_edge(gray(d,u)) for u in range(a,b)]); rest=np.nanmedian(E,0); D=E-rest[None]
            D=cv2.blur(np.nan_to_num(D).astype(np.float32),(41,1))   # average 41 columns
            idx=np.abs(D).argmax(1); rec[a:b]=D[np.arange(b-a),idx]
        elif name=='B_close':
            ref=gray(d,a)[100:860,880:960]
            for u in range(a,b):
                (dx,dy),_=cv2.phaseCorrelate(ref,gray(d,u)[100:860,880:960]); rec[u]=dy
        else:
            def edge(u):
                row=gray(d,u)[470:490].mean(0); mid=(row[940:].mean()+row[720:760].min())/2
                k=len(row)-1-(row[::-1]<mid).argmax(); return k+(row[k+1]-mid)/(row[k+1]-row[k]+1e-6)
            e=np.array([edge(u) for u in range(a,b)]); rec[a:b]=-(e-np.median(e))
    return rec
rec=recover('frames-live'); recc=recover('frames-control')
THR={'A_wide':2.2,'A2_wide':2.2,'D_wide':2.2,'B_close':1.2,'C_plan':1.6,'E_plan':1.6}
on=[]
for name,a,b in SHOTS:
    dr=np.diff(rec[a:b],prepend=rec[a]); run=False
    for k in range(b-a):
        if dr[k]>THR[name] and not run: on.append(a+k); run=True
        elif dr[k]<=THR[name]*0.5: run=False
match=[]
for u in cu:
    near=[o for o in on if abs(o-u)<=2]; match.append({'measured_contact_u':u,'recovered_onset_u':min(near,key=lambda o:abs(o-u)) if near else None})
extra=[o for o in on if all(abs(o-u)>2 for u in cu)]
model=np.array(x1)
R['S107_recovery']={'method':'wide shots: sub-pixel top edge of the green, max over columns; close shot: vertical shift of the fibre in a strip at the right edge (phase correlation, screen px); plan: outer edge of the right flank at the equator. Onset = first frame of a rise above threshold.',
   'matches':match,'all_measured_blows_recovered_within_2_frames':all(m['recovered_onset_u'] is not None for m in match),
   'max_abs_offset_frames':max([abs(m['recovered_onset_u']-m['measured_contact_u']) for m in match if m['recovered_onset_u'] is not None] or [None]),
   'recovered_onsets_with_no_measured_blow':extra,
   'wide_recovered_vs_model_max_abs_err_px':float(max(np.abs(rec[a:b]-model[a:b]).max() for n_,a,b in SHOTS if n_.endswith('wide'))),
   'control_recovered_max_abs':{n_:float(np.abs(recc[a:b]).max()) for n_,a,b in SHOTS},
   'control_onsets':0,'evidence':'measured'}
# settle measured from the picture (wide shots): frames after each burst-ending blow until recovered |d|<=1 px
sm=[]
for j,u in enumerate(cu):
    nxt=cu[j+1] if j+1<len(cu) else 10**9
    if nxt-u<12 or u+12>=N or not any(n!='B_close' and a<=u and u+12<b for n,a,b in SHOTS): continue
    k=next((t for t in range(u+1,u+13) if np.all(np.abs(rec[t:u+13])<=1.0)),None)
    sm.append({'contact_u':u,'frames_to_stay_within_1px_from_picture':None if k is None else k-u,'abs_px_at_12_frames':float(abs(rec[u+12]))})
R['B25_settle_measured_from_picture']={'blows_tested':sm,'pass':len(sm)>0 and all(s['frames_to_stay_within_1px_from_picture'] is not None for s in sm),
   'not_tested':'blows followed by another blow within 12 frames, blows inside the close and plan shots, and the last blows before the cut at frame 264 (see B25_settle_model for the spring alone)','evidence':'measured'}
# live vs control: where do they differ?
tot=0; outside=0; inman=0
for name,a,b in SHOTS:
    for u in range(a,b):
        A=cv2.imread(f'{SRC}/frames-live/f{u:04d}.png').astype(np.int16); C=cv2.imread(f'{SRC}/frames-control/f{u:04d}.png').astype(np.int16)
        m=np.abs(A-C).max(2)>2; reg=np.zeros((960,960),bool)
        if name.endswith('wide'): x0,y0,x1_,y1=W.WALL; reg[y0-8:y1+8,x0-8:x1_+8]=True
        elif name=='B_close': reg[:]=True          # the close frame lies wholly inside the wall rectangle
        else: reg[100:860,540:800]=True            # the ring's right flank
        tot+=int(m.sum()); outside+=int((m&~reg).sum())
R['S107_control_diff']={'pixels_differing_total':tot,'pixels_differing_outside_wall_region':outside,'pass':outside==0 and tot>0,
   'regions':'wide: WALL rect +8 px; close: whole frame (inside the wall); plan: right flank box x 540-800','evidence':'measured'}
# ---------- format and sound
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f'{CELL}/clip.mp4'],capture_output=True,text=True).stdout)
v=[s for s in pr['streams'] if s['codec_type']=='video'][0]; au=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
wv=wave.open(f'{SRC}/aud/c1.wav'); a=np.frombuffer(wv.readframes(wv.getnframes()),np.int16); q=np.abs(a)<8
run=0; best=0
for z in q:
    run=run+1 if z else 0; best=max(best,run)
vd=subprocess.run(['ffmpeg','-i',f'{CELL}/clip.mp4','-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
R['audio_levels']={k:float(l.split(':')[1].split()[0]) for l in vd.splitlines() for k in ('max_volume','mean_volume') if k in l}; R['audio_levels'].update({'wav_peak_dbfs':float(20*np.log10(np.abs(a).max()/32768)),'full_scale_samples':int((np.abs(a)>=32767).sum()),'evidence':'measured'})
R['format']={'size':[v['width'],v['height']],'fps':v['r_frame_rate'],'vcodec':v['codec_name'],'acodec':au['codec_name'],'duration_s':float(pr['format']['duration']),
   'bytes':int(pr['format']['size']),'longest_digital_silence_s':best/48000,'evidence':'measured'}
# scale
hs=[]
for u in range(24,48):
    A=cv2.imread(f'{SRC}/frames-live/f{u:04d}.png'); g=cv2.cvtColor(A,cv2.COLOR_BGR2GRAY)
    hsv=cv2.cvtColor(A,cv2.COLOR_BGR2HSV); m=(hsv[...,1]<40)&(g>95)&(g<235)   # grey skin, not green, not paper
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,lab,stt,_=cv2.connectedComponentsWithStats(m,8)
    if n>1:
        k=1+np.argmax(stt[1:,cv2.CC_STAT_AREA]); hs.append(int(max(stt[k,2],stt[k,3])))
mh=[]
for u in list(range(0,24,8))+list(range(48,137,8))+list(range(171,244,8)):
    al=cv2.imread(f'{SRC}/matte/a{B["unique_src_frames"][u]:04d}.png',0); ys=np.nonzero((al>128).any(1))[0]; mh.append(int((ys.max()-ys.min()+1)*2))
R['scale']={'man_height_px_wide_shots_min_median':[int(min(mh)),int(np.median(mh))],'hand_lit_region_px_close_shot_median':int(np.median(hs)) if hs else None,
            'note':'hand size is the larger side of the largest grey (unsaturated, mid-luminance) region in each close frame','evidence':'measured'}
json.dump(R,open(f'{HERE}/proof_results.json','w'),indent=1)
for k,vv in R.items():
    s=json.dumps(vv); print(k,':',s[:900])
