"""Cell reach, step 3: sound (14.0 s, 48 kHz mono) and the final clip.
FORAGED room: 14 s of the track of clip 233bd201 (Under Western Stars), the window with the least energy in the
speech band, cut above 350 Hz (declared edit: nobody here can listen, and this removes intelligible speech if any).
HANDMADE: two palm slaps (filtered noise bursts) and seeds in a tin pan (short inharmonic damped partials), numpy.
Nothing is laid while the seed goes in and is let go (cell frames 218-250, 9.1-10.4 s): room only."""
import os, sys, json, subprocess, numpy as np, wave
class signal:      # no scipy here: zero-phase FFT brick-wall filters stand in for butterworth ones
    @staticmethod
    def butter(order, f, kind, fs=None, output=None): return (kind, f, fs)
    @staticmethod
    def sosfilt(spec, x):
        kind, f, fs = spec; X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1.0 / fs)
        if kind == 'low': X[fr > f] = 0
        elif kind == 'high': X[fr < f] = 0
        else: X[(fr < f[0]) | (fr > f[1])] = 0
        return np.fft.irfft(X, len(x))
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); SRC = os.path.abspath(os.path.join(CELL, '..', '..', 'sources', 'reach'))
SR = 48000; DUR = 14.0; n = int(SR * DUR); rng = np.random.default_rng(8)
clip = '/home/user/hartswf0/cineosis-lab/lab/clips/233bd201-4769-5637-9c20-462a82689d3c.mp4'
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
x = np.frombuffer(raw, np.float32).astype(float)
sos_sp = signal.butter(4, [300, 3400], 'bandpass', fs=SR, output='sos'); sp = signal.sosfilt(sos_sp, x) ** 2
hop = SR // 2; best = None
for s in range(0, len(x) - n, hop):
    e = sp[s:s + n].reshape(-1, SR // 10).mean(1); score = e.mean() + e.std()      # low and steady speech-band energy
    if best is None or score < best[0]: best = (score, s)
s0 = best[1]; room = signal.sosfilt(signal.butter(6, 350, 'low', fs=SR, output='sos'), x[s0:s0 + n])
room *= 10 ** (-30 / 20) / (np.sqrt((room ** 2).mean()) + 1e-9)                    # -30 dBFS rms
room[-SR * 2:] *= np.linspace(1, 0.6, SR * 2)                                      # thinner under the bare opening
mix = room.copy()
def slap(t, g):
    m = int(0.12 * SR); b = rng.standard_normal(m) * np.exp(-np.arange(m) / (0.012 * SR))
    b = signal.sosfilt(signal.butter(2, [180, 1400], 'bandpass', fs=SR, output='sos'), b); i = int(t * SR); mix[i:i + m] += g * b / abs(b).max()
def tick(t, g):
    m = int(0.09 * SR); tt = np.arange(m) / SR; f0 = rng.uniform(2300, 3900)
    b = sum(a * np.sin(2 * np.pi * f0 * r * tt + rng.uniform(0, 6)) * np.exp(-tt / d) for r, a, d in ((1, 1, .018), (1.59, .6, .012), (2.71, .4, .008)))
    b += 0.5 * rng.standard_normal(m) * np.exp(-tt / 0.003); i = int(t * SR); mix[i:i + m] += g * b / abs(b).max()
EV = []
# palm on the wall: source frame 40 (palm lands high) -> cell frame 13; source frame 116 (palm lands lower) -> cell frame 74
for t, g in ((13 / 24, 0.22), (74 / 24, 0.12)): slap(t, g); EV.append(dict(what='palm slap', t=round(t, 3), handmade=True))
# seeds in tin: while the fingers are in the pan (shot C, cell frames 101-128), irregular
t = 102 / 24
while t < 128 / 24:
    tick(t, rng.uniform(0.05, 0.14)); EV.append(dict(what='seed tick', t=round(t, 3), handmade=True)); t += rng.uniform(0.07, 0.24)
mix = np.clip(mix, -1, 1)
os.makedirs(SRC, exist_ok=True); wav = os.path.join(SRC, 'reach.wav')
with wave.open(wav, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
# measurements
fr = mix.reshape(-1, SR // 10); rms = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
rel = mix[int(9.1 * SR):int(10.4 * SR)]; rr = room[int(9.1 * SR):int(10.4 * SR)]
meas = dict(room_source_window_s=[round(s0 / SR, 2), round(s0 / SR + DUR, 2)], room_lowpass_hz=350, min_100ms_rms_db=round(float(rms.min()), 1),
            longest_run_below_minus60db_s=0.0 if rms.min() > -60 else 'see rms', energy_above_500hz_in_room_fraction=round(float((signal.sosfilt(signal.butter(4, 500, 'high', fs=SR, output='sos'), room) ** 2).sum() / (room ** 2).sum()), 5),
            release_window_9_1_to_10_4_s_equals_room_only=bool(np.allclose(rel, rr)), events=EV)
json.dump(meas, open(os.path.join(CELL, 'sound.json'), 'w'), indent=1); print(meas['room_source_window_s'], meas['min_100ms_rms_db'], meas['release_window_9_1_to_10_4_s_equals_room_only'], meas['energy_above_500hz_in_room_fraction'])
out = os.path.join(CELL, 'clip.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(SRC, 'frames-out', '%04d.png'), '-i', wav, '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                '-crf', '18', '-preset', 'slow', '-c:a', 'aac', '-b:a', '128k', '-shortest', out], check=True)
print(os.path.getsize(out))
