"""Arena v2 episode (FITNESS.md contract): FITNESS controller, empty-the-hopper runs, torque and
axle-load logging every physics substep, failure traces with ring buffers.

Extends sim.Episode (v1 is unchanged and still used by evaluate.py).

Units inside: metres, newtons, N m, seconds. Reports: mm, N, N cm, s.
"""
import collections
import json
import math
import os
import time

import mujoco
import numpy as np

import sim

# ---------------------------------------------------------------- v2 configuration
# Every number: FITNESS.md (the contract), v1 arena (sim.DEFAULTS, measured there), or ASSUMED.
V2 = {
    "contract": "breeder/FITNESS.md",
    "timestep": 0.0005,                 # v1 (README: sweep on ref_wheel)
    "solref": [0.001, 1.0],             # v1
    "solver": 'solver="CG"',            # v2: benchmark 2026-12-20 on ref_wheel, 150 balls, 4 parallel:
    "fill_solver": 'solver="CG"',       #   Newton 9.5 s / PGS 4.5 s / CG 5.8 s wall per 2 s sim; max ball-part
                                        #   penetration Newton 0.126, PGS 0.296, CG 0.086 mm. CG chosen (README_V2).
    "control_dt": 0.01,                 # v1, ASSUMED Pybricks loop period
    "ball_d_mm": [15.5, 16.5],          # FITNESS: each ball drawn from 15.5-16.5 mm
    "size_jitter": 0.0,                 # FITNESS draws each ball in range; no extra per-seed scale (v1 had +-3 %)
    "ball_density": 1200.0,             # FITNESS 1.2 g/cm3 ASSUMED
    "friction_range": [0.30, 0.60],     # FITNESS ASSUMED range, per seed
    "part_jitter_mm": 0.2,              # FITNESS +-0.2 mm per seed
    "cmd_timeout": 6.0,                 # FITNESS: until one ball or 6 s
    "jam_s": 0.5,                       # FITNESS: stall longer than 0.5 s
    "reverse_s": 0.3,                   # FITNESS: reverse 0.3 s
    "max_retries": 3,                   # FITNESS: up to 3 retries; after that = unrecovered jam
    "stall_speed_frac": 0.2,            # v1: stall = duty saturated and |speed| < 20 % of target (ASSUMED)
    "settle_after": 0.6,                # v1: arrivals still counted 0.6 s after the motor stops
    "initial_settle": 1.5,              # S1 (v1 value); S2/S3 full fill use fill_settle
    "fill_settle": 2.5,                 # s for a full pour to come to rest (fill test used 3.0 in v1) ASSUMED
    "pen_fail_mm": 0.5,                 # FITNESS G6
    "speed_kp": 0.5, "speed_ki": 5.0,   # v1 PI speed loop (gains times omega0)
    "record_fps": 30,
    "park_delay": 0.3,
    "fill_max_balls": 320,
    "stranded_zero_streak": 3,          # referee rule: 3 consecutive zero replies (no jam) end an empty run
    "s1_abort_zero_streak": 5,          # referee rule: S1 run aborted after 5 consecutive zeros (remaining = zero)
    "dead_jam_streak": 3,               # referee rule: 3 consecutive unrecovered jams = machine dead, run ends
    "trace_max_per_run": 40,
    "clip_seconds": 2.0,
    "motor": {
        # FITNESS: 45603 stall 18 N cm, 185 rpm no-load at 7.2 V (search snippets: ASSUMED); torque limit = stall.
        # The 18 N cm is an output-shaft figure, so the v1 internal Coulomb term (frictionloss) is set to 0
        # and the actuator torque IS the torque on the mechanism. Armature: v1 motor.json (Pybricks model, cited).
        "tau_stall": 0.18, "omega0": 185.0 * 2 * math.pi / 60.0, "friction": 0.0, "damping": 0.0,
        "armature": 0.000301,
        "source": "FITNESS.md: stall 18 N cm, 185 rpm (ASSUMED, search snippets); armature from motor.json (cited)",
    },
}
# fall-back defaults v1 code needs
for _k, _v in sim.DEFAULTS.items():
    V2.setdefault(_k, _v)


# G10 payload suite (FITNESS.md). size_mm: nominal; jitter_mm: +- on the scale; bound_mm: bounding diameter used for
# spawn spacing / throat radius. Density and friction as for gumballs: ASSUMED.
PAYLOADS = {
    "P1": {"name": "gumball", "shape": "sphere", "d_mm": 16.0, "tol_mm": 0.5},
    "P2": {"name": "small ball", "shape": "sphere", "d_mm": 10.0, "tol_mm": 0.3},
    "P3": {"name": "large ball", "shape": "sphere", "d_mm": 25.0, "tol_mm": 0.5},
    "P4": {"name": "lentil", "shape": "ellipsoid", "dims_mm": [14.0, 14.0, 7.0], "d_mm": 14.0, "tol_mm": 0.3},
    "P5": {"name": "capsule", "shape": "capsule", "dims_mm": [8.0, 20.0], "d_mm": 20.0, "tol_mm": 0.3},
    "P6": {"name": "cube", "shape": "box", "dims_mm": [12.0, 12.0, 12.0], "d_mm": 12.0 * 3 ** 0.5, "tol_mm": 0.3},
    "P7": {"name": "irregular", "shape": "hull", "d_mm": 14.0, "tol_mm": 0.5},
}


def payload_xml(xml, payload, rng):
    """Replace the sphere geoms written by mjcf.build_xml with the payload class's shape.
    Each object's scale follows its drawn bounding diameter (d_i / nominal d)."""
    import re
    shape = payload["shape"]
    if shape == "sphere":
        return xml
    rho = 1200.0
    assets = []

    def rep(mo):
        i, r = int(mo.group(1)), float(mo.group(2))
        s = (2 * r) / (payload["d_mm"] / 1000.0)
        if shape == "ellipsoid":
            a, b, c = [x / 2000.0 * s for x in payload["dims_mm"]]
            vol = 4 / 3 * math.pi * a * b * c
            g = f'type="ellipsoid" size="{a:.6g} {b:.6g} {c:.6g}"'
        elif shape == "capsule":
            rr, L = payload["dims_mm"][0] / 2000.0 * s, payload["dims_mm"][1] / 1000.0 * s
            hl = max(L / 2 - rr, 1e-4)
            vol = math.pi * rr ** 2 * 2 * hl + 4 / 3 * math.pi * rr ** 3
            g = f'type="capsule" size="{rr:.6g} {hl:.6g}"'
        elif shape == "box":
            h = payload["dims_mm"][0] / 2000.0 * s
            vol = (2 * h) ** 3
            g = f'type="box" size="{h:.6g} {h:.6g} {h:.6g}"'
        else:   # hull: 8-14 random points on a 14 mm-ish ellipsoid shell
            k = int(rng.integers(8, 15))
            u = rng.normal(size=(k, 3))
            u /= np.linalg.norm(u, axis=1, keepdims=True)
            ax = np.array([7.0, 6.0, 5.0]) / 1000.0 * s * rng.uniform(0.85, 1.15, 3)
            pts = u * ax
            from scipy.spatial import ConvexHull
            try:
                vol = ConvexHull(pts).volume
            except Exception:
                vol = 4 / 3 * math.pi * float(np.prod(ax)) * 0.5
            assets.append(f'<mesh name="pl{i}" vertex="{" ".join(f"{x:.6g}" for x in pts.ravel())}"/>')
            g = f'type="mesh" mesh="pl{i}"'
        return f'<geom name="ball{i}" class="ball" {g} mass="{rho * vol:.6g}"'

    xml = re.sub(r'<geom name="ball(\d+)" class="ball" size="([0-9.eE+-]+)" mass="[0-9.eE+-]+"', rep, xml)

    def rot(mo):
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        return f'<body name="ball{mo.group(1)}" pos="{mo.group(2)}" quat="{q[0]:.6g} {q[1]:.6g} {q[2]:.6g} {q[3]:.6g}">'
    xml = re.sub(r'<body name="ball(\d+)" pos="([^"]+)">', rot, xml)
    if assets:
        xml = xml.replace("<asset>", "<asset>\n    " + "\n    ".join(assets), 1)
    return xml


