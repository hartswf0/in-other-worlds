"""S260: three executable hypotheses for the same resting line. All three give stage.SLACK at rest.
All three are INVENTED rule sets; none is recovered from footage. Same interface as band.Band."""
import numpy as np, band
from band import st

class H1Picture:
    """H1: the line is a picture. Nothing in this program reads the foot: no collider, no state."""
    name = 'H1 picture'; collides = False
    def __init__(self):
        self.P = [np.array(st.SLACK_TOP, float), np.array(st.SLACK_BOT, float)]; self.t = 0; self.tension = 0.0
    def snapshot(self): return dict(t=self.t)
    def restore(self, s):
        self.t = s['t']
        if 'P' in s: self.P = [np.array(p, float) for p in s['P']]
    def step(self, load_x=None, load_force=0.0): self.t += 1; return self.top(), self.bot()
    def top(self): return [[float(x), float(y)] for x, y in self.P[0]]
    def bot(self): return [[float(x), float(y)] for x, y in self.P[1]]
    def y_at(self, x, k=0): return float(np.interp(x, self.P[k][:, 0], self.P[k][:, 1]))
    def pull(self): return 0.0
    def min_gap(self): return float(np.min(self.P[1][:, 1] - self.P[0][:, 1]))

class H2SlackCord(band.Band):
    """H2: a slack cord that is not made fast at the ochre end. It hangs in SLACK under its own weight; whenever the
    pull in it exceeds 1.25 x its resting pull, cord pays out (natural length grows) and never comes back."""
    name = 'H2 slack cord'; collides = True; PAY = 0.0025
    def __init__(self):
        super().__init__(0.0); self.extra = [1.0, 1.0]
        self.Trest = [float((c.H0 * np.sqrt(1 + (np.diff(c.P0[:, 1]) / np.diff(c.P0[:, 0])) ** 2)).max()) for c in (self.top_c, self.bot_c)]
    def snapshot(self): s = super().snapshot(); s['extra'] = list(self.extra); return s
    def restore(self, s): super().restore(s); self.extra = list(s.get('extra', [1.0, 1.0]))
    def _lengths(self, chain, tau, k): return chain.params(tau)[0] * self.extra[k]
    def _after_substep(self, dt):
        for k in (0, 1):
            over = float(self._T[k].max()) / self.Trest[k] - 1.25
            if over > 0: self.extra[k] += self.PAY * over * dt

class H3Band(band.Band):
    """H3: the band under tension (band.Band itself). Deflects and holds; stiffness rises with tension."""
    name = 'H3 band under tension'

def worlds(): return {'H1': H1Picture(), 'H2': H2SlackCord(), 'H3': H3Band(0.0)}
