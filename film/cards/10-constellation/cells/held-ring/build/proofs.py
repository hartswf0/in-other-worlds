#!/usr/bin/env python3
"""proofs.py (cell held-ring, repair r1): runs the tests behind proof.md and writes build/proofs.json.
 ROUNDNESS everywhere is the position-independent shape measure of stage.shape(): radial range over the fitted radius.
 B2/B3 from build/metrics.json; B20 dependency check + re-render in a fresh process (frame hash must match);
 S195 matched ablations; S269 exact count and simulation of 16 x 6 = 96 configurations."""
import numpy as np, json, os, sys, itertools, subprocess
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); sys.path.insert(0,HERE)
import stage, render
OPS=('HAUL','MARK','PRESS','HALT'); WK=('held','heave','released','end')
def windows(L):
    d=stage.summary(L); x=L['x']; node=L['node']
    out={k:round(100*d[k],2) for k in WK}; out['joined']=d['joined']; out['centre_shift_released_card_px']=d['centre_shift_released']
    out['hand_moved_released_card_px']={op:round(float(np.linalg.norm(x[300][node[op]]-x[240][node[op]])),2) for op in OPS}
    return out
def abl(present): return windows(stage.run(present=tuple(present)))
def combo(args):
    oi,perm,hi,holds=args
    order={'W1':'HAUL','W2':perm[0],'W3':perm[1],'W4':perm[2]}
    L=stage.run(order=order,holds=holds); w=windows(L)
    return dict(id=f'o{oi}h{hi:02d}',order=order,holds=holds,n_holding=sum(holds.values()),**w,outcome=stage.outcome(L))
