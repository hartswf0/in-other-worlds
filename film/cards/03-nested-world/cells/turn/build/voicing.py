"""Where is the clip's optical track pitched? Autocorrelation periodicity and f0 per 60 ms window. Bursts of high periodicity with a gliding
f0 of 150-190 Hz are what a narrator's voice looks like; nobody here can listen, so this is a measurement, not an identification."""
import numpy as np, wave, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
w=wave.open(f'{CELL}/../../sources/turn/crank.wav'); SR=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
win=int(0.06*SR); hop=int(0.05*SR); rows=[]
for i in range(0,len(a)-win,hop):
    x=(a[i:i+win]-a[i:i+win].mean())[::4]; ac=np.correlate(x,x,'full')[len(x)-1:]; ac/=ac[0]+1e-12
    lo,hi=int(SR/4/400),int(SR/4/80); k=lo+int(np.argmax(ac[lo:hi])); rows.append(dict(t=round(i/SR,2),rms=round(float(np.sqrt((x**2).mean())),3),periodicity=round(float(ac[k]),2),f0=round(SR/4/k)))
v=[r['t'] for r in rows if r['periodicity']>=0.6 and r['rms']>0.04]
json.dump(dict(method=__doc__,voiced_windows_s=v,used_in_paper_section=dict(crank_loop=[0.234,1.034],room=[3.38,3.78]),
   max_periodicity_in_crank_loop=max(r['periodicity'] for r in rows if 0.2<=r['t']<=0.98),max_periodicity_in_room=max(r['periodicity'] for r in rows if 3.38<=r['t']<=3.72),windows=rows),open(f'{CELL}/world/voicing.json','w'))
print('voiced windows',v)
