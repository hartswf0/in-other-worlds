"""Sound for cell 'put'. All FORAGED; placement is HANDMADE from the runtime's event log.
bed: All My Babies (1953) room tone, two quiet stretches, +18 dB, hard audio cut at the picture cut (2.5 s).
contacts: one pan/utensil knock from Toute La Bande ep. 9 (1970) clip d2156bef at 15.33-15.65 s, placed at every
'contact' event in logs/events.json, gain following the logged impact speed. No synthesis, no speech stretch used."""
import json, os, subprocess, numpy as np, wave, math
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CARD=os.path.dirname(os.path.dirname(CELL))
SR=48000; DUR=276/24.0
clips={c['id'][:8]:c for c in json.load(open(os.path.join(CARD,'sources','clips.json')))}
def cut(cid,t0,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(dur),'-i',clips[cid]['media']['clip'],'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True)
    return np.frombuffer(p.stdout,np.int16).astype(np.float32)/32768
def main():
    out=np.zeros(int(DUR*SR),np.float32); g=10**(18/20.0); plan=[]
    a=cut('6d8ef29d',12.30,2.5); n=min(len(a),int(2.5*SR)); out[:n]=a[:n]*g
    plan.append({'clip':'6d8ef29d','src_t':[12.30,14.80],'at':0.0,'gain_db':18,'role':'room tone under the POTTERY shot'})
    b=cut('156dc09e',0.30,9.0); n0=int(2.5*SR); n=min(len(b),len(out)-n0); out[n0:n0+n]=b[:n]*g
    plan.append({'clip':'156dc09e','src_t':[0.30,9.30],'at':2.5,'gain_db':18,'role':'room tone under the paper stage'})
    k=cut('d2156bef',15.33,0.32); k[-480:]*=np.linspace(1,0,480); pk=float(np.abs(k).max())
    ev=json.load(open(os.path.join(CELL,'logs','events.json')))
    for e in ev:
        if e['event']!='contact': continue
        db=max(-34.0,min(0.0,20*math.log10(e['speed']/393.0)))+ (0 if e['object']=='ochre' else -12)
        amp=(0.5/pk)*10**(db/20.0); i=int(((60+e['tick'])/24.0)*SR); m=min(len(k),len(out)-i)
        if m>0: out[i:i+m]+=k[:m]*amp
        plan.append({'clip':'d2156bef','src_t':[15.33,15.65],'at':round((60+e['tick'])/24.0,3),'gain_db':round(20*math.log10(amp),1),'role':'contact: %s, impact %.0f px/s (tick %d)'%(e['object'],e['speed'],e['tick'])})
    out=np.clip(out,-0.98,0.98)
    w=wave.open(os.path.join(CARD,'sources','put','put.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
    win=int(0.25*SR); rms=[float(20*np.log10(np.sqrt((out[i:i+win]**2).mean())+1e-9)) for i in range(0,len(out)-win+1,win)]
    json.dump({'plan':plan,'rms_db_per_250ms':[round(x,1) for x in rms],'min_rms_db':round(min(rms),1)},open(os.path.join(CELL,'logs','sound.json'),'w'),indent=1)
    print('min rms dB',min(rms),'contacts',sum(1 for p in plan if p['clip']=='d2156bef'))
main()
