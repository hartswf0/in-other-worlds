"""One episode in MuJoCo: settle gumballs in the hopper, then run K "dispense" commands.

Modes
  closed : like a closed-loop Pybricks program -- run the motor at a set speed until the outlet
           sensor sees a ball (or timeout), then brake; jam recovery: reverse briefly on stall.
  open   : fixed motor angle per command (META['open_loop_deg']), no sensor in the loop.
  fill   : capacity test -- pour many balls, settle, count what the machine holds.

All lengths in metres inside; metrics are reported in mm / s.
"""
import colorsys  # noqa: F401  (used by mjcf)
import json
import math
import os
import time

import mujoco
import numpy as np

import mjcf

HERE = os.path.dirname(os.path.abspath(__file__))

DEFAULTS = {
    "timestep": 0.0005,            # s
    "solref": [0.001, 1.0],        # contact time constant (s) = 2 x timestep (MuJoCo minimum), damping ratio
    "solimp": [0.99, 0.999, 0.001, 0.5, 2],   # stiff contacts: chosen by a sweep on ref_wheel (README)
    "control_dt": 0.01,            # controller tick (s); Pybricks loops are of this order (ASSUMED)
    "n_balls": 60,
    "ball_d_mm": [15.5, 16.5],     # uniform, unless META['ball_diameter_mm'] says otherwise
    "ball_density": 1200.0,        # kg/m3, ASSUMED (sugar-shell gumball)
    "commands": 20,
    "cmd_timeout": 6.0,            # s per command before it counts as "zero"
    "settle_after": 0.6,           # s after the motor stops, still counting arrivals
    "initial_settle": 1.5,         # s, balls drop into the hopper with the motor braked
    "jam_s": 0.5,                  # stall (duty saturated, speed < 20 % of target) longer than this = jam
    "reverse_s": 0.3,              # closed-loop jam recovery: reverse this long
    "speed_kp": 0.5,               # PI speed loop: duty per (rad/s), times omega0 (loop gain 0.5)
    "speed_ki": 5.0,               # integral gain, times omega0 (integral time 0.1 s)
    "pen_fail_mm": 0.5,            # ball-part penetration above this = physics failure
    "abort_after_stuck": 3,        # stop a run after this many consecutive jammed zeros with the motor stuck
    "friction_range": [0.3, 0.6],
    "size_jitter": 0.03,           # +-3 % ball size (one factor per seed)
    "part_jitter_mm": 0.2,         # +- per axis, per part (collision only)
    "record_fps": 30,
    "park_delay": 0.3,             # s a counted ball stays visible in the outlet before it is removed
    "fill_max_balls": 260,
    "fill_settle": 3.0,
    "fill_solver": 'solver="PGS" iterations="30"',   # Newton is ~4x slower with 150+ balls (README)
    "solver": 'solver="Newton"',
    "motor": {                     # overridden by motor.json
        "tau_stall": 0.15, "omega0": math.radians(1000.0), "armature": 1e-5, "damping": 1e-5,
        "friction": 0.0, "source": "ASSUMED (fallback when motor.json is absent)",
    },
}


def load_cfg(overrides=None):
    cfg = json.loads(json.dumps(DEFAULTS))
    mpath = os.path.join(HERE, "motor.json")
    if os.path.exists(mpath):
        mj = json.load(open(mpath))
        for k in ("tau_stall", "omega0", "armature", "damping", "friction", "source", "motor"):
            if k in mj:
                cfg["motor"][k] = mj[k]
        if "omega0_dps" in mj:
            cfg["motor"]["omega0"] = math.radians(mj["omega0_dps"])
    if overrides:
        for k, v in overrides.items():
            cfg[k] = v
    return cfg


def _ball_range(machine, cfg):
    bd = machine.get("META", {}).get("ball_diameter_mm", cfg["ball_d_mm"])
    if isinstance(bd, (int, float)):
        bd = [bd, bd]
    return float(bd[0]) / 1000, float(bd[1]) / 1000