def cfg_v2(overrides=None):
    cfg = json.loads(json.dumps(V2))
    if overrides:
        cfg.update(overrides)
    return cfg


# ---------------------------------------------------------------- motor selection (additive, 2026-12-21)
# META['motor'] absent (or "45603") -> the v2 default above, unchanged. META['motor'] == "21980" -> the LEGO
# Powered Up / WeDo 2.0 Medium Motor: model from motor_21980.json (ASSUMED proxy, see that file), kind "dc" =
# no rotation sensor, so the referee's controller is the duty/timeout controller of Episode2.command_dc.
MOTOR_FILES = {"21980": "motor_21980.json"}
DC_ATTEMPT_S = (V2["cmd_timeout"] - V2["max_retries"] * V2["reverse_s"]) / (V2["max_retries"] + 1)   # 1.275 s:
#   4 attempts + 3 reverse pulses fill exactly the FITNESS 6 s command budget (split: referee rule, ASSUMED)


def motor_for(cfg, META):
    """Return cfg with the motor META names (and META['clutch_Ncm'] as an actuator force limit).
    Idempotent. No META['motor'] and no META['clutch_Ncm'] -> cfg returned unchanged (same object)."""
    META = META or {}
    mid = str(META.get("motor") or "").strip()
    clutch = META.get("clutch_Ncm")
    if (not mid or mid == "45603") and clutch is None:
        return cfg
    if cfg.get("_motor_applied"):
        return cfg
    cfg = json.loads(json.dumps(cfg))
    if mid and mid != "45603":
        if mid not in MOTOR_FILES:
            raise ValueError(f"META['motor'] = {mid!r}: unknown motor (known: 45603 default, {sorted(MOTOR_FILES)})")
        mj = json.load(open(os.path.join(sim.HERE, MOTOR_FILES[mid])))
        cfg["motor"] = {"id": mid, "kind": mj.get("kind", "servo"), "tau_stall": float(mj["tau_stall"]),
                        "omega0": float(mj["omega0"]), "friction": float(mj.get("friction", 0.0)),
                        "damping": float(mj.get("damping", 0.0)), "armature": float(mj["armature"]),
                        "source": f"{MOTOR_FILES[mid]}: {mj.get('status', '')}"}
    if clutch is not None:
        c = float(clutch) / 100.0
        st = cfg["motor"]["tau_stall"]
        cfg["motor"]["clutch_Ncm"] = float(clutch)
        cfg["motor"]["force_limit"] = min(c, st)
        if c >= st:
            cfg["motor"]["clutch_note"] = f"clutch {clutch} N cm >= stall {st * 100:.2f} N cm: no effect"
    cfg["_motor_applied"] = True
    return cfg


# ---------------------------------------------------------------- clutch gear model (additive, 2026-12-21)
# META['clutch'] = '76019' (or its alias '60c01', or {'part': '76019', 'joint': <joint>}) -> slip torque drawn per seed
# from U(2.5, 5) N cm: forage/loads.md G1 ("always slips above 5.0, never below 2.5", stamped on the part; SNIPPET),
# the per-seed uniform draw is ASSUMED (loads.md 'NEW (optional): clutch-gear fuse'). A clutch on a follower axle
# (joint given) caps the motor at slip x |ratio| (ratio = follower turns per drive turn). META['clutch_Ncm'] still
# overrides with a fixed value and is flagged nonstandard.
CLUTCH_PARTS = {"76019": "76019", "60c01": "76019"}
CLUTCH_SLIP_NCM = (2.5, 5.0)
CLUTCH_SRC = ("forage/loads.md G1: 76019 slips at 2.5-5 N cm (SNIPPET, stamped on the part); "
              "per-seed uniform draw U(2.5, 5) ASSUMED")


def clutch_spec(META):
    """(part, joint) for META['clutch'], or None. Raises on an unknown clutch part."""
    c = (META or {}).get("clutch")
    if not c:
        return None
    part, joint = (c.get("part"), c.get("joint")) if isinstance(c, dict) else (c, None)
    part = str(part).strip().split("_")[-1]
    if part not in CLUTCH_PARTS:
        raise ValueError(f"META['clutch'] = {c!r}: unknown clutch part (known: {sorted(CLUTCH_PARTS)})")
    return CLUTCH_PARTS[part], joint


def clutch_for_seed(cfg, machine, seed):
    """Per-seed slip torque of a declared clutch gear (META['clutch']). No META['clutch'], or META['clutch_Ncm']
    set (fixed override, applied by motor_for) -> cfg unchanged (same object)."""
    META = machine.get("META") or {}
    spec = clutch_spec(META)
    if spec is None or META.get("clutch_Ncm") is not None:
        return cfg
    part, joint = spec
    slip = float(np.random.default_rng(7000 + int(seed)).uniform(*CLUTCH_SLIP_NCM))   # own stream: other draws unchanged
    ratio = 1.0
    if joint and joint != "drive":
        J = machine["joints"].get(joint)
        if J is None or not J.get("mimic"):
            raise ValueError(f"META['clutch'] joint {joint!r} is not the drive or a follower of it")
        ratio = abs(float(J["mimic"]["multiplier"]))
    cfg = json.loads(json.dumps(cfg))
    st = cfg["motor"]["tau_stall"]
    at_motor = slip * ratio / 100.0
    cfg["motor"].update({"clutch_part": part, "clutch_joint": joint or "drive", "clutch_slip_Ncm": round(slip, 4),
                         "clutch_Ncm": round(slip * ratio, 4), "force_limit": min(at_motor, st),
                         "clutch_source": CLUTCH_SRC})
    if at_motor >= st:
        cfg["motor"]["clutch_note"] = f"clutch {slip * ratio:.2f} N cm at the motor >= stall {st * 100:.2f} N cm: no effect"
    return cfg


