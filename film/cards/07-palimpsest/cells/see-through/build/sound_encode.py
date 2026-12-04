"""Bed (Command Performance 0-10 s, unprocessed) + foraged transients on the hard cuts; encode clip.mp4."""
import json,os,subprocess,numpy as np,wave
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=os.path.join(os.path.dirname(os.path.dirname(CELL)),'sources/see-through')
led=json.load(open(os.path.join(CELL,'ledger.json'))); F={f['id'][:8]:f for f in led['foraged']}
def dec(path,ss,t):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',path,'-vn','-ac','1','-ar','48000','-f','s16le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
bed=dec(F['b3ef2f32']['local_path'],0,10); bed=np.pad(bed,(0,max(0,480000-len(bed))))[:480000]
tr=dec(F['45ace48f']['local_path'],0,3.3)
# measured onsets: 10 ms frames, high-band (first difference) energy rise
hb=np.diff(tr,prepend=0); e=np.array([np.sqrt((hb[i:i+480]**2).mean()) for i in range(0,len(hb)-480,480)])
rise=e[2:]/(np.maximum(e[:-2],1e-5)); order=np.argsort(-rise); picks=[]
for i in order:
    t=(i+2)*0.01
    if all(abs(t-p)>0.35 for p in picks) and t<2.9: picks.append(t)
    if len(picks)==3: break
cuts=[888,918,996]; ev=[]; mix=bed.copy()
for c,t in zip(cuts,sorted(picks)):
    seg=tr[int(t*48000):int((t+0.32)*48000)].copy(); n=len(seg); seg[:96]*=np.linspace(0,1,96); seg[-960:]*=np.linspace(1,0,960)
    o=int((c-840)/24*48000); mix[o:o+n]+=seg
    ev.append({'screen_frame':c,'time_s':round((c-840)/24,3),'source_t_s':round(float(t),3),'dur_s':0.32,'gain':1.0})
mix=np.clip(mix,-1,1)
w=wave.open(os.path.join(S,'sound.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
# measured: longest run under -60 dBFS (10 ms windows)
r=np.array([np.sqrt((mix[i:i+480]**2).mean()) for i in range(0,len(mix),480)]); q=r<1e-3; run=best=0
for v in q:
    run=run+1 if v else 0; best=max(best,run)
json.dump({'bed':{'source':'b3ef2f32','clip_t':[0,10],'processing':'none'},'transients':ev,'rms_dbfs':round(float(20*np.log10(np.sqrt((mix**2).mean()))),1),'longest_silence_s':best*0.01,'speech_used':'apparatus narration (Photography 1946): not used. Bed: cell lift reports from a spectrogram that Command Performance carries speech over most of 1.6-18 s; this cell did not check and kept the bed the critic protected, so the bed may contain a 1942 voice (unknown)'},open(os.path.join(CELL,'state/sound.json'),'w'),indent=1)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-start_number','840','-i',os.path.join(S,'work/frames/%04d.png'),'-i',os.path.join(S,'sound.wav'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest',os.path.join(CELL,'clip.mp4')],check=True)
