#!/usr/bin/env python3
"""Build a MuJoCo scene from model/first-fight.mpd (R3 harness).

(PyBullet has no wheel for this Python 3.13 and its source build failed, so
the engine is MuJoCo 4.2.0 from PyPI.)

APPROXIMATIONS (stated, not hidden):
* Every LEGO part is its exact LDraw bounding box with the 4-LDU stud layer removed
  (studs, tubes, hollow undersides, rounded edges are not modelled).  Frame parts are
  static boxes; the rotor submodel is ONE rigid body made of its parts' boxes on a
  hinge about the axle.  Axle, bushes and Technic holes are not modelled (the hinge
  stands in for them; axle play and the rotor's 5-LDU axial play are not modelled).
* Ratchet and worm are joint stops: during a cycle the hinge may not go back past its
  start angle (anti-back ratchet); at rest it is locked at its angle (self-locking worm).
* Gumballs are rigid spheres (no out-of-round, no stickiness).  Density 1200 kg/m^3 (R0).
* Friction: each geom gets mu = 0.40 * U[0.7, 1.3]; MuJoCo uses the larger of the two
  geoms' values at a contact.  The 0.40 nominal is R0.
* Contact stiffness: solref (0.002 s, 1), timestep 0.5 ms.
* Crank drive: the rotor is driven by a velocity servo at 90 deg/s with a torque cap
  T_JAM.  The worm, ratchet and pawl are not in this scene as parts (see joint stops).  A cycle that cannot finish
  its 90 degrees under the cap within 3 s is a JAM.
* Part position jitter: each part's centre moves by U[-0.1, 0.1] mm per axis.
Units: SI metres. LDraw (x, y, z) LDU -> MuJoCo (x, z, -y) * 0.0004 m (right-handed, +Z up).
"""
import os, sys, math
import numpy as np
import mujoco

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import mpd  # noqa: E402

LDU = 0.0004
T_JAM = 0.05          # N m at the rotor, ~2 N at the arm tip.  R0: a force that would pop a LEGO arm or crush a ball
T_HOLD = 10.0
OMEGA = math.pi / 2
MU0 = 0.40
AXLE_Z = 15           # LDraw z of the rotor centre
TIMESTEP = float(os.environ.get("FORGE_DT", "0.0005"))     # s
SOLREF = float(os.environ.get("FORGE_SOLREF", "0.001"))    # contact time constant, s (>= 2 timesteps)

def to_mj(v):
    x, y, z = v
    return np.array([x, z, -y]) * LDU

def box_mj(b0, b1):
    c = to_mj((b0 + b1) / 2)
    ext = np.abs(np.array([b1[0] - b0[0], b1[2] - b0[2], b1[1] - b0[1]])) * LDU / 2
    return c, ext

def f3(v):
    return " ".join("%.7f" % x for x in v)

