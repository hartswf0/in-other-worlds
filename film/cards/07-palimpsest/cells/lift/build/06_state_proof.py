# S184 strata register + validator, S126 feature table, ledger, strips
import cv2,numpy as np,json,os,hashlib
from common import *
M=json.load(open(os.path.join(CELL,'build','measured.json'))); TL=json.load(open(os.path.join(CELL,'build','timeline.json'))); SND=json.load(open(os.path.join(CELL,'build','sound.json')))
T=TL['frames']; foot=M['foot']; S=TL['card_scale_factor']
OX,OY=960+599,960+547   # ring 1 centre goes to the card's ring-B centre in the central 960 window of the 2880 sheet
def sheet(c): c=np.array(c,np.float32); return np.stack([(c[:,0]-foot['cx'])*S+OX,(c[:,1]-foot['cy'])*S+OY],1).round(1).tolist()
def h(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
first=lambda cond: next(x['frame'] for x in T if cond(x))
f_cup_down=first(lambda x:x['src_frame']>=44); f_ring=first(lambda x:x['ring1'])
ctx=[
 dict(id='C0_sheet',type='surface',what='bare paper sheet (249,241,230), handmade in code',first_screen_frame=0,evidence='structurally verified'),
 dict(id='C1_wheel_contour',type='interface/line',what='contour of the wheel-head matte (GrabCut on the median of bare-wheel source frames 272-290), drawn as a black line, paper inside',source_frames=[272,290],first_screen_frame=0,contour_sheet=sheet(M['wheel_contour_src']),matte_hash=h(os.path.join(SRC,'wheel_matte.png')),evidence='measured'),
 dict(id='C2_cup1_at_rest',type='deposit',what='cup 1 standing on the wheel; cut-out, foot matte from the median of resting source frames 44-244',source_frames=[44,244],first_screen_frame=f_cup_down,last_screen_frame=f_ring-1,foot_centre_sheet=[OX,OY],foot_half_width_sheet=round(foot['half_width']*S,1),matte_hash=h(os.path.join(SRC,'foot_matte.png')),evidence='measured'),
 dict(id='C3_ring1',type='interface/line',what='trace of cup 1: an axis-aligned ellipse least-squares fitted to the measured lower arc of the cup-1 foot matte; its upper half is the inferred continuation',ellipse_src=M['ring1_ellipse'],first_screen_frame=f_ring,contour_sheet=sheet(M['ring1_src']),lower_arc='measured',upper_arc='inferred',evidence='measured (lower arc) / inferred (upper arc)'),
]
rel=[
 dict(id='R1',later='C1_wheel_contour',earlier='C0_sheet',relation='over',status='observed',basis='line pixels replace paper pixels from screen frame 0'),
 dict(id='R2',later='C2_cup1_at_rest',earlier='C0_sheet',relation='over',status='observed',basis=f'cup cut-out covers paper from screen frame {f_cup_down} (source 44 on)'),
 dict(id='R3',later='C3_ring1',earlier='C2_cup1_at_rest',relation='derived_from/after',status='inferred',constructed=True,basis=f'CONSTRUCTED by the maker, not seen in the 1926 print: ring 1 is computed from the cup-1 foot matte and first drawn at screen frame {f_ring}, when the cup is in her grip (source frame {TL["ring_from_src_frame"]}); from then it is drawn only where no cut-out covers it. That the cup left a mark is the film\'s claim, so the relation is tagged inferred.'),
 dict(id='R4',later='C2_cup1_at_rest',earlier='C1_wheel_contour',relation='after',status='inferred',basis='in the 1926 scene the wheel is there before the cup; on the sheet the line is drawn over the cup (stage contract: lines last), so no over/under is asserted between them'),
 dict(id='R5',later='C3_ring1',earlier='C1_wheel_contour',relation='after',status='inferred',basis='ring 1 lies inside the wheel contour and is laid down later in screen time; the two lines do not cross in this cell, so their stacking is not observable'),
]
parents={c['id']:sorted(r['earlier'] for r in rel if r['later']==c['id'] and r['relation'].startswith('derived_from')) for c in ctx}   # derived from the relations, not written by hand
strata=dict(schema='strata/1',opened_by='cell lift',sheet=dict(size=[2880,2880],card_window=[960,960,1920,1920],
  source_to_sheet=dict(scale=S,source_origin=[foot['cx'],foot['cy']],sheet_origin=[OX,OY],note='one similarity; chosen so the cup-1 foot half-width (8.5 source px) equals ring-B radius 248 sheet px. At this scale the wheel contour runs outside the 2880 sheet: see amendment.')),
  contexts=ctx,relations=rel,parents=parents,open_question='Which relationships are directly observed versus inferred? Answer per relation in "status". The far (upper) half of ring 1 is inferred by symmetry, not seen.',
  alternatives=['linearisation A: C0 < C1 < C2 < C3','linearisation B: C0 < C2 < C1 < C3 is NOT excluded by observed relations alone (R4 is inferred)'])
os.makedirs(os.path.join(CELL,'state'),exist_ok=True); json.dump(strata,open(os.path.join(CELL,'state','strata.json'),'w'),indent=1)
# ---- validator
def validate(s):
    ids={c['id'] for c in s['contexts']}; errs=[]
    for r in s['relations']:
        if r['status'] not in('observed','inferred'): errs.append('untagged '+r['id'])
        if r['later'] not in ids or r['earlier'] not in ids: errs.append('dangling '+r['id'])
    g={i:[] for i in ids}
    for r in s['relations']: g[r['earlier']].append(r['later'])
    state={}
    def dfs(n):
        state[n]=1
        for m in g[n]:
            if state.get(m)==1: return True
            if m not in state and dfs(m): return True
        state[n]=2; return False
    if any(dfs(n) for n in ids if n not in state): errs.append('cycle')
    if s['parents'].get('C3_ring1')!=['C2_cup1_at_rest']: errs.append('ring1 parent')
    return errs
errs=validate(strata)
bad=json.loads(json.dumps(strata)); bad['relations'].append(dict(id='X',later='C0_sheet',earlier='C3_ring1',relation='over',status='observed'))
ctrl=validate(bad)
# ---- S126 feature table per cut-out
used=sorted({x['src_frame'] for x in T if x['figure']})
def lab(k): return cv2.imread(os.path.join(SRC,'seg',f'{k:04d}.png'),0)
sp_w=[];sp_c=[]
for k,v in M['single_frame_specks'].items():
    k=int(k)
    if k in used:
        L=lab(k)
        for x,y,a in v:
            if L[y,x]==1: sp_w.append([k,x,y,a])
            if L[y,x]==2: sp_c.append([k,x,y,a])
gw=M['gate_weave']; wv={int(k):v for k,v in gw['per_frame_dx_dy_response'].items() if v[2]>0.5}
W=np.array([v[:2] for v in wv.values()])
expo={k:round(float(gray(k)[20:60,20:150].mean()),1) for k in (14,30,44,78,150,220,244,268)}
s126=dict(features=[
 dict(cutout='woman (all poses)',feature='exposure drift of the print (fade-up at the head of the shot)',type='historical, photochemical/optical',source_frames=list(expo.keys()),measured=expo,unit='mean grey of backdrop patch x20-150,y20-60',kept='yes: greys of the cut-out are the source greys, no normalisation'),
 dict(cutout='woman, cup',feature='vignette (corner fall-off of the 1926 print)',type='historical, optical',source_frames=list(M['vignette'].keys()),measured=M['vignette'],kept='yes inside the mattes; the vignetted backdrop itself is cut away, so on screen it survives only as the grey gradient across the figure'),
 dict(cutout='woman, cup',feature='gate weave (frame-to-frame registration jitter)',type='historical, mechanical (or transfer): cannot be told apart here',source_frames=[min(wv),max(wv)],measured=dict(n=len(wv),std_px=W.std(0).round(3).tolist(),min_px=W.min(0).round(3).tolist(),max_px=W.max(0).round(3).tolist(),method='phase correlation of the static tray region against source frame 150, responses > 0.5 only'),kept='yes: cut-outs are placed at raw frame coordinates, not stabilised; contour lines are fixed on the sheet, so the weave shows as the cut-out moving against the line'),
 dict(cutout='woman',feature='single-frame specks (dirt/sparkle)',type='historical or transfer artefact: unknown which',source_frames=sorted({s[0] for s in sp_w}),measured=dict(count=len(sp_w),items_k_x_y_area=sp_w[:40]),kept='yes, untouched'),
 dict(cutout='cup',feature='single-frame specks',type='as above',source_frames=sorted({s[0] for s in sp_c}),measured=dict(count=len(sp_c)),kept='yes, untouched'),
 dict(cutout='all',feature='frame doubling of the 59.94 fps transfer (every film frame appears twice)',type='transfer feature, not 1926',source_frames=[0,489],measured='229 of 489 successive-frame differences exceed 0.5 grey levels',kept='only even frames used'),
 dict(cutout='all',feature='codec softness / 320x240 resolution',type='transfer feature',measured='unknown how much of the softness is the print',kept='yes; Lanczos enlargement only, no sharpening'),
],sheet_diff=dict(frames=len(T),non_paper_px_outside_mattes_and_lines=TL['total_non_paper_px_on_bare_sheet'],checked_px=int(sum(x['sheet_free_px'] for x in T))),introduced_defects=0,
 not_done='edge lettering and sprocket holes are not in the 320x240 transfer and are not shown; no grain, scratch or flicker is synthesised')
# ---- B52 mechanics
mech={}
for x in T: mech.setdefault(x['mechanic'],[]).append(x['frame'])
def runs(fr):
    if not fr: return []
    out=[];a=fr[0];p=fr[0]
    for f in fr[1:]:
        if f!=p+1: out.append([a,p]);a=f
        p=f
    out.append([a,p]);return out
holds=[]; 
i=0
while i<len(T):
    j=i
    while j+1<len(T) and T[j+1]['src_frame']==T[i]['src_frame'] and T[j+1]['slide_dx_src_px']==T[i]['slide_dx_src_px'] and T[j+1]['shot']==T[i]['shot']: j+=1
    if j-i+1>=3: holds.append([i,j,T[i]['src_frame']])
    i=j+1
ringvis=[[x['frame'],x['src_frame'],x['ring1_visible_fraction']] for x in T if x['shot']==4]
b52=dict(ring1_visible_fraction_shot4=ringvis,substitute_first_frames=mech.get('substitute',[]),slide_frames=runs(sorted(mech.get('slide',[])+mech.get('slide-hold',[]))),holds_3_or_more_frames=holds,
  distinct_poses_by_shot=TL['distinct_poses_by_shot'])
json.dump(dict(strata_validation=dict(errors=errs,control_with_injected_cycle=ctrl),s126=s126,b52=b52),open(os.path.join(CELL,'build','proof_numbers.json'),'w'),indent=1)
print('strata errors',errs,'control',ctrl); print(json.dumps(b52)[:900]); print('specks woman',len(sp_w),'cup',len(sp_c),'weave',W.std(0),W.min(0),W.max(0),'expo',expo)
# ---- strips (silent, textless)
FR=os.path.join(SRC,'frames-lift')
def strip(fs,out,w=240):
    cv2.imwrite(out,np.hstack([cv2.resize(cv2.imread(os.path.join(FR,f'{f:04d}.png')),(w,w),interpolation=cv2.INTER_AREA) for f in fs]),[cv2.IMWRITE_JPEG_QUALITY,85])
strip([8,22,28,40,60,84,96,120,150,160,166],os.path.join(CELL,'cause-strip.jpg'))
cv2.imwrite(os.path.join(CELL,'shot4-strip.jpg'),np.vstack([np.hstack([cv2.resize(cv2.imread(os.path.join(FR,f'{f:04d}.png')),(240,240),interpolation=cv2.INTER_AREA) for f in row]) for row in ([168,174,177,180,183,186,189,192],[195,198,201,204,207,210,236,263])]),[cv2.IMWRITE_JPEG_QUALITY,85])
fs=list(range(0,264,6)); cv2.imwrite(os.path.join(CELL,'sheet.jpg'),np.vstack([np.hstack([cv2.resize(cv2.imread(os.path.join(FR,f'{f:04d}.png')),(240,240),interpolation=cv2.INTER_AREA) for f in fs[i:i+11]]) for i in range(0,44,11)]),[cv2.IMWRITE_JPEG_QUALITY,82])
