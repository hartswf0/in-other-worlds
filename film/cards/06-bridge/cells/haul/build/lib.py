"""lib.py: handmade deformation tools for cell haul (card 06).
ARAP (B9): triangle mesh, per-triangle local rotation estimates, global least-squares solve, soft handle constraints,
feature-protect weights. This is the local/global ARAP iteration on triangles, not Igarashi's 2005 two-step closed form.
MLS (B35): affine / similarity / rigid moving least squares on control points (Schaefer et al. 2006), forward map on vertices.
meshwarp: render a textured deformed mesh by a per-triangle inverse map and one Lanczos cv2.remap (premultiplied RGBA)."""
import numpy as np, cv2

def grid_mesh(alpha, step, thr=1, box=None):
    """cells of a step x step grid that contain any matte; returns V (n,2 float, source px), T (m,3 int, ccw in image coords y down => positive signed area as computed by area())."""
    h, w = alpha.shape; ys, xs = np.where(alpha > thr)
    x0, x1, y0, y1 = (xs.min(), xs.max() + 1, ys.min(), ys.max() + 1) if box is None else box
    idx = {}; V = []; T = []
    def vid(x, y):
        if (x, y) not in idx: idx[(x, y)] = len(V); V.append((x, y))
        return idx[(x, y)]
    for gy in range(int(y0), int(y1), step):
        for gx in range(int(x0), int(x1), step):
            if alpha[gy:gy + step, gx:gx + step].max(initial=0) > thr:
                a, b, c, d = vid(gx, gy), vid(gx + step, gy), vid(gx + step, gy + step), vid(gx, gy + step)
                T += [(a, b, c), (a, c, d)]
    return np.array(V, float), np.array(T, int)

def area(P, T):
    a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
    return 0.5 * ((b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]))

class Arap:
    def __init__(self, V, T, wt, handles, lam=200.0):
        """V rest vertices, T triangles, wt per-triangle stiffness (protected features get a large weight), handles = vertex ids."""
        self.V, self.T, self.wt, self.h, self.lam = V, T, wt, np.array(handles), lam
        n = len(V); L = np.zeros((n, n)); self.E = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            i, j = T[:, a], T[:, b]; self.E.append((i, j, V[i] - V[j]))
            np.add.at(L, (i, i), wt); np.add.at(L, (j, j), wt); np.add.at(L, (i, j), -wt); np.add.at(L, (j, i), -wt)
        L[self.h, self.h] += lam; self.Linv = np.linalg.inv(L)
    def solve(self, targets, iters=14):
        n = len(self.V); P = self.V.copy(); th = np.zeros(len(self.T))
        for it in range(iters + 1):
            c, s = np.cos(th), np.sin(th); b = np.zeros((n, 2))
            for i, j, d in self.E:
                r = np.stack([c * d[:, 0] - s * d[:, 1], s * d[:, 0] + c * d[:, 1]], 1) * self.wt[:, None]
                np.add.at(b, i, r); np.add.at(b, j, -r)
            b[self.h] += self.lam * targets
            P = self.Linv @ b                                   # global step: energy minimisation with rotations fixed
            sx = np.zeros(len(self.T)); cx = np.zeros(len(self.T))
            for i, j, d in self.E:                              # local step: best rotation per triangle
                e = P[i] - P[j]; cx += d[:, 0] * e[:, 0] + d[:, 1] * e[:, 1]; sx += d[:, 0] * e[:, 1] - d[:, 1] * e[:, 0]
            th = np.arctan2(sx, cx)
        en = 0.0; c, s = np.cos(th), np.sin(th)
        for i, j, d in self.E:
            r = np.stack([c * d[:, 0] - s * d[:, 1], s * d[:, 0] + c * d[:, 1]], 1); en += float((self.wt * ((P[i] - P[j] - r) ** 2).sum(1)).sum())
        return P, en