if __name__=='__main__':
    P={}
    M=json.load(open(f'{HERE}/metrics.json')); pf=M['per_frame']; r=np.array([m['shape'] for m in pf])*100; N=len(r)
    press=np.array([m['grip'][2] for m in pf]); rel=int(np.argmax(~press)); reg=int(rel+np.argmax(press[rel:]))
    J=np.load(f'{CELL}/package/band.npz')['joined']; allfour=np.array([all(m['grip']) for m in pf])&J; joined_from=int(np.argmax(allfour))
    over=r>12; c=0; best=0
    for f in range(N):
        c=c+1 if over[f] and f>=rel else 0; best=max(best,c)
    base=float(r[rel-1]); peak=float(r[rel:reg].max())
    t10=next(f for f in range(rel,reg) if r[f]>base+0.1*(peak-base)); t90=next(f for f in range(rel,reg) if r[f]>base+0.9*(peak-base))
    back=next((f for f in range(reg,N) if r[f:].max()<2),None)
    first_true=next(f for f in range(joined_from,rel) if r[f:150].max()<2)
    shots=json.load(open(f'{CELL}/package/scene.json'))['shots']
    P['B2']=dict(measure='radial range over fitted radius (position-independent), per frame',
                 line_joined_and_four_grips_on_from_frame=joined_from,under_2pct_from_frame=int(first_true),four_held_before_heave_max_pct_frames_first_true_to_150=round(float(r[first_true:150].max()),3),
                 four_held_during_heave_mean_pct=round(float(r[190:rel].mean()),2),four_held_during_heave_max_pct=round(float(r[150:rel].max()),2),
                 release_frame=rel,regrip_frame=reg,longest_run_over_12pct_frames=int(best),peak_released_pct=round(peak,2),
                 release_change_10_to_90_frames=[int(t10),int(t90)],release_change_frames=int(t90-t10+1),
                 first_frame_under_2pct_after_return=back,final_pct=round(float(r[-1]),3),
                 fitted_centre_shift_released_card_px=round(float(np.linalg.norm(np.array(pf[300]['centre'])-np.array(pf[240]['centre']))),2),
                 rms_over_r_pct=dict(before=round(100*pf[240]['rms'],2),released=round(100*pf[300]['rms'],2)),
                 close_shots={s['id']:dict(frames=s['f1']-s['f0'],seconds=round((s['f1']-s['f0'])/24,2),
                              tallest_body_px={w:max(m['height_px'].get(w,0) for m in pf[s['f0']:s['f1']]) for w in ('haul','child')}) for s in shots if s['cam']!='wide'},
                 per_frame_pct=[round(float(v),2) for v in r])
    P['B3']=dict(frames=len(pf),max_mean_abs_diff_from_paper=round(max(m['b3_mean'] for m in pf),3),max_single_pixel_diff=max(m['b3_max'] for m in pf),total_cutout_px_in_region=int(sum(m['b3_cutout_px'] for m in pf)),min_region_px=min(m['region_px'] for m in pf))
    al={}
    for m in pf:
        for w,v in m['align_px'].items():
            if v is not None: al.setdefault(w,{}).setdefault('wide' if m['shot'] in 'BDFH' else 'close',[]).append((v,m['f']))
    P['B20']=dict(broken_dependencies=render.check_deps(json.load(open(f'{CELL}/package/scene.json'))),
                  grip_to_nearest_opaque_px_max={w:{k:dict(px=round(max(v)[0],2),at_frame=max(v)[1],frames_over_4px=sum(1 for a in v if a[0]>4)) for k,v in d.items()} for w,d in al.items()},
                  ring_matte_px_removed_max={w:max(m['masked_by_ring_px'].get(w,0) for m in pf) for w in ('haul','halt','mark','child')})
    out2=os.path.join(render.SRCOUT,'frames-rerender')
    subprocess.run([sys.executable,os.path.join(HERE,'render.py'),'render',out2],check=True,stdout=subprocess.DEVNULL)
    r2=json.load(open(os.path.join(out2,'metrics.json')))
    P['B20']['first_render_sha256']=M['frames_sha256']; P['B20']['rerender_from_package_sha256']=r2['frames_sha256']; P['B20']['identical']=M['frames_sha256']==r2['frames_sha256']
    P['B26']=dict(frame_ms_mean=M['frame_ms_mean'],frame_ms_max=M['frame_ms_max'],peak_rss_mb=M['peak_rss_mb'],max_pivot_err_px=max(m['pivot_err'] for m in pf),zorder_asserted_frames=len(pf))
    jobs=[]
    for oi,perm in enumerate(itertools.permutations(('MARK','PRESS','HALT'))):
        for hi,bits in enumerate(itertools.product((True,False),repeat=4)): jobs.append((oi,perm,hi,dict(zip(OPS,bits))))
    sets=[list(OPS)]+[[p for p in OPS if p!=o] for o in OPS]+[[o] for o in OPS]
    with Pool(4) as pool: ab=pool.map(abl,sets); res=pool.map(combo,jobs)
    base=ab[0]; tab=[dict(case='all four',present=list(OPS),**base)]
    for k,o in enumerate(OPS):
        w=ab[1+k]; d={q:round(w[q]-base[q],2) for q in WK}
        tab.append(dict(case='without '+o,present=sets[1+k],**w,delta_points=d,max_abs_delta_points=max(abs(v) for v in d.values())))
    for k,o in enumerate(OPS): tab.append(dict(case=o+' alone',present=[o],**ab[5+k]))
    P['S195']=dict(windows_frames=stage.WIN,design_holds={k:[round(float(a),4) for a in v] for k,v in stage.PDES.items()},table=tab)
    cnt={}
    for x in res: cnt[x['outcome']]=cnt.get(x['outcome'],0)+1
    by={}
    for x in res:
        k='-'.join(('HAUL',x['order']['W2'],x['order']['W3'],x['order']['W4'])); by.setdefault(k,{}); by[k][x['outcome']]=by[k].get(x['outcome'],0)+1
    P['S269']=dict(hold_release_configurations=2**4,circular_orders=len(set(tuple(j[1]) for j in jobs)),simulated=len(res),outcome_counts=cnt,outcomes_by_order=by,
                   rendered_subset=['order HAUL-MARK-PRESS-HALT, all four holding, with PRESS releasing and RETURNING on the schedule read from the child footage (this clip). The 96 runs use release-without-return, so the rendered film is not one of them; its nearest counted run is o0h02 (PRESS released).'],runs=res)
    json.dump(P,open(f'{HERE}/proofs.json','w'),indent=0)
    for k in ('B2','B3','B20','B26'): print(k,{a:b for a,b in P[k].items() if a!='per_frame_pct'})
    for t in tab: print(t)
    print('S269',{a:b for a,b in P['S269'].items() if a!='runs'})
