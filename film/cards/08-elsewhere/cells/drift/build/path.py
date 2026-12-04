"""B6 Whitney Harmonic Motion: the dot's motion is an oscillator bank, HANDMADE in code.
All positions here are 'apparent card px': where the dot is seen on the wall plane from the CARD station
(stage.dot_world(apparent) gives the world point on the dot plane d = -120). Time t is seconds after the dot's
first frame (cell frame ONSET, film time 29.5 s).

    p(t) = C(t) + e(t) * ( AX * cos(2 pi F1 t + PHX),  AY * cos(2 pi F2 t + PHY) )        F2 = 1.5 * F1

  two oscillators in a 3:2 frequency relation (y : x), stated phases, one decaying envelope e(t) = exp(-(t/TAU)^3),
  riding on a slow carrier C(t) that is not an oscillator: cubic Hermite segments through four hand-set knots.
  The carrier holds still for 3 s, is solved at T_RETURN so that p(T_RETURN) = START exactly (the dot goes back
  through the place it was first seen), and reaches the card's address at T_ARRIVE.
The same two phases drive the two sine tones in sound.py (audio frequency = K_AUDIO * motion frequency)."""
import os, sys, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL))
sys.path.insert(0, FILM)
import stage

FPS = 24; NF = 312                      # 13 s: film 27.0 to 40.0 s
ONSET = 60                              # first cell frame with the dot (film 29.5 s)
START = (181.0, 175.0)                  # apparent: x, y of cells/reach/handoff.json last_modelled_position (see amendments)
TARGET = tuple(stage.DOT['c'])          # the card's address (221.3, 113.1) apparent
R_SEED = math.sqrt(9 * 7 / 4.0) * 2.2   # seed 9 x 7 source px at 2.2 world px per source px: equal-area radius 8.73
R_FULL = stage.DOT['r']
F1 = 0.4; F2 = 1.5 * F1                # Hz: x oscillator, y oscillator (3:2)
AX, AY = 11.0, 11.0                    # apparent px
PHX, PHY = 0.0, math.pi                 # both start at an extreme, so the dot starts from rest: x at the right of its swing, y at the top (going down)
TAU = 6.0
T_HOLD, T_RETURN, T_ARRIVE = 3.0, 136 / 24.0, 10.0
T_SWELL = (T_RETURN, T_RETURN + 2.6)
K_AUDIO = 220.0 / F1                    # tone 1 = 220 Hz, tone 2 = 330 Hz: a fifth, the same 3:2
T_END = (NF - 1 - ONSET) / FPS

def env(t): return np.exp(-(np.asarray(t, float) / TAU) ** 3)
def osc(t):
    t = np.asarray(t, float)
    return np.stack([AX * np.cos(2 * np.pi * F1 * t + PHX), AY * np.cos(2 * np.pi * F2 * t + PHY)], -1)
C0 = np.array(START) - env(0.0) * osc(0.0)
CR = np.array(START) - env(T_RETURN) * osc(T_RETURN)
_kt = np.array([0.0, T_HOLD, T_RETURN, T_ARRIVE, T_END + 1.0])
_kc = np.array([C0, C0, CR, TARGET, TARGET])
_km = np.zeros((5, 2)); _km[2] = 0.8 * (np.array(TARGET) - C0) / (T_ARRIVE - T_HOLD)      # carrier velocity at the return knot; zero at the others
def carrier(t):
    t = np.asarray(t, float); i = np.clip(np.searchsorted(_kt, t, side='right') - 1, 0, 3); h = _kt[i + 1] - _kt[i]; u = ((t - _kt[i]) / h)[..., None]
    h = h[..., None]; h00 = 2 * u ** 3 - 3 * u ** 2 + 1; h10 = u ** 3 - 2 * u ** 2 + u; h01 = -2 * u ** 3 + 3 * u ** 2; h11 = u ** 3 - u ** 2
    return h00 * _kc[i] + h10 * h * _km[i] + h01 * _kc[i + 1] + h11 * h * _km[i + 1]
def pos(t): return carrier(t) + env(t)[..., None] * osc(t)
def radius(t):
    u = np.clip((np.asarray(t, float) - T_SWELL[0]) / (T_SWELL[1] - T_SWELL[0]), 0, 1); u = u * u * (3 - 2 * u)
    return R_SEED + (R_FULL - R_SEED) * u

