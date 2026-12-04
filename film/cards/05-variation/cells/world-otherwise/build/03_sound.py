"""Sound for cell world-otherwise (10.0 s, 48 kHz mono).
Source = the run-1 sound of cell 1, resynthesised here sample for sample from cells/as-it-was/build/05_sound.py (same formulas, same
seed, same draw order), kept as separate stems. For every block the wind+splash stem over the block's run-1 interval is laid in;
for direction -1 that segment is reversed sample by sample (np.flip), not re-synthesised. Foraged beds are measured first."""
from grammar import *
import subprocess, wave, math
SR = 48000; N1 = 13 * SR; rng = np.random.default_rng(5); rep = {}
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
def rd(path):
    w = wave.open(path); n = w.getnchannels(); b = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    return b.reshape(-1, n).mean(1) if n > 1 else b
# ---- foraged bed candidates, measured with the rule cell 1 stated
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'
def measure(b):
    win = 4096; fl_, ton = [], []
    for i in range(0, len(b) - win, win // 2):
        S = np.abs(np.fft.rfft(b[i:i + win] * np.hanning(win))) ** 2 + 1e-12; f = np.fft.rfftfreq(win, 1 / SR); m = (f > 200) & (f < 4000)
        fl_.append(float(np.exp(np.mean(np.log(S[m]))) / np.mean(S[m]))); sm = np.convolve(S, np.ones(31) / 31, 'same'); ton.append(float(np.max(S[m] / sm[m])))
    env = np.abs(band(b, 300, 3000)); env = env[:len(env) // 480 * 480].reshape(-1, 480).mean(1); E = np.abs(np.fft.rfft(env - env.mean())); fe = np.fft.rfftfreq(len(env), 0.01)
    syl = float(E[(fe >= 3) & (fe <= 8)].sum() / (E[(fe > 0.2)].sum() + 1e-9))
    d = dict(seconds=round(len(b) / SR, 2), rms_dbfs=round(20 * math.log10(np.sqrt(np.mean(b ** 2)) + 1e-9), 1), spectral_flatness_median=round(float(np.median(fl_)), 3),
             tonal_peak_ratio_p90=round(float(np.percentile(ton, 90)), 1), syllabic_3_8Hz_share=round(syl, 3))
    d['accepted'] = bool(d['spectral_flatness_median'] > 0.25 and d['tonal_peak_ratio_p90'] < 12 and d['syllabic_3_8Hz_share'] < 0.30); return d
rep['foraged_bed_candidates'] = {}; rep['rule'] = 'use only if flatness>0.25 and tonal ratio<12 and syllabic share<0.30 (cell 1 rule)'
forbed = None
for pre in ('68ae3c9e', 'b8637147', '965fd226'):
    fn = [x for x in os.listdir(CLIPS) if x.startswith(pre)]
    if not fn: rep['foraged_bed_candidates'][pre] = dict(error='clip not found'); continue
    tmp = os.path.join(SRC, 'cand_%s.wav' % pre)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CLIPS + fn[0], '-vn', '-ac', '1', '-ar', str(SR), tmp])
    try:
        b = rd(tmp); m = measure(b); m['file'] = fn[0]; rep['foraged_bed_candidates'][pre] = m
        if m['accepted'] and forbed is None: forbed = (pre, b)
    except Exception as e: rep['foraged_bed_candidates'][pre] = dict(error=str(e)[:100])
# ---- cell-1 stems, same draw order as 05_sound.py: air, ticks, wind, splash
air = band(rng.standard_normal(N1).astype(np.float32), 120, 2500); air = air / np.max(np.abs(air)) * 0.02 * (1 + 0.3 * np.sin(2 * np.pi * 0.21 * np.arange(N1) / SR))
ticks = np.zeros(N1, np.float32); stem = np.zeros(N1, np.float32); ring = np.zeros(N1, np.float32)
def add(buf, x, f):
    i = int(f / 24.0 * SR); n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n]
r1 = json.load(open(os.path.join(K1, 'sound_report.json')))
for f in r1['rung_ticks_frames']:
    n = int(0.09 * SR); t = np.arange(n) / SR; add(ticks, (np.sin(2 * np.pi * 1450 * t) * 0.5 + np.sin(2 * np.pi * 2210 * t) * 0.3 + rng.standard_normal(n) * 0.15) * np.exp(-t * 60) * 0.35, f)
