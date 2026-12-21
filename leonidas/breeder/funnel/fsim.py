"""Fast DEM-style MuJoCo episode for the funnel evolver (no sand3d in the loop).

Rigid spheres (d 15.5-16.5 mm, 1.2 g/cm3 ASSUMED, mu 0.3-0.6 per seed ASSUMED, rolling friction ASSUMED)
in a hopper/funnel/throat built from boxes and convex prisms, over a pocket rotor driven by the
SPIKE Medium Angular Motor model of the arena (arena/motor.json), through a gear ratio.

Controller (breeder/FITNESS.md): each command runs the rotor at the commanded motor speed until the
exit sensor counts one ball or 6 s pass; a stall (duty saturated, speed < 20 % of target) longer than
0.5 s -> reverse 0.3 s and retry, up to 3 retries; the 4th stall in one command = UNRECOVERED JAM.
A command that times out with balls still in the machine = ZERO (feed failure / arch); >= 2 balls = DOUBLE.

Endurance mode ("recycle"): every ball counted at the sensor is put back on top of the pile, so the
head over the throat stays constant and K dispenses need only N balls. Drain mode: no recycling,
dispense until empty -> stranded balls (G3).
"""
import json
import math
import os
import time

import mujoco
import numpy as np

import geom as G

HERE = os.path.dirname(os.path.abspath(__file__))
ARENA = os.path.join(HERE, "..", "arena")

CFG = {
    "timestep": 0.001,
    "solref": [0.002, 1.0],
    "solimp": [0.99, 0.999, 0.001, 0.5, 2],
    "rolling": 2e-4,             # m, rolling-friction length (ASSUMED; condim 6) -- stiffens arches (granular.md T8)
    "torsional": 2e-3,           # m (ASSUMED)
    "control_dt": 0.01,
    "ball_d": [15.5, 16.5],
    "ball_density": 1200.0,      # ASSUMED (FITNESS.md)
    "friction_range": [0.3, 0.6],
    "part_jitter_mm": 0.2,
    "rotor_density": 600.0,      # kg/m3: hollow LEGO plates ~ 0.55-0.6 of solid ABS 1040 (ASSUMED)
    "cmd_timeout": 6.0,
    "jam_s": 0.5, "reverse_s": 0.3, "max_retries": 3,
    "count_window": 0.3,         # s after the brake during which arrivals still belong to the command (ASSUMED)
    "accel_dps2": 3000.0,        # motor-side speed-ramp limit (ASSUMED; Pybricks run() ramps)
    "speed_kp": 0.5, "speed_ki": 5.0,   # as arena/sim.py
    "initial_settle": 1.0,
    "condim": 3, "solver": "PGS",   # evolution model (speed); the holdout re-checks with condim 6 + Newton
    "stall_ref_Nm": 0.18,        # FITNESS.md stall 18 N.cm (snippet, ASSUMED) -> G4 limits 9 / 4.5 N.cm
    "axle_limit_N": 20.0,        # FITNESS.md G5 (ASSUMED)
    "pinion_r_mm": 4.0,          # 8t pitch radius (forge/facts/units.md rule: 1.25 t LDU = 0.5 t mm)
}


def motor_params():
    mj = json.load(open(os.path.join(ARENA, "motor.json")))
    return {"tau": mj["tau_stall"], "omega0": mj["omega0"], "friction": mj["friction"], "armature": mj["armature"]}


def _prism(name, poly2d, z0, z1, axes="xy", fixed=None):
    """Mesh asset for a convex prism. axes='xy': poly in (x,y), extruded z0..z1.
    axes='dz': poly in (d, z) along a wall; fixed = (side, a0, a1) extrusion along the wall."""
    v = []
    if axes == "xy":
        for (x, y) in poly2d:
            v += [(x, y, z0), (x, y, z1)]
    else:
        side, a0, a1, t = fixed
        for (dd, zz) in poly2d:
            for a in (a0, a1):
                if side == "xm":
                    v.append((t[0] - dd, a, zz))
                elif side == "xp":
                    v.append((t[1] + dd, a, zz))
                elif side == "ym":
                    v.append((a, t[2] - dd, zz))
                else:
                    v.append((a, t[3] + dd, zz))
    s = " ".join(f"{p[0] / 1000:.6f} {p[1] / 1000:.6f} {p[2] / 1000:.6f}" for p in v)
    return f'<mesh name="{name}" vertex="{s}"/>'


