"""Sound. Foraged first: measure the boys' clip at their own splashes with the rule cell 1 stated; use it only if it measures clean.
Everything else HANDMADE synthesis tied to executed events in trace.json. Writes sources/other-bodies/scene.wav, ../sound.json and ../clip.mp4."""
from common import *
import wave, subprocess, itertools
SR = 48000; tr = json.load(open(os.path.join(CELL, 'trace.json'))); ev = tr['events']; N = 288
w = wave.open(os.path.join(SRC, 'clip.wav')); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
def measure(seg):
    n = 2048; fr = [seg[i:i + n] * np.hanning(n) for i in range(0, len(seg) - n, n // 2)]; P = np.abs(np.fft.rfft(np.array(fr), axis=1)) ** 2 + 1e-12
    fl = float(np.median(np.exp(np.mean(np.log(P[:, 4:256]), 1)) / np.mean(P[:, 4:256], 1))); ton = float(np.percentile(P[:, 4:256].max(1) / np.median(P[:, 4:256], 1), 90))
    env = np.abs(seg); env = np.convolve(env, np.ones(480) / 480, 'same')[::480]; E = np.abs(np.fft.rfft(env - env.mean())) ** 2; fq = np.fft.rfftfreq(len(env), 0.01)
    return dict(seconds=round(len(seg) / SR, 2), rms_dbfs=round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)), 1), spectral_flatness_median=round(fl, 3), tonal_peak_ratio_p90=round(ton, 1), syllabic_3_8Hz_share=round(float(E[(fq >= 3) & (fq <= 8)].sum() / (E[fq > 0.5].sum() + 1e-12)), 3))
wins = {'boy A splash (src frames 48-66)': (48, 66), 'boy B splash (114-132)': (114, 132), 'boy C splash (177-195)': (177, 195)}
rep = {}
for k, (a, b) in wins.items():
    m = measure(x[int(a / 29.97 * SR):int(b / 29.97 * SR)]); m['accepted'] = bool(m['spectral_flatness_median'] > 0.25 and m['tonal_peak_ratio_p90'] < 12 and m['syllabic_3_8Hz_share'] < 0.30); rep[k] = m
use_foraged = [k for k in rep if rep[k]['accepted']]
rng = np.random.RandomState(14); T = N / 24.0; n = int(T * SR); t = np.arange(n) / SR; out = np.zeros(n, np.float32)
def bp(noise, lo, hi):
    X = np.fft.rfft(noise); f = np.fft.rfftfreq(len(noise), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(noise)).astype(np.float32)
bed = bp(rng.randn(n), 180, 2400); bed *= 0.035 * (1 + 0.25 * np.sin(2 * np.pi * 0.21 * t)) / (np.abs(bed).max() + 1e-9) * 3; out += bed          # air bed, continuous
def add(sig, f): i = int(f / 24.0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i]
def knock(f0, amp, dur=0.16):       # plank knock: damped wooden partials + a short contact click
    tt = np.arange(int(dur * SR)) / SR; return amp * (np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * 38) + 0.5 * np.sin(2 * np.pi * f0 * 2.76 * tt) * np.exp(-tt * 60) + 0.25 * rng.randn(len(tt)) * np.exp(-tt * 400)).astype(np.float32)
for f in ev['steps']: add(knock(150, 0.22), f)
for f in ev['knocks']: add(knock(118, 0.34, 0.22), f)
for f in ev['twang']:               # the plank springs back after the take-off: a falling low tone
    tt = np.arange(int(0.5 * SR)) / SR; add((0.3 * np.sin(2 * np.pi * (70 + 30 * np.exp(-tt * 6)) * tt) * np.exp(-tt * 7) * (1 + 0.5 * np.sin(2 * np.pi * 11 * tt))).astype(np.float32), f)
tl = tr['timeline']; a, b = tl['flight'], tl['splash']                                                              # air tone rising with the fall, as in run 1
tt = np.arange(int((b - a) / 24.0 * SR)) / SR; u = tt / tt[-1]; add((0.05 * u * np.sin(2 * np.pi * np.cumsum(260 + 420 * u ** 2) / SR)).astype(np.float32), a)
if use_foraged:
    k = use_foraged[0]; a0, b0 = wins[k]; seg = x[int(a0 / 29.97 * SR):int(b0 / 29.97 * SR)].copy(); seg *= 0.5 / (np.abs(seg).max() + 1e-9); fade = np.linspace(1, 0, len(seg)) ** 0.5; add(seg * fade, tl['splash'])
else:
    tt = np.arange(int(1.6 * SR)) / SR; sp = bp(rng.randn(len(tt)), 300, 7000); sp /= np.abs(sp).max(); add((0.55 * sp * (np.exp(-tt * 3.2) * (1 - np.exp(-tt * 90)))).astype(np.float32), tl['splash'])
    add((0.4 * np.sin(2 * np.pi * 62 * tt) * np.exp(-tt * 9)).astype(np.float32), tl['splash'])
tt = np.arange(int(0.9 * SR)) / SR; add((0.07 * np.sin(2 * np.pi * 196 * tt) * np.exp(-tt * 3) * (1 - np.exp(-tt * 30))).astype(np.float32), tl['ring'])       # ring 2: one low partial
out = np.clip(out, -0.95, 0.95); blk = [float(20 * np.log10(np.sqrt(np.mean(out[i:i + 2400] ** 2)) + 1e-9)) for i in range(0, n - 2400, 2400)]
ww = wave.open(os.path.join(SRC, 'scene.wav'), 'w'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes((out * 32767).astype(np.int16).tobytes()); ww.close()
json.dump(dict(foraged_candidate='652e9a2d own track at the three splashes', rule='use only if flatness>0.25 and tonal ratio<12 and syllabic share<0.30 (the rule cell 1 stated; measured here on 94 Hz - 6 kHz because the track is band-limited)', windows=rep, foraged_used=bool(use_foraged),
               handmade=['air bed: band-passed seeded noise 180-2400 Hz', 'footfalls: damped partials 150 Hz at trace steps %s' % ev['steps'], 'plank knocks 118 Hz at %s' % ev['knocks'], 'plank spring tone at %s' % ev['twang'], 'air tone rising through flight+entry', 'splash: noise burst 300-7000 Hz + 62 Hz thump at frame %d' % tl['splash'], 'ring tone 196 Hz at frame %d' % tl['ring']],
               min_block_dbfs=round(min(blk), 1), longest_below_minus60_s=round(0.05 * max([0] + [sum(1 for _ in g) for k, g in itertools.groupby(blk, lambda v: v < -60) if k]), 2), peak=round(float(np.abs(out).max()), 3)), open(os.path.join(CELL, 'sound.json'), 'w'), indent=1)
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(SRC, 'frames-scene', '%04d.png'), '-i', os.path.join(SRC, 'scene.wav'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow', '-c:a', 'aac', '-b:a', '128k', '-shortest', os.path.join(CELL, 'clip.mp4')])
print(json.dumps(rep), use_foraged, min(blk))
