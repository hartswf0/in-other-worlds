"""The sound, synthesized from the same score the picture is drawn from.

usage: python3 audio.py <score.json from `node score.js`> <out.wav>

Two voices a fifth apart (3 : 2) stand for the two worlds: O sounds 220 Hz, G 330 Hz.
Each rule strikes a bell; each card landing in register sounds the fifth; each world
that blooms rings once; every alignment of an inner and an outer world pings.
Nothing is sampled or borrowed: sines, decays and filtered noise only.
"""
import json, sys, wave
import numpy as np

score = json.load(open(sys.argv[1])); S = score['S']; EV = score['events']; DUR = score['dur']
SR = 44100; N = int(DUR * SR); t = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(7)

def add(sig, t0, pan=0.0):
    i = int(t0 * SR); n = min(len(sig), N - i)
    if n <= 0: return
    L[i:i + n] += sig[:n] * np.sqrt((1 - pan) / 2); R[i:i + n] += sig[:n] * np.sqrt((1 + pan) / 2)

def bell(f, dur=3.0, amp=0.2, parts=((1, 1), (2.76, 0.35), (5.4, 0.12)), attack=0.004):
    n = int(dur * SR); x = np.arange(n) / SR; s = np.zeros(n)
    for m, a in parts:
        if f * m < 9000: s += a * np.sin(2 * np.pi * f * m * x) * np.exp(-x * (2.2 + 1.4 * m) / dur * 2.2)
    return amp * s * np.minimum(1, x / attack)

def pad(fs, dur, amp, rise=0.8, fall=1.2):
    n = int(dur * SR); x = np.arange(n) / SR
    env = np.clip(x / rise, 0, 1) * np.clip((dur - x) / fall, 0, 1); env = env * env * (3 - 2 * env)
    return amp * env * sum(np.sin(2 * np.pi * f * x + i) / len(fs) for i, f in enumerate(fs))

def tick(amp=0.05):
    n = int(0.03 * SR); x = rng.standard_normal(n); x = np.diff(np.concatenate([[0], x]))
    return amp * x * np.exp(-np.arange(n) / (0.006 * SR))

def drone(freq_pts, amp_pts, harm=((1, 1), (2, 0.25), (3, 0.08))):
    f = np.interp(t, [p[0] for p in freq_pts], [p[1] for p in freq_pts]); a = np.interp(t, [p[0] for p in amp_pts], [p[1] for p in amp_pts])
    ph = 2 * np.pi * np.cumsum(f) / SR
    return a * sum(w * np.sin(m * ph) for m, w in harm)

c = S
# O: black at 110 Hz, takes its colour and its octave in THE ENCOUNTER, lasts to the title
o = drone([(0, 110), (c['c02']['m0'], 110), (c['c02']['m1'], 220), (DUR, 220)],
          [(0, 0), (c['seed']['out0'], 0), (c['seed']['end'], 0.075), (c['worlds']['zoom0'], 0.075), (c['worlds']['zoom1'], 0.05), (c['title']['m1'], 0.06), (c['title']['out0'], 0.06), (c['title']['out1'], 0), (DUR, 0)])
# G: enters with the split at 165, a fifth above O; 330 once both are coloured; thins as it turns to line; gone at the hole
g = drone([(0, 165), (c['c02']['m0'], 165), (c['c02']['m1'], 330), (c['c03']['m0'], 330), (c['c03']['m1'], 165), (c['c05']['m0'], 165), (c['c05']['m1'], 330), (DUR, 330)],
          [(0, 0), (c['c01']['m0'], 0), (c['c01']['m1'], 0.06), (c['c05']['m0'], 0.06), (c['c05']['m1'], 0.03), (c['c06']['m0'], 0.03), (c['c06']['m1'], 0.06), (c['c07']['m0'], 0.06), (c['c07']['m1'], 0.022),
           (c['c08']['m0'], 0.022), (c['c08']['m1'], 0.0), (c['c10']['m1'], 0.0), (c['c10']['a0'], 0.03), (c['hex']['m0'], 0.03), (c['hex']['m1'], 0.0), (DUR, 0)])
