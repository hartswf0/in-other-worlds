"""Sound for cell 1 (13.0 s, 48 kHz mono). Foraged pool bed only if it measures clean; everything else handmade and keyed to trace events."""
from common import *
import subprocess, wave, kit, stage
SR = 48000; N = 13 * SR; rng = np.random.default_rng(5); T = kit.KIT['timing']; rep = {}
def lp(x, fc):
    a = math.exp(-2 * math.pi * fc / SR); y = np.empty_like(x); z = 0.0
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (f / fc) ** 2), len(x))
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
# ---- candidate bed: pool track of 652e9a2d (measure, do not trust)
bedsrc = '/home/user/hartswf0/cineosis-lab/lab/clips/652e9a2d-1bf9-57bb-9a49-33397e9432e5.mp4'; tmp = os.path.join(SRC, 'bed_raw.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', bedsrc, '-ac', '1', '-ar', str(SR), tmp]); bed = None
try:
    w = wave.open(tmp); b = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    win = 4096; fl_, ton = [], []
    for i in range(0, len(b) - win, win // 2):
        S = np.abs(np.fft.rfft(b[i:i + win] * np.hanning(win))) ** 2 + 1e-12; f = np.fft.rfftfreq(win, 1 / SR); m = (f > 200) & (f < 4000)
        fl_.append(float(np.exp(np.mean(np.log(S[m]))) / np.mean(S[m]))); sm = np.convolve(S, np.ones(31) / 31, 'same'); ton.append(float(np.max(S[m] / sm[m])))
    env = np.abs(band(b, 300, 3000)); env = env.reshape(-1)[:len(env) // 480 * 480].reshape(-1, 480).mean(1); E = np.abs(np.fft.rfft(env - env.mean())); fe = np.fft.rfftfreq(len(env), 0.01)
    syl = float(E[(fe >= 3) & (fe <= 8)].sum() / (E[(fe > 0.2)].sum() + 1e-9))
    rep['bed_candidate'] = dict(clip='652e9a2d', seconds=round(len(b) / SR, 2), rms_dbfs=round(20 * math.log10(np.sqrt(np.mean(b ** 2)) + 1e-9), 1), spectral_flatness_median=round(float(np.median(fl_)), 3),
                                tonal_peak_ratio_p90=round(float(np.percentile(ton, 90)), 1), syllabic_3_8Hz_share=round(syl, 3))
    clean = np.median(fl_) > 0.25 and np.percentile(ton, 90) < 12 and syl < 0.30
    rep['bed_candidate']['rule'] = 'use only if flatness>0.25 and tonal ratio<12 and syllabic share<0.30'; rep['bed_candidate']['accepted'] = bool(clean)
    if clean:
        reps = int(np.ceil(N / len(b))) + 1; x = np.concatenate([b if i % 2 == 0 else b[::-1] for i in range(reps)])[:N]; bed = x / (np.max(np.abs(x)) + 1e-9) * 0.10
except Exception as e: rep['bed_candidate'] = dict(error=str(e), accepted=False)
out = np.zeros(N, np.float32)
if bed is not None: out += bed; rep['bed'] = 'FORAGED 652e9a2d pool track, forward/backward alternated'
else:
    air = band(rng.standard_normal(N).astype(np.float32), 120, 2500); air = air / np.max(np.abs(air)) * 0.02 * (1 + 0.3 * np.sin(2 * np.pi * 0.21 * np.arange(N) / SR)); out += air; rep['bed'] = 'HANDMADE band-passed noise (air), because the foraged candidate did not measure clean'
def add(x, f): 
    i = int(f / 24.0 * SR); n = min(len(x), N - i); out[i:i + n] += x[:n]
# ---- rung ticks: one at each local maximum of the climber's measured reach (trace length), close shot frames 0-59
climb = sorted(k for k in kit.BY_K if kit.BY_K[k]['event'] == 'climbs'); L = np.array([kit.BY_K[k]['length_src'] for k in climb]); Ls = np.convolve(np.pad(L, 2, mode='edge'), np.ones(5) / 5, 'valid')
ticks = [i for i in range(2, len(L) - 2) if Ls[i] >= Ls[i - 1] and Ls[i] > Ls[i + 1] and Ls[i] >= Ls[i - 2] and Ls[i] >= Ls[i + 2]]
tf = [round(i * 59.0 / (len(climb) - 1), 1) for i in ticks]; rep['rung_ticks_frames'] = tf
for f in tf:
    n = int(0.09 * SR); t = np.arange(n) / SR; add((np.sin(2 * np.pi * 1450 * t) * 0.5 + np.sin(2 * np.pi * 2210 * t) * 0.3 + rng.standard_normal(n) * 0.15) * np.exp(-t * 60) * 0.35, f)
# ---- wind tone: pitch and level follow the fall speed on the trace path (frames 84-236)
f0, f1 = T['flight_from'], 236; n = int((f1 - f0) / 24.0 * SR); tt = np.arange(n) / SR
u = np.clip((tt * 24 * T['src_per_frame']) / 176.0, 0, 1.15); P = kit.KIT['path']; vy = P['VY0'] + 2 * P['BQ'] * u; vx = (P['E'][0] - P['P0'][0]) / P['UEND']; sp = np.sqrt(vx * vx + vy * vy); sp = sp / sp.max()
ph = 2 * np.pi * np.cumsum(180 + 420 * sp ** 1.5) / SR; noise = rng.standard_normal(n).astype(np.float32); wn = band(noise, 300, 3000)
wind = (0.10 * np.sin(ph) + 0.05 * np.sin(2.01 * ph) + 0.5 * wn / np.max(np.abs(wn)) * 0.25) * (0.15 + 0.85 * sp ** 2) * np.clip(tt / 0.3, 0, 1) * np.clip((n / SR - tt) / 0.08, 0, 1)
add(wind.astype(np.float32) * 0.9, f0)
# ---- splash at the frame the head goes in (212): noise burst, low thump, hiss tail
n = int(2.6 * SR); t = np.arange(n) / SR; nz = rng.standard_normal(n).astype(np.float32)
spl = band(nz, 400, 9000) / 3.0 * (np.exp(-t * 3.0) * 0.9 + 0.25 * np.exp(-t * 0.9)) * np.clip(t / 0.02, 0, 1) + 0.6 * np.sin(2 * np.pi * (70 - 25 * t) * t) * np.exp(-t * 9)
add(spl.astype(np.float32) * 0.5, T['splash_from'])
# ---- ring 1 leaves the disc (240): one low soft tone
n = int(2.5 * SR); t = np.arange(n) / SR; add((np.sin(2 * np.pi * 110 * t) + 0.4 * np.sin(2 * np.pi * 165 * t)) * np.exp(-t * 1.6) * np.clip(t / 0.05, 0, 1) * 0.16, T['ring'])
out = np.clip(out, -0.98, 0.98)
# ---- measured: silence intervals
blk = int(0.05 * SR); r = np.array([20 * math.log10(np.sqrt(np.mean(out[i:i + blk] ** 2)) + 1e-12) for i in range(0, N - blk, blk)]); run = mx = 0
for v in r: run = run + 1 if v < -60 else 0; mx = max(mx, run)
def lvl(f, d=12): i = int(f / 24 * SR); return round(20 * math.log10(np.sqrt(np.mean(out[i:i + int(d / 24 * SR)] ** 2)) + 1e-12), 1)
rep.update(longest_below_minus60_s=round(mx * 0.05, 2), min_block_dbfs=round(float(r.min()), 1), peak=round(float(np.max(np.abs(out))), 3), level_before_splash_dbfs=lvl(196), level_at_splash_dbfs=lvl(212), level_at_ring_dbfs=lvl(240), level_end_dbfs=lvl(298))
w = wave.open(os.path.join(SRC, 'sound.wav'), 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
json.dump(rep, open(os.path.join(CELL, 'sound_report.json'), 'w'), indent=1); print(json.dumps(rep))
