"""B54 proof: rebuild one trial shot (T3) from graph.json records ALONE -- node paths + hashes + per-frame placement records --
with its own compositor (no import of nest.py or build.py), and compare with the rendered frames and with clip.mp4."""
import os, sys, json, hashlib, subprocess
import numpy as np, cv2
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=json.load(open(os.path.join(CELL,'graph.json'))); N={n['id']:n for n in G['nodes']}; R=G['rebuild_records']
imgs={}
def img(i):
    if i not in imgs:
        p=os.path.join(CELL,N[i]['path']); assert hashlib.sha256(open(p,'rb').read()).hexdigest()==N[i]['file_sha256'],'hash mismatch '+i
        im=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32); a=im[...,3:4]/255.0; imgs[i]=np.dstack([im[...,:3]*a,a])
    return imgs[i]
k=R['station']['k']; c=R['station']['c']; V=np.array([[k,0,480-k*c[0]],[0,k,480-k*c[1]],[0,0,1.0]])
shot=N['shot:'+R['shot']]; f0=shot['clip_frames'][0]; out=[]
cap=cv2.VideoCapture(os.path.join(CELL,'clip.mp4')); cap.set(cv2.CAP_PROP_POS_FRAMES,0); mp4=[]
while True:
    ok,f=cap.read()
    if not ok: break
    mp4.append(f)
for j,ops in enumerate(R['frames']):
    fr=np.empty((960,960,3),np.float32); fr[:]=(234,243,251)
    for key,M in ops:
        Mv=(V@np.vstack([np.array(M,float),[0,0,1]]))[:2]; w=cv2.warpAffine(img(key),Mv,(960,960),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
        fr=w[...,:3]+fr*(1-w[...,3:4])
    fr=np.clip(fr+0.5,0,255).astype(np.uint8)
    ref=cv2.imread(os.path.join(CELL,'frames-render','%04d.png'%(f0+j)))
    out.append({'frame':f0+j,'sha_equal':hashlib.sha256(fr.tobytes()).hexdigest()==shot['frame_sha256'][j],
                'mad_vs_png':(float(np.abs(fr.astype(float)-ref).mean()) if ref is not None else None),'mad_vs_mp4':float(np.abs(fr.astype(float)-mp4[f0+j]).mean())})
res={'shot':R['shot'],'frames':len(out),'all_sha_equal':all(o['sha_equal'] for o in out),'max_mad_vs_png':max(o['mad_vs_png'] or 0 for o in out),'max_mad_vs_mp4':max(o['mad_vs_mp4'] for o in out),'mean_mad_vs_mp4':float(np.mean([o['mad_vs_mp4'] for o in out])),'mp4_frames':len(mp4)}
# first frames of A and B in the mp4 itself
a=mp4[0].astype(float); b=mp4[N['shot:B1']['clip_frames'][0]].astype(float); res['mp4_first_frames_A_B_mad']=float(np.abs(a-b).mean())
json.dump(res,open(os.path.join(CELL,'rebuild_result.json'),'w'),indent=1); print(res)