class Scene:
    def __init__(self, mpd_path, rng, balls, extra_rotor=(), boxes=None, rest_deg=0.0, slopes=()):
        """balls: list of (diameter_mm, (x, y, z) LDU).
        boxes: optional list of (id, b0, b1, is_rotor) in LDraw world LDU, used INSTEAD of the .mpd
        (exploration geometry only, never a claim about the model)."""
        self.rng = rng
        if boxes is None:
            items = []
            for p in mpd.flatten(mpd_path):
                if p["part"] in ("3707.dat", "3713.dat") or p["part"].startswith("ball"):
                    continue
                b0, b1 = mpd.world_box(p, body_only=True)
                items.append((p["id"], b0, b1, "rotor.ldr" in p["via"]))
        else:
            items = [(i, np.array(b0, float), np.array(b1, float), r) for i, b0, b1, r in boxes]
        geoms_static, geoms_rotor = [], []
        axle = to_mj((0, 0, AXLE_Z))
        for pid, b0, b1, is_rot in items:
            jit = rng.uniform(-0.25, 0.25, 3)            # +/- 0.1 mm
            c, ext = box_mj(b0 + jit, b1 + jit)
            mu = MU0 * rng.uniform(0.7, 1.3)
            if is_rot:
                geoms_rotor.append('<geom name="%s" type="box" pos="%s" size="%s" friction="%.4f 0.005 0.0001" density="300"/>'
                                   % (pid, f3(c - axle), f3(ext), mu))
            else:
                geoms_static.append('<geom name="%s" type="box" pos="%s" size="%s" friction="%.4f 0.005 0.0001"/>'
                                    % (pid, f3(c), f3(ext), mu))
        for k, (name, A, B, z0, z1, t) in enumerate(slopes):
            # static sloped face: segment A->B in the (x, Y-up) plane, solid on the right of A->B, thickness t (LDU)
            A = np.array(A, float); B = np.array(B, float)
            dvec = B - A; Ls = np.linalg.norm(dvec); u = dvec / Ls; nin = np.array([u[1], -u[0]])
            cxy = (A + B) / 2 + nin * t / 2
            c = np.array([cxy[0], (z0 + z1) / 2, cxy[1]]) * LDU
            ang = math.atan2(dvec[1], dvec[0])
            half = np.array([Ls / 2, (z1 - z0) / 2, t / 2]) * LDU
            q = [math.cos(-ang / 2), 0, math.sin(-ang / 2), 0]
            geoms_static.append('<geom name="%s" type="box" pos="%s" size="%s" quat="%s" friction="%.4f 0.005 0.0001"/>'
                                % (name, f3(c), f3(half), f3(q), MU0 * rng.uniform(0.7, 1.3)))
        for k, (b0, b1) in enumerate(extra_rotor):       # probe boxes (LDraw world coords), NOT parts
            c, ext = box_mj(np.array(b0, float), np.array(b1, float))
            geoms_rotor.append('<geom name="PROBE%d" type="box" pos="%s" size="%s" friction="%.4f 0.005 0.0001" density="300"/>'
                               % (k, f3(c - axle), f3(ext), MU0 * rng.uniform(0.7, 1.3)))
        bxml = []
        for i, (d, pos) in enumerate(balls):
            mu = MU0 * rng.uniform(0.7, 1.3)
            bxml.append('<body name="ball%d" pos="%s"><freejoint/><geom name="BALL%d" type="sphere" size="%.6f" '
                        'density="1200" friction="%.4f 0.005 0.0001"/></body>' % (i, f3(to_mj(pos)), i, d / 2000.0, mu))
        xml = """<mujoco model="first-fight">
 <option timestep="%g" gravity="0 0 -9.81" solver="Newton" iterations="50" cone="elliptic" integrator="implicitfast"/>
 <default><geom solref="%g 1" solimp="0.95 0.99 0.0005" condim="4"/></default>
 <worldbody>
  %s
  <body name="rotor" pos="%s" quat="%s"><joint name="hinge" type="hinge" axis="0 1 0" damping="0.002" armature="0.0005" limited="true" range="-0.001 0.001"/>
   %s
  </body>
  %s
 </worldbody>
 <actuator><velocity name="crank" joint="hinge" kv="1" forcelimited="true" forcerange="-%g %g"/></actuator>
</mujoco>""" % (TIMESTEP, SOLREF, "\n  ".join(geoms_static), f3(axle), f3([math.cos(math.radians(-rest_deg) / 2), 0, math.sin(math.radians(-rest_deg) / 2), 0]), "\n   ".join(geoms_rotor), "\n  ".join(bxml), T_HOLD, T_HOLD)
        self.xml = xml
        self.rest_rad = math.radians(rest_deg)   # rotor drawn/reported angle = hinge angle - rest_rad
        self.m = mujoco.MjModel.from_xml_string(xml)
        self.d = mujoco.MjData(self.m)
        self.jid = mujoco.mj_name2id(self.m, mujoco.mjtObj.mjOBJ_JOINT, "hinge")
        self.ball_bodies = [mujoco.mj_name2id(self.m, mujoco.mjtObj.mjOBJ_BODY, "ball%d" % i) for i in range(len(balls))]

    def drive(self, target, cap):
        """Crank drive: velocity servo (target rad/s) under a torque cap; the worm's no-back is a joint stop."""
        self.m.actuator_forcerange[0] = (-cap, cap)
        self.d.ctrl[0] = target

    def lock(self, lo, hi):
        """Joint stops: the anti-back ratchet (lo) and, at rest, the self-locking worm (hi)."""
        self.m.jnt_range[self.jid] = (lo, hi)

    def ball_speed_max(self):
        # balls still in the model only (a dispensed ball falls off the base plate and keeps falling)
        v = [float(np.linalg.norm(self.d.cvel[b][3:])) for i, b in enumerate(self.ball_bodies) if self.ball_ldu(i)[1] < 150]
        return max(v) if v else 0.0

    def step(self, n=1):
        mujoco.mj_step(self.m, self.d, nstep=n)

    def angle(self):
        return float(self.d.qpos[self.m.jnt_qposadr[self.jid]])

    def ball_ldu(self, i):
        p = self.d.xpos[self.ball_bodies[i]]
        return np.array([p[0], -p[2], p[1]]) / LDU

    def loads(self):
        out, f6 = [], np.zeros(6)
        for k in range(self.d.ncon):
            c = self.d.contact[k]
            mujoco.mj_contactForce(self.m, self.d, k, f6)
            n1 = mujoco.mj_id2name(self.m, mujoco.mjtObj.mjOBJ_GEOM, c.geom1)
            n2 = mujoco.mj_id2name(self.m, mujoco.mjtObj.mjOBJ_GEOM, c.geom2)
            out.append((float(f6[0]), n1, n2))
        out.sort(reverse=True)
        return out
