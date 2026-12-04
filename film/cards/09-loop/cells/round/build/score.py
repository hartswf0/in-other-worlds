#!/usr/bin/env python3
"""S020 Common Source Score: the line-score compiler for the whole film.

One score (a list of ink samples as in state/line.json) -> two renders:
  render_ink(samples, view)        the picture of the line
  render_tone(samples, n, nibs)    mapping A, the handmade pencil/nib tone used in the film
  render_tone_b(samples, n, nibs)  mapping B, an independent variable-area "optical" mapping (kept for comparison)
Every ink sample owns exactly one audio sample range (sample_range()).

Sample fields used: i, frame, sub, nsub, x, y, width, heading, stroke, nib_id, contact,
optional: speed (sheet px / frame), osc (ring oscillator phase, rad), arc (sheet px along the stroke).
A digitally made mapping after McLaren's Synchromy; not an optical process.
"""
import numpy as np, cv2, json, math
SR = 48000; FPS = 24; SPF = SR // FPS          # 2000 audio samples per picture frame
PAPER = (250, 242, 231); BLACK = (30, 29, 24)   # RGB, sampled from ref/card.png

def sample_range(s):
    n = s.get('nsub', 1); k = s.get('sub', 0)
    a = s['frame'] * SPF + (k * SPF) // n
    b = s['frame'] * SPF + ((k + 1) * SPF) // n
    return a, b

def check_ranges(samples):
    """every ink sample has exactly one range, ranges are non-empty and disjoint per nib"""
    seen = {}; bad = 0
    for s in samples:
        a, b = sample_range(s)
        if b <= a: bad += 1
        key = (s.get('nib_id'), a)
        if key in seen: bad += 1
        seen[key] = s['i']
    return dict(samples=len(samples), ranges=len(seen), empty_or_duplicate=bad)

def render_ink(samples, view, size=960, upto=None, ss=2, base=None):
    """view = (cx, cy, z): sheet point at the screen centre, screen px per sheet px. Returns BGR uint8."""
    cx, cy, z = view; S = size * ss
    img = np.full((S, S, 3), PAPER[::-1], np.uint8) if base is None else cv2.resize(base, (S, S))
    col = BLACK[::-1]
    prev = None
    for s in samples:
        if upto is not None and s['i'] > upto: break
        px = ((s['x'] - cx) * z + size / 2) * ss; py = ((s['y'] - cy) * z + size / 2) * ss
        r = max(0.6 * ss, s['width'] * z * ss / 2)
        if -200 < px < S + 200 and -200 < py < S + 200:
            cv2.circle(img, (int(round(px * 16)), int(round(py * 16))), int(round(r * 16)), col, -1, cv2.LINE_AA, 4)
        if prev is not None and prev[3] == s.get('stroke') and prev[4] == s.get('nib_id'):
            x0, y0, r0 = prev[0], prev[1], prev[2]
            dx, dy = px - x0, py - y0; d = math.hypot(dx, dy)
            if d > 0.5 and (min(px, x0) < S + 200 and max(px, x0) > -200 and min(py, y0) < S + 200 and max(py, y0) > -200):
                nx, ny = -dy / d, dx / d
                poly = np.array([[x0 + nx * r0, y0 + ny * r0], [px + nx * r, py + ny * r],
                                 [px - nx * r, py - ny * r], [x0 - nx * r0, y0 - ny * r0]])
                cv2.fillConvexPoly(img, np.round(poly * 16).astype(np.int32), col, cv2.LINE_AA, 4)
        prev = (px, py, r, s.get('stroke'), s.get('nib_id'))
    return cv2.resize(img, (size, size), interpolation=cv2.INTER_AREA) if ss > 1 else img

_rng = np.random.RandomState(9)
_GRAIN = _rng.uniform(-1, 1, 1 << 16)          # the paper's tooth: one fixed table, indexed by place along the line

def _grain(u):
    k = np.floor(u).astype(np.int64); f = u - k
    return _GRAIN[k & 0xFFFF] * (1 - f) + _GRAIN[(k + 1) & 0xFFFF] * f

def render_tone(samples, n, nibs):
    """Mapping A. level <- width; pitch <- ring oscillator phase (returns to f0 when the phase comes back to 0);
    scratch <- the paper's tooth read at the nib's speed; a tick where a stroke starts (point meets paper)."""
    out = np.zeros(n); amp = np.zeros(n); frq = np.zeros(n); arc = np.zeros(n); spd = np.zeros(n)
    ticks = []
    last = None
    for s in samples:
        a, b = sample_range(s)
        if a >= n: continue
        b = min(b, n)
        nb = nibs[s['nib_id']]
        f0 = nb['tone_f0']
        f = f0 * 2 ** (nb.get('tone_dev_semitones', 2.0) * (1 - math.cos(s.get('osc', 0.0))) / 2 / 12)
        amp[a:b] = min(1.2, s['width'] / nb['w_max']); frq[a:b] = f
        a0 = s.get('arc', 0.0); a1 = a0 + s.get('speed', 0.0) / s.get('nsub', 1)
        arc[a:b] = np.linspace(a0, a1, b - a, endpoint=False); spd[a:b] = min(1.5, s.get('speed', 0.0) / nb['v0'])
        if last is None or last != (s.get('stroke'), s.get('nib_id')): ticks.append(a)
        last = (s.get('stroke'), s.get('nib_id'))
    k = int(SR * 0.004); ker = np.hanning(2 * k + 1); ker /= ker.sum()
    env = np.convolve(amp, ker, 'same'); senv = np.convolve(spd, ker, 'same')
    frq_s = np.where(frq > 0, frq, np.nan)
    idx = np.where(~np.isnan(frq_s))[0]
    if len(idx) == 0: return out
    frq_f = np.interp(np.arange(n), idx, frq_s[idx])
    ph = 2 * np.pi * np.cumsum(frq_f) / SR
    tone = sum(np.sin(h * ph) / h ** 1.5 for h in (1, 2, 3, 4, 5, 6))
    scratch = _grain(arc / 2.5)                     # tooth every 2.5 sheet px
    scratch = scratch - np.convolve(scratch, np.ones(24) / 24, 'same')
    out = 0.16 * env * tone + 0.30 * env * senv * scratch
    for a in ticks:                                  # the point touching paper: a short grain burst
        m = min(n - a, int(SR * 0.03))
        if m > 0: out[a:a + m] += 0.35 * _grain(np.arange(m) * 0.9 + a) * np.exp(-np.arange(m) / (SR * 0.006))
    return out

def render_tone_b(samples, n, nibs):
    """Mapping B, independent of A: a variable-area track. Pulse rate <- heading (one octave per full turn),
    pulse width <- line width. No oscillator phase, no speed, no grain."""
    out = np.zeros(n); ph = 0.0
    for s in samples:
        a, b = sample_range(s)
        if a >= n: continue
        b = min(b, n); nb = nibs[s['nib_id']]
        f = 110.0 * 2 ** ((s['heading'] % (2 * math.pi)) / (2 * math.pi))
        duty = 0.08 + 0.42 * min(1.0, max(0.0, (s['width'] - nb['w_min']) / (nb['w_max'] - nb['w_min'])))
        t = ph + f * np.arange(b - a) / SR
        out[a:b] = np.where((t % 1.0) < duty, 0.25, -0.25 * duty / (1 - duty))
        ph = (ph + f * (b - a) / SR) % 1.0
    return out

if __name__ == '__main__':
    import sys, os
    line = json.load(open(sys.argv[1])); print(check_ranges(line))
