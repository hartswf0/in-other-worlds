"""B40 live capture technician. Track the second real push in Let Yourself Go (1940), frames 140-252 (static camera).
Two bright ridges (the poles on the panel's leading and trailing edges) are followed in rows 6-44, above the boy's head.
  trail = the edge that uncovers the real opening (niche, table, telephone appear to its right)
  lead  = the pole his outstretched hand is on
Check: camera is static (registration of the shelf region, x 250-318, rows 6-60, against f150).
Writes streams/push2.json."""
import cv2,numpy as np,json,os
from common import *
y0,y1=BAND; A,B=140,252
G={f:cv2.imread(src(f),0).astype(np.float32) for f in range(A,B+1)}
P={f:G[f][y0:y1].mean(0) for f in G}
def hp(p): return p-cv2.GaussianBlur(p[None],(0,0),5)[0]
def follow(f0,x0,frames,back=6,fwd=3):
    out={}; prev=x0
    for f in frames:
        h=hp(P[f]); lo,hi=int(max(2,prev-back)),int(min(316,prev+fwd)); x=lo+int(np.argmax(h[lo:hi+1]))
        w=np.clip(h[x-2:x+3],0,None); xs=np.arange(x-2,x+3); prev=float((w*xs).sum()/max(w.sum(),1e-6)); out[f]=(prev,float(h[x]))
    return out
trail=follow(170,208,range(170,B+1)); trail.update(follow(170,208,range(169,A-1,-1),back=3,fwd=6))
lead=follow(172,126,range(172,B+1)); lead.update(follow(172,126,range(171,A-1,-1),back=3,fwd=8))
# camera check
ref=G[150][6:60,250:318]; cam={}
for f in G:
    (dx,dy),r=cv2.phaseCorrelate(ref,G[f][6:60,250:318]); cam[f]=(dx,dy)
REST=float(np.median([trail[f][0] for f in range(150,176)]))
tr={f:REST-trail[f][0] for f in G}
mov=[f for f in range(150,B+1) if tr[f]>1.5]; first=mov[0]
stop=float(np.median([tr[f] for f in range(225,B+1)]))
out={'id':'push2','what':'per-frame horizontal position of the real sliding panel edges, second push, Let Yourself Go (1940) clip 46874a7c',
 'source_clip':BOY.split('/')[-1],'source_fps':29.97,'band_rows':list(BAND),'mirrored':False,
 'method':'bright ridge centroid (sub-pixel) of each edge pole in the band, followed frame to frame; no smoothing',
 'rest_edge_src_px':REST,'track_stop_travel_src_px':float(max(tr[f] for f in range(150,B+1))),'settled_travel_src_px':stop,'first_moving_frame':first,
 'check':{'camera_shift_px_vs_f150_max_abs':float(max(max(abs(a),abs(b)) for a,b in cam.values())),
          'rest_noise_px_f150_175':float(max(abs(tr[f]) for f in range(150,176)))},
 'frames':[{'i':f-150,'src_frame':f,'edge_src_px':round(trail[f][0],3),'travel_src_px':round(max(tr[f],0.0) if f>=first else 0.0,3),
            'lead_src_px':round(lead[f][0],3),'ridge_strength':round(trail[f][1],1)} for f in range(150,B+1)]}
os.makedirs(os.path.join(CELL,'streams'),exist_ok=True)
json.dump(out,open(os.path.join(CELL,'streams','push2.json'),'w'),indent=0)
print({k:out[k] for k in ('rest_edge_src_px','track_stop_travel_src_px','settled_travel_src_px','first_moving_frame','check')})
print([(f,round(trail[f][0],1),round(lead[f][0],1)) for f in range(150,253,6)])
