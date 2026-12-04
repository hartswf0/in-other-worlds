"""Depth audio (B5): each layer's own foraged track enters or leaves as its plane passes. No synthesis."""
import json, os, subprocess, wave
import numpy as np
from config import *
SR = 48000
ix = json.load(open(SPAN_INDEX)); plog = json.load(open(os.path.join(LOGS, 'plane_log.json')))
def load(key):
    p = os.path.join(SRC, key + '_audio.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ix['documents'][key]['path'], '-ac', '1', '-ar', str(SR), p], check=True)
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
def rms_db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
def norm(a, db): return a * 10 ** ((db - rms_db(a)) / 20)
N = int(NFRAMES / FPS * SR); spf = SR // FPS
def env(per_frame):
    e = np.repeat(np.array(per_frame, float), spf)[:N]
    k = np.ones(960) / 960                      # 20 ms slew so gain steps do not click
    return np.convolve(np.pad(e, 480, mode='edge'), k, 'valid')[:N]
log = dict(stems=[])
# 1 truck: Singing Wheels track, from the port span's in-point; gain = share of ring planes still in frame
t = load('ce9c888a'); s0 = int(ix['spans']['S_port']['in_frame'] / SRC_FPS * SR)
truck = norm(t[s0:s0 + N], -23); truck = np.pad(truck, (0, N - len(truck)))
g = [1.0 if r['shot'] == 'A' else (sum(n in r['planes'] for n in ('R1', 'R2', 'R3')) / 3.0 if r['shot'] == 'B' else 0.0) for r in plog]
truck = truck * env(g); log['stems'].append(dict(name='truck', source='ce9c888a', from_s=s0 / SR, gain_per_frame=g, rule='A: 1; B: rings still in frame / 3'))
# 2 room: Going Steady? track, only its low-level stretches between speech (measured < -40 dB in 50 ms windows)
a = load('983d6d92'); w = SR // 20
lv = np.array([rms_db(a[i:i + w]) for i in range(0, len(a) - w, w)])
segs = []; i = 0
while i < len(lv):
    if lv[i] < -40:
        j = i
        while j < len(lv) and lv[j] < -40: j += 1
        if (j - i) * w >= 0.3 * SR and j * w < 9.3 * SR: segs.append((i * w, j * w))
        i = j
    else: i += 1
xf = 960; room = np.zeros(0)
for (p, q) in segs:
    c = a[p:q].copy(); c[:xf] *= np.linspace(0, 1, xf); c[-xf:] *= np.linspace(1, 0, xf)
    room = c if len(room) == 0 else np.concatenate([room[:-xf], room[-xf:] + c[:xf], c[xf:]])
reps = int(np.ceil(N / len(room))) + 1
room = norm(np.concatenate([room] * reps)[:N], -33)
g = []
for r in plog:
    if r['shot'] == 'A': g.append(0.0)
    elif r['shot'] == 'B': g.append(min(1.0, r['planes']['M']['r_in'] / 150.0) if 'F' in r['planes'] and r['frame'] >= 50 else 0.0)
    else: g.append(1.0)
room = room * env(g); log['stems'].append(dict(name='room', source='983d6d92', segments_s=[[p / SR, q / SR] for p, q in segs], loop_len_s=len(room) and sum(q - p for p, q in segs) / SR,
      gain_per_frame=g, rule='B: glass radius / 150 px after the mirror clears the ring; C, D: 1'))
# 3 camera room: Key to Our Horizons track, in sync with the capped-lens span, hard in and out with shot C
b = load('7102b861'); fa, fb = SHOTS[2][1], SHOTS[2][2]
s0 = int(ix['spans']['S_box']['in_frame'] / SRC_FPS * SR); n = (fb - fa) * spf
box = np.zeros(N); seg = norm(b[s0:s0 + n], -21); box[fa * spf:fa * spf + len(seg)] = seg
box = box * env([1.0 if r['shot'] == 'C' else 0.0 for r in plog])
log['stems'].append(dict(name='camera_room', source='7102b861', from_s=s0 / SR, sync='source time = span in-point + film time', rule='shot C only'))
mix = truck + room + box
pk = np.abs(mix).max(); mix = mix * min(1.0, 0.89 / pk)
out = os.path.join(SRC, 'mix.wav')
ww = wave.open(out, 'w'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes((mix * 32767).astype(np.int16).tobytes()); ww.close()
win = SR // 4
log['mix_rms_db_per_250ms'] = [round(rms_db(mix[i:i + win]), 1) for i in range(0, N - win + 1, win)]
log['min_window_db'] = min(log['mix_rms_db_per_250ms']); log['peak'] = float(np.abs(mix).max())
log['note'] = 'All three tracks are foraged clip sound. Speech content was not assessed by ear; the room stem uses only stretches measured below -40 dB. Truck and camera-room stems may contain narration or music: unknown.'
json.dump(log, open(os.path.join(LOGS, 'sound.json'), 'w'), indent=1)
print('room segs', log['stems'][1]['segments_s'], 'min window dB', log['min_window_db'])
