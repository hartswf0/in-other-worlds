#!/usr/bin/env python3
"""Card 07 branch-global: the sound track. numpy + ffmpeg decode only. No synthesis, no speech, no reversal,
no loop: every source second is used at most once.

Replaces r1's bed (acefc60e laid 3.07 times end to end, a sample-identical loop, at -30 LUFS).

LAYERS (film time, after the re-cut; see branch-global/edl.json)
  1. ROOM  All My Babies (1953) clip 156dc09e, clip 0.0-9.6 s (the speech-free head of the clip; voiced
           frames first appear at 9.75 s), under the pottery and the start of the pour, film 0.0-9.6.
  2. PRINT The Unique Contribution (Part II) (1959) clip acefc60e, clip 0.0-9.6 s, film 9.2-18.8
           (X-ray and see-through), then clip 9.6-18.9 s, film 21.2-30.5 (plan, run, card). Used once.
  3. PRESS Men, Steel and Earthquakes (1960) clip 3e715a85, the two longest unvoiced runs measured by
           cell press (clip 0.0-1.86 s and 4.57-5.51 s), film 18.5-21.27, under the man lifting the lid.
  4. ONSETS foraged onsets as r1 placed them, but only the three rubble onsets that measure unvoiced
           (clip 4.17, 9.15, 10.63 s; r1's 5.46 and 10.13 s measured 71% and 29% voiced and are dropped) (jar: All My Babies; rubble: Men, Steel and Earthquakes),
           at r1 positions mapped through the new EDL, 5-7 dB hotter than r1, two of them layered.
Gain: one global gain to -24 LUFS integrated (ffmpeg ebur128 measured), then checked for peak.
"""
import os, sys, json, subprocess, wave, glob
import numpy as np
BR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CL = '/home/user/hartswf0/cineosis-lab/lab/clips/'
SR = 48000; FPS = 24
N = int(sys.argv[1]) if len(sys.argv) > 1 else json.load(open(os.path.join(BR, 'edl.json')))['frames']
L = N * SR // FPS
def clip(prefix):
    g = glob.glob(CL + prefix + '*.mp4'); assert len(g) == 1, (prefix, g); return g[0]
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
def db(x): return float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12))
def voiced(x, thr=.5, floor=-50, W=1920, hop=480):
    out = []
    for i in range(0, len(x) - W, hop):
        f = x[i:i + W] * np.hanning(W); e = 20 * np.log10(np.sqrt((f ** 2).mean()) + 1e-9)
        S = np.abs(np.fft.rfft(f, 4096)) ** 2; ac = np.fft.irfft(S)[:700]; ac /= ac[0] + 1e-12
        out.append(bool(ac[SR // 300:SR // 80].max() > thr and e > floor))
    return np.array(out)

room = load(clip('156dc09e')); prt = load(clip('acefc60e')); rub = load(clip('3e715a85')); jar = room
mix = np.zeros(L, np.float32); log = []

def lay(src, c0, c1, t0, rms_db, fin=0.4, fout=0.4, name=''):
    a = src[int(c0 * SR):int(c1 * SR)].copy()
    g = 10 ** ((rms_db - db(a)) / 20); a *= g
    fi, fo = int(fin * SR), int(fout * SR)
    if fi: a[:fi] *= np.sin(np.linspace(0, np.pi / 2, fi))
    if fo: a[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo))
    i = int(t0 * SR); a = a[:max(0, L - i)]; mix[i:i + len(a)] += a
    log.append(dict(layer=name, clip_s=[c0, c1], film_s=[round(t0, 3), round(t0 + len(a) / SR, 3)], rms_dbfs_before_global_gain=rms_db))

lay(room, 0.0, 9.6, 0.0, -29, fin=0.02, fout=0.5, name='ROOM All My Babies (1953) 156dc09e')
lay(prt, 0.0, 9.6, 9.2, -30, fin=0.4, fout=0.3, name='PRINT The Unique Contribution II (1959) acefc60e, part 1')
segs = json.load(open(os.path.join(BR, 'edl.json')))['segments']
P = next(x['t'][0] for x in segs if x['label'].startswith('press')) - 0.15   # press starts
lay(rub, 0.0, 1.86, P, -27, fin=0.3, fout=0.06, name='PRESS Men, Steel and Earthquakes (1960) 3e715a85, unvoiced run 1')
lay(rub, 4.57, 5.51, P + 1.83, -27, fin=0.06, fout=0.15, name='PRESS Men, Steel and Earthquakes (1960) 3e715a85, unvoiced run 2')
lay(prt, 9.6, 18.9, max(P + 2.62, L / SR - 9.3), -30, fin=0.15, fout=0.5, name='PRINT The Unique Contribution II (1959) acefc60e, part 2 (continues where part 1 stopped)')

# onsets: r1 frame -> new frame via edl.json
rows = json.load(open(os.path.join(BR, 'edl.json')))['frames_table']
m = {}
for rr in rows: m.setdefault(rr['r1_frame'], rr['film_frame'])
def piece(src, t0, dur, peak_dbfs):
    a = src[int(t0 * SR):int((t0 + dur) * SR)].copy()
    a[:240] *= np.linspace(0, 1, 240); a[-2400:] *= np.linspace(1, 0, 2400)
    return a * (10 ** (peak_dbfs / 20) / (np.abs(a).max() + 1e-9))
JS = (1.115, 0.40); JL = (0.355, 0.40)
EV = [  # r1 frame, on picture, src, (t0,dur), peak dBFS (r1 peak in comment)
    # r1 frame 24 (she stands the cup): no placed onset; ROOM's own onset at clip 1.145 s lands at film 1.145 s
    (166,  'the hand takes the cup (wide)',               'jar', JL, -5),             # r1 -9 at r1 frame 183
    (206,  'the cup is gone; the ring is there (layered)', 'jar', JS, -9),            # new
    (206,  'the cup is gone; the ring is there (layered)', 'rub', (10.63, 0.32), -12), # new
    (532,  'the stream reaches the sheet',                'rub', (9.15, 0.32), -6),   # r1 -12 at r1 frame 522
    (852,  'cut from the painted case to its X-ray',      'rub', (4.17, 0.32), -5),   # r1 -11
    (943,  'the ring line starts across the ochre',       'rub', (10.63, 0.32), -7),  # r1 -12
    (975,  'the ring is whole across the ochre',          'rub', (9.15, 0.32), -7),   # r1 -12
    (1138, 'the lid lands, close',                        'rub', (4.17, 0.32), -3),   # r1 -6
    (1155, 'the lid is down on the poured ochre, plan',   'rub', (9.15, 0.32), -4),   # r1 -7
    (1155, 'the lid is down (layered: the cup set down)', 'jar', JS, -12),            # new
    (1168, 'the lid is lifted off the print',             'rub', (10.63, 0.32), -5),  # r1 -9
    (1242, 'the ant-under-a-lens hold of the run',        'rub', (9.15, 0.32), -6),  # r1 -10
    ('card', 'cut to the card: a cup set down, once more', 'jar', JS, -10),           # new
]
ev = []
card0 = next(rr['film_frame'] for rr in rows if rr['r1_frame'] == 'endcard')
for fr, what, s, (t0, d), pk in EV:
    nf = card0 if fr == 'card' else m[fr]
    a = piece(jar if s == 'jar' else rub, t0, d, pk); i = int(nf / FPS * SR) - int(.03 * SR)
    mix[i:i + len(a)] += a[:max(0, L - i)]
    ev.append(dict(r1_frame=fr, film_frame=nf, t_s=round(nf / FPS, 3), on_picture=what,
                   source='All My Babies (1953) 156dc09e' if s == 'jar' else 'Men, Steel and Earthquakes (1960) 3e715a85',
                   source_t_s=[t0, round(t0 + d, 3)], peak_dbfs_before_global_gain=pk))
fo = int(0.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo) ** 2        # end fade over the last 0.5 s only

def write(x, p):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
os.makedirs(os.path.join(BR, 'work'), exist_ok=True)
tmp = os.path.join(BR, 'work', 'pre.wav'); write(mix, tmp)
def lufs(p):
    e = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    s = e[e.rfind('Summary'):]
    I = float(s.split('I:')[1].split('LUFS')[0]); LRA = float(s.split('LRA:')[1].split('LU')[0]); return I, LRA
I0, _ = lufs(tmp)
TARGET = -24.0
g = 10 ** ((TARGET - I0) / 20)
mix *= g
# peak control: a plain look-ahead gain envelope (no new material): where |x| would pass -1 dBFS, gain is
# pulled down with a 5 ms look-ahead and a 120 ms release. It acts only on the few onsets above -1 dBFS.
CEIL = 10 ** (-1.2 / 20); H = int(.005 * SR)
a = np.abs(mix); pad = np.concatenate([a, np.zeros(H)])
look = np.lib.stride_tricks.sliding_window_view(pad, H + 1).max(axis=1)[:len(mix)]
need = np.minimum(1.0, CEIL / np.maximum(look, 1e-9))
rel = np.exp(-1 / (0.12 * SR)); gg = np.empty_like(need); cur = 1.0
for i in range(len(need)):
    cur = need[i] if need[i] < cur else min(need[i], 1 - (1 - cur) * rel); gg[i] = cur
limited_ms = round(float((gg < 0.999).sum()) / SR * 1000, 1)
mix *= gg
out = os.path.join(BR, 'work', 'film.wav'); write(mix, out)
I1, LRA = lufs(out)
w10 = np.array([db(mix[i:i + 480]) for i in range(0, L - fo - 480, 480)])
v = voiced(mix)
json.dump(dict(layers=log, onsets=ev, global_gain_db=round(float(20 * np.log10(g)), 2), peak_gain_reduction_active_ms=limited_ms,
               measured=dict(duration_s=round(L / SR, 3), integrated_lufs=I1, lra_lu=LRA, sample_peak_dbfs=round(float(20 * np.log10(np.abs(mix).max())), 2),
                             min_10ms_dbfs_before_end_fade=round(float(w10.min()), 1), per_second_rms_dbfs=[round(db(mix[s * SR:(s + 1) * SR]), 1) for s in range(int(L / SR))],
                             voiced_share_mix=round(float(v.mean()), 4)),
               limits='voicing test = autocorrelation peak 80-300 Hz in 40 ms windows; cannot exclude whispered speech; nobody listened'),
          open(os.path.join(BR, 'sound.json'), 'w'), indent=1)
print('sound', I1, 'LUFS, LRA', LRA, 'peak', round(20 * np.log10(np.abs(mix).max()), 2), 'voiced', round(float(v.mean()), 4))
