"""Post-process a sand3d URDF for MuJoCo: add <inertial> (mesh mass properties at an ASSUMED
ABS density) and <collision> (the visual meshes; MuJoCo collides them as convex hulls), then
load it, add a velocity actuator on the motor joint and run it.
usage: add_physics.py in.urdf out.urdf [--no-gear-contact]"""
import sys, os, math, xml.etree.ElementTree as ET
import numpy as np, trimesh, mujoco
RHO = 1050.0   # kg/m3, ABS density ASSUMED (not measured here)
src, dst = sys.argv[1], sys.argv[2]
base = os.path.dirname(os.path.abspath(src))
tree = ET.parse(src); robot = tree.getroot()
meshdir = None
for link in robot.iter("link"):
    vis = link.findall("visual")
    if not vis: continue
    ms = []
    for v in vis:
        fn = v.find("geometry/mesh").get("filename"); meshdir = os.path.dirname(fn)
        ms.append(trimesh.load(os.path.join(base, fn), force="mesh"))
        col = ET.SubElement(link, "collision", name=v.get("name") + "_col")
        ET.SubElement(col, "origin", xyz="0 0 0", rpy="0 0 0")
        ET.SubElement(ET.SubElement(col, "geometry"), "mesh", filename=fn)
    m = trimesh.util.concatenate(ms); m.density = RHO
    mp = m.mass_properties
    I = mp["inertia"]          # about the centre of mass, link axes
    inert = ET.Element("inertial")
    ET.SubElement(inert, "origin", xyz=" ".join(f"{c:.9g}" for c in mp["center_mass"]), rpy="0 0 0")
    ET.SubElement(inert, "mass", value=f"{mp['mass']:.9g}")
    ET.SubElement(inert, "inertia", ixx=f"{I[0,0]:.6e}", ixy=f"{I[0,1]:.6e}", ixz=f"{I[0,2]:.6e}",
                  iyy=f"{I[1,1]:.6e}", iyz=f"{I[1,2]:.6e}", izz=f"{I[2,2]:.6e}")
    link.insert(0, inert)
    print(f"{link.get('name')}: mass {mp['mass']*1000:.3f} g, com {np.round(mp['center_mass']*1000,3)} mm")
mj = ET.SubElement(robot, "mujoco"); ET.SubElement(mj, "compiler", discardvisual="false", balanceinertia="true")
for j in robot.iter("joint"):
    ET.SubElement(j, "dynamics", damping=next((x.split("=")[1] for x in sys.argv if x.startswith("--damp=")), "1e-4"), friction="0")
ET.indent(robot, "  "); tree.write(dst, xml_declaration=True)

spec = mujoco.MjSpec.from_file(dst)
m0 = spec.compile()
print("compiled: nbody", m0.nbody, "njnt", m0.njnt, "ngeom", m0.ngeom, "neq (mimic->equality)", m0.neq)
for i in range(m0.neq): print("  eq", i, mujoco.mjtEq(m0.eq_type[i]).name, "obj", m0.eq_obj1id[i], m0.eq_obj2id[i], "data", np.round(m0.eq_data[i][:5], 4))
if "--no-gear-contact" in sys.argv:
    for g in spec.geoms:
        if "gear" in g.name and "_col" in g.name: g.contype = 0; g.conaffinity = 0
a = spec.add_actuator(); a.name = "motor_vel"; a.target = "motor"; a.trntype = mujoco.mjtTrn.mjTRN_JOINT
kv = float(next((x.split("=")[1] for x in sys.argv if x.startswith("--kv=")), "0.01"))
if "--implicit" in sys.argv: spec.option.integrator = mujoco.mjtIntegrator.mjINT_IMPLICITFAST
if "--exclude-beam" in sys.argv:
    for b in ("3647_gear_8t_on_axle", "3648b_gear_24t_on_axle"):
        e = spec.add_exclude(); e.bodyname1 = "world"; e.bodyname2 = b
a.set_to_velocity(kv=kv)
m = spec.compile(); d = mujoco.MjData(m)
d.ctrl[0] = 2 * math.pi        # 1 rev/s commanded
jm, j24 = m.joint("motor").qposadr[0], m.joint("mesh_24").qposadr[0]
for step in range(int(2.0 / m.opt.timestep)):
    mujoco.mj_step(m, d)
print(f"t={d.time:.2f}s motor={math.degrees(d.qpos[jm]):.1f} deg  mesh_24={math.degrees(d.qpos[j24]):.1f} deg  ratio={d.qpos[j24]/d.qpos[jm] if d.qpos[jm] else float('nan'):.4f}  ncon={d.ncon}")
