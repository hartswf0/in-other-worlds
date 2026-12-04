"""Sound for cell chorus (12.0 s, 48 kHz mono). All HANDMADE and computed from the trace:
one sine partial per outline whose audio phase is 2*pi*K*C_i(t) (the instance's own unwrapped dive phase, sped up K = f0*T/24 times),
so frequency = f0 * d(phase)/d(tau): 330 Hz and 220 Hz carriers, spread while the fan opens/closes (beats), exact 3:2 at the reunion.
The filled body sounds the fundamental (110 Hz). Bed, splash and ring tone follow cell 1's recipe (its foraged bed candidate failed measurement)."""
from score import *
import wave
p = load_params(); corpus = load_corpus(); SR = 48000; N = NF * SR // 24; rng = np.random.default_rng(54); rep = {}
tr = compute(p, corpus); Fr = reunion_frame(p); t = np.arange(N) / SR; fpos = t * 24.0; tau = (fpos - p['t0']) / p['T']; out = np.zeros(N)
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
air = band(rng.standard_normal(N), 120, 2500); out += air / np.max(np.abs(air)) * 0.02 * (1 + 0.3 * np.sin(2 * np.pi * 0.21 * t))
K = p['f0_hz'] * p['T'] / 24.0; q = p['env_peak']; tc = np.clip(tau, 0, 1)
x1 = np.clip(tc / q, 0, 1); x2 = np.clip((tc - q) / (1 - q), 0, 1); e = np.where(tc < q, x1 * x1 * (3 - 2 * x1), 1 - x2 * x2 * (3 - 2 * x2)); e[(tau <= 0) | (tau >= 1)] = 0
active = (tau >= 0) & (tau <= 1); tail = np.exp(-np.clip(tau - 1, 0, None) * p['T'] / 24.0 * 5.0)
wid = np.zeros((p['n_instances'], NF))
for st in tr:
    for inst in st['instances']: wid[inst['i'], st['frame']] = inst['width']
for i in range(p['n_instances']):
    n = p['rate_A'] if group(i) == 'A' else p['rate_B']; C = n * tc + delta(i, p) * e
    a = np.interp(fpos, np.arange(NF), wid[i]); a = np.where(tau > 1, tail, a) * np.clip(tau * p['T'] / 6.0, 0, 1)
    out += 0.030 * a * np.sin(2 * np.pi * K * C + 2 * np.pi * n * p['f0_hz'] * np.clip(tau - 1, 0, None) * p['T'] / 24.0)
# the filled body: the fundamental, from the let-go to the entry; level follows its fall speed
ent = p['splash_from']; tb = np.clip(tau, 0, (ent - p['t0']) / p['T']); kb = p['k0'] + tb * (p['kR'] - p['k0']); u = (kb - 300) / 176.0
P_ = kit.KIT['path']; vy = P_['VY0'] + 2 * P_['BQ'] * u; vx = (P_['E'][0] - P_['P0'][0]) / P_['UEND']; sp = np.sqrt(vx * vx + vy * vy); sp = sp / sp.max()
gate = np.clip((fpos - p['t0']) / 6.0, 0, 1) * np.clip((ent + 2 - fpos) / 2.0, 0, 1)
out += (0.10 * np.sin(2 * np.pi * K * tb) + 0.03 * np.sin(4 * np.pi * K * tb)) * (0.35 + 0.65 * sp ** 2) * gate
def add(x, f):
    i = int(f / 24.0 * SR); n = min(len(x), N - i); out[i:i + n] += x[:n]
n = int(2.6 * SR); ts = np.arange(n) / SR; nz = rng.standard_normal(n)
add((band(nz, 400, 9000) / 3.0 * (np.exp(-ts * 3.0) * 0.9 + 0.25 * np.exp(-ts * 0.9)) * np.clip(ts / 0.02, 0, 1) + 0.6 * np.sin(2 * np.pi * (70 - 25 * ts) * ts) * np.exp(-ts * 9)) * 0.5, ent)
n = int(2.0 * SR); ts = np.arange(n) / SR; add((np.sin(2 * np.pi * 110 * ts) + 0.4 * np.sin(2 * np.pi * 165 * ts)) * np.exp(-ts * 1.6) * np.clip(ts / 0.05, 0, 1) * 0.16, p['ring'])
out = np.clip(out, -0.98, 0.98)
# ---- measured
blk = int(0.05 * SR); r = np.array([20 * math.log10(np.sqrt(np.mean(out[i:i + blk] ** 2)) + 1e-12) for i in range(0, N - blk, blk)]); run = mx = 0
for v in r: run = run + 1 if v < -60 else 0; mx = max(mx, run)
def spec(f, win=0.4):
    i = int(f / 24.0 * SR) - int(win * SR); x = out[i:i + int(win * SR)] * np.hanning(int(win * SR)); S = np.abs(np.fft.rfft(x, 8 * len(x))) ** 2; fr = np.fft.rfftfreq(8 * len(x), 1 / SR); res = {}
    for name, lo, hi in (('B_around_220', 150, 275), ('A_around_330', 276, 420)):
        m = (fr >= lo) & (fr <= hi); pw = S[m] / S[m].sum(); mu = float((fr[m] * pw).sum()); res[name] = dict(peak_hz=round(float(fr[m][np.argmax(S[m])]), 2), centroid_hz=round(mu, 2), rms_bandwidth_hz=round(float(np.sqrt(((fr[m] - mu) ** 2 * pw).sum())), 2))
    res['peak_ratio_A_over_B'] = round(res['A_around_330']['peak_hz'] / res['B_around_220']['peak_hz'], 4); return res
cross = p['t0'] + p['T'] // 2
rep.update(longest_below_minus60_s=round(mx * 0.05, 2), min_block_dbfs=round(float(r.min()), 1), peak=round(float(np.max(np.abs(out))), 3), K_cycles_per_dive_cycle=K,
           spectrum_ending_at_crossing=dict(frame=cross + 5, **spec(cross + 5)), spectrum_ending_at_reunion=dict(frame=Fr, **spec(Fr)), spectrum_just_after_reunion=dict(frame=Fr + 8, **spec(Fr + 8, 0.3)),
           events=dict(partials_from=p['t0'], reunion=Fr, splash=ent, ring_tone=p['ring']), bed='HANDMADE band-passed noise; cell 1 measured the foraged pool track (652e9a2d) and rejected it (flatness 0.026, tonal ratio 16.4)',
           label='measured on the rendered samples; nobody listened')
w = wave.open(os.path.join(SRC, 'sound.wav'), 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
json.dump(rep, open(os.path.join(CELL, 'sound.json'), 'w'), indent=1); print(json.dumps(rep, indent=0)[:1800])
