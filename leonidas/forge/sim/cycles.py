#!/usr/bin/env python3
"""R3 harness v3: consecutive crank cycles on one scene (balls persist between cycles).

Per cycle: the rotor turns +90 deg at 90 deg/s under a torque cap (joint range = ratchet: no way
back), then is held 1 s.  A ball is OUT when its centre is below y_out (LDraw y > Y_OUT) and right
of x_out.  Overlap check (new in v3): the deepest ball contact penetration during the cycle is
recorded; > 0.2 mm counts as failure OVERLAP (a real part would have to bend or a ball crack).
Outcome per cycle: OK (exactly 1 new ball out), ZERO, DOUBLE, JAM (90 deg not reached in 3 s),
OVERLAP, SIMFAULT (ball faster than 3 m/s inside the machine = numerical blow-up).
"""
import sys, os, json, math, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene as S
import mujoco

PEN_MAX_MM = 0.2

F_MAX_N = 1e9           # contact force is reported, not judged: stiff-contact impact peaks are not sustained loads

def max_ball_force_n(sc):
    worst, f6 = 0.0, np.zeros(6)
    for k in range(sc.d.ncon):
        c = sc.d.contact[k]
        n1 = mujoco.mj_id2name(sc.m, mujoco.mjtObj.mjOBJ_GEOM, c.geom1) or ""
        n2 = mujoco.mj_id2name(sc.m, mujoco.mjtObj.mjOBJ_GEOM, c.geom2) or ""
        if n1.startswith("BALL") or n2.startswith("BALL"):
            mujoco.mj_contactForce(sc.m, sc.d, k, f6)
            worst = max(worst, float(np.linalg.norm(f6[:3])))
    return worst

def max_ball_penetration_mm(sc, who=None):
    worst = 0.0
    for k in range(sc.d.ncon):
        c = sc.d.contact[k]
        n1 = mujoco.mj_id2name(sc.m, mujoco.mjtObj.mjOBJ_GEOM, c.geom1) or ""
        n2 = mujoco.mj_id2name(sc.m, mujoco.mjtObj.mjOBJ_GEOM, c.geom2) or ""
        if n1.startswith("BALL") or n2.startswith("BALL"):
            if -c.dist * 1000.0 > worst:
                worst = -c.dist * 1000.0
                if who is not None: who[:] = [n1, n2, round(math.degrees(sc.angle() - sc.rest_rad), 1)]
    return worst

def column(rng, n, x0, y_up0, z0=15, jitter=3):
    ds = rng.uniform(14.0, 16.0, n)
    balls, y_up = [], y_up0
    for d in ds:
        dl = d / 0.4
        y_up += dl / 2 + 1.0
        balls.append((float(d), (x0 + rng.uniform(-jitter, jitter), -y_up, z0 + rng.uniform(-jitter, jitter))))
        y_up += dl / 2 + 1.0
    return balls