def stroke_spec(META):
    """META['stroke'] (motor without rotation sensor): one dispense = forward dc(duty_fwd) for fwd_s, brake dwell_s,
    reverse dc(-duty_ret) for ret_s. Returns a normalised dict or None (no stroke = command_dc as before)."""
    st = (META or {}).get("stroke")
    if not st:
        return None
    fwd_s, ret_s = float(st["fwd_s"]), float(st["ret_s"])
    duty_f = float(st.get("duty_fwd", META.get("open_loop_duty", 100.0)))
    duty_r = float(st.get("duty_ret", duty_f))
    dwell = float(st.get("dwell_s", 0.0) or 0.0)
    if fwd_s <= 0 or ret_s <= 0 or dwell < 0 or not (0 < abs(duty_f) <= 100) or not (0 < abs(duty_r) <= 100):
        raise ValueError(f"META['stroke'] = {st!r}: need fwd_s > 0, ret_s > 0, dwell_s >= 0, 0 < duty <= 100")
    return {"fwd_s": fwd_s, "ret_s": ret_s, "duty_fwd": abs(duty_f), "duty_ret": abs(duty_r), "dwell_s": dwell,
            "cycle_s": fwd_s + dwell + ret_s}


def _q(a, p):
    return float(np.percentile(a, p)) if len(a) else 0.0


