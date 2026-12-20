"""Does a convex decomposition keep the Technic holes open? CoACD on the exported 3701 mesh."""
import sys, time, numpy as np, trimesh, coacd
coacd.set_log_level("error")
m = trimesh.load("beam_axle_gear_meshes/3701_technic_brick_1x4.obj", force="mesh")
for thr in (0.05, 0.02):
    t = time.time()
    parts = coacd.run_coacd(coacd.Mesh(m.vertices, m.faces), threshold=thr)
    hulls = [trimesh.Trimesh(v, f).convex_hull for v, f in parts]
    centres = np.array([[x, 0, 0.0056] for x in (-0.008, 0, 0.008)])   # hole axes, mid-depth
    def inside(h, c):   # convex hull: inside iff behind every face plane
        return bool(np.all(np.einsum("ij,ij->i", h.face_normals, c - h.triangles[:, 0]) <= 0))
    blocked = [any(inside(h, c) for h in hulls) for c in centres]
    print(f"threshold {thr}: {len(hulls)} convex parts in {time.time()-t:.1f}s; hole centres blocked: {blocked}; "
          f"sum hull vol {sum(h.volume for h in hulls)*1e9:.0f} mm3 vs mesh {m.volume*1e9:.0f}")
