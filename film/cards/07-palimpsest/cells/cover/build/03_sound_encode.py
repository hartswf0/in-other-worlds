"""Sound. The 1942 clip's own track is narration (inspected spectrally, see speech_scan), so it is NOT used. Bed: the optical track of cache clip acefc60e, 0-11 s, gain only. Encode clip.mp4."""
import os,sys,subprocess,wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
wav=os.path.join(SRC,'audio','cell.wav'); fr=os.path.join(SRC,'frames-cover','%04d.png'); out=os.path.join(CELL,'clip.mp4')
GAIN_DB=14
subprocess.check_call(['ffmpeg','-v','error','-y','-i',BED_CLIP,'-vn','-t','11','-ac','1','-ar','48000','-af','volume=%ddB,afade=t=in:d=0.015,afade=t=out:st=10.985:d=0.015'%GAIN_DB,wav])
def speech_scan(path):
    """spectral inspection, not listening: per 0.5 s window, (a) level, (b) harmonicity = peak of the normalised autocorrelation at lags of 70-350 Hz, (c) how much the pitch lag moves between adjacent 32 ms frames. Voiced speech: strong harmonicity with a gliding pitch, in bursts."""
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-vn','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(np.float64)/32768; n=256; rows=[]
    fr=[x[i:i+n]*np.hanning(n) for i in range(0,len(x)-n,n)]
    har=[]; 
    for f in fr:
        ac=np.correlate(f,f,'full')[n-1:]; 
        if ac[0]<1e-9: har.append((0.0,0)); continue
        seg=ac[23:115]/ac[0]; har.append((float(seg.max()),int(seg.argmax())+23))
    per=int(0.5*8000/n); out=[]
    for i in range(0,len(fr)-per+1,per):
        h=[a for a,_ in har[i:i+per]]; lag=[b for a,b in har[i:i+per] if a>0.5]
        lev=20*np.log10(max(np.sqrt(np.mean(x[i*n:(i+per)*n]**2)),1e-9))
        out.append(dict(t=round(i*n/8000,2),rms_db=round(float(lev),1),voiced_frames=int(sum(a>0.5 for a in h)),of=per,distinct_pitch_lags=len(set(lag))))
    return out
scan_1942=speech_scan(CLIP); scan_bed=speech_scan(wav)
w=wave.open(wav); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768
win=int(48000*0.25); rms=[float(np.sqrt((a[i:i+win]**2).mean())) for i in range(0,len(a)-win+1,win)]
db=[round(20*np.log10(max(r,1e-9)),1) for r in rms]
zero_run=0; cur=0
for v in a:
    cur=cur+1 if v==0 else 0; zero_run=max(zero_run,cur)
subprocess.check_call(['ffmpeg','-v','error','-y','-framerate','24','-i',fr,'-i',wav,'-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out])
info=dict(source='optical sound track of cache clip acefc60e (The Unique Contribution, Part II, 1959), clip seconds 0.0-11.0, mono 48 kHz: steady track hiss with a low hum; a bed, not synchronous sound. It is not the sound of the pour: no recording of this pour exists in the cache without the narrator over it',
          processing='gain +%d dB, 15 ms fade in/out; nothing else'%GAIN_DB,
          rejected=dict(what='Command Performance (1942) clip b3ef2f32 own track (used in r0)',why='spectral inspection: harmonic stacks with gliding pitch in four bursts, about 1.6-3.2 s, 3.7-7.0 s, 7.7-9.3 s and 10.4-18 s (spectrogram and the per-window scan below). That is a narrator. Its only speech-free stretches are 0-1.6 s (with steady tones, probably music), 7.0-7.7 s and 9.3-10.4 s: too short for an 11 s bed without looping',scan_per_500ms=scan_1942),
          bed_scan_per_500ms=scan_bed,
          lock='the bed is not event-locked to picture and makes no claim to be; the cell has no sync sound', seconds=len(a)/48000, rms_db_per_250ms=db, min_db=min(db), longest_run_of_zero_samples_s=zero_run/48000,
          speech='bed: 0 windows with voiced frames expected; see bed_scan_per_500ms (measured). Nobody has listened to it.',
          clip_sha256=sha_file(out), clip_bytes=os.path.getsize(out))
json.dump(info,open(os.path.join(CELL,'build','sound.json'),'w'),indent=1)
rl=json.load(open(os.path.join(CELL,'build','render_log.json')))
log('encode',[{'id':'printed_frames_576-839','sha256':sha(''.join(r['sha256'] for r in rl).encode())},{'id':'bed_clip_acefc60e','sha256':sha_file(BED_CLIP)}],[{'id':'clip.mp4','sha256':info['clip_sha256']}],crf=17)
print(info['seconds'],info['min_db'],info['longest_run_of_zero_samples_s'],info['clip_bytes'])