class Episode2(sim.Episode):
    """One v2 run. kind: 'screen' (fixed number of commands) or 'empty' (until empty / cap)."""

    def __init__(self, machine, cfg, seed, n_balls, kind="screen", clips=False, ctrl="closed", payload="P1"):
        import mjcf
        cfg = motor_for(cfg, machine.get("META"))     # no META['motor'] / clutch_Ncm: cfg unchanged
        cfg = clutch_for_seed(cfg, machine, seed)     # no META['clutch']: cfg unchanged
        self.payload_class = payload
        pl = PAYLOADS[payload]
        if payload != "P1":       # P1 keeps the candidate's declared ball range (default 15.5-16.5)
            machine = dict(machine, META=dict(machine.get("META", {}),
                                              ball_diameter_mm=[pl["d_mm"] - pl["tol_mm"], pl["d_mm"] + pl["tol_mm"]]))
        orig = mjcf.build_xml
        prng = np.random.default_rng(5000 + seed)

        def bx(*a, **k):
            xml, info = orig(*a, **k)
            return payload_xml(xml, pl, prng), info
        mjcf.build_xml = bx
        try:
            super().__init__(machine, cfg, seed=seed, mode=ctrl, record=False, randomize=True, n_balls=n_balls)
        finally:
            mjcf.build_xml = orig
        self.kind, self.clips, self.ctrl = kind, clips, ctrl
        m = self.m
        self.stall = cfg["motor"]["tau_stall"]
        # driven axles: the drive joint and every joint that follows it (URDF mimic -> equality)
        self.axles = []
        for jn, J in machine["joints"].items():
            if J["type"] in ("continuous", "revolute") and (jn == "drive" or J.get("mimic")):
                jid = m.joint(jn).id
                ratio = 1.0
                if J.get("mimic"):
                    ratio = float(J["mimic"]["multiplier"])
                self.axles.append({"joint": jn, "jid": jid, "body": int(m.jnt_bodyid[jid]), "ratio": ratio,
                                   "body_name": m.body(int(m.jnt_bodyid[jid])).name})
        self.ax_body = np.array([a["body"] for a in self.axles], dtype=int)
        self.ax_jid = np.array([a["jid"] for a in self.axles], dtype=int)
        self.root_of = m.body_rootid
        # throat: marker_throat / META regions throat, else (outlet centre x,y ; hopper floor z)
        mk = machine["markers"]
        if "throat" in mk:
            lo, hi = np.array(mk["throat"][0]), np.array(mk["throat"][1])
            self.throat, self.throat_src = (lo + hi) / 2, "marker_throat"
        elif machine.get("META", {}).get("throat_mm"):
            self.throat, self.throat_src = np.array(machine["META"]["throat_mm"], float) / 1000, "META throat_mm"
        else:
            oc = (np.array(mk["outlet"][0]) + np.array(mk["outlet"][1])) / 2
            self.throat = np.array([oc[0], oc[1], mk["hopper"][0][2]])
            self.throat_src = "fallback: outlet centre x,y at the hopper-box floor z"
        self.dmean = float(np.mean(self.diam))
        # logs (per substep)
        self.tau_chunks, self.on_chunks, self.rad_chunks = [], [], []
        self.ax_chunks, self.bend_chunks = [], []
        self.tick_t = []
        self.motor_on_flag = False
        self.ring = collections.deque(maxlen=int(round(1.0 / cfg["control_dt"])))   # 1 s of control ticks
        nclip = int(round(cfg["clip_seconds"] * cfg["record_fps"]))
        self.clipbuf = collections.deque(maxlen=nclip)
        self.next_clip = 0.0
        self.failures = []
        self.clip_saves = []
        self.cmd_phase = False
        self.snaps = {"torque_peak": (0.0, None), "load_peak": (0.0, None)}

    # ------------------------------------------------------------ logging
    def _axle_loads(self):
        """Radial / axial reaction force at each driven axle (N) and bending moment about the joint
        anchor perpendicular to the axis (N m). cfrc_int[b] = force the parent exerts on body b's subtree
        through b's joint, com-based (reference point: subtree_com of b's root body)."""
        d = self.d
        mujoco.mj_rnePostConstraint(self.m, d)
        F = d.cfrc_int[self.ax_body]                    # (k, 6): torque(3), force(3)
        f, tq = F[:, 3:6], F[:, 0:3]
        a = d.xaxis[self.ax_jid]
        fa = np.sum(f * a, axis=1)
        frad = np.linalg.norm(f - fa[:, None] * a, axis=1)
        ref = d.subtree_com[self.root_of[self.ax_body]]
        anc = d.xanchor[self.ax_jid]
        Manc = tq + np.cross(ref - anc, f)              # moment at the anchor
        Ma = np.sum(Manc * a, axis=1)
        Mb = np.linalg.norm(Manc - Ma[:, None] * a, axis=1)
        return frad, np.abs(fa), Mb

    def tick(self, duty):
        cfg = self.cfg
        self.d.ctrl[0] = float(np.clip(duty, -1, 1))
        events = []
        ns = self.nsub
        tau = np.empty(ns)
        rad = np.empty((ns, len(self.axles)))
        axl = np.empty((ns, len(self.axles)))
        bend = np.empty((ns, len(self.axles)))
        for k in range(ns):
            mujoco.mj_step(self.m, self.d)
            tau[k] = self.d.actuator_force[0]
            rad[k], axl[k], bend[k] = self._axle_loads()
        self.tau_chunks.append(tau)
        self.tick_t.append(self.d.time)
        self.on_chunks.append(np.full(ns, self.motor_on_flag))
        self.rad_chunks.append(rad)
        self.ax_chunks.append(axl)
        self.bend_chunks.append(bend)
        self.ring.append((round(self.d.time, 3), round(float(np.abs(tau).max()) * 100, 3),
                          round(float(tau.mean()) * 100, 3), round(math.degrees(self.omega()), 1),
                          round(float(rad.max()), 3), round(float(self.d.ctrl[0]), 3)))
        if self.cmd_phase:   # snapshots of the worst torque / load moments (G4/G5 traces)
            tmax = float(np.abs(tau).max()) * 100
            if tmax > self.snaps["torque_peak"][0]:
                self.snaps["torque_peak"] = (tmax, self._snapshot("torque_peak", {"abs_tau_Ncm": round(tmax, 3)}))
            rmean = float(rad.mean(axis=0).max()) if rad.size else 0.0
            if rmean > self.snaps["load_peak"][0]:
                self.snaps["load_peak"] = (rmean, self._snapshot("load_peak", {"radial_tick_mean_N": round(rmean, 3),
                                                                               "radial_tick_max_N": round(float(rad.max()), 3)}))
        self._check_pen()
        P = self.ball_pos()
        act = self.state == 0
        inside = act & np.all((P >= self.out_lo) & (P <= self.out_hi), axis=1)
        for i in np.where(inside)[0]:
            events.append((int(i), "outlet"))
            self.state[i] = 1
            self.pending[int(i)] = self.d.time + cfg["park_delay"]
        for i, tp in list(self.pending.items()):
            if self.d.time >= tp:
                self.park(i, 1)
                del self.pending[i]
        out_xy = np.any((P[:, :2] < self.mlo[:2]) | (P[:, :2] > self.mhi[:2]), axis=1) | (P[:, 2] < -0.01)
        lost = (self.state == 0) & out_xy
        for i in np.where(lost)[0]:
            events.append((int(i), "lost"))
            self.park(int(i), 2)
        if self.clips and self.d.time >= self.next_clip:
            self.clipbuf.append((self.d.time, self.d.qpos.copy(), dict(self.overlay), self.state.copy()))
            self.next_clip += 1.0 / cfg["record_fps"]
        return events

    # ------------------------------------------------------------ failure trace
    def throat_balls(self):
        P = self.ball_pos()
        act = np.where(self.state == 0)[0]
        r = np.linalg.norm(P[act] - self.throat, axis=1)
        near = act[r <= 3 * self.dmean]
        V = np.array([self.d.qvel[self.bv[i]:self.bv[i] + 3] for i in near]).reshape(-1, 3)
        return [{"ball": int(i), "pos_mm": (P[i] * 1000).round(2).tolist(),
                 "speed_mm_s": round(float(np.linalg.norm(V[k])) * 1000, 1),
                 "d_mm": round(float(self.diam[i]) * 1000, 3)} for k, i in enumerate(near)]

    def _snapshot(self, kind, extra):
        return dict({"kind": kind, "t": round(self.d.time, 3), "cmd": self.overlay.get("cmd", 0) - 1,
                     "top_contact_pairs_N": self.contact_pairs(top=3),
                     "torque_trace_1s": {"cols": ["t_s", "abs_tau_max_Ncm", "tau_mean_Ncm", "speed_dps", "radial_max_N",
                                                  "duty"], "rows": list(self.ring)},
                     "balls_within_3d_of_throat": self.throat_balls()}, **extra)

    def log_failure(self, kind, cmd, extra=None, snap=None):
        if len(self.failures) >= self.cfg["trace_max_per_run"]:
            return
        if snap is not None:      # taken at the decisive moment (jam / timeout / second ball), not at command end
            rec = dict(snap, kind=kind, cmd=cmd, logged_at_t=round(self.d.time, 3),
                       balls_in_machine=int(np.sum(self.state == 0)))
            tb = rec["balls_within_3d_of_throat"]
            rec.update({"throat_mm": (self.throat * 1000).round(2).tolist(), "throat_source": self.throat_src,
                        "n_near_throat": len(tb), "n_near_throat_at_rest": sum(1 for b in tb if b["speed_mm_s"] < 5.0)})
            if extra:
                rec.update(extra)
            if self.clips and kind in ("unrecovered_jam", "zero", "double", "lost") and len(self.clip_saves) < 3:
                rec["clip_index"] = len(self.clip_saves)
                self.clip_saves.append(list(self.clipbuf))
            self.failures.append(rec)
            return
        tb = self.throat_balls()
        slow = sum(1 for b in tb if b["speed_mm_s"] < 5.0)
        rec = {"kind": kind, "t": round(self.d.time, 3), "cmd": cmd,
               "top_contact_pairs_N": self.contact_pairs(top=3),
               "torque_trace_1s": {"cols": ["t_s", "abs_tau_max_Ncm", "tau_mean_Ncm", "speed_dps", "radial_max_N",
                                            "duty"], "rows": list(self.ring)},
               "throat_mm": (self.throat * 1000).round(2).tolist(), "throat_source": self.throat_src,
               "balls_within_3d_of_throat": tb, "n_near_throat": len(tb), "n_near_throat_at_rest": slow,
               "balls_in_machine": int(np.sum(self.state == 0))}
        if extra:
            rec.update(extra)
        if self.clips and kind in ("unrecovered_jam", "zero", "double", "lost") and len(self.clip_saves) < 3:
            rec["clip_index"] = len(self.clip_saves)
            self.clip_saves.append(list(self.clipbuf))
        self.failures.append(rec)

    # ------------------------------------------------------------ one command (FITNESS controller)
    def command(self, c, v, kp, ki, w0, open_rad=None):
        cfg, mot, dt = self.cfg, self.cfg["motor"], self.cfg["control_dt"]
        d = self.d
        t_start, q_start = d.time, self.angle()
        goal = None if open_rad is None else q_start + math.copysign(open_rad, v)
        arrivals, lost_now, stalls = [], [], []
        motor_on, reversing_until, t_stop, t_first = True, -1.0, None, None
        integ, stall_t, timed_out, jam = 0.0, 0.0, False, False
        snap = None
        jam_by_timeout = False
        self.motor_on_flag = True
        while True:
            t = d.time
            if motor_on and goal is not None and t >= reversing_until \
                    and abs(goal - self.angle()) < math.radians(1.5):
                motor_on, t_stop = False, t          # open loop: fixed actuation reached; the sensor is ignored
                self.motor_on_flag = False
            if motor_on:
                if t < reversing_until:
                    target = -v
                elif goal is not None:
                    target = float(np.clip(8.0 * (goal - self.angle()), -abs(v), abs(v)))
                else:
                    target = v
                w = self.omega()
                e = target - w
                integ = float(np.clip(integ + e * dt, -1.0 / ki, 1.0 / ki))
                ff = target / w0 + (math.copysign(mot.get("friction", 0.0) / mot["tau_stall"], target)
                                    if abs(target) > 1e-6 else 0.0)
                duty = float(np.clip(ff + kp * e + ki * integ, -1, 1))
                if t >= reversing_until and abs(target) > 0.05 and abs(w) < cfg["stall_speed_frac"] * abs(target) \
                        and abs(duty) >= 0.99:
                    stall_t += dt
                else:
                    stall_t = 0.0
                if stall_t > cfg["jam_s"]:
                    stalls.append({"t": round(t, 3), "motor_deg": round(math.degrees(self.angle() - q_start), 1),
                                   "top_pairs": self.contact_pairs(top=2)})
                    stall_t, integ = 0.0, 0.0
                    if len(stalls) > cfg["max_retries"]:
                        snap = self._snapshot("unrecovered_jam", {})
                        jam = True
                        motor_on, t_stop = False, t
                        self.motor_on_flag = False
                    else:
                        reversing_until = t + cfg["reverse_s"]
            else:
                duty = 0.0
            ev = self.tick(duty)
            for i, kind in ev:
                if kind == "outlet":
                    arrivals.append((round(d.time - t_start, 3), i))
                    if len(arrivals) == 2 and snap is None:
                        snap = self._snapshot("double", {})
                    if t_first is None:
                        t_first = d.time - t_start
                        if motor_on and goal is None:
                            motor_on, t_stop = False, d.time
                            self.motor_on_flag = False
                else:
                    lost_now.append(i)
            if motor_on and d.time - t_start >= cfg["cmd_timeout"]:
                # referee rule: a timeout in the middle of a retry cycle (>= 1 stall in this command, and the drive
                # stalled now, reversing, or within 1.5 s of the last stall) is an unrecovered jam, not EMPTY:
                # the retries did not clear it before the 6 s ran out.
                if stalls and not arrivals and (stall_t > 0 or d.time < reversing_until + 1.5):
                    jam = True
                    jam_by_timeout = True
                    if snap is None:
                        snap = self._snapshot("unrecovered_jam", {})
                if snap is None:
                    snap = self._snapshot("timeout", {})
                motor_on, t_stop, timed_out = False, d.time, True
                self.motor_on_flag = False
            if not motor_on and d.time - t_stop >= cfg["settle_after"]:
                break
        n_out = len(arrivals)
        if jam:
            outcome = "jam"
        else:
            outcome = "one" if n_out == 1 else ("zero" if n_out == 0 else "double")
        reply = "JAM" if jam else ("EMPTY" if n_out == 0 else "OK")
        r = {"cmd": c, "t_start": round(t_start, 3), "duration": round(d.time - t_start, 3), "balls": n_out,
             "outcome": outcome, "reply": reply, "t_first": None if t_first is None else round(t_first, 3),
             "motor_deg": round(math.degrees(self.angle() - q_start), 1), "stalls": len(stalls),
             "lost": len(lost_now), "timed_out": timed_out,
             "jam_by_timeout": jam_by_timeout}
        if outcome == "jam":
            self.log_failure("unrecovered_jam", c, {"stalls": stalls, "jam_by_timeout": jam_by_timeout}, snap)
        elif outcome == "zero":
            self.log_failure("zero", c, {"motor_deg": r["motor_deg"], "stalls": stalls}, snap)
        elif outcome == "double":
            self.log_failure("double", c, {"arrivals_s": [a for a, _ in arrivals], "stalls": stalls}, snap)
        elif stalls:
            self.log_failure("recovered_stall", c, {"stalls": stalls})
        if lost_now:
            self.log_failure("lost", c, {"n_lost": len(lost_now)})
        return r

    # ------------------------------------------------------------ one command, motor without rotation sensor
    def _at_end_stop(self):
        """True if a limited driven joint (drive or follower with a MuJoCo range) is within 1.5 deg of a range end:
        a stall there is a designed end stop (self-indexing), not a jam."""
        m, d = self.m, self.d
        for jid in self.ax_jid:
            if m.jnt_limited[jid]:
                q = d.qpos[m.jnt_qposadr[jid]]
                lo, hi = m.jnt_range[jid]
                if q - lo < math.radians(1.5) or hi - q < math.radians(1.5):
                    return True
        return False

    def command_dc(self, c, duty, open_s=None, attempt_s=None, return_s=0.0):
        """Referee controller for a motor WITHOUT a rotation sensor (Pybricks DCMotor: dc/stop/brake only).
        open loop (open_s given): duty for open_s seconds (then -duty for return_s, if > 0), then brake (duty 0);
            the sensor is ignored; outcome = arrivals (one / zero / double); there is no jam outcome.
        closed loop: duty until the outlet sensor counts a ball (then brake) or attempt_s passes; then reverse
            (-duty) for reverse_s and retry, up to max_retries; then reply JAM. Motor angle/speed/torque are NOT used
            for control. They are used only to label the outcome for the statistics (ground truth the real hub
            cannot see): no ball + the drive blocked (|speed| < stall_speed_frac x free speed at that duty for
            > jam_s, not at a joint-range end stop) in the last attempt = 'jam'; no ball otherwise = 'zero'."""
        cfg, mot, dt = self.cfg, self.cfg["motor"], self.cfg["control_dt"]
        d = self.d
        w0 = mot["omega0"]
        t_start, q_start = d.time, self.angle()
        arrivals, lost_now, blocked = [], [], []
        motor_on, t_stop, t_first = True, None, None
        snap = None
        timed_out = gave_up = False
        attempt, phase = 0, "run"
        phase_end = t_start + (open_s if open_s is not None else attempt_s)
        blk_t, blk_logged, blocked_last = 0.0, False, False
        self.motor_on_flag = True
        while True:
            t = d.time
            if motor_on:
                if open_s is not None:
                    if phase == "run" and t >= phase_end:
                        if return_s and return_s > 0:
                            phase, phase_end = "rev", t + return_s
                        else:
                            motor_on, t_stop = False, t
                    elif phase == "rev" and t >= phase_end:
                        motor_on, t_stop = False, t
                else:
                    if phase == "run" and t >= phase_end:        # attempt timed out without a ball
                        if attempt < cfg["max_retries"]:
                            attempt += 1
                            phase, phase_end = "rev", t + cfg["reverse_s"]
                            blk_t, blk_logged, blocked_last = 0.0, False, False
                        else:
                            if snap is None:
                                snap = self._snapshot("timeout", {})
                            motor_on, t_stop, timed_out, gave_up = False, t, True, True
                    elif phase == "rev" and t >= phase_end:
                        phase, phase_end = "run", t + attempt_s
                if not motor_on:
                    self.motor_on_flag = False
            u = (duty if phase == "run" else -duty) if motor_on else 0.0
            if motor_on and phase == "run":                       # ground truth only (logging / outcome label)
                w = self.omega()
                if abs(w) < cfg["stall_speed_frac"] * abs(duty) * w0 and not self._at_end_stop():
                    blk_t += dt
                else:
                    blk_t = 0.0
                if blk_t > cfg["jam_s"] and not blk_logged:
                    blk_logged, blocked_last = True, True
                    blocked.append({"t": round(t, 3), "attempt": attempt, "motor_deg": round(math.degrees(self.angle() - q_start), 1),
                                    "top_pairs": self.contact_pairs(top=2)})
            ev = self.tick(u)
            for i, kind in ev:
                if kind == "outlet":
                    arrivals.append((round(d.time - t_start, 3), i))
                    if len(arrivals) == 2 and snap is None:
                        snap = self._snapshot("double", {})
                    if t_first is None:
                        t_first = d.time - t_start
                        if motor_on and open_s is None:
                            motor_on, t_stop = False, d.time
                            self.motor_on_flag = False
                else:
                    lost_now.append(i)
            if not motor_on and d.time - t_stop >= cfg["settle_after"]:
                break
        n_out = len(arrivals)
        if n_out:
            outcome = "one" if n_out == 1 else "double"
        elif open_s is None and gave_up and blocked_last:
            outcome = "jam"
        else:
            outcome = "zero"
        if open_s is None:
            reply = "OK" if n_out else "JAM"          # the controller cannot tell empty from blocked: it says JAM
        else:
            reply = "OK" if n_out else "EMPTY"
        if outcome == "jam" and snap is not None:
            snap = dict(snap, kind="unrecovered_jam")
        r = {"cmd": c, "t_start": round(t_start, 3), "duration": round(d.time - t_start, 3), "balls": n_out,
             "outcome": outcome, "reply": reply, "t_first": None if t_first is None else round(t_first, 3),
             "motor_deg": round(math.degrees(self.angle() - q_start), 1), "stalls": len(blocked),
             "lost": len(lost_now), "timed_out": timed_out, "attempts": attempt + 1,
             "jam_by_timeout": outcome == "jam"}     # the dc controller only ever ends a jam by its timeouts
        if outcome == "jam":
            self.log_failure("unrecovered_jam", c, {"blocked": blocked, "attempts": attempt + 1}, snap)
        elif outcome == "zero":
            self.log_failure("zero", c, {"motor_deg": r["motor_deg"], "blocked": blocked, "attempts": attempt + 1,
                                         "reply": reply}, snap)
        elif outcome == "double":
            self.log_failure("double", c, {"arrivals_s": [a for a, _ in arrivals], "blocked": blocked}, snap)
        elif blocked or attempt:
            self.log_failure("recovered_stall" if blocked else "retried", c, {"blocked": blocked, "attempts": attempt + 1})
        if lost_now:
            self.log_failure("lost", c, {"n_lost": len(lost_now)})
        return r

    # ------------------------------------------------------------ one command, sensorless stroke machine
    def command_stroke(self, c, sign, stk, open_loop=False):
        """Referee controller for a 21980 machine that declares META['stroke'] (added 2026-12-21): an oscillating
        end-stop mechanism (shuttle, rocking sector, verge, scoop). One CYCLE = dc(+duty_fwd) for fwd_s (into the
        drop stop), brake (duty 0) for dwell_s, dc(-duty_ret) for ret_s (back onto the fill stop). Directions times
        META drive_direction (sign).
        open loop (G9): exactly one cycle per command, then brake; the sensor is ignored; outcome = arrivals (one /
            zero / double); no jam outcome (as command_dc).
        closed loop: cycles are repeated until the outlet sensor has counted a ball by the END of a cycle (the cycle
            that saw the ball is completed, so the mechanism is back on its fill stop), or until the cycle budget is
            spent: n_max = min(max_retries + 1, max(1, floor(cmd_timeout / cycle_s))) cycles (4 with the FITNESS
            numbers when a cycle is <= 1.5 s). No ball after n_max cycles = reply JAM (the sensorless controller
            cannot tell empty from blocked, as command_dc). Each cycle's return stroke is the FITNESS back-off.
            Outcome label for the statistics (ground truth): no ball + the drive blocked (|speed| < stall_speed_frac x
            free speed at that duty for > jam_s, not within 1.5 deg of a joint-range end stop) during a stroke of
            the LAST cycle = 'jam'; else 'zero'. Arrivals are counted until settle_after after the motor stops."""
        cfg, mot, dt = self.cfg, self.cfg["motor"], self.cfg["control_dt"]
        d = self.d
        w0 = mot["omega0"]
        t_start, q_start = d.time, self.angle()
        n_max = 1 if open_loop else min(cfg["max_retries"] + 1, max(1, int(math.floor(cfg["cmd_timeout"] / stk["cycle_s"] + 1e-9))))
        plan = [("fwd", stk["fwd_s"], sign * stk["duty_fwd"] / 100.0), ("dwell", stk["dwell_s"], 0.0),
                ("ret", stk["ret_s"], -sign * stk["duty_ret"] / 100.0)]
        arrivals, lost_now, blocked = [], [], []
        snap = None
        t_first = None
        cycle, k = 0, 0
        phase_end = t_start + plan[0][1]
        motor_on, t_stop, gave_up = True, None, False
        blk_t, blk_logged, blocked_last = 0.0, False, False
        while True:
            t = d.time
            if motor_on:
                while motor_on and t >= phase_end:          # next phase (skips a zero-length dwell)
                    k += 1
                    if k == len(plan):                       # a cycle is complete
                        cycle += 1
                        if arrivals or open_loop or cycle >= n_max:
                            motor_on, t_stop = False, t
                            gave_up = not arrivals and not open_loop
                            if gave_up and snap is None:
                                snap = self._snapshot("timeout", {})
                            break
                        k = 0
                        blk_t, blk_logged, blocked_last = 0.0, False, False
                    phase_end = t + plan[k][1]
            u = plan[k][2] if motor_on else 0.0
            self.motor_on_flag = motor_on and u != 0.0
            if motor_on and u != 0.0:                         # ground truth only (outcome label)
                w = self.omega()
                if abs(w) < cfg["stall_speed_frac"] * abs(u) * w0 and not self._at_end_stop():
                    blk_t += dt
                else:
                    blk_t = 0.0
                if blk_t > cfg["jam_s"] and not blk_logged:
                    blk_logged, blocked_last = True, True
                    blocked.append({"t": round(t, 3), "cycle": cycle, "phase": plan[k][0],
                                    "motor_deg": round(math.degrees(self.angle() - q_start), 1),
                                    "top_pairs": self.contact_pairs(top=2)})
            elif motor_on:
                blk_t = 0.0
            ev = self.tick(u)
            for i, kind in ev:
                if kind == "outlet":
                    arrivals.append((round(d.time - t_start, 3), i))
                    if len(arrivals) == 2 and snap is None:
                        snap = self._snapshot("double", {})
                    if t_first is None:
                        t_first = d.time - t_start
                else:
                    lost_now.append(i)
            if not motor_on and d.time - t_stop >= cfg["settle_after"]:
                break
        self.motor_on_flag = False
        n_out = len(arrivals)
        if n_out:
            outcome = "one" if n_out == 1 else "double"
        elif not open_loop and gave_up and blocked_last:
            outcome = "jam"
        else:
            outcome = "zero"
        reply = ("OK" if n_out else "JAM") if not open_loop else ("OK" if n_out else "EMPTY")
        if outcome == "jam" and snap is not None:
            snap = dict(snap, kind="unrecovered_jam")
        r = {"cmd": c, "t_start": round(t_start, 3), "duration": round(d.time - t_start, 3), "balls": n_out,
             "outcome": outcome, "reply": reply, "t_first": None if t_first is None else round(t_first, 3),
             "motor_deg": round(math.degrees(self.angle() - q_start), 1), "stalls": len(blocked),
             "lost": len(lost_now), "timed_out": gave_up, "attempts": cycle, "cycles": cycle,
             "jam_by_timeout": outcome == "jam"}
        if outcome == "jam":
            self.log_failure("unrecovered_jam", c, {"blocked": blocked, "cycles": cycle}, snap)
        elif outcome == "zero":
            self.log_failure("zero", c, {"motor_deg": r["motor_deg"], "blocked": blocked, "cycles": cycle,
                                         "reply": reply}, snap)
        elif outcome == "double":
            self.log_failure("double", c, {"arrivals_s": [a for a, _ in arrivals], "blocked": blocked, "cycles": cycle}, snap)
        elif blocked or cycle > 1:
            self.log_failure("recovered_stall" if blocked else "retried", c, {"blocked": blocked, "cycles": cycle})
        if lost_now:
            self.log_failure("lost", c, {"n_lost": len(lost_now)})
        return r

    # ------------------------------------------------------------ a whole run
    def run(self, n_commands=None, cap=300):
        cfg, mot = self.cfg, self.cfg["motor"]
        META = self.machine.get("META", {})
        w0 = mot["omega0"]
        sign = float(META.get("drive_direction", 1.0))
        v = sign * math.radians(float(META.get("run_speed_dps", 180.0)))
        v = float(np.clip(v, -0.95 * w0, 0.95 * w0))
        kp, ki = cfg["speed_kp"] / w0, cfg["speed_ki"] / w0
        open_rad = None
        stk = None
        dc = mot.get("kind") == "dc"
        if dc:   # motor without rotation sensor (META['motor'] == '21980'): duty + time, see command_dc
            od_pct = float(META.get("open_loop_duty", 100.0))
            duty_open = float(np.clip(sign * od_pct / 100.0, -1, 1))
            duty_run = float(np.clip(sign * float(META.get("run_duty", od_pct)) / 100.0, -1, 1))
            attempt_s = float(META.get("attempt_s", DC_ATTEMPT_S))
            open_s = None
            stk = stroke_spec(META)     # META['stroke'] (2026-12-21): cycle controller; None = as before
            if self.ctrl == "open" and stk is None:
                if META.get("open_loop_s") is None:
                    raise ValueError("motor without rotation sensor: the open-loop run (G9) needs META['open_loop_s']")
                open_s = float(META["open_loop_s"])
            return_s = float(META.get("open_loop_return_s", 0.0) or 0.0)
        elif self.ctrl == "open":
            od = META.get("open_loop_deg")
            if od is None:
                od = 360.0 * float(META.get("gear_ratio", 1.0)) / float(META.get("pockets_per_rev", 1))
            open_rad = math.radians(float(od))
        t0 = time.time()
        self.overlay = {"mode": f"v2 {self.kind} {self.ctrl} {self.payload_class}", "cmd": 0, "one": 0, "zero": 0, "double": 0, "jam": 0}
        settle_s = cfg["initial_settle"] if self.kind == "screen" else cfg["fill_settle"]
        self.motor_on_flag = False
        pre = self.settle(settle_s)
        n_settle_ticks = len(self.tau_chunks)
        self.cmd_phase = True
        leaked = sum(1 for _, e in pre if e == "outlet")
        spilled = sum(1 for _, e in pre if e == "lost")
        loaded = int(np.sum(self.state == 0))
        results = []
        end_reason = None
        limit = n_commands if self.kind == "screen" else cap
        zstreak = jstreak = 0
        while len(results) < limit:
            if np.sum(self.state == 0) == 0:
                end_reason = "empty"
                break
            c = len(results)
            self.overlay["cmd"] = c + 1
            if dc and stk is not None:
                r = self.command_stroke(c, sign, stk, open_loop=self.ctrl == "open")
            elif dc:
                r = self.command_dc(c, duty_open if open_s is not None else duty_run, open_s=open_s,
                                    attempt_s=attempt_s, return_s=return_s)
            else:
                r = self.command(c, v, kp, ki, w0, open_rad)
            results.append(r)
            self.overlay[r["outcome"]] = self.overlay.get(r["outcome"], 0) + 1
            zstreak = zstreak + 1 if r["outcome"] == "zero" else 0
            jstreak = jstreak + 1 if r["outcome"] == "jam" else 0
            if jstreak >= cfg["dead_jam_streak"]:
                end_reason = "dead (consecutive unrecovered jams)"
                break
            if self.kind == "empty" and zstreak >= cfg["stranded_zero_streak"]:
                end_reason = "stranded (consecutive EMPTY replies)"
                break
            if self.kind == "screen" and zstreak >= cfg["s1_abort_zero_streak"]:
                end_reason = "aborted (consecutive zeros); remaining commands counted as zero"
                break
        if end_reason is None:
            end_reason = "command cap" if self.kind == "empty" else "commands done"
        remaining = int(np.sum(self.state == 0))
        # bookkeeping for the statistics
        extrapolated = 0
        if self.kind == "screen" and end_reason.startswith("aborted"):
            extrapolated = n_commands - len(results)
        terminal_zeros = 0
        if self.kind == "empty" and end_reason.startswith("stranded"):
            terminal_zeros = zstreak
        stranded = remaining if (self.kind == "empty" and not end_reason.startswith("command cap")) else None
        # exclude the terminal EMPTY streak from G2 only when the machine is (nearly) empty (<= 2 stranded)
        excl = terminal_zeros if (stranded is not None and stranded <= 2) else 0
        counted = results[:len(results) - excl] if excl else results
        n_att = len(counted) + extrapolated
        n_one = sum(r["outcome"] == "one" for r in counted)
        n_zero = sum(r["outcome"] == "zero" for r in counted) + extrapolated
        n_dbl = sum(r["outcome"] == "double" for r in counted)
        n_jam = sum(r["outcome"] == "jam" for r in results)
        rec_stalls = sum(r["stalls"] for r in results if r["outcome"] != "jam")
        cmd_time = sum(r["duration"] for r in counted)
        # torque / load statistics over the command phase (settle excluded)
        tau = np.concatenate(self.tau_chunks[n_settle_ticks:]) if len(self.tau_chunks) > n_settle_ticks else np.zeros(1)
        on = np.concatenate(self.on_chunks[n_settle_ticks:]) if len(self.on_chunks) > n_settle_ticks else np.zeros(1, bool)
        rad = np.concatenate(self.rad_chunks[n_settle_ticks:]) if len(self.rad_chunks) > n_settle_ticks else np.zeros((1, len(self.axles)))
        axl = np.concatenate(self.ax_chunks[n_settle_ticks:]) if len(self.ax_chunks) > n_settle_ticks else np.zeros((1, len(self.axles)))
        bend = np.concatenate(self.bend_chunks[n_settle_ticks:]) if len(self.bend_chunks) > n_settle_ticks else np.zeros((1, len(self.axles)))
        at = np.abs(tau)
        ts = cfg["timestep"]
        torque = {
            "stall_Ncm": round(self.stall * 100, 3),
            "peak_Ncm": round(float(at.max()) * 100, 3),
            "p99_Ncm": round(_q(at, 99) * 100, 3),
            "rms_motor_on_Ncm": round(float(np.sqrt(np.mean(tau[on] ** 2))) * 100, 3) if on.any() else 0.0,
            "rms_all_command_time_Ncm": round(float(np.sqrt(np.mean(tau ** 2))) * 100, 3),
            "seconds_at_limit": round(float(np.sum(at >= 0.99 * mot.get("force_limit", self.stall))) * ts, 4),
            "seconds_motor_on": round(float(on.sum()) * ts, 3),
            "samples": int(len(tau)), "sample_dt_s": ts,
            "signal": "MjData.actuator_force[motor] (= qfrc_actuator on the drive dof), every physics substep",
        }
        axles = []
        win = max(1, int(round(0.005 / ts)))
        tt = np.array(self.tick_t[n_settle_ticks:]) if len(self.tick_t) > n_settle_ticks else np.zeros(1)
        for k, A in enumerate(self.axles):
            mov = np.convolve(rad[:, k], np.ones(win) / win, mode="valid") if len(rad) >= win else rad[:, k]
            ip = int(np.argmax(rad[:, k]))
            t_pk = float(tt[min(ip // self.nsub, len(tt) - 1)]) if len(tt) else None
            axles.append({"joint": A["joint"], "body": A["body_name"], "ratio_to_drive": A["ratio"],
                          "radial_peak_raw_N": round(float(rad[:, k].max()), 4),
                          "radial_peak_raw_t_s": None if t_pk is None else round(t_pk, 3),
                          "radial_peak_N": round(float(mov.max()), 4),
                          "radial_peak_filter": f"max of the {win * ts * 1000:.1f} ms moving mean (single-substep solver spikes removed)",
                          "radial_p999_N": round(_q(rad[:, k], 99.9), 4),
                          "radial_p99_N": round(_q(rad[:, k], 99), 4),
                          "radial_rms_N": round(float(np.sqrt(np.mean(rad[:, k] ** 2))), 4),
                          "axial_peak_N": round(float(axl[:, k].max()), 4),
                          "bending_peak_Nmm": round(float(bend[:, k].max()) * 1000, 3),
                          "bending_p99_Nmm": round(_q(bend[:, k], 99) * 1000, 3)})
        tooth_tau = {"peak": float(at.max()), "p99": _q(at, 99)}
        met = {
            "kind": self.kind, "ctrl": self.ctrl, "payload": self.payload_class, "seed": self.seed, "balls_poured": self.n, "balls_loaded": loaded,
            "leaked_before_start": leaked, "spilled_at_fill": spilled,
            "commands_issued": len(results), "commands_counted": n_att, "extrapolated_zero_commands": extrapolated,
            "terminal_empty_excluded": excl, "end_reason": end_reason,
            "n_one": n_one, "n_zero": n_zero, "n_double": n_dbl, "n_unrecovered_jam": n_jam,
            "recovered_stalls": rec_stalls, "commands_with_recovered_stall": sum(1 for r in results if r["stalls"] and r["outcome"] != "jam"),
            "balls_dispensed": int(np.sum(self.state == 1)) - leaked, "balls_lost": int(np.sum(self.state == 2)),
            "balls_remaining": remaining, "stranded": stranded,
            "command_seconds": round(cmd_time, 3),
            "max_penetration_mm": round(self.max_pen * 1000, 4), "max_penetration_pair": self.max_pen_pair,
            "max_ball_ball_penetration_mm": round(self.max_bb_pen * 1000, 4),
            "penetration_events": self.pen_events,
            "torque": torque, "axles": axles, "tooth_torque_Nm": tooth_tau,
            "friction": round(self.friction, 4),
            "ball_d_mm_range": [round(float(self.diam.min()) * 1000, 3), round(float(self.diam.max()) * 1000, 3)],
            "throat_mm": (self.throat * 1000).round(2).tolist(), "throat_source": self.throat_src,
            "run_speed_dps": round(math.degrees(v), 2),
            **({"motor_id": mot.get("id"), "controller": "dc duty/timeout (no rotation sensor)",
                "duty": duty_open if open_s is not None else duty_run, "open_loop_s": open_s,
                "attempt_s": None if open_s is not None else attempt_s,
                "force_limit_Ncm": round(mot.get("force_limit", self.stall) * 100, 3),
                "replies": {k: sum(1 for r in results if r["reply"] == k) for k in ("OK", "EMPTY", "JAM")},
                "jam_replies_with_free_drive": sum(1 for r in results if r["reply"] == "JAM" and r["outcome"] == "zero"),
                "retried_commands": sum(1 for r in results if r.get("attempts", 1) > 1)} if dc else {}),
            **({"controller": "dc stroke cycle (no rotation sensor; META['stroke'])", "stroke": stk,
                "duty": None, "attempt_s": None,
                "cycles_max": 1 if self.ctrl == "open" else min(cfg["max_retries"] + 1, max(1, int(math.floor(cfg["cmd_timeout"] / stk["cycle_s"] + 1e-9)))),
                "cycles_total": sum(r["cycles"] for r in results)} if (dc and stk is not None) else {}),
            **({"clutch": {k: mot[k] for k in ("clutch_part", "clutch_joint", "clutch_slip_Ncm", "clutch_Ncm", "clutch_source")
                           if k in mot}} if mot.get("clutch_part") else {}),
            **({"clutch_override_Ncm_nonstandard": mot["clutch_Ncm"]} if (META.get("clutch_Ncm") is not None) else {}),
            "sim_seconds": round(self.d.time, 3), "wall_seconds": round(time.time() - t0, 2),
            "n_unrecovered_jam_by_timeout": sum(1 for r in results if r["jam_by_timeout"]),
            "per_command": [dict({k: r[k] for k in ("cmd", "outcome", "reply", "balls", "duration", "stalls", "lost", "t_first",
                                                    "jam_by_timeout")},
                                 **({"attempts": r["attempts"], "motor_deg": r["motor_deg"]} if dc else {}),
                                 **({"cycles": r["cycles"]} if "cycles" in r else {}))
                            for r in results],
            "failures": self.failures + [v[1] for v in self.snaps.values() if v[1] is not None],
        }
        return met