L += o; R += o * 0.9; L += g * 0.85; R += g
# the seed: a low hum that the first disc inherits
add(pad([55, 110.4], c['seed']['end'] + 1.5, 0.11, rise=2.5, fall=2.5), 0.2)
# the dark: slow filtered noise while the worlds turn, and the two rates as tones 3 : 2
w = c['worlds']; n = int((w['exit1'] - w['zoom0']) * SR); x = np.cumsum(rng.standard_normal(n)); x -= np.convolve(x, np.ones(4000) / 4000, 'same'); x /= np.abs(x).max()
env = np.clip(np.arange(n) / (2.5 * SR), 0, 1) * np.clip((n - np.arange(n)) / (3.0 * SR), 0, 1)
add(0.035 * x * env, w['zoom0'])
tt = np.arange(n) / SR; inner = score['rates']['inner']; outer = score['rates']['outer']
add(0.035 * env * np.sin(2 * np.pi * 165 * tt) * (0.6 + 0.4 * np.sin(inner * tt * 4)), w['zoom0'], -0.4)
add(0.035 * env * np.sin(2 * np.pi * 110 * tt) * (0.6 + 0.4 * np.sin(outer * tt * 4)), w['zoom0'], 0.4)

RULE = {'SPLIT': 330, 'MEET': 440, 'NEST': 495, 'ECHO': 550, 'JOIN': 660, 'TRACE': 586.67, 'HOLE': 733.33, 'ENTER': 110, 'RELATE': 880, 'FACET': 660, 'NAME': 440}
INNER = [660, 825, 990, 1237.5]; OUTER = [440, 495, 550, 660, 733.33, 825]
for e in EV:
    k = e['k']; T = e['t']
    if k == 'rule':
        f = RULE[e['name']]
        if e['name'] == 'ENTER': add(bell(f, 6, 0.3, parts=((1, 1), (1.5, 0.5), (2, 0.3))), T); add(bell(55, 6, 0.3, parts=((1, 1),), attack=0.4), T)
        else: add(bell(f, 3.2, 0.13), T, -0.2)
        if e['name'] == 'ECHO':
            for i in range(1, 4): add(bell(f, 2.4, 0.13 * 0.6 ** i), T + 0.42 * i, 0.25 * i)
    elif k == 'land': add(pad([220, 330], 3.0, 0.085, rise=0.5, fall=2.0), T); add(bell(110, 1.6, 0.16, parts=((1, 1),), attack=0.02), T)
    elif k in ('line', 'quote'): add(tick(), T)
    elif k == 'third': add(pad([1320, 1650, 1980, 2640], 3.2, 0.05, rise=1.2, fall=1.6), T); add(bell(880, 3, 0.07), T + 0.2, 0.3)
    elif k == 'bloom': add(bell((INNER if e['ring'] == 0 else OUTER)[e['i']], 3.4, 0.085), T, (-0.6 + 0.4 * e['i']) if e['ring'] == 0 else (-0.75 + 0.3 * e['i']))
    elif k == 'align': add(bell(1320, 1.6, 0.085, parts=((1, 1), (1.5, 0.7))), T, -0.5); add(bell(1980, 1.6, 0.06, parts=((1, 1),)), T + 0.07, 0.5); add(pad([440, 660], 1.4, 0.04, rise=0.05, fall=1.2), T)
    elif k == 'hex':
        for i, f in enumerate([660, 586.67, 495, 440, 330, 220]): add(bell(f, 2.4, 0.075), T - 0.9 + 0.15 * i, -0.5 + 0.2 * i)
    elif k == 'title': add(pad([110, 220, 330, 440, 550], S['title']['out1'] - T, 0.22, rise=1.6, fall=1.4), T); add(bell(440, 4, 0.12), T + 1.0)

m = max(np.abs(L).max(), np.abs(R).max()); g = 0.7 / m
pcm = (np.stack([L, R], 1) * g * 32767).astype('<i2')
with wave.open(sys.argv[2], 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
print('seconds', DUR, 'peak before gain', round(float(m), 3), 'events', len(EV))
