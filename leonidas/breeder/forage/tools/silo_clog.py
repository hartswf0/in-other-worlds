"""Gumball silo clog ensemble in MuJoCo (forager prototype, granular track).

Flat-bottom (or conical) silo with a 16-gon orifice of inscribed diameter D,
N spheres of diameter d. Fill with gate closed, open gate, count exits.
A run is CLOGGED if no sphere exits for `clog_window` s while spheres remain.
Optional vertical vibration of the whole silo (mocap body) after a clog.

All material numbers here are ASSUMED (see report); geometry ratios are the point.
"""
import sys, json, math
import numpy as np
import mujoco

def build_xml(D_over_d, d=0.016, n=120, wall=5.0, cone_deg=None, mu=0.5):
    r = d / 2
    W = wall * d             # silo inner width (square)
    R = D_over_d * d / 2     # orifice inscribed radius
    th = 0.004               # plate half thickness
    geoms = []
    # orifice plate: 16 boxes tangent to circle radius R
    k = 16
    for i in range(k):
        a = 2 * math.pi * i / k
        hw = W            # radial half extent (overhangs walls, fine)
        ht = R * math.tan(math.pi / k) + 0.002 + W  # tangential half length
        cx, cy = (R + hw) * math.cos(a), (R + hw) * math.sin(a)
        geoms.append(f'<geom type="box" size="{hw} {ht} {th}" pos="{cx} {cy} {-th}" euler="0 0 {math.degrees(a)}" rgba=".6 .6 .6 .3"/>')
    H = 0.6
    if cone_deg is not None:
        # conical-ish hopper: 16 tilted panels, half-angle cone_deg from vertical
        hh = 2.2 * W
        t = math.radians(cone_deg)
        for i in range(k):
            a = 2 * math.pi * i / k
            # panel inner edge starts at orifice radius R at z=0
            L = hh / math.cos(t)
            cxr = R + math.sin(t) * L / 2 + th
            cz = math.cos(t) * L / 2
            pw = (R + math.sin(t) * L) * math.tan(math.pi / k) * 1.15
            geoms.append(f'<body pos="{cxr*math.cos(a)} {cxr*math.sin(a)} {cz}" euler="0 0 {math.degrees(a)}"><geom type="box" size="{th} {pw} {L/2}" euler="0 {-cone_deg} 0" rgba=".5 .5 .8 .3"/></body>')
        base = math.cos(t) * hh
        Wtop = R + math.sin(t) * hh + 0.01
    else:
        base = 0.0
        Wtop = W / 2
    # vertical walls (square) above base
    for (x, y, sx, sy) in [(Wtop + th, 0, th, Wtop + 2*th), (-Wtop - th, 0, th, Wtop + 2*th),
                           (0, Wtop + th, Wtop + 2*th, th), (0, -Wtop - th, Wtop + 2*th, th)]:
        geoms.append(f'<geom type="box" size="{sx} {sy} {H/2}" pos="{x} {y} {base + H/2}" rgba=".6 .6 .6 .1"/>')
    silo = "\n".join(geoms)
    gate = f'<geom name="gate" type="box" size="{R+0.01} {R+0.01} {th}" pos="0 0 {-3*th}" rgba="1 0 0 .5"/>'
    balls = []
    rng_unused = None
    for j in range(n):
        balls.append(f'<body name="b{j}" pos="0 0 {1+j}"><freejoint/><geom type="sphere" size="{r}" mass="{1100*4/3*math.pi*r**3:.6g}"/></body>')
    xml = f"""<mujoco>
<option timestep="0.0005" gravity="0 0 -9.81" integrator="implicitfast"/>
<default><geom friction="{mu} 0.005 0.0001" solref="0.004 1" solimp="0.95 0.99 0.001" condim="3"/></default>
<worldbody>
<body name="silo" mocap="true" pos="0 0 0">
{silo}
{gate}
</body>
<geom type="plane" size="1 1 .01" pos="0 0 -0.5" />
{''.join(balls)}
</worldbody></mujoco>"""
    return xml, Wtop, base, r

