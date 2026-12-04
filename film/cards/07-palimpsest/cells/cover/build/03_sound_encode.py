"""Sound: the 1942 clip's own track, 0-11 s, continuous, unprocessed apart from 15 ms edge fades. Encode clip.mp4."""
import os,sys,subprocess,wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
wav=os.path.join(SRC,'audio','cell.wav'); fr=os.path.join(SRC,'frames-cover','%04d.png'); out=os.path.join(CELL,'clip.mp4')
subprocess.check_call(['ffmpeg','-v','error','-y','-i',CLIP,'-vn','-t','11','-ac','1','-ar','48000','-af','afade=t=in:d=0.015,afade=t=out:st=10.985:d=0.015',wav])
w=wave.open(wav); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768
win=int(48000*0.25); rms=[float(np.sqrt((a[i:i+win]**2).mean())) for i in range(0,len(a)-win+1,win)]
db=[round(20*np.log10(max(r,1e-9)),1) for r in rms]
zero_run=0; cur=0
for v in a:
    cur=cur+1 if v==0 else 0; zero_run=max(zero_run,cur)
subprocess.check_call(['ffmpeg','-v','error','-y','-framerate','24','-i',fr,'-i',wav,'-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out])
info=dict(source='Command Performance (1942) clip b3ef2f32 own audio track, clip seconds 0.0-11.0, mono 48 kHz; picture runs at 24 fps from 29.97 fps source frames so picture and sound are not in sync frame for frame',
          processing='15 ms fade in/out only', seconds=len(a)/48000, rms_db_per_250ms=db, min_db=min(db), longest_run_of_zero_samples_s=zero_run/48000,
          speech='unknown: the cache index labels this track "sound" by a heuristic; nobody here has listened to it',
          clip_sha256=sha_file(out), clip_bytes=os.path.getsize(out))
json.dump(info,open(os.path.join(CELL,'build','sound.json'),'w'),indent=1)
rl=json.load(open(os.path.join(CELL,'build','render_log.json')))
log('encode',[{'id':'printed_frames_576-839','sha256':sha(''.join(r['sha256'] for r in rl).encode())},{'id':'clip','sha256':sha_file(CLIP)}],[{'id':'clip.mp4','sha256':info['clip_sha256']}],crf=17)
print(info['seconds'],info['min_db'],info['longest_run_of_zero_samples_s'],info['clip_bytes'])
