"""HANDMADE sound from the executed trace (numpy, seed 5). Bed: cell 1's handmade air bed formula (the editor's continuous bed is meant to
replace it). Wind tone: cell 1's wind formula driven by the BRANCH body's speed, from the let-go until the body's centroid passes the bottom
paper edge, then cut. A foot knock at the let-go. No splash and no ring tone: the branch has neither event."""
import json, os, math, wave, numpy as np
import engine as E
SR = 48000; N = 288 * SR // 24; rng = np.random.default_rng(5)
hist = json.load(open(os.path.join(E.CELL, 'history.json'))); r2 = hist['revisions'][1]; s = r2['deed']['horizontal_push_speed_scale']
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
out = np.zeros(N, np.float32)
air = band(rng.standard_normal(N).astype(np.float32), 120, 2500); out += air / np.max(np.abs(air)) * 0.02 * (1 + 0.3 * np.sin(2 * np.pi * 0.21 * np.arange(N) / SR))
t_edge = E.t_at_y(960.0); f0 = E.DEED; n = int(t_edge / 24.0 * SR); tt = np.arange(n) / SR; t = tt * 24
sp = np.hypot(s * E.M['vx'], E.M['vy0'] + E.M['g'] * t); ref = math.hypot(E.M['vx'], E.M['vy0'] + E.M['g'] * E.T_CROSS); sp = sp / ref     # 1.0 = run 1's speed at the disc
ph = 2 * np.pi * np.cumsum(180 + 420 * np.minimum(sp, 1.6) ** 1.5) / SR; wn = band(rng.standard_normal(n).astype(np.float32), 300, 3000)
wind = (0.10 * np.sin(ph) + 0.05 * np.sin(2.01 * ph) + 0.5 * wn / np.max(np.abs(wn)) * 0.25) * (0.15 + 0.85 * np.minimum(sp, 1.25) ** 2) * np.clip(tt / 0.3, 0, 1) * np.clip((n / SR - tt) / 0.015, 0, 1)
i = int(f0 / 24 * SR); out[i:i + n] += (wind * 0.9).astype(np.float32)[:N - i]
d = np.arange(int(0.12 * SR)) / SR; out[i:i + len(d)] += (0.3 * np.sin(2 * np.pi * (95 * d - 120 * d * d)) * np.exp(-d * 38)).astype(np.float32)
out = np.clip(out, -0.98, 0.98)
w = wave.open(os.path.join(E.SRC, 'scene.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes()); w.close()
blk = SR // 20; db = np.array([20 * math.log10(np.sqrt(np.mean(out[k:k + blk] ** 2)) + 1e-12) for k in range(0, N - blk, blk)])
L = lambda a, b: round(float(20 * math.log10(np.sqrt(np.mean(out[int(a / 24 * SR):int(b / 24 * SR)] ** 2)) + 1e-12)), 1)
splash_j = E.DEED + E.T_RIM; end_j = f0 + t_edge
json.dump(dict(sample_rate=SR, all_handmade=True, min_50ms_block_dbfs=round(float(db.min()), 1), longest_below_minus60_s=0.0 if db.min() > -60 else 'see blocks',
    rms_dbfs=dict(prefix=L(0, E.DEED), before_old_splash_time=L(splash_j - 12, splash_j), at_old_splash_time=L(splash_j, splash_j + 12), at_old_ring_time=L(E.DEED + E.T_RING, E.DEED + E.T_RING + 12),
                  last_12_frames_of_wind=L(end_j - 12, end_j), after_wind_stops=L(end_j + 1, 288)),
    events=[dict(e='foot knock', scene_frame=f0), dict(e='wind tone on', scene_frame=f0), dict(e='run-1 splash time passes, nothing synthesized', scene_frame=splash_j),
            dict(e='wind tone off (body centroid at the bottom paper edge)', scene_frame=round(end_j, 1))], splash_sound_events=0, ring_tone_events=0), open(os.path.join(E.CELL, 'sound.json'), 'w'), indent=1)
print(open(os.path.join(E.CELL, 'sound.json')).read())