# shots (cell frames, inclusive first, exclusive last)
SHOTS = [dict(id='A_eyes', f0=0, f1=48, kind='print'),
         dict(id='O1_opening', f0=48, f1=150, kind='stage', cam=stage.cam(181.0, 162.0, 1000.0)),
         dict(id='G_girl', f0=150, f1=175, kind='cutout', name='girl', src0=113),
         dict(id='O2_opening', f0=175, f1=276, kind='stage', cam=stage.cam(196.0, 128.0, 1000.0)),
         dict(id='M_man', f0=276, f1=312, kind='cutout', name='man', src0=200)]
def shot_of(f): return next(s for s in SHOTS if s['f0'] <= f < s['f1'])

def state(f):
    """the dot's state at cell frame f (None before ONSET): apparent xy, world xy on the dot plane, radii."""
    if f < ONSET: return None
    t = (f - ONSET) / FPS; a = pos(t); r = float(radius(t)); k = stage.DOT_R_WORLD / stage.DOT['r']
    return dict(f=f, t=t, apparent=(float(a[0]), float(a[1])), world=stage.dot_world((float(a[0]), float(a[1]))), r_apparent=r, r_world=r * k)

_th = np.linspace(0, 2 * np.pi, 2880, endpoint=False)
_RIM = np.stack([stage.OP['c'][0] + stage.OP['rx'] * np.cos(_th), stage.OP['c'][1] + stage.OP['ry'] * np.sin(_th)], -1)
def clearance(st, cam):
    """world px (wall plane) between the dot's disc as seen from `cam` and the opening's rim. Negative = hidden by green."""
    x, y = stage.project(st['world'], cam, stage.D_DOT); s0 = stage.scale(cam, 0.0)
    wx = cam['cx'] + (x - stage.W / 2) / s0; wy = cam['cy'] + (y - stage.H / 2) / s0      # dot centre seen on the wall plane
    rw = st['r_world'] * stage.scale(cam, stage.D_DOT) / s0
    inside = ((wx - stage.OP['c'][0]) / stage.OP['rx']) ** 2 + ((wy - stage.OP['c'][1]) / stage.OP['ry']) ** 2 < 1
    d = float(np.hypot(_RIM[:, 0] - wx, _RIM[:, 1] - wy).min())
    return (d if inside else -d) - rw

if __name__ == '__main__':
    fs = np.arange(ONSET, NF); sts = [state(int(f)) for f in fs]
    ap = np.array([s['apparent'] for s in sts]); wd = np.array([s['world'] for s in sts])
    step_ap = np.hypot(*np.diff(ap, axis=0).T)
    print('C0', C0, 'CR', CR, 'max apparent step', step_ap.max(), '-> screen px at D=1000', step_ap.max() * stage.scale(stage.CARD, 0))
    print('y max', ap[:, 1].max(), 'at t', fs[ap[:, 1].argmax()] / 24 - ONSET / 24, 'x range', ap[:, 0].min(), ap[:, 0].max(), 'y min', ap[:, 1].min())
    for s in SHOTS:
        if s['kind'] == 'stage':
            cl = [clearance(state(f), s['cam']) for f in range(max(s['f0'], ONSET), s['f1'])]; print(s['id'], 'min clearance', min(cl))
    print('clearance at CARD all frames', min(clearance(s, stage.CARD) for s in sts))
    tw = np.array(stage.dot_world()); dist = np.hypot(*(wd - tw).T)
    for f in (263, 264, 287, 311): print(f, 'dist to dot_world', dist[f - ONSET], 'r', sts[f - ONSET]['r_apparent'])
    i = int(round(T_RETURN * 24)); print('return frame', ONSET + i, 'dist to START', np.hypot(*(ap[i] - START)), 'min dist to start after t=4', np.hypot(*(ap[96:] - np.array(START)).T).min())
    # spectrum of frame-to-frame velocity
    for nm, tr in (('x', wd[:, 0]), ('y', wd[:, 1])):
        v = np.diff(tr); v = v * np.hanning(len(v)); n = 1 << 16; sp = np.abs(np.fft.rfft(v, n)); fr = np.fft.rfftfreq(n, 1 / 24)
        m = (fr > 0.15) & (fr < 2); print(nm, 'velocity peak Hz', fr[m][sp[m].argmax()])
