#!/usr/bin/env python3
"""S128: measure the real record's revolution period from the 1958 turntable shot (source frames 515-604)."""
import cv2,numpy as np,json
S='/home/user/in-other-worlds/film/cards/09-loop/sources/stuck'
def load(a,b): return np.stack([cv2.imread(f'{S}/bb/{i:04d}.png',0).astype(np.float32) for i in range(a,b+1)])
def acorr(s,lo,hi,sel=None):
    k=np.ones(15)/15
    tr=np.apply_along_axis(lambda v:np.convolve(np.pad(v,7,mode='edge'),k,'valid'),0,s)
    h=(s-tr).reshape(len(s),-1); var=h.var(0); idx=np.nonzero(var>np.percentile(var,80))[0]
    if sel is not None: idx=idx[sel(len(idx))]
    x=h[:,idx]; out={}
    for L in range(lo,hi):
        out[L]=float((x[L:]*x[:-L]).mean()/np.sqrt((x[L:]**2).mean()*(x[:-L]**2).mean()))
    return out
def peak(ac,lo,hi):
    L=max(range(lo,hi),key=lambda l:ac[l]); a,b,c=ac[L-1],ac[L],ac[L+1]
    return L+0.5*(a-c)/(a-2*b+c), b
s=load(515,604); ac=acorr(s,4,72)
T,c=peak(ac,52,66)
rng=np.random.default_rng(1); Ts=[]
for k in range(12):
    sub=lambda n: rng.permutation(n)[:n//4]
    Ts.append(peak(acorr(s,50,68,sub),52,66)[0])
err=float(np.std(Ts))
s2=load(446,511); ac2=acorr(s2,4,52); T2,c2=peak(ac2,24,36)
out={'shot':'1958 turntable, source frames 515-604 (90 frames at 29.97 fps)','period_source_frames':T,'period_error_source_frames_1sd_pixel_subsets':err,
 'autocorr_at_peak':c,'period_s':T/29.97,'period_error_s':err/29.97,'rpm':60/(T/29.97),'period_film_frames_24fps':T/29.97*24,'period_error_film_frames':err/29.97*24,
 'second_shot':{'frames':'446-511 (66 frames, too short for a lag of 58)','peak_lag':T2,'autocorr':c2,'reading':'half-period (two-fold pattern on the label/spindle); 2x = %.1f'%(2*T2)},
 'weak_points':'label marks in this shot are mostly fixed highlights; periodicity comes from faint moving surface marks; autocorrelation at the peak is low (%.2f). Only 1.5 revolutions fit in the shot. 1942 disc: no mark on the lacquer could be timed (not measured).'%c,
 'evidence':'measured'}
json.dump(out,open('/home/user/in-other-worlds/film/cards/09-loop/cells/stuck/clock.json','w'),indent=1); print(json.dumps(out,indent=1))
