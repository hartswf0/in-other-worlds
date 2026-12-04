"""sound.py: the sound of cell haul. FORAGED beds cut with the picture (Caught Mapping under the hand shots, Platform Posture under the
feet shots, each at its own clip time), plus HANDMADE band tone (pitch from the simulation's pull, per frame), creak (noise scaled by the
line's speed) and footfalls on the simulation's contact frames. No speech synthesis. Muxes sources/haul/silent.mp4 -> ../clip.mp4."""
import os, sys, json, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.normpath(os.path.join(CELL, '..', '..')); SRC = os.path.join(CARD, 'sources', 'haul')
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'; SHOES = CLIPS + 'f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4'; CM = CLIPS + 'c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b.mp4'
RUN = json.load(open(os.path.join(CELL, 'run.json'))); FR = RUN['frames']; N = len(FR); sr = 44100; SPF = sr / 24.0; L = int(round(N * SPF))
def dec(src, name):
    out = os.path.join(SRC, name); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-ac', '2', '-ar', str(sr), '-f', 's16le', out], check=True)
    return np.fromfile(out, np.int16).reshape(-1, 2).astype(np.float32) / 32768
shoes, cm = dec(SHOES, 'a_shoes.raw'), dec(CM, 'a_cm.raw'); t = np.arange(L)
def bed(a, off=0.0): i = (t + int(off * sr)) % len(a); return a[i]
hand_shot = np.repeat(np.array([f['shot'] in ('A', 'D3') for f in FR], np.float32), int(np.ceil(SPF)))[:L] if False else np.interp(t / SPF, np.arange(N) + 0.5, [1.0 if f['shot'] in ('A', 'D3') else 0.0 for f in FR])
hand_shot = (hand_shot > 0.5).astype(np.float32); k = np.hanning(441); k /= k.sum(); gate = np.convolve(hand_shot, k, 'same')[:, None]        # 10 ms declick at the cuts, not a cross-fade of pictures
mix = 0.7 * bed(cm, 0.3) * gate + 0.6 * bed(shoes, 2.0) * (1 - gate)
pull = np.interp(t / SPF, np.arange(N) + 0.5, [f['pull'] for f in FR]); speed = np.interp(t / SPF, np.arange(N) + 0.5, [f['speed'] for f in FR])
f0 = 58.0 * np.sqrt(pull / 133.0); ph = 2 * np.pi * np.cumsum(f0) / sr
tone = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph + 0.4)) * (0.055 + 0.05 * np.clip(speed, 0, 1.5))
rng = np.random.default_rng(6); nz = rng.standard_normal(L); nz = np.convolve(nz, np.ones(24) / 24, 'same') - np.convolve(nz, np.ones(200) / 200, 'same')
creak = nz * np.clip(speed - 0.25, 0, 2.5) * 0.10 * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t / sr))
mix += (tone + creak)[:, None]
falls = []
for c in RUN['contacts']:
    Ln = int(0.11 * sr); tt = np.arange(Ln) / sr; z = rng.standard_normal(Ln); z = np.convolve(z, np.ones(40) / 40, 'same')
    if c['on'] == 'bank': th = (0.5 * np.sin(2 * np.pi * 90 * tt) * np.exp(-tt * 45) + 1.6 * z * np.exp(-tt * 70)) * 0.24                  # as cell A's footfall
    else: th = (0.7 * np.sin(2 * np.pi * 140 * tt) * np.exp(-tt * 30) + 0.9 * z * np.exp(-tt * 90)) * 0.22                                  # on the line: less floor, more string
    i = int(c['n'] * SPF); mix[i:i + Ln] += th[:len(mix) - i, None]; falls.append(c['n'])
mix = np.clip(mix, -1, 1); (mix * 32767).astype(np.int16).tofile(os.path.join(SRC, 'mix.raw'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(SRC, 'silent.mp4'), '-f', 's16le', '-ar', str(sr), '-ac', '2', '-i', os.path.join(SRC, 'mix.raw'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                '-shortest', '-movflags', '+faststart', os.path.join(CELL, 'clip.mp4')], check=True)
rmsw = [float(np.sqrt((mix[int(i * sr * 0.5):int((i + 1) * sr * 0.5)] ** 2).mean())) for i in range(int(L / sr * 2))]
json.dump(dict(sample_rate=sr, footfall_frames=falls, tone_hz=[round(float(f0.min()), 1), round(float(f0.max()), 1)], half_second_rms=[round(v, 4) for v in rmsw], min_half_second_rms=round(min(rmsw), 4), peak=round(float(np.abs(mix).max()), 3),
               bed=dict(hand_shots='Caught Mapping clip audio from 0.3 s, gain 0.7', feet_shots='Platform Posture clip audio from 2.0 s, gain 0.6')), open(os.path.join(CELL, 'sound_log.json'), 'w'), indent=1)
print('sound ok', min(rmsw), max(rmsw))
