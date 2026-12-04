"""HANDMADE sound for the scene, synthesized from the executed trace (numpy, seed 5): a quiet water/air bed that never
stops; a wind tone whose pitch and level follow the branch body's fall speed from the let-go to the paper edge and then
stops; a small foot knock at the let-go. No splash is synthesized because the branch has no entry event."""
import json, os, numpy as np, wave
import engine as E
SR = 48000; N = 288 * SR // 24; rng = np.random.default_rng(5); t = np.arange(N) / SR
hist = json.load(open(os.path.join(E.HERE, '../history.json'))); r2 = hist['revisions'][1]
s = r2['deed']['horizontal_push_speed_scale']; t_end = r2['t_end']
def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = a * acc + (1 - a) * x[i]; y[i] = acc
    return y
# bed: low-passed noise with slow swell + sparse high ripples
bed = lowpass(rng.standard_normal(N), 420) * 2.2; bed += lowpass(rng.standard_normal(N), 2500) * 0.25
bed *= 0.05 * (1 + 0.35 * np.sin(2 * np.pi * 0.21 * t + 1.0) + 0.2 * np.sin(2 * np.pi * 0.083 * t))
# wind tone from fall speed
f0 = E.DEED; fr = (t * 24) - f0; speed = np.zeros(N); on = (fr >= 0) & (fr <= t_end)
speed[on] = np.hypot(s * E.VX1, E.VY0 + E.GRAV * fr[on])
freq = 170 + 34 * speed; ph = 2 * np.pi * np.cumsum(freq) / SR
tone = (np.sin(ph) + 0.35 * np.sin(2 * ph + 0.4) + 0.15 * np.sin(3 * ph)) * 0.5
hiss = rng.standard_normal(N); hiss = hiss - lowpass(hiss, 900)
amp = np.clip(speed / 18.0, 0, 1) ** 1.3 * on; att = np.clip(fr / 6.0, 0, 1)
k = np.searchsorted(fr, t_end); rel = np.ones(N); n_rel = int(0.012 * SR); rel[k:k + n_rel] = np.linspace(1, 0, n_rel)[:max(0, min(n_rel, N - k))]; rel[k + n_rel:] = 0
wind = (0.30 * tone + 0.10 * hiss) * amp * att * rel
# foot knock at the let-go
kn = np.zeros(N); i0 = int(f0 / 24 * SR); d = np.arange(int(0.12 * SR)) / SR
kn[i0:i0 + len(d)] = 0.35 * np.sin(2 * np.pi * (95 * d - 120 * d * d)) * np.exp(-d * 38)
mix = bed + wind + kn; mix = mix / max(1.0, np.abs(mix).max() / 0.89)
out = os.path.join(E.SRC, 'scene.wav'); w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype('<i2').tobytes()); w.close()
# measurements
win = SR // 10; rms = np.array([np.sqrt(np.mean(mix[i:i + win] ** 2)) for i in range(0, N - win, win)]); db = 20 * np.log10(rms + 1e-12)
def band(a, b): return float(20 * np.log10(np.sqrt(np.mean(mix[int(a / 24 * SR):int(b / 24 * SR)] ** 2)) + 1e-12))
json.dump(dict(sample_rate=SR, min_100ms_rms_dbfs=float(db.min()), longest_run_below_minus60_s=0.0 if db.min() > -60 else None,
               rms_dbfs=dict(prefix_0_48=band(0, 48), fall_48_to_exit=band(48, 48 + t_end), run1_splash_time_118_126=band(118, 126),
                             after_exit=band(48 + t_end + 2, 288)), wind_stops_at_scene_frame=48 + t_end,
               events=[dict(e='foot knock', scene_frame=48), dict(e='wind tone on', scene_frame=48), dict(e='wind tone off', scene_frame=48 + t_end)],
               splash_sound_events=0), open(os.path.join(E.HERE, '../sound.json'), 'w'), indent=1)
print(open(os.path.join(E.HERE, '../sound.json')).read())
