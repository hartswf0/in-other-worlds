#!/usr/bin/env python3
"""sound.py (cell four-views): one continuous track, 48 kHz mono.
FORAGED: each world's own clip sound under its own view (child: the 1938 source is silent, so its view has no clip sound).
HANDMADE: the band as a string. The arcs between neighbouring gripping hands each sound f = 55 Hz * (2 pi r) / (arc length),
arc length summed from the logged node positions of the simulation frame on screen; when a hand is off the line its arc joins
its neighbour's. The two arcs that meet at the viewpoint's own grip are twice as loud. Struck at every cut."""
import os, json, wave, math
import numpy as np
import views as VW
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = os.path.join(CARD, 'sources', 'four-sheets'); OUT = os.path.join(CARD, 'sources', 'four-views'); SR = 48000; FPS = 24
CLIPS = [  # shot, world wav, src_start, src_end, gain.  V4a: the rectangle shows clip frames from 34 at the clip's own rate, so its sound starts at 34 / 29.97 s: in sync
    ('V1', 'halt', 3.0, 5.2, 0.9), ('V2', 'mark', 3.2, 4.15, 0.35), ('V4a', 'fire', 34 / 29.97, 34 / 29.97 + 1.5, 0.9), ('V4', 'fire', 34 / 29.97 + 1.5, 4.95, 0.9), ('X2', 'fire', 0.0, 1.1, 0.9)]

def rd(w):
    wv = wave.open(os.path.join(SRC, w + '.wav')); x = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float64) / 32768; assert wv.getframerate() == SR and wv.getnchannels() == 1; return x

def main():
    S, g, V, comp, L, LV, vo = VW.main(write=False); runs = {'selected': L, 'variant': LV}
    vl = json.load(open(os.path.join(CELL, 'viewlog.json')))['frames']; n = len(vl); N = n * SR // FPS
    # per screen frame: for each operator's arc (starting at its node, running to the next gripping node): frequency and gain
    freq = np.zeros((n, 4)); amp = np.zeros((n, 4)); OPS = VW.OPS
    for i, fr in enumerate(vl):
        Lr = runs[fr['run']]; f = fr['sim_frame']; x = Lr['x'][f]; seg = np.linalg.norm(np.roll(x[:S.NSEG], -1, 0) - x[:S.NSEG], axis=1)
        nodes = sorted((Lr['node'][op], op) for op in OPS if Lr['grip'][f][op])
        for k, (nd, op) in enumerate(nodes):
            nx = nodes[(k + 1) % len(nodes)][0]; ln = seg[np.arange(nd, nx if nx > nd else nx + len(seg)) % len(seg)].sum()
            j = OPS.index(op); freq[i, j] = 55.0 * 2 * math.pi * S.R / max(ln, 1e-6)
            near = fr['viewpoint'] in (op, nodes[(k + 1) % len(nodes)][1]); amp[i, j] = 0.085 if near else 0.04
    t = np.arange(N) / SR * FPS; idx = np.clip(t.astype(int), 0, n - 1)
    cuts = [0] + [i for i in range(1, n) if vl[i]['shot'] != vl[i - 1]['shot']]
    strike = np.ones(N)
    for c in cuts:
        s0 = c * SR // FPS; k = np.arange(N - s0)
        strike[s0:] = 1 + 1.6 * np.exp(-k / (0.22 * SR))
    out = np.zeros(N); sm = int(0.012 * SR); ker = np.ones(sm) / sm
    for j in range(4):
        fj = freq[idx, j]                                        # a silent voice keeps its last pitch so it does not chirp when it returns
        nz = fj > 0; last = np.maximum.accumulate(np.where(nz, np.arange(N), 0)); fj = np.where(nz, fj, fj[last]); fj[fj <= 0] = 220.0
        fj = np.convolve(fj, ker, 'same'); a = np.convolve(amp[idx, j], ker, 'same')
        ph = 2 * math.pi * np.cumsum(fj) / SR
        out += a * strike * (np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph))
    used = []
    shots = {}
    for i, fr in enumerate(vl): shots.setdefault(fr['shot'], [i, i]); shots[fr['shot']][1] = i
    for shot, w, a0, a1, gain in CLIPS:
        s0 = shots[shot][0] * SR // FPS; room = (shots[shot][1] + 1) * SR // FPS - s0
        x = rd(w)[int(a0 * SR):int(a1 * SR)][:room].copy(); e = int(0.008 * SR); x[:e] *= np.linspace(0, 1, e); x[-e:] *= np.linspace(1, 0, e)
        out[s0:s0 + len(x)] += gain * x
        used.append(dict(shot=shot, world=w, wav=os.path.relpath(os.path.join(SRC, w + '.wav'), CARD), src_start=a0, src_end=round(a0 + len(x) / SR, 3), out_start=round(s0 / SR, 3), gain=gain))
    pk = np.abs(out).max(); out = out / max(1.0, pk / 0.89)
    wv = wave.open(os.path.join(OUT, 'sound.wav'), 'w'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((out * 32767).astype(np.int16).tobytes()); wv.close()
    q = SR // 4; lev = [round(float(20 * np.log10(max(1e-9, np.sqrt((out[i:i + q] ** 2).mean())))), 1) for i in range(0, N, q)]
    json.dump(dict(clip_sound=used, handmade='arc pitches, f = 55*(2 pi r)/arc length from the logged nodes; partials 1, 0.3, 0.12; struck at cuts',
                   arc_hz_first_frame=freq[0].tolist(), arc_hz_min=freq[freq > 0].min(), arc_hz_max=freq.max(), level_dbfs_per_quarter_second=lev, min_dbfs=min(lev), peak_scale=float(max(1.0, pk / 0.89))),
              open(os.path.join(CELL, 'soundlog.json'), 'w'), indent=1)
    print('sound', N / SR, 's min dBFS/quarter', min(lev), 'hz', freq[0])
if __name__ == '__main__': main()