def spawn_positions(box, diam, rng, start_z=None):
    """Grid in the box (metres), layer by layer upward; continues above the box if needed."""
    lo, hi = np.array(box[0]), np.array(box[1])
    dmax = float(np.max(diam))
    s = dmax + 0.0012
    nx = max(1, int((hi[0] - lo[0] - dmax) // s) + 1)
    ny = max(1, int((hi[1] - lo[1] - dmax) // s) + 1)
    x0 = (lo[0] + hi[0]) / 2 - (nx - 1) * s / 2
    y0 = (lo[1] + hi[1]) / 2 - (ny - 1) * s / 2
    z = (lo[2] + dmax / 2 + 0.0005) if start_z is None else start_z
    out = []
    k = 0
    while len(out) < len(diam):
        for ix in range(nx):
            for iy in range(ny):
                if len(out) >= len(diam):
                    break
                j = rng.uniform(-0.0003, 0.0003, 2)
                out.append(np.array([x0 + ix * s + j[0], y0 + iy * s + j[1], z + k * s]))
        k += 1
    return out, (nx * ny)


class Episode:
    def __init__(self, machine, cfg, seed=0, mode="closed", record=False, randomize=True, n_balls=None):
        self.machine, self.cfg, self.seed, self.mode, self.record = machine, cfg, seed, mode, record
        rng = np.random.default_rng(1000 + seed)
        self.friction = float(rng.uniform(*cfg["friction_range"])) if randomize else float(np.mean(cfg["friction_range"]))
        self.size_scale = float(1 + rng.uniform(-cfg["size_jitter"], cfg["size_jitter"])) if randomize else 1.0
        pj = cfg["part_jitter_mm"] / 1000 if randomize else 0.0
        d0, d1 = _ball_range(machine, cfg)
        n = n_balls if n_balls is not None else cfg["n_balls"]
        self.diam = rng.uniform(d0, d1, n) * self.size_scale
        hop = machine["markers"]["hopper"]
        pos, self.layer_capacity = spawn_positions(hop, self.diam, rng)
        self.spawn_above_box = int(sum(p[2] + 0.0 > hop[1][2] for p in pos))
        xml, self.xml_info = mjcf.build_xml(machine, list(zip(pos, self.diam)), cfg, rng=rng,
                                            part_jitter=pj, friction=self.friction,
                                            option_extra=cfg["fill_solver"] if mode == "fill" else cfg["solver"])
        self.xml = xml
        self.m = mujoco.MjModel.from_xml_string(xml)
        self.d = mujoco.MjData(self.m)
        m = self.m
        self.n = n
        self.bq = np.array([m.jnt_qposadr[m.joint(f"bj{i}").id] for i in range(n)], dtype=int)
        self.bv = np.array([m.jnt_dofadr[m.joint(f"bj{i}").id] for i in range(n)], dtype=int)
        self.bg = np.array([m.geom(f"ball{i}").id for i in range(n)], dtype=int)
        jd = m.joint("drive").id
        self.dq, self.dv = m.jnt_qposadr[jd], m.jnt_dofadr[jd]
        # geom kinds / labels
        self.gk = np.full(m.ngeom, 3, dtype=int)
        self.glabel = []
        for g in range(m.ngeom):
            nm = m.geom(g).name
            if nm.startswith("c|"):
                self.gk[g] = 0
                self.glabel.append(nm.split("|")[1])
            elif nm.startswith("ball"):
                self.gk[g] = 1
                self.glabel.append(nm)
            else:
                self.gk[g] = 2 if nm == "floor" else 3
                self.glabel.append(nm or f"geom{g}")
        ob = machine["markers"]["outlet"]
        self.out_lo, self.out_hi = np.array(ob[0]), np.array(ob[1])
        lo, hi = np.array(machine["aabb"][0]), np.array(machine["aabb"][1])
        self.mlo, self.mhi = lo - 0.002, hi + 0.002
        self.state = np.zeros(n, dtype=int)       # 0 active, 1 dispensed, 2 lost
        self.pending = {}
        self.parked = 0
        self.max_pen = 0.0
        self.max_pen_pair = None
        self.max_bb_pen = 0.0
        self.pen_fail_ticks = 0
        self.pen_events = []
        self.frames = []
        self.next_rec = 0.0
        self.overlay = {}
        self.nsub = max(1, int(round(cfg["control_dt"] / cfg["timestep"])))
        self.spawn_fixes = self._fix_spawn()

    # ---------- helpers
    def _fix_spawn(self):
        """Balls spawned inside parts (marker box overlapping geometry) are moved up, above the pile."""
        fixed = 0
        for _ in range(3):
            mujoco.mj_forward(self.m, self.d)
            bad = set()
            for c in range(self.d.ncon):
                con = self.d.contact[c]
                g1, g2 = con.geom1, con.geom2
                if con.dist < -0.0005 and (self.gk[g1] == 0 or self.gk[g2] == 0) and (self.gk[g1] == 1 or self.gk[g2] == 1):
                    b = g1 if self.gk[g1] == 1 else g2
                    bad.add(int(np.where(self.bg == b)[0][0]))
            if not bad:
                break
            top = self.d.qpos[self.bq + 2].max()
            for k, i in enumerate(sorted(bad)):
                self.d.qpos[self.bq[i]:self.bq[i] + 3] = [self.machine["markers"]["hopper"][0][0] + 0.01 + (k % 4) * 0.018,
                                                          (self.machine["markers"]["hopper"][0][1] + self.machine["markers"]["hopper"][1][1]) / 2,
                                                          top + 0.02 + (k // 4) * 0.018]
                fixed += 1
        return fixed

    def ball_pos(self):
        q = self.d.qpos
        return np.stack([q[self.bq], q[self.bq + 1], q[self.bq + 2]], axis=1)

    def park(self, i, why):
        self.state[i] = why
        g = self.bg[i]
        self.m.geom_contype[g] = 2
        self.m.geom_conaffinity[g] = 2
        k = self.parked
        self.parked += 1
        p = mjcf.PARK_ORIGIN + np.array([0.02 * (k % 40), 0.02 * (k // 40), 0.012])
        self.d.qpos[self.bq[i]:self.bq[i] + 3] = p
        self.d.qvel[self.bv[i]:self.bv[i] + 6] = 0

    def contact_pairs(self, top=3):
        """Aggregate normal contact force by labelled pair; returns [(a, b, N)] largest first."""
        agg = {}
        f6 = np.zeros(6)
        for c in range(self.d.ncon):
            con = self.d.contact[c]
            if con.exclude:
                continue
            mujoco.mj_contactForce(self.m, self.d, c, f6)
            a, b = sorted((self.glabel[con.geom1], self.glabel[con.geom2]))
            if a == "shelf" or b == "shelf":
                continue
            agg[(a, b)] = agg.get((a, b), 0.0) + abs(f6[0])
        items = sorted(agg.items(), key=lambda kv: -kv[1])[:top]
        return [(a, b, round(float(f), 4)) for (a, b), f in items]

    def _check_pen(self):
        nc = self.d.ncon
        if nc == 0:
            return
        geo = self.d.contact.geom[:nc]
        dist = self.d.contact.dist[:nc]
        k0, k1 = self.gk[geo[:, 0]], self.gk[geo[:, 1]]
        bm = ((k0 == 0) & (k1 == 1)) | ((k0 == 1) & (k1 == 0))
        if bm.any():
            i = int(np.argmin(np.where(bm, dist, np.inf)))
            pen = -float(dist[i])
            if pen > self.max_pen:
                self.max_pen = pen
                self.max_pen_pair = (self.glabel[geo[i, 0]], self.glabel[geo[i, 1]], round(self.d.time, 3))
            if pen > self.cfg["pen_fail_mm"] / 1000:
                self.pen_fail_ticks += 1
                if len(self.pen_events) < 10:
                    self.pen_events.append({"t": round(self.d.time, 3), "mm": round(pen * 1000, 3),
                                            "pair": [self.glabel[geo[i, 0]], self.glabel[geo[i, 1]]]})
        bb = (k0 == 1) & (k1 == 1)
        if bb.any():
            self.max_bb_pen = max(self.max_bb_pen, -float(np.min(dist[bb])))

    def tick(self, duty):
        """One control period. Returns list of (ball, event) for new outlet/lost events."""
        self.d.ctrl[0] = float(np.clip(duty, -1, 1))
        events = []
        for _ in range(self.nsub):
            mujoco.mj_step(self.m, self.d)
        self._check_pen()
        P = self.ball_pos()
        act = self.state == 0
        inside = act & np.all((P >= self.out_lo) & (P <= self.out_hi), axis=1)
        for i in np.where(inside)[0]:
            events.append((int(i), "outlet"))
            self.state[i] = 1                       # counted now; removed (parked) park_delay later,
            self.pending[int(i)] = self.d.time + self.cfg["park_delay"]   # so the video shows it land
        for i, tp in list(self.pending.items()):
            if self.d.time >= tp:
                self.park(i, 1)
                del self.pending[i]
        out_xy = np.any((P[:, :2] < self.mlo[:2]) | (P[:, :2] > self.mhi[:2]), axis=1) | (P[:, 2] < -0.01)
        lost = (self.state == 0) & out_xy
        for i in np.where(lost)[0]:
            events.append((int(i), "lost"))
            self.park(int(i), 2)
        if self.record and self.d.time >= self.next_rec:
            self.frames.append((self.d.time, self.d.qpos.copy(), dict(self.overlay)))
            self.next_rec += 1.0 / self.cfg["record_fps"]
        return events

    def omega(self):
        return float(self.d.qvel[self.dv])

    def angle(self):
        return float(self.d.qpos[self.dq])

    # ---------- runs
    def settle(self, seconds):
        t_end = self.d.time + seconds
        ev = []
        while self.d.time < t_end:
            ev += self.tick(0.0)
        return ev

    def run_commands(self):
        cfg, mot = self.cfg, self.cfg["motor"]
        META = self.machine.get("META", {})
        w0, dt = mot["omega0"], cfg["control_dt"]
        sign = float(META.get("drive_direction", 1.0))
        v = sign * math.radians(float(META.get("run_speed_dps", 180.0)))
        v = float(np.clip(v, -0.95 * w0, 0.95 * w0))
        open_deg = META.get("open_loop_deg")
        if open_deg is None:
            open_deg = 360.0 * float(META.get("gear_ratio", 1.0)) / float(META.get("pockets_per_rev", 1))
        kp, ki = cfg["speed_kp"] / w0, cfg["speed_ki"] / w0
        t0_wall = time.time()
        self.overlay = {"mode": self.mode, "cmd": 0, "K": cfg["commands"], "one": 0, "zero": 0, "double": 0,
                        "jams": 0, "dispensed": 0}
        pre = self.settle(cfg["initial_settle"])
        leaked = sum(1 for _, e in pre if e == "outlet")
        lost_pre = sum(1 for _, e in pre if e == "lost")
        results, traces = [], []
        jams_total = 0
        aborted_after = None
        for c in range(cfg["commands"]):
            na = cfg["abort_after_stuck"]
            if na and len(results) >= na and all(r["outcome"] == "zero" and r["jams"] > 0 for r in results[-na:]) \
                    and sum(abs(r["motor_deg"]) for r in results[-na:]) < 30.0:
                aborted_after = c
                for c2 in range(c, cfg["commands"]):
                    results.append({"cmd": c2, "t_start": None, "duration": 0.0, "balls": 0, "outcome": "zero",
                                    "t_first": None, "motor_deg": 0.0, "jams": 0, "lost": 0, "timed_out": False,
                                    "skipped": True})
                traces.append({"cmd": c, "time": round(self.d.time, 3), "outcome": "aborted", "balls": 0,
                               "jams": [], "decisive": None, "lost": 0,
                               "text": f"run aborted: the last {na} commands were jammed zeros with the motor stuck "
                                       f"(< 30 deg in total); commands {c}..{cfg['commands'] - 1} counted as zero"})
                break
            self.overlay["cmd"] = c + 1
            t_start, q_start = self.d.time, self.angle()
            goal = q_start + sign * math.radians(open_deg)
            arrivals, lost_now, jam_ev = [], [], []
            motor_on, reversing_until, t_stop, t_first = True, -1.0, None, None
            integ, stall_t, timed_out = 0.0, 0.0, False
            decisive = None
            while True:
                t = self.d.time
                if motor_on:
                    if self.mode == "open":
                        err = goal - self.angle()
                        target = float(np.clip(8.0 * err, -abs(v), abs(v)))
                        if abs(err) < math.radians(1.5):
                            motor_on, t_stop = False, t
                    else:
                        target = -v if t < reversing_until else v
                else:
                    target = 0.0
                if motor_on:
                    w = self.omega()
                    e = target - w
                    integ = float(np.clip(integ + e * dt, -1.0 / ki, 1.0 / ki))
                    ff = target / w0 + math.copysign(mot.get("friction", 0.0) / mot["tau_stall"], target) * (abs(target) > 1e-6)
                    duty = ff + kp * e + ki * integ        # feed-forward (speed + Coulomb friction) + PI
                    duty = float(np.clip(duty, -1, 1))
                    if abs(target) > 0.05 and abs(w) < 0.2 * abs(target) and abs(duty) >= 0.99:
                        stall_t += dt
                    else:
                        stall_t = 0.0
                    if stall_t >= cfg["jam_s"]:
                        pairs = self.contact_pairs()
                        jam_ev.append({"t": round(t, 3), "motor_deg": round(math.degrees(self.angle() - q_start), 1),
                                       "top_pairs": pairs})
                        jams_total += 1
                        self.overlay["jams"] = jams_total
                        stall_t = 0.0
                        integ = 0.0
                        if self.mode == "closed":
                            reversing_until = t + cfg["reverse_s"]
                else:
                    duty = 0.0       # brake (Pybricks motor.brake(): passive, back-EMF)
                ev = self.tick(duty)
                for i, kind in ev:
                    if kind == "outlet":
                        arrivals.append((round(self.d.time - t_start, 3), i))
                        self.overlay["dispensed"] = self.overlay.get("dispensed", 0) + 1
                        if len(arrivals) == 2 and decisive is None:
                            decisive = {"t": round(self.d.time, 3), "why": "second ball", "top_pairs": self.contact_pairs()}
                        if t_first is None:
                            t_first = self.d.time - t_start
                            if self.mode == "closed" and motor_on:
                                motor_on, t_stop = False, self.d.time
                    else:
                        lost_now.append(i)
                if motor_on and self.d.time - t_start >= cfg["cmd_timeout"]:
                    decisive = decisive or {"t": round(self.d.time, 3), "why": "timeout", "top_pairs": self.contact_pairs()}
                    motor_on, t_stop, timed_out = False, self.d.time, True
                if not motor_on and self.d.time - t_stop >= cfg["settle_after"]:
                    break
            n_out = len(arrivals)
            outcome = "one" if n_out == 1 else ("zero" if n_out == 0 else "double")
            self.overlay[outcome] = self.overlay.get(outcome, 0) + 1
            r = {"cmd": c, "t_start": round(t_start, 3), "duration": round(self.d.time - t_start, 3),
                 "balls": n_out, "outcome": outcome, "t_first": None if t_first is None else round(t_first, 3),
                 "motor_deg": round(math.degrees(self.angle() - q_start), 1), "jams": len(jam_ev),
                 "lost": len(lost_now), "timed_out": timed_out}
            results.append(r)
            if outcome != "one" or jam_ev or lost_now:
                active_in_hopper = int(np.sum(self.state == 0))
                text = []
                if outcome == "zero":
                    text.append(f"no ball at the outlet within {cfg['cmd_timeout']:.1f} s; motor turned {r['motor_deg']:.0f} deg")
                elif outcome == "double":
                    text.append(f"{n_out} balls at the outlet (arrivals at {[a for a, _ in arrivals]} s after the command)")
                else:
                    text.append("one ball, but with incidents")
                if jam_ev:
                    text.append(f"{len(jam_ev)} jam(s): stalled at the torque limit > {cfg['jam_s']} s"
                                f" (first at t={jam_ev[0]['t']} s, hardest contact {jam_ev[0]['top_pairs'][:1]})")
                if lost_now:
                    text.append(f"{len(lost_now)} ball(s) left the machine outside the outlet")
                if decisive and decisive["top_pairs"]:
                    a, b, f = decisive["top_pairs"][0]
                    text.append(f"at {decisive['why']} the largest contact force was {a} <-> {b}: {f:.3f} N")
                text.append(f"{active_in_hopper} balls still in the machine")
                traces.append({"cmd": c, "time": round(t_start, 3), "outcome": outcome, "balls": n_out,
                               "jams": jam_ev, "decisive": decisive, "lost": len(lost_now), "text": "; ".join(text)})
        K = len(results)
        disp = [r["t_first"] for r in results if r["t_first"] is not None]
        n_disp = int(np.sum(self.state == 1)) - leaked
        sim_time = self.d.time
        met = {
            "mode": self.mode, "seed": self.seed, "commands": K,
            "exactly_one_rate": sum(r["outcome"] == "one" for r in results) / K,
            "zero_rate": sum(r["outcome"] == "zero" for r in results) / K,
            "double_rate": sum(r["outcome"] == "double" for r in results) / K,
            "jams": jams_total,
            "aborted_after_cmd": aborted_after,
            "commands_with_jam": sum(r["jams"] > 0 for r in results),
            "mean_seconds_per_dispense": round(float(np.mean(disp)), 3) if disp else None,
            "seconds_per_ball_overall": round(sum(r["duration"] for r in results) / n_disp, 3) if n_disp else None,
            "balls_start": self.n, "balls_dispensed": n_disp, "leaked_before_start": leaked,
            "balls_lost": int(np.sum(self.state == 2)), "lost_before_start": lost_pre,
            "balls_remaining": int(np.sum(self.state == 0)),
            "max_penetration_mm": round(self.max_pen * 1000, 3), "max_penetration_pair": self.max_pen_pair,
            "max_ball_ball_penetration_mm": round(self.max_bb_pen * 1000, 3),
            "penetration_fail_ticks": self.pen_fail_ticks,
            "physics_failure": self.max_pen * 1000 > cfg["pen_fail_mm"],
            "penetration_events": self.pen_events,
            "friction": round(self.friction, 4), "ball_size_scale": round(self.size_scale, 4),
            "ball_d_mm_range": [round(float(self.diam.min()) * 1000, 3), round(float(self.diam.max()) * 1000, 3)],
            "part_jitter_mm": self.cfg["part_jitter_mm"],
            "spawned_above_hopper_box": self.spawn_above_box, "spawn_fixes": self.spawn_fixes,
            "open_loop_deg": open_deg if self.mode == "open" else None,
            "run_speed_dps": round(math.degrees(v), 2),
            "sim_seconds": round(sim_time, 3), "wall_seconds": round(time.time() - t0_wall, 2),
            "per_command": results, "traces": traces,
        }
        return met

    def fill_test(self):
        """Pour self.n balls (spawned in/above the hopper box), settle, count what the machine holds."""
        t0 = time.time()
        ev = self.settle(self.cfg["fill_settle"])
        P = self.ball_pos()
        hop = self.machine["markers"]["hopper"]
        act = self.state == 0
        dmin = float(self.diam.min())
        held = act & (P[:, 2] > dmin) & (P[:, 2] <= hop[1][2] + 0.25 * dmin) \
            & np.all((P[:, :2] >= self.mlo[:2]) & (P[:, :2] <= self.mhi[:2]), axis=1)
        heap = act & (P[:, 2] > hop[1][2] + 0.25 * dmin)
        vel = np.abs(self.d.qvel[self.bv[act]]).max() if act.any() else 0.0
        return {"poured": self.n, "held_level_full": int(held.sum()), "heaped_above_rim": int(heap.sum()),
                "fell_out": int(np.sum(self.state == 2)), "reached_outlet": sum(1 for _, e in ev if e == "outlet"),
                "max_ball_speed_end": round(float(vel), 4), "sim_seconds": round(self.d.time, 3),
                "wall_seconds": round(time.time() - t0, 2),
                "max_penetration_mm": round(self.max_pen * 1000, 3)}


def capacity_from_volume(machine, cfg, phi=0.58):
    """Hopper box volume x packing fraction / mean ball volume. phi ASSUMED (random packing 0.55-0.64)."""
    lo, hi = np.array(machine["markers"]["hopper"][0]), np.array(machine["markers"]["hopper"][1])
    V = float(np.prod(hi - lo))
    d0, d1 = _ball_range(machine, cfg)
    dm = (d0 + d1) / 2
    vb = math.pi / 6 * dm ** 3
    return {"hopper_box_cm3": round(V * 1e6, 1), "packing_fraction_assumed": phi,
            "estimate": int(phi * V / vb)}
