#!/usr/bin/env python3
"""proofs.py (cell held-ring): runs the tests behind proof.md and writes build/proofs.json.
 B2/B3 from build/metrics.json; B20 dependency check + re-render in a fresh process (frame hash must match);
 S195 matched ablations; S269 exact count and simulation of 16 x 6 = 96 configurations."""
import numpy as np, json, os, sys, itertools, subprocess, hashlib
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); sys.path.insert(0,HERE)
import stage, render
OPS=('HAUL','MARK','PRESS','HALT')
def windows(L):
    r=np.array(L['round'])*100
    return dict(held_160_190=round(float(r[160:190].max()),2),heave_244_278=round(float(r[244:278].mean()),2),released_300_338=round(float(r[300:338].mean()),2),end_374_384=round(float(r[374:].max()),2),joined=bool(L['joined'][-1]))
def abl(present):
    sc=json.load(open(f'{CELL}/package/scene.json')); press=sc['press_holds']
    return windows(stage.run(present=tuple(present),press_holds=press))
def combo(args):
    oi,perm,hi,holds=args
    order={'W1':'HAUL','W2':perm[0],'W3':perm[1],'W4':perm[2]}
    L=stage.run(order=order,holds=holds); w=windows(L); r=w['released_300_338']
    cls='OPEN' if not w['joined'] else ('ROUND' if r<2 else ('EGG' if r<12 else 'SPRUNG'))
    return dict(id=f'o{oi}h{hi:02d}',order=order,holds=holds,n_holding=sum(holds.values()),**w,outcome=cls)
if __name__=='__main__':
    P={}
    M=json.load(open(f'{HERE}/metrics.json')); pf=M['per_frame']; r=np.array([m['round'] for m in pf])*100
    press=np.array([m['grip'][2] for m in pf]); rel=int(np.argmax(~press)); reg=int(rel+np.argmax(press[rel:]))
    over=r>12; runs=[]; c=0
    for f in range(len(r)):
        c=c+1 if over[f] and f>=rel else 0; runs.append(c)
    peak=float(r[rel:reg].max()); t10=next(f for f in range(rel,reg) if r[f]>r[rel-1]+0.1*(peak-r[rel-1])); t90=next(f for f in range(rel,reg) if r[f]>r[rel-1]+0.9*(peak-r[rel-1]))
    back=next(f for f in range(reg,384) if r[f:].max()<2)
    P['B2']=dict(four_held_before_heave_max_pct=round(float(r[152:192].max()),3),four_held_during_heave_pct=round(float(r[244:rel].mean()),2),release_frame=rel,regrip_frame=reg,
                 longest_run_over_12pct_frames=int(max(runs)),peak_released_pct=round(peak,2),release_change_10_to_90_frames=[int(t10),int(t90)],
                 frames_from_release_to_peak=int(np.argmax(r[rel:reg])),first_frame_under_2pct_after_return=int(back),final_pct=round(float(r[-1]),3),
                 return_change_frames=[reg,int(back)],per_frame_pct=[round(float(v),2) for v in r])
    P['B3']=dict(frames=len(pf),max_mean_abs_diff_from_paper=round(max(m['b3_mean'] for m in pf),3),max_single_pixel_diff=max(m['b3_max'] for m in pf),total_cutout_px_in_region=int(sum(m['b3_cutout_px'] for m in pf)),min_region_px=min(m['region_px'] for m in pf))
    al={}
    for m in pf:
        for w,v in m['align_px'].items():
            if v is not None: al.setdefault(w,{}).setdefault('wide' if m['shot'] in 'BDFH' else 'close',[]).append(v)
    P['B20']=dict(broken_dependencies=render.check_deps(json.load(open(f'{CELL}/package/scene.json'))),
                  grip_to_nearest_opaque_px_max={w:{k:round(max(v),2) for k,v in d.items()} for w,d in al.items()})
    out2=os.path.join(render.SRCOUT,'frames-rerender')
    subprocess.run([sys.executable,os.path.join(HERE,'render.py'),'render',out2],check=True,stdout=subprocess.DEVNULL)
    r2=json.load(open(os.path.join(out2,'metrics.json')))
    P['B20']['first_render_sha256']=M['frames_sha256']; P['B20']['rerender_from_package_sha256']=r2['frames_sha256']; P['B20']['identical']=M['frames_sha256']==r2['frames_sha256']
    P['B26']=dict(frame_ms_mean=M['frame_ms_mean'],frame_ms_max=M['frame_ms_max'],peak_rss_mb=M['peak_rss_mb'],max_pivot_err_px=max(m['pivot_err'] for m in pf),zorder_asserted_frames=len(pf))
    base=abl(OPS); tab=[dict(case='all four',present=list(OPS),**base)]
    for o in OPS:
        w=abl([p for p in OPS if p!=o]); d={k:round(w[k]-base[k],2) for k in ('held_160_190','heave_244_278','released_300_338','end_374_384')}
        tab.append(dict(case='without '+o,present=[p for p in OPS if p!=o],**w,delta_points=d,max_abs_delta_points=max(abs(v) for v in d.values())))
    for o in OPS: tab.append(dict(case=o+' alone',present=[o],**abl([o])))
    P['S195']=tab
    jobs=[]
    for oi,perm in enumerate(itertools.permutations(('MARK','PRESS','HALT'))):
        for hi,bits in enumerate(itertools.product((True,False),repeat=4)): jobs.append((oi,perm,hi,dict(zip(OPS,bits))))
    with Pool(4) as pool: res=pool.map(combo,jobs)
    cnt={}
    for x in res: cnt[x['outcome']]=cnt.get(x['outcome'],0)+1
    P['S269']=dict(hold_release_configurations=2**4,circular_orders=len(set(tuple(j[1]) for j in jobs)),simulated=len(res),outcome_counts=cnt,
                   rendered_subset=['o0h00 with the release-and-return schedule read from the child footage (this clip); the 96 runs use release-without-return'],runs=res)
    json.dump(P,open(f'{HERE}/proofs.json','w'),indent=0)
    for k in ('B2','B3','B20','B26'): print(k,{a:b for a,b in P[k].items() if a!='per_frame_pct'})
    for t in P['S195']: print(t)
    print('S269',{a:b for a,b in P['S269'].items() if a!='runs'})
    by={}
    for x in res: by.setdefault((x['order']['W2'],x['order']['W3'],x['order']['W4']),{}).setdefault(x['outcome'],0); by[(x['order']['W2'],x['order']['W3'],x['order']['W4'])][x['outcome']]+=1
    print(by)
