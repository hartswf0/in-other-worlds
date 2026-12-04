#!/usr/bin/env python3
"""Sound: one continuous real room bed (Command Performance, 1942, cache clip b3ef2f32) played forward under the whole scene,
plus three foraged transients cut from the same clip's loudest impact. Nothing synthesized. Writes sources/put-back/sound.wav (git-ignored)."""
from common import *
import subprocess,wave
CLIP='/home/user/hartswf0/cineosis-lab/lab/clips/b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'
raw=subprocess.run(['ffmpeg','-v','error','-i',CLIP,'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(np.float32)/32768; sr=48000
N=13*sr; bed=x[int(0.5*sr):int(0.5*sr)+N].copy()
# loudest short-time onset outside the bed's own stretch if possible
e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); on=np.diff(e,prepend=e[0]); t=int(np.argmax(on[int(13.5*sr):])+13.5*sr) if len(x)>14*sr else int(np.argmax(on))
tr=x[max(t-480,0):t+int(0.30*sr)].copy(); w=np.ones(len(tr)); w[:240]=np.linspace(0,1,240); w[-4800:]=np.linspace(1,0,4800); tr*=w
out=bed*0.9
def put(at,g):
    i=int(at*sr); out[i:i+len(tr)]+=tr[:max(0,min(len(tr),N-i))]*g
put(34/24,0.8)      # (a) the cup lands on its ring
put(134/24,0.35)    # (b) lift
put(216/24,0.8)     # (b) second set-down
out=np.clip(out/max(1,np.abs(out).max()),-1,1)
with wave.open(f'{SRCD}/sound.wav','wb') as wv: wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((out*32767).astype(np.int16).tobytes())
fr=out[:len(out)//2400*2400].reshape(-1,2400); rms=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
sil=0;best=0
for v in rms:
    sil=sil+1 if v<-60 else 0; best=max(best,sil)
info=dict(bed='clip 0.5-13.5 s, forward',transient_source_s=round(t/sr,2),transient_len_s=round(len(tr)/sr,2),rms_db_mean=float(rms.mean()),rms_db_min=float(rms.min()),longest_below_minus60dB_s=best*0.05,clip_len_s=len(x)/sr)
json.dump(info,open(f'{CELL}/state/sound.json','w'),indent=1); print(info)
