# REPAIR r1. Foraged sound only, one source whose cause is on its picture: All My Babies (1953), clip 156dc09e, 0-9.8 s:
# an overhead shot of hands setting a small jar into a cloth-lined tray in a quiet room. No speech in that stretch
# (spectrogram inspected: no harmonic stacks before 10.6 s; the r0 bed, Command Performance 0-11 s, WAS narration and is dropped).
import subprocess,numpy as np,json,os,wave,glob
from common import *
L='/home/user/hartswf0/cineosis-lab/lab/clips/'
SRCCLIP=glob.glob(L+'156dc09e*.mp4')[0]
A=os.path.join(SRC,'audio'); os.makedirs(A,exist_ok=True); SR=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRCCLIP,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout,'<i2').astype(np.float32)/32768
def cut(t0,t1): return x[int(t0*SR):int(t1*SR)].copy()
GAIN=10**(22/20.)            # one fixed gain for everything from this clip (bed RMS about -50 dBFS in the source)
XF=int(0.06*SR)
a=cut(1.55,9.75); b=cut(1.95,4.90)                    # room: 8.2 s, then 2.86 s of the same room again, 60 ms linear crossfade
r=np.linspace(0,1,XF,dtype=np.float32)
bed=np.concatenate([a[:-XF],a[-XF:]*(1-r)+b[:XF]*r,b[XF:]])[:11*SR]; assert len(bed)==11*SR
T=json.load(open(os.path.join(CELL,'build','timeline.json')))['frames']
f_set=next(v['frame'] for v in T if v['shot']==1 and v['src_frame']>=36)      # cup released on the wheel (src 36)
f_lift=next(v['frame'] for v in T if v['shot']==4 and v['src_frame']>=252)    # cup foot off the wheel (src 252)
mix=bed*GAIN; ev=[]
# transients: the two loudest onsets of the hand-and-jar shot (measured 1.145 s and 0.385 s), 0.40 s each, same gain as the bed
for t_on,f,nm,tg in ((1.145,f_set,'set-down',0.6),(0.385,f_lift,'lift',1.5)):
    seg=cut(t_on-0.03,t_on+0.37); env=np.ones(len(seg),np.float32); env[:240]=np.linspace(0,1,240); env[-4800:]=np.linspace(1,0,4800)
    seg=seg*env*GAIN*tg; s0=int(f/24*SR)-int(0.03*SR); mix[s0:s0+len(seg)]+=seg
    ev.append(dict(event=nm,screen_frame=f,time_s=round(f/24,3),source_clip=os.path.basename(SRCCLIP),source_t_s=[round(t_on-0.03,3),round(t_on+0.37,3)],onset_s=t_on,gain_db=round(float(22+20*np.log10(tg)),1),peak_dbfs=round(float(20*np.log10(np.abs(seg).max()+1e-9)),1)))
clipped=int((np.abs(mix)>1).sum()); mix=np.clip(mix,-1,1)
q=np.abs(mix)<0.001; run=0;best=0
for v in q: run=run+1 if v else 0; best=max(best,run)
w=wave.open(os.path.join(A,'lift.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
info=dict(bed=dict(clip=os.path.basename(SRCCLIP),source_t=[[1.55,9.75],[1.95,4.90]],crossfade_s=0.06,gain_db=22,rms_dbfs=round(float(20*np.log10(np.sqrt((mix**2).mean())+1e-9)),1)),
  transients=ev,clipped_samples=clipped,longest_run_below_minus60dBFS_s=round(best/SR,3),
  identification='spectrogram and picture inspected, not listened to: see proof.md. Cause of the two onsets = hand handling a small jar at the tray edge, on picture within +-0.2 s of each onset (perceptually judged from frames); the exact contact frame is not resolved.')
json.dump(info,open(os.path.join(CELL,'build','sound.json'),'w'),indent=1); print(info)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',os.path.join(SRC,'frames-lift','%04d.png'),'-i',os.path.join(A,'lift.wav'),
  '-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','slow','-r','24','-c:a','aac','-b:a','128k','-shortest',os.path.join(CELL,'clip.mp4')],check=True)
# spectrogram of the delivered track, for the record (git-ignored)
subprocess.run(['ffmpeg','-v','error','-y','-i',os.path.join(A,'lift.wav'),'-lavfi','showspectrumpic=s=1600x300:legend=0:scale=log:stop=8000',os.path.join(SRC,'lift-spec.png')],check=True)