def build(spec, n_balls, seed, cfg=CFG, z_spawn_extra=0.0):
    """Return (xml, info). All geometry from spec (mm)."""
    rng = np.random.default_rng(seed)
    mu = float(rng.uniform(*cfg["friction_range"]))
    jit = cfg["part_jitter_mm"]
    diam = rng.uniform(cfg["ball_d"][0], cfg["ball_d"][1], n_balls)
    mot = motor_params()
    gear = float(spec["gear"])
    z = spec["z"]
    R, h = spec["rotor"]["R"], spec["rotor"]["h"]
    t, f = spec["throat"], spec["foot"]
    ext = max(R + 70.0, max(abs(v) for v in f) + 16.0)
    assets, statics, rotor_geoms = [], [], []
    nm = [0]

    def J():
        return rng.uniform(-jit, jit, 3) if jit else np.zeros(3)

    def box(label, x0, x1, y0, y1, z0, z1):
        if x1 - x0 < 0.05 or y1 - y0 < 0.05 or z1 - z0 < 0.05:
            return
        j = J()
        c = ((x0 + x1) / 2 + j[0], (y0 + y1) / 2 + j[1], (z0 + z1) / 2 + j[2])
        nm[0] += 1
        statics.append(f'<geom name="s|{label}|{nm[0]}" type="box" pos="{c[0]/1000:.6f} {c[1]/1000:.6f} {c[2]/1000:.6f}" '
                       f'size="{(x1-x0)/2000:.6f} {(y1-y0)/2000:.6f} {(z1-z0)/2000:.6f}" class="part"/>')

    def mesh_static(label, poly, z0, z1, axes="xy", fixed=None):
        nm[0] += 1
        mname = f"m{nm[0]}"
        assets.append(_prism(mname, poly, z0, z1, axes, fixed))
        j = J()
        statics.append(f'<geom name="s|{label}|{nm[0]}" type="mesh" mesh="{mname}" pos="{j[0]/1000:.6f} {j[1]/1000:.6f} {j[2]/1000:.6f}" class="part"/>')

    # deck (z -3.2..0) with the exit hole
    e = spec["exit_hole"]
    box("deck", -ext, e[0], -ext, ext, -G.PLATE, 0)
    box("deck", e[1], ext, -ext, ext, -G.PLATE, 0)
    box("deck", e[0], e[1], -ext, e[2], -G.PLATE, 0)
    box("deck", e[0], e[1], e[3], ext, -G.PLATE, 0)
    # collar: annular sectors R+0.8 .. ext, z 0..rotor_top
    ns = 24
    rin = (R + 0.8) / math.cos(math.pi / ns)
    rout = ext * 1.45
    for k in range(ns):
        a0, a1 = 2 * math.pi * k / ns, 2 * math.pi * (k + 1) / ns
        poly = [(rin * math.cos(a0), rin * math.sin(a0)), (rout * math.cos(a0), rout * math.sin(a0)),
                (rout * math.cos(a1), rout * math.sin(a1)), (rin * math.cos(a1), rin * math.sin(a1))]
        mesh_static("collar", poly, 0.0, z["rotor_top"])
    # cover
    cb, ct = z["cover_bot"], z["cover_top"]
    if spec["cover_mode"] == "guard_only":
        gd = spec["guard"]
        box("guard", gd[0], gd[1], gd[2], gd[3], cb, ct)
    else:
        box("cover", -ext, t[0], -ext, ext, cb, ct)
        box("cover", t[1], ext, -ext, ext, cb, ct)
        box("cover", t[0], t[1], -ext, t[2], cb, ct)
        st = spec["strike"]
        if st == 2:      # inverted-45 chamfer under the trailing edge (3660a): opening widens toward the rotor
            box("cover", t[0], t[1], t[3] + 12.0, ext, cb, ct)
            poly = [(0.0, cb + 6.4), (6.4, cb), (12.0, cb), (12.0, ct + 6.4), (0.0, ct + 6.4)]
            mesh_static("strike_inv45_3660a", poly, 0, 0, axes="dz", fixed=("yp", t[0], t[1], t))
        else:
            box("cover", t[0], t[1], t[3], ext, cb, ct)
            if st == 1:  # 45-deg ramp (3040b) standing on the cover, low edge at the throat edge
                poly = [(0.0, ct), (0.0, ct + G.LIP), (8.0, ct + G.BRICK), (8.0, ct)]
                mesh_static("strike_ramp45_3040b", poly, 0, 0, axes="dz", fixed=("yp", t[0], t[1], t))
    # throat channel
    zf = z["funnel"]
    if spec["channel"] > 0:
        box("channel", t[0] - 8, t[0], t[2] - 8, t[3] + 8, ct, zf)
        box("channel", t[1], t[1] + 8, t[2] - 8, t[3] + 8, ct, zf)
        box("channel", t[0], t[1], t[2] - 8, t[2], ct, zf)
        box("channel", t[0], t[1], t[3], t[3] + 8, ct, zf)
    # funnel courses
    for side, wl in spec["walls"].items():
        if wl["run"] <= 0:
            continue
        tan = math.tan(math.radians(wl["tilt"]))
        run, H = wl["run"], wl["course_h"]
        a0, a1 = (f[2] - 8, f[3] + 8) if side in ("xm", "xp") else (f[0] - 8, f[1] + 8)
        for k in range(wl["courses"]):
            zb = zf + k * H
            d0 = k * run
            zbot = ct if k == 0 else zb - H
            top = zb + G.LIP + run * tan
            poly = [(d0, zbot), (d0, zb + G.LIP), (d0 + run, top), (d0 + run + 8, top), (d0 + run + 8, zbot)]
            mesh_static(f"slope{wl['family']}_{wl['ldraw']}", poly, 0, 0, axes="dz", fixed=(side, a0, a1, t))
    # hopper vertical walls (sim height: enough for the spawn)
    zt = spec.get("z_top_sim", z["funnel_top"] + 120.0)
    box("wall", f[0] - 8, f[0], f[2] - 8, f[3] + 8, ct, zt)
    box("wall", f[1], f[1] + 8, f[2] - 8, f[3] + 8, ct, zt)
    box("wall", f[0], f[1], f[2] - 8, f[2], ct, zt)
    box("wall", f[0], f[1], f[3], f[3] + 8, ct, zt)
    # bridge breaker bump: 1x1 brick protruding 4 mm into the throat at the middle of one edge
    bmp = spec["bump"]
    if bmp:
        cx, cy = (t[0] + t[1]) / 2, (t[2] + t[3]) / 2
        if bmp == 1:
            box("bump_3005", t[0] - 4, t[0] + 4, cy - 4, cy + 4, ct, ct + G.BRICK)
        elif bmp == 2:
            box("bump_3005", t[1] - 4, t[1] + 4, cy - 4, cy + 4, ct, ct + G.BRICK)
        elif bmp == 3:
            box("bump_3005", cx - 4, cx + 4, t[2] - 4, t[2] + 4, ct, ct + G.BRICK)
        else:
            box("bump_3005", cx - 4, cx + 4, t[3] - 4, t[3] + 4, ct, ct + G.BRICK)
    # catch floor under the deck
    box("catch", -ext, ext, -ext, ext, -60.0, -56.0)
    # rotor
    r = spec["rotor"]
    pieces = G.rotor_pieces(r["N"], r["w"], r["l"], r["R"], r.get("r_out"))
    pieces = [p for p in pieces if len(p) >= 3 and abs(sum(p[k][0] * p[(k + 1) % len(p)][1] - p[(k + 1) % len(p)][0] * p[k][1] for k in range(len(p)))) / 2 > 4.0]
    for i, poly in enumerate(pieces):
        mname = f"rot{i}"
        assets.append(_prism(mname, poly, 0.8, z["rotor_top"]))
        rotor_geoms.append(f'<geom name="r|rotor|{i}" type="mesh" mesh="{mname}" class="part" density="{cfg["rotor_density"]}"/>')
    if r["agitator"] > 0:
        N = r["N"]
        for i in range(N):
            a = 2 * math.pi * (i + 0.5) / N
            rr = max(r["R"] - r["l"] / 2, 8.0)
            hz = r["agitator"]
            rotor_geoms.append(f'<geom name="r|agitator|{i}" type="cylinder" size="{2.4/1000:.5f} {hz/2000:.5f}" '
                               f'pos="{rr*math.cos(a)/1000:.6f} {rr*math.sin(a)/1000:.6f} {(z["rotor_top"]+hz/2)/1000:.6f}" class="part" density="{cfg["rotor_density"]}"/>')
    # balls
    pad = 9.0
    lo = np.array([f[0] + pad, f[2] + pad])
    hi = np.array([f[1] - pad, f[3] - pad])
    dmax = cfg["ball_d"][1] + 0.6
    nx = max(1, int((hi[0] - lo[0]) // dmax) + 1)
    ny = max(1, int((hi[1] - lo[1]) // dmax) + 1)
    xs = np.linspace(lo[0], hi[0], nx) if nx > 1 else np.array([(lo[0] + hi[0]) / 2])
    ys = np.linspace(lo[1], hi[1], ny) if ny > 1 else np.array([(lo[1] + hi[1]) / 2])
    z0 = z["funnel_top"] + 10.0 + z_spawn_extra
    balls = []
    k = 0
    while len(balls) < n_balls:
        for x in xs:
            for y in ys:
                if len(balls) < n_balls:
                    j = rng.uniform(-0.4, 0.4, 2)
                    balls.append((x + j[0], y + j[1], z0 + k * dmax))
        k += 1
    zmax_spawn = z0 + k * dmax
    bxml = []
    for i, ((x, y, zz), d) in enumerate(zip(balls, diam)):
        bxml.append(f'<body name="b{i}" pos="{x/1000:.6f} {y/1000:.6f} {zz/1000:.6f}"><freejoint name="bj{i}"/>'
                    f'<geom name="ball{i}" type="sphere" size="{d/2000:.6f}" class="ball"/></body>')
    arm = mot["armature"] * gear ** 2
    fr = mot["friction"] * gear
    so = " ".join(map(str, cfg["solref"]))
    si = " ".join(map(str, cfg["solimp"]))
    xml = f"""<mujoco model="funnel">
<compiler angle="radian" autolimits="true"/>
<option timestep="{cfg['timestep']}" integrator="implicitfast" solver="{cfg.get('solver', 'Newton')}" iterations="30" ls_iterations="10" cone="pyramidal"/>
<size memory="64M"/>
<default>
  <geom solref="{so}" solimp="{si}" condim="{cfg.get('condim', 6)}" friction="{mu} {cfg['torsional']} {cfg['rolling']}"/>
  <default class="part"><geom contype="2" conaffinity="1" rgba="0.8 0.2 0.2 1"/></default>
  <default class="ball"><geom contype="1" conaffinity="1" density="{cfg['ball_density']}" rgba="0.95 0.8 0.1 1"/></default>
</default>
<asset>{''.join(assets)}</asset>
<worldbody>
{''.join(statics)}
<body name="rotor" pos="0 0 0"><joint name="drive" type="hinge" axis="0 0 1" armature="{arm}" frictionloss="{fr}" damping="0"/>
{''.join(rotor_geoms)}
</body>
{''.join(bxml)}
</worldbody>
<actuator><general name="motor" joint="drive" gear="{gear}" gainprm="{mot['tau']}" biastype="affine"
  biasprm="0 0 {-mot['tau'] / mot['omega0']}" ctrlrange="-1 1" forcerange="{-mot['tau']} {mot['tau']}"/></actuator>
</mujoco>"""
    info = {"mu": mu, "diam": diam, "ext": ext, "spawn_top": zmax_spawn, "n_pieces": len(pieces)}
    return xml, info


class Episode:
    def __init__(self, spec, n_balls, seed, cfg=CFG, recycle=True):
        self.spec, self.cfg, self.seed, self.recycle = spec, cfg, seed, recycle
        self.rng = np.random.default_rng(10_000 + seed)
        sp = dict(spec)
        sp["z_top_sim"] = max(spec["z"]["funnel_top"] + 60.0, 0)
        xml, info = build(sp, n_balls, seed, cfg)
        # walls tall enough for the spawned column
        sp["z_top_sim"] = info["spawn_top"] + 30.0
        xml, info = build(sp, n_balls, seed, cfg)
        self.info = info
        self.m = mujoco.MjModel.from_xml_string(xml)
        self.d = mujoco.MjData(self.m)
        m = self.m
        self.n = n_balls
        self.bq = np.array([m.jnt_qposadr[m.joint(f"bj{i}").id] for i in range(n_balls)])
        self.bv = np.array([m.jnt_dofadr[m.joint(f"bj{i}").id] for i in range(n_balls)])
        self.bgeom = np.array([m.geom(f"ball{i}").id for i in range(n_balls)])
        jd = m.joint("drive").id
        self.dq, self.dv = m.jnt_qposadr[jd], m.jnt_dofadr[jd]
        self.rotor_body = m.body("rotor").id
        self.gear = float(spec["gear"])
        self.mot = motor_params()
        self.nsub = int(round(cfg["control_dt"] / cfg["timestep"]))
        self.is_ball = np.zeros(m.ngeom, bool)
        self.is_ball[self.bgeom] = True
        self.glabel = [m.geom(g).name.split("|")[1] if "|" in m.geom(g).name else m.geom(g).name for g in range(m.ngeom)]
        e = spec["exit_hole"]
        self.out_lo = np.array([e[0], e[2], -50.0]) / 1000
        self.out_hi = np.array([e[1], e[3], -8.0]) / 1000
        f = spec["foot"]
        self.foot = f
        self.ext = info["ext"] / 1000
        self.state = np.zeros(n_balls, int)   # 0 in machine, 1 dispensed (drain mode)
        self.max_pen = 0.0
        self.max_pen_pair = None
        self.tau_log = []          # (t, motor torque N.m) per tick while the motor is driven
        self.radial_peak = 0.0
        self.rad_log = []
        self.thrust_peak = 0.0
        self.lost = 0
        self.events = []

    # ---------------------------------------------------------------- helpers
    def ball_pos(self):
        q = self.d.qpos
        return np.stack([q[self.bq], q[self.bq + 1], q[self.bq + 2]], 1)

    def _respawn(self, i):
        P = self.ball_pos()
        act = self.state == 0
        act[i] = False
        top = P[act, 2].max() if act.any() else self.spec["z"]["funnel_top"] / 1000
        f = self.foot
        x = self.rng.uniform(f[0] + 9, f[1] - 9) / 1000
        y = self.rng.uniform(f[2] + 9, f[3] - 9) / 1000
        self.d.qpos[self.bq[i]:self.bq[i] + 3] = [x, y, top + 0.018]
        self.d.qpos[self.bq[i] + 3:self.bq[i] + 7] = [1, 0, 0, 0]
        self.d.qvel[self.bv[i]:self.bv[i] + 6] = 0

    def _park(self, i):
        k = int(np.sum(self.state != 0))
        self.d.qpos[self.bq[i]:self.bq[i] + 3] = [5.0 + 0.03 * (k % 30), 5.0 + 0.03 * (k // 30), 0.02]
        self.d.qvel[self.bv[i]:self.bv[i] + 6] = 0
        self.m.geom_contype[self.bgeom[i]] = 0
        self.m.geom_conaffinity[self.bgeom[i]] = 0

    def _pen(self):
        nc = self.d.ncon
        if nc == 0:
            return
        geo = self.d.contact.geom[:nc]
        dist = self.d.contact.dist[:nc]
        b0, b1 = self.is_ball[geo[:, 0]], self.is_ball[geo[:, 1]]
        bp = b0 ^ b1
        if bp.any():
            k = int(np.argmin(np.where(bp, dist, np.inf)))
            if -float(dist[k]) > self.max_pen:
                self.max_pen = -float(dist[k])
                self.max_pen_pair = (self.glabel[geo[k, 0]], self.glabel[geo[k, 1]], round(self.d.time, 2))

    def top_pairs(self, k=3):
        agg = {}
        f6 = np.zeros(6)
        for c in range(self.d.ncon):
            con = self.d.contact[c]
            mujoco.mj_contactForce(self.m, self.d, c, f6)
            a, b = sorted((self.glabel[con.geom1], self.glabel[con.geom2]))
            agg[(a, b)] = agg.get((a, b), 0.0) + abs(f6[0])
        return [(a, b, round(v, 3)) for (a, b), v in sorted(agg.items(), key=lambda kv: -kv[1])[:k]]

    def tick(self, duty, log=True):
        self.d.ctrl[0] = duty
        tsum = 0.0
        for _ in range(self.nsub):
            mujoco.mj_step(self.m, self.d)
            tsum += self.d.actuator_force[0]
        self._pen()
        tau = tsum / self.nsub
        if log:
            self.tau_log.append(tau)
            mujoco.mj_rnePostConstraint(self.m, self.d)
            fr = self.d.cfrc_int[self.rotor_body]
            rad = math.hypot(fr[3], fr[4])
            self.rad_log.append(rad)
            if rad > self.radial_peak:
                self.radial_peak = rad
            self.thrust_peak = max(self.thrust_peak, abs(fr[5]))
        # sensor + loss
        P = self.ball_pos()
        act = self.state == 0
        inside = act & np.all((P >= self.out_lo) & (P <= self.out_hi), 1)
        hits = list(np.where(inside)[0])
        lost = act & ~inside & ((np.abs(P[:, 0]) > self.ext * 1.5) | (np.abs(P[:, 1]) > self.ext * 1.5) | (P[:, 2] < -0.052))
        for i in np.where(lost)[0]:
            self.lost += 1
            if self.recycle:
                self._respawn(i)
            else:
                self.state[i] = 2
                self._park(i)
        for i in hits:
            if self.recycle:
                self._respawn(i)
            else:
                self.state[i] = 1
                self._park(i)
        return len(hits)

    def throat_balls(self):
        """Balls within 3 diameters above the throat opening (arch region)."""
        P = self.ball_pos() * 1000
        t, z = self.spec["throat"], self.spec["z"]
        act = self.state == 0
        m = act & (P[:, 0] > t[0] - 8) & (P[:, 0] < t[1] + 8) & (P[:, 1] > t[2] - 8) & (P[:, 1] < t[3] + 8) \
            & (P[:, 2] > z["rotor_top"]) & (P[:, 2] < z["cover_top"] + 48)
        return int(m.sum())

    # ---------------------------------------------------------------- run
    def run(self, K, stop_on_jam=True, drain=False, max_zero_streak=2, wall_limit=None):
        cfg, mot = self.cfg, self.mot
        g = self.gear
        w0 = mot["omega0"]
        dt = cfg["control_dt"]
        v_cmd = math.radians(min(float(self.spec["speed_dps"]), 0.95 * math.degrees(w0)))
        acc = math.radians(cfg["accel_dps2"])
        kp, ki = cfg["speed_kp"] / w0, cfg["speed_ki"] / w0
        t_wall0 = time.time()
        pre = 0
        while self.d.time < cfg["initial_settle"]:
            pre += self.tick(0.0, log=False)
        fill = None
        if drain:   # fill check: balls above the real hopper rim after the settle (G3 capacity)
            ztop = self.spec.get("z_top_real") or G.hopper_top(self.spec)[0]
            for _ in range(150):
                pre += self.tick(0.0, log=False)
            P = self.ball_pos() * 1000
            dmin = 15.5
            fill = {"z_top_mm": round(ztop, 1), "above_rim": int(np.sum(P[:, 2] - dmin / 2 > ztop)),
                    "n": self.n, "settle_s": round(self.d.time, 2)}
        res = {"one": 0, "double": 0, "zero": 0, "jam": 0, "stalls": 0, "commands": 0, "leaked_pre": pre,
               "first_fail_cmd": None, "arch_zeros": 0, "cmd_times": [], "fail_traces": [], "fill": fill}
        zero_streak = 0
        pending_extra = 0
        for c in range(K):
            if wall_limit and time.time() - t_wall0 > wall_limit:
                res["wall_limited"] = True
                break
            res["commands"] += 1
            t0 = self.d.time
            arrivals = pending_extra
            pending_extra = 0
            stalls, retries = 0, 0
            integ, stall_t = 0.0, 0.0
            target, sp = 0.0, v_cmd
            rev_until = -1.0
            jammed = False
            motor_on = arrivals == 0
            t_stop = self.d.time if not motor_on else None
            while True:
                if motor_on:
                    tgt = -sp if self.d.time < rev_until else sp
                    # ramp
                    step = acc * dt
                    target = tgt if abs(tgt - target) <= step else target + math.copysign(step, tgt - target)
                    w = float(self.d.qvel[self.dv]) * g
                    e = target - w
                    integ = float(np.clip(integ + e * dt, -1.0 / ki, 1.0 / ki))
                    ff = target / w0 + (math.copysign(mot["friction"] / mot["tau"], target) if abs(target) > 1e-6 else 0.0)
                    duty = float(np.clip(ff + kp * e + ki * integ, -1, 1))
                    if abs(target) > 0.05 and abs(w) < 0.2 * abs(target) and abs(duty) >= 0.99:
                        stall_t += dt
                    else:
                        stall_t = 0.0
                    if stall_t >= cfg["jam_s"]:
                        stalls += 1
                        stall_t, integ = 0.0, 0.0
                        if stalls > cfg["max_retries"]:
                            jammed = True
                            motor_on, t_stop = False, self.d.time
                        else:
                            rev_until = self.d.time + cfg["reverse_s"]
                else:
                    duty = 0.0
                arrivals += self.tick(duty, log=motor_on)
                if motor_on and arrivals >= 1:
                    motor_on, t_stop = False, self.d.time
                    res["cmd_times"].append(self.d.time - t0)
                if motor_on and self.d.time - t0 >= cfg["cmd_timeout"]:
                    motor_on, t_stop = False, self.d.time
                if not motor_on and self.d.time - t_stop >= cfg["count_window"]:
                    break
            res["stalls"] += min(stalls, cfg["max_retries"])
            remaining = int(np.sum(self.state == 0))
            if jammed:
                outcome = "jam"
            elif arrivals == 0:
                outcome = "zero"
            elif arrivals == 1:
                outcome = "one"
            else:
                outcome = "double"
            if drain and outcome == "zero" and remaining <= 2 + 0 and not jammed:
                outcome = "empty"
            res[outcome] = res.get(outcome, 0) + 1
            if outcome in ("jam", "zero", "double") and len(res["fail_traces"]) < 6:
                res["fail_traces"].append({"cmd": c, "t": round(self.d.time, 2), "outcome": outcome,
                                           "arrivals": arrivals, "stalls": stalls,
                                           "throat_balls": self.throat_balls(), "top_pairs": self.top_pairs(2),
                                           "tau_last_1s": [round(x, 4) for x in self.tau_log[-100:][::10]]})
            if outcome == "zero":
                if self.throat_balls() > 0:
                    res["arch_zeros"] += 1
            if outcome in ("jam", "zero") and res["first_fail_cmd"] is None:
                res["first_fail_cmd"] = c
            if outcome == "jam" and stop_on_jam:
                break
            if outcome in ("zero", "empty"):
                zero_streak += 1
                if zero_streak >= max_zero_streak:
                    break
            else:
                zero_streak = 0
        tl = np.abs(np.array(self.tau_log)) if self.tau_log else np.zeros(1)
        res.update({
            "seed": self.seed, "mu": round(self.info["mu"], 4), "n_balls": self.n,
            "peak_tau_Nm": round(float(tl.max()), 5), "rms_tau_Nm": round(float(np.sqrt(np.mean(tl ** 2))), 5),
            "p99_tau_Nm": round(float(np.percentile(tl, 99)), 5),
            "radial_peak_N": round(self.radial_peak, 3),
            "radial_peak50ms_N": round(float(np.convolve(self.rad_log, np.ones(5) / 5, "valid").max()) if len(self.rad_log) >= 5 else 0.0, 3), "thrust_peak_N": round(self.thrust_peak, 3),
            "max_pen_mm": round(self.max_pen * 1000, 3), "max_pen_pair": self.max_pen_pair, "lost": self.lost,
            "remaining": int(np.sum(self.state == 0)), "sim_s": round(self.d.time, 2),
            "wall_s": round(time.time() - t_wall0, 2),
            "mean_cmd_s": round(float(np.mean(res["cmd_times"])), 3) if res["cmd_times"] else None,
        })
        del res["cmd_times"]
        return res


def evaluate(spec, seeds, K=60, n_balls=90, cfg=CFG, wall_limit=None):
    """Endurance protocol (recycling). Returns per-seed results + the scalar fitness."""
    runs = []
    for s in seeds:
        try:
            ep = Episode(spec, n_balls, s, cfg, recycle=True)
            runs.append(ep.run(K, wall_limit=wall_limit))
        except Exception as ex:   # invalid model -> worst fitness
            runs.append({"seed": s, "error": repr(ex)[:300], "commands": 0})
    return runs, fitness(runs, K, spec)


def seed_score(r, K):
    """1.0 = K exactly-one dispenses. Unrecovered jam: every command not reached counts as failed."""
    if "error" in r:
        return -1.0
    done = r["commands"]
    unreached = K - done
    bad = r["zero"] + r["jam"] + unreached
    return 1.0 - bad / K - 0.5 * r["double"] / K - 0.05 * r["stalls"] / K


def fitness(runs, K, spec):
    if any("error" in r for r in runs):
        return -1.0
    sc = [seed_score(r, K) for r in runs]
    worst = min(sc)
    peak = max(r["peak_tau_Nm"] for r in runs)
    rms = max(r["rms_tau_Nm"] for r in runs)
    rad = max(r["radial_peak_N"] for r in runs)
    pen = max(r["max_pen_mm"] for r in runs)
    stall = CFG["stall_ref_Nm"]
    F = worst
    F -= 0.5 * max(0.0, peak / stall - 0.5)          # G4 peak <= 50 % stall
    F -= 0.5 * max(0.0, rms / stall - 0.25)          # G4 rms <= 25 % stall
    F -= 0.1 * max(0.0, rad / CFG["axle_limit_N"] - 1.0)   # G5
    F -= 0.2 * (pen > 0.5)                           # G6
    F += 0.02 * (1 - min(1.0, peak / stall))         # torque margin (tie-break)
    times = [r["mean_cmd_s"] for r in runs if r.get("mean_cmd_s")]
    if times:
        F += 0.01 * min(1.0, 1.0 / max(np.mean(times), 0.05) / 2.0)   # throughput tie-break (2 /s = full)
    return round(float(F), 5)
