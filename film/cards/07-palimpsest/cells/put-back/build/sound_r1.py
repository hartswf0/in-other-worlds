#!/usr/bin/env python3
"""Sound r1: the real room bed only (Command Performance, 1942, cache clip b3ef2f32, 0.5-13.5 s, forward). The three press-lid transients of r0
are removed: a lid slam is not a cup on a wheel, and no ceramic-on-wood recording was found in time. Nothing synthesized."""
from common import *
import subprocess,wave
CLIP='/home/user/hartswf0/cineosis-lab/lab/clips/b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'
raw=subprocess.run(['ffmpeg','-v','error','-i',CLIP,'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(np.float32)/32768; sr=48000
out=x[int(0.5*sr):int(13.5*sr)]*0.9
with wave.open(f'{SRCD}/sound.wav','wb') as wv: wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes())
fr=out[:len(out)//2400*2400].reshape(-1,2400); rms=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
sil=best=0
for v in rms:
    sil=sil+1 if v<-60 else 0; best=max(best,sil)
info=dict(revision='r1',bed='clip b3ef2f32 0.5-13.5 s, forward, gain 0.9',transients='none',rms_db_mean=float(rms.mean()),rms_db_min=float(rms.min()),rms_db_max=float(rms.max()),longest_below_minus60dB_s=best*0.05,evidence='measured from samples; not listened to')
json.dump(info,open(f'{CELL}/state/sound.json','w'),indent=1); print(info)
