"""S215 verifier: walks every placed puppet back to the source clip, re-hashing every link and re-deriving the cut-out
from frame x matte. Exit code 0 only if every link holds. Run: python3 build/verify_chain.py"""
import json, hashlib, os, sys, subprocess, tempfile, cv2, numpy as np
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
CLIP='/home/user/hartswf0/cineosis-lab/lab/clips/f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
def shs(s): return hashlib.sha256(s.encode()).hexdigest()[:16]
ch=json.load(open(CELL+'chain.json')); feet=json.load(open(CELL+'feet/feet.json')); placed=json.load(open(CELL+'placed.json'))['placed']
fail=[]; n=0
full=hashlib.sha256(open(CLIP,'rb').read()).hexdigest()
if full!=ch['source']['sha256']: fail.append('clip hash')
tmp=tempfile.mkdtemp(); subprocess.run(['ffmpeg','-v','error','-y','-i',CLIP,'-fps_mode','passthrough','-frames:v','192',tmp+'/%04d.png'],check=True)
seen=set()
for p in placed:
    k,f=p['shoe'],p['src_frame']; q=dict(p); ps=q.pop('placed_sha')
    if shs(json.dumps(q,sort_keys=True))!=ps: fail.append(('placed record',p['n'],k))
    r=feet['frames'][k][str(f)]
    if r['cut_sha']!=p['cut_sha']: fail.append(('placed->cut',p['n'],k))
    if not r['ok']: fail.append(('placed uses a rejected cut-out',p['n'],k))
    if (k,f) in seen: continue
    seen.add((k,f)); n+=1
    fp=tmp+'/%04d.png'%f; cp=CELL+'feet/%s/%04d.png'%(k,f); ap=CELL+'layers/matte/%04d%s.png'%(f,k); mp=CELL+'layers/mask/%04d%s.png'%(f,k)
    if sha(fp)!=r['frame_sha']: fail.append(('frame',f)); continue
    if sha(mp)!=r['mask_sha']: fail.append(('mask',f,k))
    if sha(ap)!=r['matte_sha']: fail.append(('matte',f,k))
    if sha(cp)!=r['cut_sha']: fail.append(('cut',f,k))
    im=cv2.imread(fp); al=cv2.imread(ap,0); mk=cv2.imread(mp,0); cut=cv2.imread(cp,-1)
    ys,xs=np.nonzero(al); crop=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1]
    if crop!=r['crop']: fail.append(('crop',f,k))
    x0,y0,x1,y1=crop
    if not (np.array_equal(cut[:,:,:3],im[y0:y1,x0:x1]) and np.array_equal(cut[:,:,3],al[y0:y1,x0:x1])): fail.append(('cut-out is not frame x matte',f,k))
    # matte may differ from the mask only in the 1 px boundary band
    d=(al>127)!=(mk>127); band=cv2.dilate(mk,np.ones((3,3),np.uint8))-cv2.erode(mk,np.ones((3,3),np.uint8))
    if (d&(band==0)).any(): fail.append(('matte differs from mask outside the band',f,k))
    # contact point re-derived from the mask: lowest mask row
    if abs(np.nonzero(mk)[0].max()-r['low'][1])>0.01: fail.append(('contact low y',f,k))
# the trouser print: frame 131 x hand-set polygon mask, polygon re-rasterised from feet.json
cl=feet['cloth']; im=cv2.imread(tmp+'/%04d.png'%cl['frame']); m=np.zeros((960,1280),np.uint8); cv2.fillPoly(m,[np.round(np.array(cl['polygon'])*4).astype(np.int32)],255)
a=cv2.resize(m,(320,240),interpolation=cv2.INTER_AREA); cp=cv2.imread(CELL+'layers/cloth_print.png',-1); cm=cv2.imread(CELL+'layers/cloth_mask.png',0)
if np.abs(a.astype(int)-cm).max()>1: fail.append('cloth mask is not the recorded polygon')
ex=im.copy(); ex[cm==0]=0
if not (np.array_equal(cp[:,:,3],cm) and np.array_equal(cp[:,:,:3],ex)): fail.append('cloth print is not frame x mask')
if sha(CELL+'layers/cloth_print.png')!=ch['cloth']['cut_sha'] or sha(tmp+'/%04d.png'%cl['frame'])!=ch['cloth']['frame_sha'] or sha(CELL+'layers/cloth_mask.png')!=ch['cloth']['mask_sha']: fail.append('cloth hashes')
if any(p.get('cloth_frame')!=cl['frame'] for p in placed): fail.append('placed cloth frame')
res=dict(cloth_print_walked=True,placed_records=len(placed),distinct_cutouts_walked=n,links_per_cutout=['clip sha256','frame png sha','grabCut mask sha','matte sha','cut-out sha + pixel re-derivation','contact point re-derivation','placed record sha'],failures=fail[:20],n_failures=len(fail),verdict='pass' if not fail else 'FAIL')
json.dump(res,open(CELL+'chain_verify.json','w'),indent=1); print(json.dumps(res)[:600]); sys.exit(1 if fail else 0)
