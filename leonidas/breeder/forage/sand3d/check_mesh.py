"""Checks on the exported beam_axle_gear: gear interference over a motor sweep (Monte Carlo
on the exported OBJ meshes), axle/hole clearance, mesh watertightness."""
import numpy as np, trimesh, math, xml.etree.ElementTree as ET, sys
D = sys.argv[1] if len(sys.argv) > 1 else "."
M = lambda n: trimesh.load(f"{D}/beam_axle_gear_meshes/{n}.obj", force="mesh")
def joint_T(xyz, rpy):
    T = trimesh.transformations.euler_matrix(*rpy, axes="sxyz"); T[:3, 3] = xyz; return T
r = ET.parse(f"{D}/beam_axle_gear.urdf").getroot()
J = {j.get("name"): j for j in r.iter("joint")}
def T_of(name, angle):
    o = J[name].find("origin"); xyz = [float(v) for v in o.get("xyz").split()]; rpy = [float(v) for v in o.get("rpy").split()]
    return joint_T(xyz, rpy) @ trimesh.transformations.rotation_matrix(angle, [0, 0, 1])
for n in ["3701_technic_brick_1x4", "3647_gear_8t", "3648b_gear_24t", "3705_axle_4"]:
    m = M(n); print(n, "watertight", m.is_watertight, "faces", len(m.faces), "vol_mm3 %.1f" % (m.volume * 1e9), "hull_vol_mm3 %.1f" % (m.convex_hull.volume * 1e9))
g8, g24 = M("3647_gear_8t"), M("3648b_gear_24t")
rng = np.random.default_rng(0)
def contains(m, P, chunk=4000):
    """Generalized winding number (van Oosterom-Strackee), no rtree needed."""
    T = m.triangles; out = []
    for i in range(0, len(P), chunk):
        a = T[None, :, 0, :] - P[i:i+chunk, None, :]; b = T[None, :, 1, :] - P[i:i+chunk, None, :]; c = T[None, :, 2, :] - P[i:i+chunk, None, :]
        la, lb, lc = (np.linalg.norm(x, axis=2) for x in (a, b, c))
        num = np.einsum("pij,pij->pi", a, np.cross(b, c))
        den = la*lb*lc + np.einsum("pij,pij->pi", a, b)*lc + np.einsum("pij,pij->pi", b, c)*la + np.einsum("pij,pij->pi", c, a)*lb
        out.append(np.arctan2(num, den).sum(1) / (2*np.pi) > 0.5)
    return np.concatenate(out)
worst = 0
for deg in range(0, 46, 3):
    a = math.radians(deg)
    A = g8.copy().apply_transform(T_of("motor", a)); B = g24.copy().apply_transform(T_of("mesh_24", -a / 3))
    lo = np.maximum(A.bounds[0], B.bounds[0]); hi = np.minimum(A.bounds[1], B.bounds[1])
    if np.any(hi <= lo): print(deg, "no bbox overlap"); continue
    P = rng.uniform(lo, hi, size=(20000, 3)); inside = contains(A, P) & contains(B, P)
    v = inside.mean() * np.prod(hi - lo) * 1e9; worst = max(worst, v)
    print(f"motor {deg:3d} deg: 8t/24t overlap ~{v:.3f} mm3")
print("worst overlap mm3 ~%.3f" % worst)
# phase check: what if the 24t had no half-tooth phase
