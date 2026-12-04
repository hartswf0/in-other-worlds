"""HAUL CELL COPY of cells/step/band.py (two edits: import path; a list of foot loads). band.py: the shared span simulation for card 06, The Bridge (owned by cell C, the step; reused by cell D).

    Band(tension).step(load_x, load_force) -> (top, bot)   world polylines (card px), one film frame (1/24 s) per call

The span is two edge chains of 48 nodes each: top between stage.A_TOP and stage.B_TOP, bottom between stage.A_BOT
and stage.B_BOT. Each chain is point masses joined by tension-only elastic segments, under gravity and velocity
damping. One parameter, tension in [0,1] (the pull at the ochre end), sets three things together:
  * the segments' stiffness EA (rises with tension),
  * their natural lengths (the hand takes cord in),
  * the pull of the band's web on each edge node, toward the other edge (zero at tension 0).
Calibration (inverse statics, see _calibrate): the natural lengths at tension 0 are those for which the frozen
stage.SLACK_TOP/SLACK_BOT are the static equilibrium under gravity alone; the natural lengths and web pulls at
tension 1 are those for which stage.TOP/BOT (the card's measured lines) are the static equilibrium.
The web itself is never drawn: the paper between the lines stays empty.
ALL RULES HERE ARE INVENTED for the film. None is recovered from footage.
Units: world px, film frames; node mass 1."""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
import stage as st
N = 48
G = 0.8                 # gravity, world px / frame^2
EA0, EA1 = 250.0, 4000.0  # segment stiffness at tension 0 and 1 (force per unit strain)
H1 = 400.0              # horizontal pull at tension 1 (force units; the span's own weight is 37)
DAMP = 0.06             # velocity damping per frame
SUB = 160               # substeps per frame
FOOT_HALF = 4.0         # half-width (world px) over which a foot load is spread on the top chain
FOOT_FORCE = 120.0      # full weight of the walker on one foot (about 3.2 x the weight of one edge chain)

def _calibrate(P, EA, H=None):
    """inverse statics for a chain at rest in shape P (n x 2, y down) under node weight G and extra vertical node loads.
    Returns natural lengths l0 (n-1), extra vertical loads tie (n) (down positive; 0 at the anchors), H."""
    d = np.diff(P, axis=0); s = d[:, 1] / d[:, 0]; ds = np.diff(s)
    if H is None: H = -G / float(np.mean(ds))            # gravity alone: needs constant ds (true for a parabola on uniform x)
    tie = np.zeros(len(P)); tie[1:-1] = -H * ds - G
    T = H * np.sqrt(1 + s * s); L = np.hypot(d[:, 0], d[:, 1])
    return L / (1 + T / EA), tie, H

class Chain:
    def __init__(self, P0, P1, sign):
        self.P0, self.P1 = np.array(P0, float), np.array(P1, float)
        self.l00, t0, self.H0 = _calibrate(self.P0, EA0)
        assert np.abs(t0).max() < 1e-6 * max(1, self.H0), 'SLACK is not a gravity equilibrium on these nodes'
        self.l01, self.tie1, _ = _calibrate(self.P1, EA1, H1 * sign)
    def params(self, tau):
        return self.l00 + (self.l01 - self.l00) * tau, EA0 + (EA1 - EA0) * tau, self.tie1 * tau
    def guess(self, tau): return self.P0 + (self.P1 - self.P0) * tau

