"""render.py [--cast a,b,c] [--name NAME] -- build the scene from the registry alone, on a clean import.
Every component is run through the import rule first; a rejected component is not rendered.
Writes records/run_NAME.json (contact frames, order per frame, measured proofs, segment hashes) and, for NAME=film, clip.mp4."""
import os,sys,json,hashlib,subprocess,argparse,wave,numpy as np,cv2
from common import *
import fabric as F
ap=argparse.ArgumentParser(); ap.add_argument('--cast'); ap.add_argument('--name',default='film'); ap.add_argument('--novideo',action='store_true'); A=ap.parse_args()
R=json.load(open(os.path.join(CELL,'registry','components.json'))); MAN=json.load(open(os.path.join(CELL,'registry','cast_manifest.json')))
cast=A.cast.split(',') if A.cast else MAN['cast']; H=MAN['empty_hold_frames']
os.makedirs(os.path.join(CELL,'records'),exist_ok=True); tmp=os.path.join(SRC,'tmp'); os.makedirs(tmp,exist_ok=True)
src_before={d['frame']:F.sha(os.path.join(CARD,d['frame'])) for c in R.values() for d in c['dependencies']['frames']}
imports={}
for cid in list(R): ok,why,facts=F.import_rule(R[cid]); imports[cid]=dict(accepted=ok,reasons=why,facts=facts)
for cid in cast:
    if not imports[cid]['accepted']: sys.exit('REFUSED: %s is cast but fails the import rule: %s'%(cid,imports[cid]['reasons']))
ff=None
if not A.novideo:
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x960','-r','24','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow',os.path.join(tmp,'v_%s.mp4'%A.name)],stdin=subprocess.PIPE)
log=[]; segs=[]; n=0
def put(f):
    global n
    if ff: ff.stdin.write(f.tobytes())
    n+=1
def hold(k,label):
    for _ in range(k): put(F.PLATE); log.append(dict(film=n-1,seg=label,order='empty'))
hold(H['before'],'empty')
for si,cid in enumerate(cast):
    c=R[cid]; k=imports[cid]['facts']['contact_index']; h=hashlib.sha256(); st=n
    viol_plate=0; viol_green=0; nfront_over=0; flips=[]
    for i in range(len(c['dependencies']['frames'])):
        f,a,order=F.frame(c,i,k); h.update(f.tobytes())
        diff=(f!=F.PLATE).any(2)
        viol_plate+=int((diff&(a==0)).sum())                 # plate changed where no visitor is
        if order=='behind': viol_green+=int((diff&(F.WALL[...,3]>0.999)).sum())   # any visitor pixel showing over green before contact
        else: nfront_over+=int(((a>0.5)&F.GREEN).sum())
        if log and log[-1].get('order')!=order and log[-1].get('seg')==cid: flips.append(n)
        put(f); log.append(dict(film=n-1,seg=cid,i=i,src_frame=c['dependencies']['frames'][i]['src_frame'],order=order))
    segs.append(dict(slot_pass=si+1,component=cid,film_frames=[st,n-1],contact_index=k,contact_film_frame=st+k,contact_src_frame=c['dependencies']['frames'][k]['src_frame'],
        order_flips_at_film_frames=flips,plate_pixels_changed_outside_visitor_matte=viol_plate,visitor_pixels_over_green_up_to_contact=viol_green,
        visitor_pixels_over_green_after_contact=nfront_over,lowest_row_at_contact=imports[cid]['facts']['lowest_row_at_contact'],threshold_y=F.T,sha256=h.hexdigest()))
    if si<len(cast)-1: hold(H['between'],'empty')
hold(H['after'],'empty')
if ff: ff.stdin.close(); ff.wait()
src_after={p:F.sha(os.path.join(CARD,p)) for p in src_before}
rec=dict(name=A.name,cast=cast,frames=n,seconds=n/24.,plate_sha256=hashlib.sha256(F.PLATE.tobytes()).hexdigest(),imports=imports,segments=segs,
         source_frames_checked=len(src_before),source_frames_changed=sum(src_before[p]!=src_after[p] for p in src_before),log=log)

# ---------------- sound (film only): street bed throughout, the youth's own sync sound in his segment
if ff:
    SR=48000
    def dec(clip):
        p=subprocess.run(['ffmpeg','-v','error','-i',os.path.join(CLIPS,clip+'.mp4'),'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
        return np.frombuffer(p,np.int16).astype(np.float32)/32768.
    el=dec('14c8b94b-5000-5c5d-af14-f107d31f34ef'); N=int(n/24*SR); xf=int(0.25*SR); bed=np.zeros(N+len(el),np.float32); pos=0
    w=np.ones(len(el),np.float32); w[:xf]=np.linspace(0,1,xf); w[-xf:]=np.linspace(1,0,xf)
    while pos<N: bed[pos:pos+len(el)]+=el*w; pos+=len(el)-xf
    bed=bed[:N]; bed[:xf]=el[:xf] if len(el)>=xf else bed[:xf]
    mix=bed*0.8; audio=[dict(what='street bed',clip='14c8b94b (Third Avenue El)',rule='laid end to end with 0.25 s cross-fades, whole scene',gain=0.8)]
    for s in segs:
        c=R[s['component']]
        if c['sound']:
            a=dec(c['clip']); f0=c['dependencies']['frames'][0]['src_frame']; t0=f0/c['src_fps']; L=(s['film_frames'][1]-s['film_frames'][0]+1)/24.
            seg=a[int(t0*SR):int((t0+L)*SR)].copy(); e=int(0.03*SR); seg[:e]*=np.linspace(0,1,e); seg[-e:]*=np.linspace(1,0,e)
            o=int(s['film_frames'][0]/24*SR); mix[o:o+len(seg)]+=seg*0.9
            audio.append(dict(what='sync sound',component=c['id'],source_seconds=[round(t0,3),round(t0+L,3)],film_seconds=[s['film_frames'][0]/24.,(s['film_frames'][1]+1)/24.],gain=0.9,rms=float(np.sqrt((seg**2).mean()))))
    pk=np.abs(mix).max(); mix=mix/max(pk/0.89,1.0)
    win=int(0.5*SR); rms=[float(np.sqrt((mix[i:i+win]**2).mean())) for i in range(0,N-win+1,win)]
    rec['audio']=dict(layers=audio,rms_per_half_second=[round(v,4) for v in rms],min_rms=min(rms),evidence='measured')
    wp=os.path.join(tmp,'a.wav'); wv=wave.open(wp,'wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((mix*32767).astype(np.int16).tobytes()); wv.close()
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(tmp,'v_%s.mp4'%A.name),'-i',wp,'-c:v','copy','-c:a','aac','-b:a','128k','-shortest',os.path.join(CELL,'clip.mp4' if A.name=='film' else 'clip_%s.mp4'%A.name)])
json.dump(rec,open(os.path.join(CELL,'records','run_%s.json'%A.name),'w'),indent=1)
for s in segs: print({k:v for k,v in s.items()})
print('frames',n,'src changed',rec['source_frames_changed'])