def mls(v, p, q, kind='rigid', alpha=1.0):
    """moving least squares map of points v (m,2) given control points p -> q (k,2). kind in affine|similarity|rigid.
    Returns f(v) and the condition number of the weighted moment matrix (affine) per point."""
    v = np.asarray(v, float); d2 = ((v[:, None, :] - p[None, :, :]) ** 2).sum(2); w = 1.0 / np.maximum(d2, 1e-8) ** alpha
    ws = w.sum(1, keepdims=True); ps = (w @ p) / ws; qs = (w @ q) / ws
    ph = p[None] - ps[:, None]; qh = q[None] - qs[:, None]; x = v - ps
    if kind == 'affine':
        A = np.einsum('mk,mki,mkj->mij', w, ph, ph); B = np.einsum('mk,mki,mkj->mij', w, ph, qh)
        M = np.linalg.solve(A, B); out = np.einsum('mi,mij->mj', x, M) + qs; cond = np.linalg.cond(A)
        return out, cond
    pc = ph[..., 0] + 1j * ph[..., 1]; qc = qh[..., 0] + 1j * qh[..., 1]
    a = (w * np.conj(pc) * qc).sum(1); mu = (w * np.abs(pc) ** 2).sum(1)
    a = a / mu if kind == 'similarity' else a / np.maximum(np.abs(a), 1e-12)
    z = (x[:, 0] + 1j * x[:, 1]) * a
    return np.stack([z.real, z.imag], 1) + qs, None

def meshwarp(tex_pm, Vsrc, Vdst, T, size):
    """tex_pm: premultiplied float32 RGBA texture in source px. Vsrc/Vdst (n,2): source and destination (screen) vertices.
    size (W,H). Returns float32 premultiplied RGBA canvas. Inverse map per triangle, one Lanczos remap."""
    W, H = size; mx = np.full((H, W), -10.0, np.float32); my = np.full((H, W), -10.0, np.float32)
    for t in T:
        d = Vdst[t]; s = Vsrc[t]
        x0 = max(0, int(np.floor(d[:, 0].min()))); x1 = min(W, int(np.ceil(d[:, 0].max())) + 1)
        y0 = max(0, int(np.floor(d[:, 1].min()))); y1 = min(H, int(np.ceil(d[:, 1].max())) + 1)
        if x1 <= x0 or y1 <= y0: continue
        M = np.array([[d[1, 0] - d[0, 0], d[2, 0] - d[0, 0]], [d[1, 1] - d[0, 1], d[2, 1] - d[0, 1]]])
        det = M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]
        if abs(det) < 1e-9: continue
        Mi = np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]]) / det
        gx, gy = np.meshgrid(np.arange(x0, x1) - d[0, 0], np.arange(y0, y1) - d[0, 1])
        u = Mi[0, 0] * gx + Mi[0, 1] * gy; v = Mi[1, 0] * gx + Mi[1, 1] * gy; e = 1e-4
        m = (u >= -e) & (v >= -e) & (u + v <= 1 + e)
        sx = s[0, 0] + u * (s[1, 0] - s[0, 0]) + v * (s[2, 0] - s[0, 0]); sy = s[0, 1] + u * (s[1, 1] - s[0, 1]) + v * (s[2, 1] - s[0, 1])
        mx[y0:y1, x0:x1][m] = sx[m]; my[y0:y1, x0:x1][m] = sy[m]
    return cv2.remap(tex_pm, mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=0)

def bary_map(pt, Vsrc, Vdst, T):
    """where a source point lands under the mesh deformation."""
    for t in T:
        s = Vsrc[t]; M = np.array([[s[1, 0] - s[0, 0], s[2, 0] - s[0, 0]], [s[1, 1] - s[0, 1], s[2, 1] - s[0, 1]]])
        try: u, v = np.linalg.solve(M, np.array(pt) - s[0])
        except np.linalg.LinAlgError: continue
        if u >= -1e-6 and v >= -1e-6 and u + v <= 1 + 1e-6:
            d = Vdst[t]; return d[0] + u * (d[1] - d[0]) + v * (d[2] - d[0])
    return None

def over(canvas, pm):
    """premultiplied float RGBA 'over' a float BGR canvas, in place."""
    a = np.clip(pm[:, :, 3:] / 255.0, 0, 1); canvas[:] = np.clip(pm[:, :, :3], 0, 255) + canvas * (1 - a)
