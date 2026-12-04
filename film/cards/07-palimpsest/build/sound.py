#!/usr/bin/env python3
"""Card 07: the one sound track (editor, r1). numpy + ffmpeg decode only. No synthesis, no speech, no reversal.

BED. The frozen plan asks for the Command Performance (1942) clip as room bed. Three cells and this
script measure that track as narration (voicing test below), and the frozen rules also say no speech.
The two conflict; no-speech is kept and the bed is replaced (amendments.md, editor section).
Bed used: optical sound track of cache clip acefc60e (The Unique Contribution, Part II, 1959), the
whole 18.9 s, laid end to end with 0.5 s crossfades, one gain. It is track hiss and hum from a real
print, NOT a recorded room: the cache holds no speech-free room of this length (build/scan_beds.py).
TRANSIENTS. Foraged onsets placed on acts where a hand or lid meets something:
  jar handled on a tray, All My Babies (1953) clip 156dc09e (cell lift's two onsets), on the cup acts;
  rubble/shovel onsets, Men, Steel and Earthquakes (1960) clip 3e715a85 (cell press's five), on the lid acts.
All are PLACED: none is the sound of the thing seen. One fade-out over the last second.
"""
import os, json, subprocess, wave, hashlib
import numpy as np
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CL = '/home/user/hartswf0/cineosis-lab/lab/clips/'
SR = 48000; FPS = 24; N = 1355
BED = CL + 'acefc60e-%s.mp4'
import glob
def clip(prefix):
    g = glob.glob(CL + prefix + '*.mp4'); assert len(g) == 1, (prefix, g); return g[0]
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
def voiced(x, thr=.5, floor=-50, W=1920, hop=480):
    out = []
    for i in range(0, len(x) - W, hop):
        f = x[i:i + W] * np.hanning(W); e = 20 * np.log10(np.sqrt((f ** 2).mean()) + 1e-9)
        S = np.abs(np.fft.rfft(f, 4096)) ** 2; ac = np.fft.irfft(S)[:700]; ac /= ac[0] + 1e-12
        out.append(bool(ac[SR // 300:SR // 80].max() > thr and e > floor))
    return np.array(out)
def db(x): return float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12))

bed_src = load(clip('acefc60e')); cmd = load(clip('b3ef2f32'))
X = SR // 2
t = np.linspace(0, np.pi / 2, X)
bed = bed_src.copy()
while len(bed) < N * SR // FPS + SR:
    c = bed_src.copy()
    bed[-X:] = bed[-X:] * np.cos(t) + c[:X] * np.sin(t)   # equal-power crossfade
    bed = np.concatenate([bed, c[X:]])
bed = bed[:N * SR // FPS]
gain_db = -31.0 - db(bed); bed = bed * 10 ** (gain_db / 20)

jar = load(clip('156dc09e')); rub = load(clip('3e715a85'))
def piece(src, t0, dur, peak_dbfs):
    a = src[int(t0 * SR):int((t0 + dur) * SR)].copy()
    a[:240] *= np.linspace(0, 1, 240); a[-2400:] *= np.linspace(1, 0, 2400)
    return a * (10 ** (peak_dbfs / 20) / (np.abs(a).max() + 1e-9))
JAR_SET = (1.115, 0.40); JAR_LIFT = (0.355, 0.40)       # cell lift: onsets at 1.145 s and 0.385 s of the clip
EVENTS = [  # film frame, what is on picture, source, (t0, dur), peak dBFS   (r1 frame numbers: state/edl.json)
    (24,   'cell 1: she stands the cup inside the wheel line',                 'jar', JAR_SET,  -8),
    (183,  'cell 1: the hand takes the cup up',                                 'jar', JAR_LIFT, -9),
    (298,  'cell 2: tail-first, the cup is down on its ring',                   'jar', JAR_SET,  -9),
    (354,  'cell 2: forward, the hand takes the cup up',                        'jar', JAR_LIFT, -9),
    (404,  'cell 2: cup 2 is set down',                                         'jar', JAR_SET,  -8),
    (472,  'cell 2: cup 2 is taken away',                                       'jar', JAR_LIFT, -10),
    (522,  'cell 3: the stream reaches the sheet',                              'rub', (9.15, 0.32), -12),
    (740,  'cell 3: the beaker is taken away',                                  'rub', (10.63, 0.32), -13),
    (852,  'cell 4: cut from the painted case to its X-ray',                    'rub', (4.17, 0.32), -11),
    (943,  'cell 4: the ring line starts across the ochre',                     'rub', (10.13, 0.32), -12),
    (975,  'cell 4: the ring is whole across the ochre',                        'rub', (9.15, 0.32), -12),
    (1138, 'cell 5: the lid lands, close',                                      'rub', (5.46, 0.32), -6),
    (1155, 'cell 5: the lid is down on the poured ochre, plan',                 'rub', (4.17, 0.32), -7),
    (1168, 'cell 5: the lid is lifted off the print',                           'rub', (10.13, 0.32), -9),
    (1199, 'cell 5: first hold of the run',                                     'rub', (9.15, 0.32), -10),
    (1242, 'cell 5: second hold of the run',                                    'rub', (10.63, 0.32), -10),
]
mix = bed.copy(); ev = []
for fr, what, s, (t0, d), pk in EVENTS:
    a = piece(jar if s == 'jar' else rub, t0, d, pk); i = int(fr / FPS * SR) - int(.03 * SR)
    mix[i:i + len(a)] += a
    ev.append(dict(film_frame=fr, t_s=round(fr / FPS, 3), on_picture=what,
                   source='All My Babies (1953) clip 156dc09e' if s == 'jar' else 'Men, Steel and Earthquakes (1960) clip 3e715a85',
                   source_t_s=[t0, round(t0 + d, 3)], peak_dbfs=pk, status='placed by the editor; not the sound of what is seen'))
fo = SR; mix[-fo:] *= np.linspace(1, 0, fo)            # the single fade-out
mix = np.clip(mix, -1, 1)
out = os.path.join(CARD, 'sources', 'edit', 'film.wav'); os.makedirs(os.path.dirname(out), exist_ok=True)
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
fr_ = np.array([db(mix[i:i + 480]) for i in range(0, len(mix) - SR - 480, 480)])   # excluding the fade-out second
def longest(th):
    b = c = 0
    for q in fr_ < th: c = c + 1 if q else 0; b = max(b, c)
    return round(b * .01, 2)
v_mix = voiced(mix); v_cmd = voiced(cmd); v_bed = voiced(bed_src * 10 ** (gain_db / 20))
json.dump(dict(
    bed=dict(clip='acefc60e', title='The Unique Contribution (Part II), 1959', clip_seconds=round(len(bed_src) / SR, 2), passes=round(len(bed) / (len(bed_src) - X), 2),
             crossfade_s=0.5, gain_db=round(gain_db, 1), what='optical-track hiss and hum of a real print; not a room; repeats every 18.4 s', sha256_pcm=hashlib.sha256(bed_src.tobytes()).hexdigest()),
    plan_bed_rejected=dict(clip='b3ef2f32 Command Performance (1942)', voiced_share=round(float(v_cmd.mean()), 3),
                           why='voiced (80-300 Hz periodic) in this share of 10 ms frames: narration; the no-speech rule is kept instead'),
    transients=ev, fade_out_s=1.0,
    measured=dict(duration_s=round(len(mix) / SR, 3), rms_dbfs=round(db(mix), 1), min_10ms_dbfs_before_fade=round(float(fr_.min()), 1),
                  longest_below_minus60dbfs_s=longest(-60), longest_below_minus50dbfs_s=longest(-50), clipped_samples=int((np.abs(mix) >= 1).sum()),
                  voiced_share_mix=round(float(v_mix.mean()), 4), voiced_share_bed=round(float(v_bed.mean()), 4)),
    limits='voicing test = normalised autocorrelation peak at 80-300 Hz in 40 ms windows; it cannot exclude whispered speech; nobody listened',
    evidence='measured (levels, positions, voicing statistics); content otherwise unknown'), open(os.path.join(CARD, 'state', 'sound.json'), 'w'), indent=1)
print(open(os.path.join(CARD, 'state', 'sound.json')).read()[-900:])