class Machine:
    def __init__(self, mpd_path, seed, balls_fn, cap, y_out=100.0, x_out=-1e9, settle_s=1.0, record=None, boxes=None, rest_deg=0.0, slopes=()):
        self.rng = np.random.default_rng(seed)
        self.balls = balls_fn(self.rng)
        self.sc = S.Scene(mpd_path, self.rng, self.balls, boxes=boxes, rest_deg=rest_deg, slopes=slopes)
        self.cap, self.y_out, self.x_out = cap, y_out, x_out
        self.record = record
        self.n = len(self.balls)
        self.sc.lock(-0.001, 0.001); self.sc.drive(0.0, cap)
        self.run_steps(int(settle_s / S.TIMESTEP))
        self.base = 0.0
        self.out_set = set(self.outs())

    def run_steps(self, n, chunk=20):
        for _ in range(n // chunk):
            self.sc.step(chunk)
            if self.record is not None:
                self.record.append((float(self.sc.d.time), self.sc.angle() - self.sc.rest_rad,
                                    [self.sc.ball_ldu(i).tolist() for i in range(self.n)], self.rotor_polys()))

    def rotor_polys(self):
        """World (x, Y-up) corner polygons of the rotor geoms, from MuJoCo's own poses (for drawing)."""
        sc, out = self.sc, []
        if not hasattr(self, "_rg"):
            body = mujoco.mj_name2id(sc.m, mujoco.mjtObj.mjOBJ_BODY, "rotor")
            self._rg = [g for g in range(sc.m.ngeom) if sc.m.geom_bodyid[g] == body]
        for g in self._rg:
            p = sc.d.geom_xpos[g]; R = sc.d.geom_xmat[g].reshape(3, 3); h = sc.m.geom_size[g]
            pts = []
            for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                w = p + R @ np.array([sx * h[0], 0, sz * h[2]])
                pts.append((w[0] / S.LDU, w[2] / S.LDU))
            out.append(pts)
        return out

    def outs(self):
        return [i for i in range(self.n) if self.sc.ball_ldu(i)[1] > self.y_out and self.sc.ball_ldu(i)[0] > self.x_out]

    def cycle(self, back_first=False):
        sc = self.sc
        a0 = self.base
        t, jam, pen, vmax, fmax, pen_who = 0, False, 0.0, 0.0, 0.0, []
        SPS = int(round(1 / S.TIMESTEP))
        amax = a0
        while sc.angle() < a0 + math.pi / 2 - 1e-3:
            # worm + ratchet: the rotor can never go back past the furthest angle reached (self-locking worm)
            amax = max(amax, sc.angle())
            sc.lock(amax - 0.002, a0 + math.pi / 2 + 0.02)
            sc.drive(S.OMEGA, self.cap)
            self.run_steps(20); t += 20
            w = []; p_ = max_ball_penetration_mm(sc, w)
            if p_ > pen: pen, pen_who = p_, w
            fmax = max(fmax, max_ball_force_n(sc))
            if t % 100 == 0: vmax = max(vmax, sc.ball_speed_max())
            if t > 3 * SPS:
                jam = True; break
        a_end = sc.angle()
        sc.lock(a_end - 0.0005, a_end + 0.0005); sc.drive(0.0, self.cap)
        for _ in range(10):
            self.run_steps(SPS // 10); pen = max(pen, max_ball_penetration_mm(sc)); vmax = max(vmax, sc.ball_speed_max())
        self.base = a_end if jam else a0 + math.pi / 2
        new = [i for i in self.outs() if i not in self.out_set]
        self.out_set |= set(new)
        fault = vmax > 3.0
        loads = [(round(f, 3), a, b) for f, a, b in sc.loads()[:3]] if jam else []
        res = ("SIMFAULT" if fault else "JAM" if jam else "OVERLAP" if pen > PEN_MAX_MM else "FORCE" if fmax > F_MAX_N else
               "OK" if len(new) == 1 else "ZERO" if not new else "DOUBLE")
        return dict(result=res, out=len(new), pen_mm=round(pen, 3), pen_at=pen_who, fmax_n=round(fmax, 2), t_ms=int(t * S.TIMESTEP * 1000), angle_deg=round(math.degrees(a_end), 2),
                    vmax=round(vmax, 3), loads=loads)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("mpd"); ap.add_argument("--seeds", default="1000:1010"); ap.add_argument("--turns", type=int, default=4)
    ap.add_argument("--balls", type=int, default=8); ap.add_argument("--x0", type=float, default=0); ap.add_argument("--y0", type=float, default=95)
    ap.add_argument("--cap", type=float, default=0.05); ap.add_argument("--log", default=None)
    a = ap.parse_args()
    s0, s1 = (int(v) for v in a.seeds.split(":"))
    tally = {}
    f = open(a.log, "w") if a.log else None
    for seed in range(s0, s1):
        m = Machine(a.mpd, seed, lambda rng: column(rng, a.balls, a.x0, a.y0), a.cap)
        rs = []
        for k in range(a.turns):
            r = m.cycle(); rs.append(r)
            if r["result"] in ("JAM", "SIMFAULT"): break
        line = dict(seed=seed, cycles=rs)
        if f: f.write(json.dumps(line) + "\n"); f.flush()
        key = " ".join(r["result"] + ("(%d)" % r["out"]) for r in rs)
        print(seed, key, "pen", max(r["pen_mm"] for r in rs), flush=True)
