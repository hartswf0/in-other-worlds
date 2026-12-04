"""Proof tests for cell two-shots (B29, B31, S127, S123 + stage-contract checks). Called by build.py; writes proof.json, ledger.json."""
import os, json, hashlib, subprocess, glob
import numpy as np, cv2
from PIL import Image

def run(B,frames,starts,trace,cues,cframes,cstarts,stems,holdout):
    CELL,SRC,LAY=B.CELL,B.SRC,B.LAY; so,sg,mix=stems; P={}
    used={'man':sorted({r['man_src'] for r in trace if r.get('man_src') is not None}),
          'boy':sorted({r['boy_src'] for r in trace if r.get('boy_src') is not None})}
    used['mower']=[f for f in used['boy'] if f'mower_{f:04d}' in B.LM]
    # ---------------- B29
    def comps(name,f):
        Fp,a,_=B.layer(name,f); n,l,st,_=cv2.connectedComponentsWithStats((a>0.5).astype(np.uint8),8)
        ar=sorted(st[1:,4],reverse=True); return len(ar), int(sum(ar[1:])), int(ar[0]) if ar else 0
    def thin(name,f):
        Fp,a,_=B.layer(name,f); m=(a>0.5).astype(np.uint8); return int((m-cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))).sum())
    b29={'method':'cv2.grabCut (GC_INIT_WITH_MASK) seeded by a zone box plus sure-fg/sure-bg scribbles derived from thresholds and a clean background plate; no SAM model installed (B30 not enacted)',
         'distinct_mattes_used':{k:len({B.LM[f"{k}_{f:04d}"]["sha1"] for f in v}) for k,v in used.items()},
         'mattes_exported':{k:len(glob.glob(f'{LAY}/{k}/*.png')) for k in('man','boy','mower')},
         'failure_masks_exported':len(glob.glob(f'{LAY}/failure-masks/*.png')),
         'components_per_matte':{},'thin_structure_px':{}}
    for k,v in used.items():
        c=[comps(k,f) for f in v]
        b29['components_per_matte'][k]={'max_components':max(x[0] for x in c),'mattes_with_detached_pieces':sum(1 for x in c if x[0]>1),
            'max_detached_px_source':max(x[1] for x in c),'note':'detached pieces are within 4 px of the main body (islands farther away are removed and logged in failure-masks/stats.json)'}
        t=[thin(k,f) for f in v]; b29['thin_structure_px'][k]={'min':min(t),'median':int(np.median(t)),'note':'pixels removed by a 5x5 opening = legs, handle, hands, brim (source px)'}
    st=json.load(open(f'{LAY}/failure-masks/stats.json'))
    b29['mower_missing_in_boy_frames']=[f for f in used['boy'] if f not in used['mower']]
    mar={f:int((B.layer('mower',f)[1]>0.5).sum()) for f in used['mower']}
    b29['mower_area_source_px']={'min':min(mar.values()),'median':int(np.median(list(mar.values()))),'max':max(mar.values()),'poses_below_1500':[f for f,v in mar.items() if v<1500]}
    b29['mower_poses_printed_from_own_frame']=[f for f in used['mower'] if B.LM[f'mower_{f:04d}'].get('pixels_from_src_frame',f)==f]
    b29['mower_poses_tracked_from_a_neighbour_frame']={f:B.LM[f'mower_{f:04d}']['how'] for f in used['mower'] if B.LM[f'mower_{f:04d}'].get('pixels_from_src_frame',f)!=f}
    b29['boy_lawn_shadow_px_removed_per_frame']={s_['frame']:s_['removed_shadow_or_island_px'] for s_ in st if s_['layer']!='man' and s_['frame'] in used['boy']}
    b29['man_frames_fused_with_ridge_shadow_and_cut_by_rule']=[s['frame'] for s in st if s.get('fused_with_ridge_shadow') and s['frame'] in used['man']]
    b29['removed_island_px_total']=int(sum(s.get('removed_island_px',s.get('removed_shadow_or_island_px',0)) for s in st))
    b29['evidence']={'counts':'measured','no background islands at playback size / legs, handle, hands retained':'perceptually judged from layers/edge_sheet_2x_*.jpg (every matte used, on its own backing) and sheet.jpg (see proof.md for what failed)'}
    b29['pass_count_ge_24']=all(b29['distinct_mattes_used'][k]>=24 for k in('man','boy'))
    P['B29']=b29
    # ---------------- B31
    backs={'ochre':B.COL['ochre'],'green':B.COL['green'],'paper':B.COL['paper']}
    def comp_on(name,f,scale,back):
        Fp,a,_=B.layer(name,f); w=int(a.shape[1]*scale); h=int(a.shape[0]*scale)
        Fs=cv2.resize(Fp,(w,h),interpolation=cv2.INTER_CUBIC); As=np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC),0,1); Fs=np.clip(Fs,0,255*As)
        return Fs[...,None]+(1-As[...,None])*back, Fs, As
    rows=[]; tiles=[]
    samples=[('man',f,B.SM) for f in used['man'][::4]]+[('boy',f,B.SB) for f in used['boy'][::3]]+[('mower',f,B.SB) for f in used['mower'][::4]]
    for name,f,s in samples:
        for bn,bc in backs.items():
            C,Fs,As=comp_on(name,f,s,bc); m=(As>0.05).astype(np.uint8)
            band=(m>0)&(cv2.erode(m,np.ones((3,3),np.uint8),iterations=2)==0)
            inner=cv2.erode((As>0.95).astype(np.uint8),np.ones((3,3),np.uint8),iterations=3)>0
            ring=(cv2.dilate(inner.astype(np.uint8),np.ones((3,3),np.uint8),iterations=6)>0)&inner   # all interior (small layers)
            if band.sum()<20 or inner.sum()<20: continue
            # interior reference next to each band pixel: nearest interior value
            _,lab=cv2.distanceTransformWithLabels((~inner).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
            Fst=Fs/np.maximum(As,1e-3); lut=np.zeros(lab.max()+1,np.float32); ys,xs=np.nonzero(inner); lut[lab[ys,xs]]=Fst[ys,xs]; near=lut[lab]
            Lc=C@np.array([.299,.587,.114],np.float32); Lb=float(B.lum(bc))
            lo=np.minimum(near,Lb)-25; hi=np.maximum(near,Lb)+25
            halo=((Lc<lo)|(Lc>hi))&band
            expected=As[...,None]*near[...,None]+(1-As[...,None])*bc
            d_exp=float(np.abs(C-expected)[band].mean()); mb=C[band].mean(0); mi=C[inner].mean(0)
            op=(As>=0.5).astype(np.uint8); band2=(op>0)&(cv2.erode(op,np.ones((3,3),np.uint8),iterations=2)==0)
            d_op=float(abs((Fs/np.maximum(As,1e-3))[band2].mean()-near[band2].mean()))
            rows.append({'layer':name,'src_frame':f,'backing':bn,'band_px':int(band.sum()),'opaque_edge_2px_foreground_lum_minus_adjacent_interior':round(d_op,1),'band_mean_rgb':[round(float(x),1) for x in mb],
                'dist_to_interior_mean':round(float(np.abs(mb-mi).max()),1),'dist_to_backing':round(float(np.abs(mb-bc).max()),1),
                'mean_abs_dev_from_alpha_mix_of_adjacent_interior_and_backing':round(d_exp,1),'halo_px_frac':round(float(halo.sum()/band.sum()),4)})
    # r1: edge sheets of EVERY matte used, at 2x the wide-shot playback size (man 3.12x, boy and mower 2.9x source), each on the backing it is used on
    sheets=[]
    def tile_of(f,who):
        if who=='man':
            C,_,_=comp_on('man',f,2*B.SMW,backs['ochre']); t=np.zeros((860,560,3),np.float32)+backs['ochre']; h,w=min(860,C.shape[0]),min(560,C.shape[1]); t[860-h:,:w]=C[:h,:w]; return t
        sc=2*B.SBW; bb=B.LM[f'boy_{f:04d}']['bbox']; mb_=B.LM[f'mower_{f:04d}']['bbox']; x0=min(bb[0],mb_[0]); y0=min(bb[1],mb_[1])
        t=np.zeros((760,960,3),np.float32)+backs['green']
        for nm in('mower','boy'):
            Fp,a,(lx,ly,_,_)=B.layer(nm,f); w=int(a.shape[1]*sc); h=int(a.shape[0]*sc)
            Fs=cv2.resize(Fp,(w,h),interpolation=cv2.INTER_CUBIC); As=np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC),0,1); Fs=np.clip(Fs,0,255*As)
            X=int((lx-x0)*sc)+8; Y=int((ly-y0)*sc)+8; hh_=min(h,760-Y); ww_=min(w,960-X)
            t[Y:Y+hh_,X:X+ww_]=Fs[:hh_,:ww_,None]+(1-As[:hh_,:ww_,None])*t[Y:Y+hh_,X:X+ww_]
        return t
    for who,per,cols in(('man',18,6),('boy',12,4)):
        fl=used[who]
        for si in range(0,len(fl),per):
            ts=[tile_of(f,who) for f in fl[si:si+per]]
            while len(ts)%cols: ts.append(np.zeros_like(ts[0])+(backs['ochre'] if who=='man' else backs['green']))
            name_=f'edge_sheet_2x_{who}_{si//per+1}.jpg'
            cv2.imwrite(f'{LAY}/{name_}',cv2.cvtColor(np.vstack([np.hstack(ts[r:r+cols]) for r in range(0,len(ts),cols)]).astype(np.uint8),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,72])
            sheets.append({'file':'layers/'+name_,'src_frames':fl[si:si+per]})
    # one figure of each on all three backings (halo test on backings it is not used on)
    tiles=[]
    for name,f in(('man',used['man'][12]),('boy',used['boy'][18])):
        for bn,bc in backs.items():
            C,_,_=comp_on(name,f,2*(B.SMW if name=='man' else B.SBW),bc); t=np.zeros((860,560,3),np.float32)+bc; h,w=min(860,C.shape[0]),min(560,C.shape[1]); t[:h,:w]=C[:h,:w]; tiles.append(t)
    cv2.imwrite(f'{LAY}/edge_sheet_2x.jpg',cv2.cvtColor(np.hstack(tiles).astype(np.uint8),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,75])
    # premultiplication: C_A - C_B must equal (1-a)(A-B); premultiplied over must equal straight over
    name,f=('man',used['man'][10]); Fp,a,_=B.layer(name,f); A_,B_=B.COL['ochre'],B.COL['paper']
    CA=Fp[...,None]+(1-a[...,None])*A_; CB=Fp[...,None]+(1-a[...,None])*B_
    e1=float(np.abs((CA-CB)-(1-a[...,None])*(A_-B_)).max())
    im=np.array(Image.open(f'{LAY}/{name}/{name}_{f:04d}.png')).astype(np.float32); Fst=im[...,0]; a2=im[...,1]/255.
    e2=float(np.abs(CA-(a2[...,None]*Fst[...,None]+(1-a2[...,None])*A_)).max())
    frac={k:round(float(np.mean([( (B.layer(k,f)[1]>0.02)&(B.layer(k,f)[1]<0.98)).sum()/max(1,(B.layer(k,f)[1]>0.02).sum()) for f in v])),3) for k,v in used.items()}
    worst=max(rows,key=lambda r:r['mean_abs_dev_from_alpha_mix_of_adjacent_interior_and_backing'])
    P['B31']={'method':'trimap (erode / dilate band around the grabCut mask), alpha in the band by difference matting a=(I-B)/(F-B) against the clean plate B with F the nearest sure-foreground value, F decontaminated as (I-(1-a)B)/a and clamped to the interior range, stored straight, premultiplied on load, composited premultiplied. No closed-form or learned solver is installed (declared in plan.json not_enacted).',
        'fraction_of_matte_px_with_fractional_alpha':frac,
        'edge_band_rows':rows,
        'summary':{'rows':len(rows),'max_halo_px_frac':max(r['halo_px_frac'] for r in rows),
            'max_mean_abs_dev_from_alpha_mix':worst['mean_abs_dev_from_alpha_mix_of_adjacent_interior_and_backing'],'worst_row':{k:worst[k] for k in('layer','src_frame','backing')},
            'max_opaque_edge_foreground_dev_from_adjacent_interior':max(r['opaque_edge_2px_foreground_lum_minus_adjacent_interior'] for r in rows),'by_layer_opaque_edge_dev':{k:round(max(r['opaque_edge_2px_foreground_lum_minus_adjacent_interior'] for r in rows if r['layer']==k),1) for k in('man','boy','mower')},'by_layer_max_halo_frac':{k:max(r['halo_px_frac'] for r in rows if r['layer']==k) for k in('man','boy','mower')},'rows_where_band_mean_within_25_of_interior_or_backing':sum(1 for r in rows if min(r['dist_to_interior_mean'],r['dist_to_backing'])<=25),
            'rows_failing_that_literal_test':sum(1 for r in rows if min(r['dist_to_interior_mean'],r['dist_to_backing'])>25)},
        'premultiplication':{'max_error_CA_minus_CB_vs_(1-a)(A-B)':e1,'max_error_premultiplied_vs_straight_over':e2,'pass':e1<1e-2 and e2<1e-2},
        'edge_sheets':sheets,'evidence':'measured (band statistics, premultiplication); halo at playback size perceptually judged from layers/edge_sheet_2x*.jpg; fine hair strands are not resolved by the 640x480 source and are not reconstructed'}
    # ---------------- S127 register
    def film_t(src,f): return round(src['film_start']+src['t0']+f/B.SRC_FPS,3)
    reg={'clips':[
        {'id':'CLIP-MAN','clip':B.MAN['clip'],'title':B.MAN['title'],'page':B.MAN['page'],'permitted_interval_film_s':[614.247,638.905],'permitted_note':'only frames 60-166 of the extraction (film 617.75-621.29 s): before f60 he is fused with the ridge shadow, after f168 a woman passes behind him','rights':B.RIGHTS},
        {'id':'CLIP-BOY','clip':B.BOY['clip'],'title':B.BOY['title'],'page':B.BOY['page'],'permitted_interval_film_s':[347.28,401.334],'permitted_note':'only frames 100-186 of the extraction (film 368.12-370.99 s): before f100 his white shirt is against the white house wall and the cut fragments; f189 is past the cut in the source, picture only: the track is narration and is not used','rights':B.RIGHTS},
        {'id':'CLIP-BEDG','clip':B.BED_G['clip'],'title':B.BED_G['title'],'page':B.BED_G['page'],'permitted_interval_film_s':[B.BED_G['film_start'],B.BED_G['film_end']],'permitted_note':'sound only (music, 6.94 s, looped)','rights':B.RIGHTS}],
      'shots':[], 'sound':[
        {'id':'SND-O-BED','kind':'FORAGED','clip':'CLIP-MAN','what':"the man's own clip track, clip 1.5-12.5 s (film 615.75-626.75 s), +gain to -21 dBFS RMS, soft-clipped at 0.7",'page':B.MAN['page']},
        {'id':'SND-G-BED','kind':'FORAGED','clip':'CLIP-BEDG','what':'music track of A Place to Live, whole clip looped, -23 dBFS RMS. Amendment: plan says the inhabitant\'s own track first; the boy\'s track is narration with silences (measured -52 dBFS gaps) and was rejected','page':B.BED_G['page']},
        {'id':'SND-O-STEP','kind':'HANDMADE','what':'build.py thump(): decaying swept sine + noise burst, numpy','page':None},
        {'id':'SND-G-MOW','kind':'HANDMADE','what':'build.py clatter(): band-passed noise gated at 55 Hz, numpy','page':None},
        {'id':'SND-IMPACT','kind':'HANDMADE','what':'two thump() bursts, one in each stem, on the impact frame','page':None}],
      'revisions':[{'rev':1,'what':'man poses f46-58 and f170+ rejected (shadow fusion; woman behind him)'},{'rev':2,'what':'boy close scale 3.0 -> 2.1 after measuring him at 240 px in source; stage travel slowed to 15 px/pose (withdrawn in rev 5)'},
                   {'rev':3,'what':'green bed changed from the boy\'s own narration track to A Place to Live music'},{'rev':5,'what':'r1 repair: boy and mower re-cut (f100-186, every 2nd frame); mower cut on its own from a handle line fitted from the hands; lawn shadow removed; B shots carry the source travel; wide-shot discs carried by the source body travel; B2 = 5 push poses, stop, head hinge 20/40 deg, held to the cut; mix peak limited'},{'rev':4,'what':'control order A1 A2 B1 B2 W rendered from the same shots (sources/two-shots/control_A1A2B1B2.mp4, strip_control.jpg)'}]}
    unresolved=[]
    for sh in B.SHOTS:
        rws=[r for r in trace if r['shot']==sh['id']]
        row={'id':sh['id'],'motif':sh['motif'],'film_frames':[rws[0]['frame'],rws[-1]['frame']+1],'cut_in':'hard','sources':[]}
        for key,src,cid in(('man_src',B.MAN,'CLIP-MAN'),('boy_src',B.BOY,'CLIP-BOY')):
            fs=sorted({r[key] for r in rws if r.get(key) is not None})
            if fs: row['sources'].append({'clip':cid,'src_frames':[fs[0],fs[-1]],'poses':len(fs),'film_interval_s':[film_t(src,fs[0]),film_t(src,fs[-1])],'page':src['page'],'mirrored':cid=='CLIP-BOY'})
        row['sound_cues']=sorted({c['row'] for c in cues if (c.get('film_frames',[c.get('film_frame')])[0]>=row['film_frames'][0] and c.get('film_frames',[c.get('film_frame')])[0]<row['film_frames'][1])})
        if not row['sources']: unresolved.append(('shot',sh['id']))
        for s in row['sources']:
            c=next((c for c in reg['clips'] if c['id']==s['clip']),None)
            if c is None or not (c['permitted_interval_film_s'][0]<=s['film_interval_s'][0] and s['film_interval_s'][1]<=c['permitted_interval_film_s'][1]) or not s['page']: unresolved.append(('interval',sh['id'],s['clip']))
        reg['shots'].append(row)
    ids={s['id'] for s in reg['sound']}
    for c in cues:
        if c['row'] not in ids: unresolved.append(('cue',c['cue']))
        else:
            s=next(s for s in reg['sound'] if s['id']==c['row'])
            if s['kind']=='FORAGED' and not s['page']: unresolved.append(('cue-page',c['cue']))
    for r in trace:
        if r['shot'] not in {s['id'] for s in reg['shots']}: unresolved.append(('frame',r['frame']))
    reg['cues']=cues
    json.dump(reg,open(CELL+'/register.json','w'),indent=1)
    P['S127']={'register':'register.json','clips':len(reg['clips']),'shots':len(reg['shots']),'sound_rows':len(reg['sound']),'cues':len(cues),'frames_checked':len(trace),
        'unresolved_rows':unresolved,'pass':len(unresolved)==0,'evidence':'structurally verified',
        'not_done':'rights are as listed by the archive, not independently cleared; no second motif search or alternative edit plan beyond the one control order'}
    # ---------------- S123 interval records
    recs=[]; vec={}
    for sid in('A1','B1','A2','B2'):
        n=next(s for s in B.SHOTS if s['id']==sid)['n']; v,k=B.flow_x(frames,starts[sid],starts[sid]+n); vec[sid]={'mean_flow_x_px_per_pose':round(v,2),'pairs':k}
    declared={('A1','B1'):'opposition of direction (rightward / leftward), dark-on-light / light-on-dark, two unrelated films',
              ('B1','A2'):'opposition of direction; walking against setting down (travel against arrest)',
              ('A2','B2'):'rhyme of arrest: each stops and attends (he to the ground glass, the boy upward); directions still opposed',
              ('B2','W'):'scale jump close -> card scale; two separate frames become one frame with two moving fields',
              ('A1','A2'):'CONTROL: continuity of one figure (same world, same direction)',('A2','B1'):'CONTROL: single change of world',('B1','B2'):'CONTROL: continuity of one figure'}
    def cutrecs(order,st_,fr):
        out=[]
        for a,b in zip(order[:-1],order[1:]):
            c=st_[b]; A=cv2.imread(f'{fr}/{c-1:04d}.png').astype(np.float32); Bf=cv2.imread(f'{fr}/{c:04d}.png').astype(np.float32)
            out.append({'cut_at_frame':c,'from':a,'to':b,'outgoing_len':next(s for s in B.SHOTS if s['id']==a)['n'],'relation':declared[(a,b)],
                'vector_from':vec.get(a),'vector_to':vec.get(b),'opposed_x_sign':(vec[a]['mean_flow_x_px_per_pose']*vec[b]['mean_flow_x_px_per_pose']<0) if a in vec and b in vec else None,
                'mean_abs_pixel_change_across_cut':round(float(np.abs(A-Bf).mean()),1)})
        return out
    alt=cutrecs(B.ORDER,starts,frames); ctl=cutrecs(B.CONTROL,cstarts,cframes)
    P['S123']={'shot_vectors':vec,'man_positive':vec['A1']['mean_flow_x_px_per_pose']>0 and vec['A2']['mean_flow_x_px_per_pose']>0,'boy_negative':vec['B1']['mean_flow_x_px_per_pose']<0 and vec['B2']['mean_flow_x_px_per_pose']<0,
        'cuts_alternating':alt,'cuts_control':ctl,'strips':['strip_alternating.jpg','strip_control.jpg'],'control_video':'sources/two-shots/control_A1A2B1B2.mp4',
        'direction_reversals':{'alternating':sum(1 for c in alt if c['opposed_x_sign']),'control':sum(1 for c in ctl if c['opposed_x_sign'])},
        'evidence':'measured (Farneback flow on rendered pose pairs, pixels moving more than 1 px); the perceptual difference between the two orders is offered on the strips and not decided here',
        'not_done':'the Kino-Fot / 1922-1984 textual inquiry is not carried out (plan.json not_enacted)'}
    # ---------------- stage contract
    hts={}
    for sh in B.SHOTS:
        hs=[]
        for k in range(0,sh['n'],4):
            img,fig=B.render_shot(sh,k,{})
            if sh['id']=='W':
                for nm,sl in(('man',slice(0,int((B.OX0+B.OX1)/2+300))),): pass
            ys=np.nonzero((fig>0.5).any(1))[0]; hs.append(int(ys.max()-ys.min()+1) if len(ys) else 0)
        hts[sh['id']]={'min_px':min(hs),'max_px':max(hs)}
    # wide: per-figure heights on the impact frame, and contrast
    W=next(s for s in B.SHOTS if s['id']=='W'); row={}; img,fig=B.render_shot(W,B.IMPACT+3,row)
    xm=(row['ochre_c'][0]+row['green_c'][0])/2; l=fig[:, :int(xm)]; r=fig[:, int(xm):]
    hh=lambda m:int(np.ptp(np.nonzero((m>0.5).any(1))[0])+1)
    Lm=img@np.array([.299,.587,.114],np.float32)
    con={'man_mean_lum':round(float(Lm[:, :int(xm)][l>0.9].mean()),1),'ochre_lum':round(B.lum(B.COL['ochre']),1),'boy_and_mower_mean_lum':round(float(Lm[:, int(xm):][r>0.9].mean()),1),'green_lum':round(B.lum(B.COL['green']),1)}
    con['man_contrast']=round(abs(con['man_mean_lum']-con['ochre_lum']),1); con['boy_contrast']=round(abs(con['boy_and_mower_mean_lum']-con['green_lum']),1)
    def rmsdb(x): return float(20*np.log10(np.sqrt(np.mean(x**2))+1e-9))
    n=B.SR//2; win=[round(rmsdb(mix[i:i+n]),1) for i in range(0,len(mix)-n+1,n//2)]
    iso={}
    for sid in('A1','B1','A2','B2','W'):
        a=starts[sid]*B.SR//B.FPS; b=a+next(s for s in B.SHOTS if s['id']==sid)['n']*B.SR//B.FPS; iso[sid]={'ochre_dBFS':round(rmsdb(so[a:b]),1),'green_dBFS':round(rmsdb(sg[a:b]),1)}
    # hard cuts in the encoded file
    dec=os.path.join(SRC,'frames-decoded'); os.makedirs(dec,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',CELL+'/scene.mp4','-start_number','0',dec+'/%04d.png'],check=True)
    hc=[]
    for sid in B.ORDER[1:]:
        c=starts[sid]
        for t in(c-1,c):
            d=float(np.abs(cv2.imread(f'{dec}/{t:04d}.png').astype(np.float32)-cv2.imread(f'{frames}/{t:04d}.png').astype(np.float32)).mean()); hc.append({'frame':t,'mean_abs_diff_encoded_vs_rendered':round(d,2)})
    pr=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration,size','-of','json',CELL+'/scene.mp4'],capture_output=True,text=True)
    wide=[r for r in trace if r['shot']=='W']; moves=[]
    for p,q in zip(wide[:-1],wide[1:]):
        for key,who in(('ochre_c','man'),('green_c','boy')):
            if p[key]!=q[key] and not any(a['who']==who and 'step' in a['act'] for a in q['acts']): moves.append(q['frame'])
    P['stage_contract']={'figure_height_px_per_shot':hts,'wide_impact_frame_heights_px':{'man':hh(l),'boy_with_mower':hh(r)},'luminance_contrast':con,
        'disc_moves_without_logged_step':moves,'photographic_px_inside_overlap_all_frames':holdout,'max_overlap_px':max(r['overlap_px'] for r in wide),
        'final_centre_distance':wide[-1]['centre_distance'],'tangent_target':B.SC['tangent_centre_distance'],'impact_frame':starts['W']+B.IMPACT,'hold_frames_after_impact':len(wide)-1-B.IMPACT,'detected_footfalls_wide_pose_index':{'man':B.WMF,'boy':B.WBF},'wide_start_centres':[B.OX0,B.GX0],'static_frame_transitions':sum(1 for i in range(1,len(trace)) if float(np.abs(cv2.imread(f'{frames}/{i:04d}.png').astype(np.int16)-cv2.imread(f'{frames}/{i-1:04d}.png')).max())==0),
        'sound':{'decoded_peak_dBFS':B.DECODED_PEAK_DBFS,'half_second_windows_dBFS_min':min(win),'windows':win,'stem_levels_per_shot':iso,'note':'in the four close shots the other world\'s stem is digital silence (-180 dBFS floor of the measure); both stems are present only in W'},
        'hard_cuts_encoded':hc,'encode':json.loads(pr.stdout),'evidence':'measured'}
    json.dump(P,open(CELL+'/proof.json','w'),indent=1,default=float)
    # ---------------- ledger
    def sha(p): return hashlib.sha1(open(p,'rb').read()).hexdigest()
    led={'cell':'two-shots','foraged':[
      {'id':'CLIP-MAN','title':'THE PHOTOGRAPHER','year':1948,'author':'via movingimagearchive.com','license':B.RIGHTS,'source_url':B.MAN['page'],'start':film_t(B.MAN,used['man'][0]),'end':film_t(B.MAN,used['man'][-1]),
       'local_path':f"{B.CLIPS}/{B.MAN['clip']}.mp4",'sha1':sha(f"{B.CLIPS}/{B.MAN['clip']}.mp4"),'what_it_shows':'a man in dark clothes on a dune ridge carries a view camera on a tripod, sets it down and bends to it','used_as':f"the man: {len(used['man'])} cut-out poses (picture, own greys); his clip track as the ochre bed"},
      {'id':'CLIP-BOY','title':'Health: Your Posture','year':1953,'author':'via movingimagearchive.com','license':B.RIGHTS,'source_url':B.BOY['page'],'start':film_t(B.BOY,used['boy'][0]),'end':film_t(B.BOY,used['boy'][-1]),
       'local_path':f"{B.CLIPS}/{B.BOY['clip']}.mp4",'sha1':sha(f"{B.CLIPS}/{B.BOY['clip']}.mp4"),'what_it_shows':'a boy in a white shirt pushes a reel lawn mower to the right over a dark lawn','used_as':f"the boy ({len(used['boy'])} poses) and the mower ({len(used['mower'])} poses), separate layers, MIRRORED (declared); sound not used (narration)"},
      {'id':'CLIP-BEDG','title':'A Place to Live','year':1948,'author':'via movingimagearchive.com','license':B.RIGHTS,'source_url':B.BED_G['page'],'start':B.BED_G['film_start'],'end':B.BED_G['film_end'],
       'local_path':f"{B.CLIPS}/{B.BED_G['clip']}.mp4",'sha1':sha(f"{B.CLIPS}/{B.BED_G['clip']}.mp4"),'what_it_shows':'(sound only) orchestral music, tonal peak about 236 Hz as measured by the director','used_as':'green world bed, looped; picture not used'}],
     'handmade':[
      {'id':'DISCS','what':'ochre and green discs and paper field, flat values from plan.json stage_contract','how':'build.py disc_mask(): 3x supersampled circle, no outline, no texture'},
      {'id':'HEAD-HINGE','what':'the boy looks up in B2','how':'build.py head_tilt(): top 14.5% of the boy matte rotated about the neck by 20 then 40 degrees over two poses, then held to the cut'},
      {'id':'STAGE-MOVES','what':'figures\' stage positions','how':'A and B shots: the source\'s own travel, scaled 2.62 / 2.25, nothing added. W: each figure is at its source x scaled 1.56 / 1.55 (feet on a level line); each disc keeps a fixed offset from its inhabitant\'s body x (median x of the upper half of the matte, made monotone), so it moves when and as far as he does; 5 px recoil for 2 frames at impact'},
      {'id':'SND-O-STEP / SND-G-MOW / SND-IMPACT','what':'footfalls, mower reel rattle, impact','how':'synthesized in build.py thump() and clatter() with numpy (no samples, no speech)'}],
     'derivation':[
      'archive mp4 -> ffmpeg -ss 1.5 -t 11 (man) / -ss 17.5 -t 7.5 (boy) -> PNG frames at 29.97 fps in sources/two-shots/{man,boy}/',
      'boy frames registered to f120 by phase correlation on the house (gate weave up to 1.4 px, measured)',
      'clean plates: per-pixel max over f40-232 (man, dark on light), temporal median over f54-190 (boy)',
      'seeds -> cv2.grabCut on a 3-channel image [frame, plate, difference] -> island removal',
      'boy (r1): bright body core grown inside the cut; below the knee line dark pixels with no light pixel within 6 px above are removed as lawn shadow; face added in a head box where the plate is the white wall; 1 px erosion before matting',
      'mower (r1): hands point -> best handle angle by a ray search on the plate difference -> 3 px line as sure foreground; reel = second cv2.grabCut inside an ellipse at the far end of the line; a pose whose reel is under 1500 or over 3600 px or whose handle is not found prints the mower of the nearest accepted frame, moved to its hands and turned to its handle angle (logged per pose in layers/layers.json)',
      'trimap -> difference-matting alpha -> decontaminated luminance -> layers/<name>/<name>_<frame>.png (LA, straight alpha, bbox in layers/layers.json)',
      'build.py: premultiply, mirror (boy, mower), scale with the matte, clip to own disc, premultiplied over flat colour -> frames -> libx264 crf 17 + AAC',
      'colour: both sources are black-and-white; printed in their own greys, no tint'],
     'rejected':['boy f57-99 (white shirt on white wall: fragmented cut)','boy f189 (past the source cut)','footfall-only disc advance for the boy (2 detected footfalls in 41 poses: jumps of about 100 px would push the mower out of its own disc)','r0 mower mattes (reel missing in many poses)','man f46-58 (feet fused with ridge shadow)','man f170+ (a woman passes behind him)','boy clip sound (narration)','max-plate seeding for the man over f40-300 (camera moves after f232: plate wrong)','boy close scale 3.0 (he is 240 px in source, not 180)'],
     'outputs':{p:sha(os.path.join(CELL,p)) for p in('scene.mp4','clip-r0.mp4','sheet.jpg','strip_alternating.jpg','strip_control.jpg','trace.json','layers/layers.json')}}
    json.dump(led,open(CELL+'/ledger.json','w'),indent=1)
    print(json.dumps({'B29':{k:P['B29'][k] for k in('distinct_mattes_used','components_per_matte','thin_structure_px','mower_missing_in_boy_frames','failure_masks_exported')},
        'B31':{'frac':frac,'summary':P['B31']['summary'],'premult':P['B31']['premultiplication']},'S127':{'unresolved':unresolved},
        'S123':{'vec':vec,'rev':P['S123']['direction_reversals']},'stage':{k:v for k,v in P['stage_contract'].items() if k not in('hard_cuts_encoded',)}},indent=0,default=float)[:6000])
