"""Sound for cell approach (S125 audio frequency records; B5 depth audio). Writes sources/approach/approach.wav and sound.json.
FORAGED: room sound, Under Western Stars clip 233bd201, clip seconds 16.5 to 28.5 (reach used 1.5-15.5, drift 40-53: no stretch reused),
  cut above 350 Hz (FFT-domain 8th-order Butterworth magnitude, zero phase) like the other cells, played once, never looped. It thins by a step each time a group of watchers
  leaves the frame (events.json) and is gone when the last has left.
HANDMADE (numpy): one sine rising an octave, 110 Hz to 220 Hz, exponentially through the whole 12 s (camera.json sine_hz),
  ending on the 220 Hz tone that cell drift settles on; a short paper rustle (band-limited noise, new seed each time) at each sheet passed."""
import os, sys, json, subprocess, numpy as np, wave
def lowpass(x, fc, order=8):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1.0 / 48000); return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** (2 * order)), len(x))
def bandpass(x, f0, f1, order=6):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1.0 / 48000) + 1e-9; return np.fft.irfft(X / np.sqrt(1 + (f / f1) ** (2 * order)) / np.sqrt(1 + (f0 / f) ** (2 * order)), len(x))
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL)); SRC = os.path.join(FILM, 'sources', 'approach')
SR = 48000; N = 12 * SR; CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/233bd201-4769-5637-9c20-462a82689d3c.mp4'; WIN = (16.5, 28.5)
EV = json.load(open(os.path.join(CELL, 'events.json')))['events']; CAM = json.load(open(os.path.join(CELL, 'camera.json')))['families']['straight']['poses']
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(WIN[0]), '-t', str(WIN[1] - WIN[0]), '-i', CLIP, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
room = np.frombuffer(raw, np.float32).astype(np.float64)[:N]; room = np.pad(room, (0, N - len(room)))
room = lowpass(room, 350.0); room *= 10 ** (-30 / 20) / max(np.sqrt((room ** 2).mean()), 1e-9)
t = np.arange(N) / SR
leaves = sorted(e['frame'] / 24.0 for e in EV if 'leaves the frame' in e['event'] and 'shutter' not in e['event'])
levels = [1.0, 0.6, 0.3, 0.0]; g = np.full(N, levels[0])
for i, tl in enumerate(leaves):
    a, b = levels[i], levels[i + 1]; k = np.clip((t - tl) / 0.3, 0, 1); g = np.where(t >= tl, a + (b - a) * k, g)
room *= g
fhz = np.interp(t, [p['t'] for p in CAM], [p['sine_hz'] for p in CAM]); ph = 2 * np.pi * np.cumsum(fhz) / SR
amp = np.interp(t, [0, 0.3, 12.0], [0.0, 0.11, 0.055]); sine = amp * np.sin(ph)
rust = np.zeros(N); cues = []
for i, e in enumerate(e for e in EV if e['event'].startswith('sheet')):
    n = int(0.22 * SR); r = np.random.RandomState(700 + i).randn(n); r = bandpass(r, 1200.0, 5000.0)
    env = np.minimum(np.arange(n) / (0.015 * SR), 1.0) * np.exp(-np.arange(n) / (0.06 * SR)); s0 = int(e['frame'] / 24.0 * SR)
    rust[s0:s0 + n] += 0.035 * r * env / np.abs(r).max(); cues.append(dict(what='paper rustle (handmade)', event=e['event'], t=round(e['frame'] / 24.0, 3)))
mix = room + sine + rust; peak = float(np.abs(mix).max())
w = wave.open(os.path.join(SRC, 'approach.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
# ---- measured on the mixed signal ----
def peak_hz(seg):
    sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 8 * len(seg))); fr = np.fft.rfftfreq(8 * len(seg), 1 / SR); m = (fr > 90) & (fr < 260); return float(fr[m][np.argmax(sp[m])])
track = []
for s in range(12):
    seg = mix[int((s + 0.25) * SR): int((s + 0.75) * SR)]; lo = lowpass(seg, 80.0)        # below the sine: room only
    track.append(dict(t=s + 0.5, sine_hz_measured=round(peak_hz(seg), 1), sine_hz_program=round(float(np.interp(s + 0.5, t, fhz)), 1),
                      rms_db=round(20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-12), 1), room_below_80hz_rms_db=round(20 * np.log10(np.sqrt((lo ** 2).mean()) + 1e-12), 1), room_gain=round(float(np.interp(s + 0.5, t, g)), 2)))
win = int(0.1 * SR); r100 = [20 * np.log10(np.sqrt((mix[i:i + win] ** 2).mean()) + 1e-12) for i in range(0, N - win, win)]
json.dump(dict(room=dict(source='233bd201', window_s=WIN, lowpass_hz=350, played_once=True, gain_steps=[dict(t=round(tl, 3), to=levels[i + 1]) for i, tl in enumerate(leaves)]),
               sine=dict(from_hz=110.0, to_hz=220.0, law='exponential, phase-continuous', level=[0.11, 0.055], measured_rising_every_second=bool(all(b['sine_hz_measured'] > a['sine_hz_measured'] for a, b in zip(track, track[1:])))),
               cues=cues, peak=round(peak, 4), min_100ms_rms_db=round(min(r100), 1), longest_run_below_minus60db_s=0.0 if min(r100) > -60 else None, track=track,
               evidence='measured on the wav by FFT and rms; nobody has listened to it'), open(os.path.join(CELL, 'sound.json'), 'w'), indent=1)
print(json.dumps(track)); print('peak', peak, 'min100ms', min(r100))