class Band:
    """H3, the band under tension. Also the base class of the two rival hypotheses in hypotheses.py."""
    name = 'H3 band under tension'; collides = True
    def __init__(self, tension=0.0, relax=True):
        self.top_c = Chain(st.SLACK_TOP, st.TOP, +1.0)
        self.bot_c = Chain(st.SLACK_BOT, st.BOT, +1.0)
        self.tension = float(tension); self.t = 0
        self.P = [c.guess(self.tension) for c in (self.top_c, self.bot_c)]
        self.V = [np.zeros_like(p) for p in self.P]
        self.last = dict(load_x=None, load_force=0.0)
        if relax and 0.0 < self.tension < 1.0: self.relax()
    # ---- state
    def snapshot(self): return dict(tension=self.tension, t=self.t, P=[p.copy() for p in self.P], V=[v.copy() for v in self.V])
    def restore(self, s):
        self.tension = s['tension']; self.t = s['t']; self.P = [p.copy() for p in s['P']]; self.V = [v.copy() for v in s['V']]
    def set_tension(self, tension): self.tension = float(min(1.0, max(0.0, tension)))
    def relax(self, frames=400):
        d = self._damp(); self._damp = lambda: 2.5
        for _ in range(frames): self.step(None, 0.0)
        self._damp = lambda: d; self.V = [np.zeros_like(p) for p in self.P]; self.t = 0
    def _damp(self): return DAMP
    # ---- physics
    def _lengths(self, chain, tau, k): return chain.params(tau)[0]          # hook: H2 pays cord out here
    def _forces(self, k, P, load_x, load_force):
        chain = (self.top_c, self.bot_c)[k]; _, EA, tie = chain.params(self.tension); l0 = self._lengths(chain, self.tension, k)
        d = np.diff(P, axis=0); L = np.hypot(d[:, 0], d[:, 1]); T = np.maximum(0.0, EA * (L / l0 - 1.0))   # tension only: a cord cannot push
        f = (T / L)[:, None] * d; F = np.zeros_like(P); F[:-1] += f; F[1:] -= f
        F[:, 1] += G + tie
        if k == 0 and load_x is not None:
            # HAUL-CELL CHANGE (the only one besides the import path): load_x may be a list of (x, force) so two feet can load the line
            for lx, lf in (load_x if isinstance(load_x, (list, tuple)) else [(load_x, load_force)]):
                if not lf: continue
                w = np.clip(1.0 - np.abs(P[:, 0] - lx) / FOOT_HALF, 0, None); w[0] = w[-1] = 0
                if w.sum() > 0: F[:, 1] += lf * w / w.sum()
        self._T[k] = T
        return F
    def step(self, load_x=None, load_force=0.0):
        """advance one film frame with a vertical foot load of load_force centred at world x = load_x on the TOP line."""
        dt = 1.0 / SUB; dec = np.exp(-self._damp() * dt); self._T = [None, None]
        for _ in range(SUB):
            for k in (0, 1):
                F = self._forces(k, self.P[k], load_x, load_force)
                self.V[k] = (self.V[k] + F * dt) * dec; self.V[k][0] = 0; self.V[k][-1] = 0
                self.P[k] = self.P[k] + self.V[k] * dt
            self._after_substep(dt)
        self.t += 1; self.last = dict(load_x=load_x, load_force=load_force)
        return self.top(), self.bot()
    def _after_substep(self, dt): pass
    # ---- readout
    def top(self): return [[float(x), float(y)] for x, y in self.P[0]]
    def bot(self): return [[float(x), float(y)] for x, y in self.P[1]]
    def y_at(self, x, k=0): return float(np.interp(x, self.P[k][:, 0], self.P[k][:, 1]))
    def pull(self): return float(self._T[0].max()) if getattr(self, '_T', [None])[0] is not None else float(self.top_c.H0)
    def min_gap(self):
        xs = np.linspace(st.A_TOP[0], st.B_TOP[0], 200)
        return float(np.min(np.interp(xs, self.P[1][:, 0], self.P[1][:, 1]) - np.interp(xs, self.P[0][:, 0], self.P[0][:, 1])))

if __name__ == '__main__':
    for tau in (0.0, 0.25, 0.5, 0.75, 1.0):
        b = Band(tau); r0 = np.array(b.top()); x = 171.0; y0 = b.y_at(x)
        for i in range(60): b.step(None, 0)
        drift = float(np.abs(np.array(b.top()) - r0).max())
        for i in range(160): b.step(x, FOOT_FORCE * min(1, (i + 1) / 40))
        ref = (np.array(st.SLACK_TOP), np.array(st.TOP))
        print('tension %.2f rest drift %.4f  deflection under foot %.2f px  min gap loaded %.2f  pull %.1f' % (tau, drift, b.y_at(x) - y0, b.min_gap(), b.pull()))
    b = Band(1.0); print('RMS to CARD at tension 1: %.4f' % float(np.sqrt(np.mean((np.array(b.top()) - np.array(st.TOP)) ** 2 + (np.array(b.bot()) - np.array(st.BOT)) ** 2))))