f0, f1 = T['flight_from'], 236; n = int((f1 - f0) / 24.0 * SR); tt = np.arange(n) / SR
u = np.clip((tt * 24 * T['src_per_frame']) / 176.0, 0, 1.15); P = kit.KIT['path']; vy = P['VY0'] + 2 * P['BQ'] * u; vx = (P['E'][0] - P['P0'][0]) / P['UEND']; sp = np.sqrt(vx * vx + vy * vy); sp = sp / sp.max()
ph = 2 * np.pi * np.cumsum(180 + 420 * sp ** 1.5) / SR; noise = rng.standard_normal(n).astype(np.float32); wn = band(noise, 300, 3000)
wind = (0.10 * np.sin(ph) + 0.05 * np.sin(2.01 * ph) + 0.5 * wn / np.max(np.abs(wn)) * 0.25) * (0.15 + 0.85 * sp ** 2) * np.clip(tt / 0.3, 0, 1) * np.clip((n / SR - tt) / 0.08, 0, 1)
add(stem, wind.astype(np.float32) * 0.9, f0)
n = int(2.6 * SR); t = np.arange(n) / SR; nz = rng.standard_normal(n).astype(np.float32)
spl = band(nz, 400, 9000) / 3.0 * (np.exp(-t * 3.0) * 0.9 + 0.25 * np.exp(-t * 0.9)) * np.clip(t / 0.02, 0, 1) + 0.6 * np.sin(2 * np.pi * (70 - 25 * t) * t) * np.exp(-t * 9)
add(stem, spl.astype(np.float32) * 0.5, T['splash_from'])
n = int(2.5 * SR); t = np.arange(n) / SR; ringtone = ((np.sin(2 * np.pi * 110 * t) + 0.4 * np.sin(2 * np.pi * 165 * t)) * np.exp(-t * 1.6) * np.clip(t / 0.05, 0, 1) * 0.16).astype(np.float32)
add(ring, ringtone, T['ring'])
# check the resynthesis against cell 1's own wav where that file still exists
c1 = os.path.join(CARD, 'sources', 'as-it-was', 'sound.wav')
if os.path.exists(c1):
    ref = rd(c1); mix = np.clip(air + ticks + stem + ring, -0.98, 0.98); m = min(len(ref), len(mix))
    rep['resynthesis_vs_cell1_wav'] = dict(max_abs_diff=round(float(np.max(np.abs(ref[:m] - mix[:m]))), 6), corr=round(float(np.corrcoef(ref[:m], mix[:m])[0, 1]), 6), note='16-bit quantisation is 0.00003')
else: rep['resynthesis_vs_cell1_wav'] = 'cells sources/as-it-was/sound.wav absent: not compared'
# ---- lay the blocks
sch = schedule(); N = len(sch) * SR // 24; out = np.zeros(N, np.float32); spf = SR // 24; segs = []
i = 0
while i < len(sch):
    j = i
    while j + 1 < len(sch) and sch[j + 1]['block'] == sch[i]['block']: j += 1
    lo, hi = sorted((sch[i]['f1'], sch[j]['f1'])); seg = stem[lo * spf:(hi + 1) * spf].copy()
    if sch[i]['direction'] < 0: seg = seg[::-1].copy()
    fade = int(0.006 * SR); seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)   # 6 ms at each hard cut, against clicks
    out[i * spf:i * spf + len(seg)] += seg
    segs.append(dict(block=sch[i]['block'], version=sch[i]['version'], cell_frames=[i, j + 1], run1_frames=[lo, hi + 1], reversed=sch[i]['direction'] < 0,
                     rms_dbfs=round(20 * math.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9), 1)))
    i = j + 1
rep['segments'] = segs
# the ring tone only where a ring is sent (global 1380); it is never reversed: no ring goes back in
ringf = stage.RING_EMIT[3] - CELL0; out[ringf * spf:ringf * spf + len(ringtone)] += ringtone[:N - ringf * spf]; rep['ring_tone_cell_frame'] = ringf
if forbed is not None:
    pre, b = forbed; reps = int(np.ceil(N / len(b))) + 1; x = np.concatenate([b if k % 2 == 0 else b[::-1] for k in range(reps)])[:N]
    out += x / (np.max(np.abs(x)) + 1e-9) * 0.10; rep['bed'] = 'FORAGED %s (measured clean by the stated rule)' % pre
else:
    out += air[:N]; rep['bed'] = 'HANDMADE air bed of cell 1 (same samples, first 10 s), not reversed; no foraged candidate measured clean'
out = np.clip(out, -0.98, 0.98)
blk = int(0.05 * SR); r = np.array([20 * math.log10(np.sqrt(np.mean(out[k:k + blk] ** 2)) + 1e-12) for k in range(0, N - blk, blk)]); run = mx = 0
for v in r: run = run + 1 if v < -60 else 0; mx = max(mx, run)
def lvl(f, d=12): k = int(f / 24 * SR); return round(20 * math.log10(np.sqrt(np.mean(out[k:k + int(d / 24 * SR)] ** 2)) + 1e-12), 1)
# reversal proof: the reversed block equals the forward stem flipped
a = out[0:56 * spf] - air[0:56 * spf] if forbed is None else None
rep.update(longest_below_minus60_s=round(mx * 0.05, 2), min_block_dbfs=round(float(r.min()), 1), peak=round(float(np.max(np.abs(out))), 3),
           levels_dbfs={'rev splash swell 0-12': lvl(0), 'rev splash end 24-36': lvl(24), 'rev wind 60-72': lvl(60), 'stand 120-132': lvl(120), 'fwd wind 160-172': lvl(160), 'fwd splash 176-188': lvl(176), 'ring 204-216': lvl(204), 'end 228-240': lvl(228)})
if a is not None:
    want = stem[190 * spf:246 * spf][::-1]; core = slice(int(0.01 * SR), len(want) - int(0.01 * SR))
    rep['reverse_is_flip_of_forward_max_abs_diff'] = round(float(np.max(np.abs(a[core] - want[core]))), 7)
w = wave.open(os.path.join(SRC, 'sound.wav'), 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
json.dump(rep, open(os.path.join(CELL, 'sound.json'), 'w'), indent=1); print(json.dumps(rep, indent=1))