def run(D_over_d, seed, n=120, cone_deg=None, eps=0.0, settle=1.0, tmax=6.0,
        clog_window=1.0, vib_gamma=0.0, vib_hz=30.0, vib_time=3.0, mu=0.5):
    xml, Wtop, base, r = build_xml(D_over_d, n=n, cone_deg=cone_deg, mu=mu)
    m = mujoco.MjModel.from_xml_string(xml)
    dd = mujoco.MjData(m)
    rng = np.random.default_rng(seed)
    # place balls on jittered lattice
    pitch = 2 * r * 1.15
    nx = max(1, int((2 * Wtop - 2 * r) // pitch))
    pos = []
    z = base + 3 * r
    while len(pos) < n:
        for ix in range(nx):
            for iy in range(nx):
                if len(pos) < n:
                    x = -Wtop + r + 0.001 + ix * pitch + rng.uniform(-0.05, 0.05) * r
                    y = -Wtop + r + 0.001 + iy * pitch + rng.uniform(-0.05, 0.05) * r
                    pos.append((x, y, z))
        z += pitch
    pos = np.array(pos)
    pos[0, 0] += eps   # the "single cell flip": nudge one sphere by eps metres
    for j in range(n):
        adr = m.jnt_qposadr[j]
        dd.qpos[adr:adr+3] = pos[j]
        dd.qpos[adr+3:adr+7] = [1, 0, 0, 0]
    gid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "gate")
    nsteps = int(tmax / m.opt.timestep)
    exited = np.zeros(n, bool)
    exit_times = []
    last_exit = settle
    clog_t = None
    vib_start = None
    drained_residue = None
    unclog_t = None
    g = 9.81
    A = vib_gamma * g / (2 * math.pi * vib_hz) ** 2 if vib_gamma > 0 else 0.0
    for s in range(nsteps):
        t = s * m.opt.timestep
        if abs(t - settle) < m.opt.timestep / 2:
            m.geom_contype[gid] = 0
            m.geom_conaffinity[gid] = 0
        if vib_start is not None:
            dd.mocap_pos[0][2] = A * math.sin(2 * math.pi * vib_hz * (t - vib_start))
        mujoco.mj_step(m, dd)
        if s % 20 == 0:
            zs = dd.qpos[[m.jnt_qposadr[j] + 2 for j in range(n)]]
            newly = (~exited) & (zs < -0.02)
            if newly.any():
                exited |= newly
                for _ in range(int(newly.sum())):
                    exit_times.append(round(t, 4))
                last_exit = t
                if vib_start is not None and unclog_t is None:
                    unclog_t = t - vib_start
            if t > settle and exited.all():
                break
            if t > settle + clog_window and t - last_exit > clog_window and not exited.all():
                if clog_t is None:
                    # arch test: any remaining sphere centred over the hole, low down?
                    xyz = np.array([dd.qpos[m.jnt_qposadr[j]:m.jnt_qposadr[j]+3] for j in range(n)])
                    rem = xyz[~exited]
                    over = (np.hypot(rem[:,0], rem[:,1]) < (D_over_d*2*r)/2 + r) & (rem[:,2] < base + 6*r)
                    if not over.any():
                        drained_residue = int((~exited).sum())
                        break
                    clog_t = last_exit
                    if vib_gamma > 0:
                        vib_start = t
                        last_exit = t  # restart window
                        continue
                    break
                elif vib_start is not None and unclog_t is not None:
                    # re-clogged after unclog under vibration: stop
                    break
            if vib_start is not None and t - vib_start > vib_time and unclog_t is None:
                break
    first_clog_count = sum(1 for et in exit_times if clog_t is None or et <= clog_t)
    return dict(D_over_d=D_over_d, seed=seed, eps=eps, cone=cone_deg, mu=mu,
                clogged=clog_t is not None, avalanche=first_clog_count,
                exited_total=int(exited.sum()), n=n, vib_gamma=vib_gamma,
                unclog_s=unclog_t, residue=drained_residue, exit_times=exit_times)

if __name__ == "__main__":
    args = json.loads(sys.argv[1])
    print(json.dumps(run(**args)))
