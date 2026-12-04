# foraged sound only: room bed (Command Performance 1942) + two transients cut by measured onset from another cache clip
import subprocess,numpy as np,json,os,wave
from common import *
L='/home/user/hartswf0/cineosis-lab/lab/clips/'
BED=L+'b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'; TR=L+'45ace48f'
import glob; TR=glob.glob(TR+'*.mp4')[0]
A=os.path.join(SRC,'audio'); os.makedirs(A,exist_ok=True); SR=48000
def dec(p,o,extra=[]):
    subprocess.run(['ffmpeg','-v','error','-y','-i',p]+extra+['-ac','1','-ar',str(SR),'-f','s16le',o],check=True)
    return np.fromfile(o,dtype='<i2').astype(np.float32)/32768
bed=dec(BED,os.path.join(A,'bed.raw'))[:11*SR].copy()
tr=dec(TR,os.path.join(A,'tr.raw'))
# onsets: rise of high-band (>2 kHz) energy in 10 ms hops
hop=480; n=len(tr)//hop
X=np.abs(np.fft.rfft(tr[:n*hop].reshape(n,hop)*np.hanning(hop),axis=1)); hb=X[:,20:].sum(1); lb=X[:,:20].sum(1)+1e-6
rise=hb[1:]/(np.convolve(hb,np.ones(8)/8,'same')[:-1]+1e-3)
order=np.argsort(-rise*(hb[1:]>np.percentile(hb,80)))
picks=[]
for i in order:
    if all(abs(i-j)>60 for j in picks) and (i+1)*hop+int(0.34*SR)<len(tr) and i>2: picks.append(int(i))
    if len(picks)==2: break
T=json.load(open(os.path.join(CELL,'build','timeline.json')))['frames']
f_set=next(x['frame'] for x in T if x['shot']==1 and x['src_frame']>=36)      # cup released on the wheel (src 36)
f_lift=next(x['frame'] for x in T if x['shot']==3 and x['src_frame']>=254)    # cup leaves the wheel (src 254)
mix=bed*1.0; ev=[]
for i,f,gain,nm in ((picks[0],f_set,0.9,'set-down'),(picks[1],f_lift,0.7,'lift')):
    seg=tr[(i+1)*hop-240:(i+1)*hop-240+int(0.32*SR)].copy(); env=np.ones(len(seg)); env[:120]=np.linspace(0,1,120); env[-4800:]=np.linspace(1,0,4800)
    seg=seg*env; pk=np.abs(seg).max()+1e-6; seg=seg/pk*0.5*gain
    s0=int(f/24*SR); mix[s0:s0+len(seg)]+=seg
    ev.append(dict(event=nm,screen_frame=f,time_s=round(f/24,3),source_clip=os.path.basename(TR),source_t_s=round(((i+1)*hop-240)/SR,3),dur_s=0.32,rise_ratio=float(rise[i])))
mix=np.clip(mix,-1,1)
# measured: longest run below -60 dBFS (digital silence check)
q=np.abs(mix)<0.001; run=0;best=0
for v in q: run=run+1 if v else 0; best=max(best,run)
w=wave.open(os.path.join(A,'lift.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
info=dict(bed=dict(clip=os.path.basename(BED),source_t=[0,11.0],gain=1.0,rms_dbfs=round(float(20*np.log10(np.sqrt((bed**2).mean())+1e-9)),1)),transients=ev,longest_run_below_minus60dBFS_s=round(best/SR,3),
  note='transients were chosen by measured high-band onset, not by listening; what object makes them is unknown')
json.dump(info,open(os.path.join(CELL,'build','sound.json'),'w'),indent=1); print(info)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',os.path.join(SRC,'frames-lift','%04d.png'),'-i',os.path.join(A,'lift.wav'),
  '-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','slow','-r','24','-c:a','aac','-b:a','128k','-shortest',os.path.join(CELL,'clip.mp4')],check=True)
