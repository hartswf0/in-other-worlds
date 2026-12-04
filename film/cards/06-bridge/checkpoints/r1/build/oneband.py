"""oneband.py (editor, repair r1): ONE band program for the whole film. This is cells/step/band.py (r1, rigid sole) unchanged,
plus the one thing cell haul's copy had added: step() also accepts a list of (x, force) foot loads, so two feet can stand on
the top line during the crossing. Constants (FOOT_HALF 9, EA0 250, EA1 4000, G, DAMP ...) are cells/step/band.py's own."""
import os, sys, numpy as np
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CARD); sys.path.insert(0, os.path.join(CARD, 'cells', 'step'))
import band
class OneBand(band.Band):
    name = 'H3 band under tension (cells/step/band.py r1 + list of foot loads)'
    def _forces(self, k, P, load_x, load_force):
        if k == 0 and self.sole is None and isinstance(load_x, (list, tuple)):
            F = super()._forces(k, P, None, 0.0)
            for lx, lf in load_x:
                if not lf: continue
                w = np.clip(1.0 - np.abs(P[:, 0] - lx) / band.FOOT_HALF, 0, None); w[0] = w[-1] = 0
                if w.sum() > 0: F[:, 1] += lf * w / w.sum()
            return F
        return super()._forces(k, P, load_x, load_force)
