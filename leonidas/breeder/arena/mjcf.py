"""machine dict (loader.py) + episode randomisation -> MJCF string the harness controls.

Collision: one mesh geom per convex piece, vertices inlined (so per-seed part jitter is baked in).
Machine geoms: contype=1 conaffinity=0 -> they touch balls and the floor never touches them; machine
links never collide with each other (gear trains are kinematic: URDF mimic -> MJCF joint equality).
Balls: contype=1 conaffinity=1. Parked balls (dispensed/lost) are switched to contype=conaffinity=2
and teleported onto a far shelf that only they touch.
"""
import numpy as np
from scipy.spatial.transform import Rotation

PARK_ORIGIN = np.array([3.0, 0.0, 0.0])


def _q(T):
    q = Rotation.from_matrix(np.array(T)[:3, :3]).as_quat()  # x y z w
    return f"{q[3]:.9g} {q[0]:.9g} {q[1]:.9g} {q[2]:.9g}"


def _v(a):
    return " ".join(f"{x:.9g}" for x in np.ravel(a))


def build_xml(machine, balls, cfg, rng=None, part_jitter=0.0, friction=0.5, option_extra=""):
    """balls: list of (pos xyz metres, diameter metres). Returns (xml, info)."""
    rng = rng or np.random.default_rng(0)
    links, joints = machine["links"], machine["joints"]
    assets, info = [], {"jitter": {}}
    tau, w0 = cfg["motor"]["tau_stall"], cfg["motor"]["omega0"]
    # actuator force limit: the stall torque; or a slip clutch below it (META['clutch_Ncm'] -> sim2.motor_for)
    flim = cfg["motor"].get("force_limit", tau)
    jranges = (machine.get("META") or {}).get("joint_ranges_deg") or {}
    # Opt-in (META['joint_ranges_deg'], META['clutch_Ncm'] or a dc motor such as 21980): joint-range end stops get the
    # contact stiffness (cfg solref / solimp) instead of MuJoCo's soft default limit. Without it a follower's limit
    # on a light link loses to the joint equality and is overrun by ~10 deg (tests/test_motor_21980.py).
    M_ = machine.get("META") or {}
    stiff_lim = (bool(jranges) or M_.get("clutch_Ncm") is not None or cfg["motor"].get("kind") == "dc"
                 or bool(M_.get("clutch")))      # META['clutch'] (76019 per-seed slip, 2026-12-21)
    lim_attr = ""
    if stiff_lim:
        lim_attr = (f' solreflimit="{cfg["solref"][0]} {cfg["solref"][1]}"'
                    f' solimplimit="{_v(cfg.get("solimp", [0.99, 0.999, 0.001, 0.5, 2]))}"')
    fr = f"{friction:.4g} 0.002 0.00002"

    def body_xml(lname, indent):
        L = links[lname]
        pad = " " * indent
        out = []
        if lname == machine["root"]:
            out.append(f'{pad}<body name="{lname}" pos="0 0 0">')
        else:
            j = joints[L["joint"]]
            T = np.array(j["T"])
            out.append(f'{pad}<body name="{lname}" pos="{_v(T[:3, 3])}" quat="{_q(T)}">')
            if j["type"] in ("continuous", "revolute"):
                rng_attr = ""
                if j["type"] == "revolute" and j["limit"]:
                    rng_attr = f' limited="true" range="{j["limit"][0]:.6g} {j["limit"][1]:.6g}"'
                if j["name"] in jranges:   # META['joint_ranges_deg'] (2026-12-21): end stops on drive / followers
                    lo, hi = (np.radians(float(x)) for x in jranges[j["name"]])
                    rng_attr = f' limited="true" range="{lo:.6g} {hi:.6g}"'
                if rng_attr:
                    rng_attr += lim_attr
                arm = cfg["motor"]["armature"] if j["name"] == "drive" else 1e-7
                damp = cfg["motor"]["damping"] if j["name"] == "drive" else 1e-5
                fl = cfg["motor"].get("friction", 0.0) if j["name"] == "drive" else 0.0
                out.append(f'{pad}  <joint name="{j["name"]}" type="hinge" axis="{_v(j["axis"])}"'
                           f' armature="{arm:.4g}" damping="{damp:.3g}" frictionloss="{fl:.4g}"{rng_attr}/>')
            elif j["type"] == "prismatic":
                lim = j["limit"] or [0, 0]
                out.append(f'{pad}  <joint name="{j["name"]}" type="slide" axis="{_v(j["axis"])}" damping="1e-3"'
                           f' limited="true" range="{lim[0]:.6g} {lim[1]:.6g}"/>')
            elif j["type"] == "fixed":
                pass
            else:
                out.append(f'{pad}  <freejoint name="{j["name"]}"/>')
            I = np.array(L["inertia"]) + np.eye(3) * 1e-9
            m = max(L["mass_kg"], 1e-5)
            out.append(f'{pad}  <inertial pos="{_v(L["com"])}" mass="{m:.6g}" '
                       f'fullinertia="{I[0,0]:.6g} {I[1,1]:.6g} {I[2,2]:.6g} {I[0,1]:.6g} {I[0,2]:.6g} {I[1,2]:.6g}"/>')
        for p in L["parts"]:
            jit = rng.uniform(-part_jitter, part_jitter, 3) if part_jitter > 0 else np.zeros(3)
            info["jitter"][p["name"]] = (jit * 1000).round(4).tolist()
            for k, piece in enumerate(p["pieces"]):
                mname = f"c{len(assets)}"
                assets.append(f'<mesh name="{mname}" vertex="{_v(np.array(piece) + jit)}"/>')
                out.append(f'{pad}  <geom name="c|{p["name"]}|{k}" class="mcol" mesh="{mname}" friction="{fr}"/>')
            vname = f"v{len(assets)}"
            assets.append(f'<mesh name="{vname}" file="{p["file"]}"/>')
            rgba = p["rgba"]
            out.append(f'{pad}  <geom name="v|{p["name"]}" class="mvis" mesh="{vname}" rgba="{_v(rgba)}"/>')
        for cname, C in links.items():
            if C.get("parent") == lname:
                out.extend(body_xml(cname, indent + 2))
        out.append(f"{pad}</body>")
        return out

    bodies = body_xml(machine["root"], 4)
    eq = []
    for j in joints.values():
        if j["mimic"]:
            mj = j["mimic"]
            eq.append(f'<joint joint1="{j["name"]}" joint2="{mj["joint"]}" polycoef="{mj["offset"]:.6g} {mj["multiplier"]:.9g} 0 0 0" solref="0.002 1"'
                      + (f' solimp="{_v(cfg.get("solimp", [0.99, 0.999, 0.001, 0.5, 2]))}"' if stiff_lim else "") + '/>')
    ball_xml = []
    rho = cfg["ball_density"]
    for i, (pos, d) in enumerate(balls):
        r = d / 2
        mass = rho * 4.0 / 3.0 * np.pi * r ** 3
        hue = (i * 0.137) % 1.0
        import colorsys
        col = colorsys.hsv_to_rgb(hue, 0.75, 0.95)
        ball_xml.append(f'    <body name="ball{i}" pos="{_v(pos)}"><freejoint name="bj{i}"/>'
                        f'<geom name="ball{i}" class="ball" size="{r:.6g}" mass="{mass:.6g}" friction="{fr}" rgba="{col[0]:.3f} {col[1]:.3f} {col[2]:.3f} 1"/></body>')
    ob = machine["markers"]["outlet"]
    oc = (np.array(ob[0]) + np.array(ob[1])) / 2
    oh = (np.array(ob[1]) - np.array(ob[0])) / 2
    lo, hi = np.array(machine["aabb"][0]), np.array(machine["aabb"][1])
    ctr = (lo + hi) / 2
    ext = float(np.max(hi - lo))
    ts = cfg["timestep"]
    sr = cfg["solref"]
    xml = f"""<mujoco model="arena">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{ts}" integrator="implicitfast" gravity="0 0 -9.81" cone="pyramidal" impratio="1" {option_extra}/>
  <size memory="256M"/>
  <visual>
    <global offwidth="960" offheight="720" azimuth="120" elevation="-28"/>
    <quality shadowsize="2048"/>
    <headlight ambient="0.35 0.35 0.35" diffuse="0.55 0.55 0.55"/>
    <map znear="0.01"/>
  </visual>
  <statistic center="{_v(ctr)}" extent="{ext * 1.2:.4g}"/>
  <default>
    <geom solref="{sr[0]} {sr[1]}" solimp="{_v(cfg.get('solimp', [0.99, 0.999, 0.001, 0.5, 2]))}"/>
    <default class="mcol"><geom type="mesh" contype="1" conaffinity="0" group="3" rgba="0.2 0.6 1 0.3" density="0"/></default>
    <default class="mvis"><geom type="mesh" contype="0" conaffinity="0" group="1" density="0"/></default>
    <default class="ball"><geom type="sphere" contype="1" conaffinity="1" condim="3" group="0"/></default>
  </default>
  <asset>
    <texture name="grid" type="2d" builtin="checker" width="256" height="256" rgb1="0.82 0.84 0.86" rgb2="0.74 0.76 0.78"/>
    <material name="floor" texture="grid" texrepeat="8 8"/>
    {chr(10).join('    ' + a for a in assets)}
  </asset>
  <worldbody>
    <light pos="{ctr[0] + 0.3:.3f} {ctr[1] - 0.3:.3f} {hi[2] + 0.6:.3f}" dir="-0.4 0.4 -1" diffuse="0.6 0.6 0.6" castshadow="true"/>
    <geom name="floor" type="plane" size="1 1 0.01" material="floor" contype="1" conaffinity="0" friction="{fr}"/>
    <geom name="shelf" type="box" pos="{_v(PARK_ORIGIN + [0.5, 0, -0.01])}" size="0.6 0.6 0.01" contype="2" conaffinity="2" group="4"/>
    <site name="hopper" type="box" pos="{_v((np.array(machine['markers']['hopper'][0]) + np.array(machine['markers']['hopper'][1])) / 2)}" size="{_v((np.array(machine['markers']['hopper'][1]) - np.array(machine['markers']['hopper'][0])) / 2)}" rgba="1 1 0 0.1" group="5"/>
    <site name="outlet" type="box" pos="{_v(oc)}" size="{_v(oh)}" rgba="0.1 0.9 0.2 0.18" group="0"/>
{chr(10).join(bodies)}
{chr(10).join(ball_xml)}
  </worldbody>
  <equality>
    {chr(10).join('    ' + e for e in eq)}
  </equality>
  <actuator>
    <general name="motor" joint="drive" ctrlrange="-1 1" gaintype="fixed" biastype="affine" forcerange="{-flim:.6g} {flim:.6g}" gainprm="{tau:.6g}" biasprm="0 0 {-tau / w0:.6g}"/>
  </actuator>
</mujoco>
"""
    return xml, info
