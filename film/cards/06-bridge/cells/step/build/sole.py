"""Measure the underside of the right-shoe cut-outs (cell A's set, clip f97abd9f) and write layers/sole_profile.json:
the lower contour of each flat-standing print behind its toe tip, the median contour, and its convex hull from below
(what a taut cord can touch). band.Sole uses the hull as the rigid collider. Units: world px (source px x src2world)."""
import cv2, numpy as np, json, os
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); F = os.path.join(C, '..', 'bank', 'feet'); FJ = json.load(open(os.path.join(F, 'feet.json'))); S2W = FJ['src2world']
R = [1, 2, 70, 125, 126, 127, 128, 136, 137, 138, 139, 140, 141, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 192]
P = []; piv = {}
for f in R:
    a = cv2.imread(os.path.join(F, 'R', '%04d.png' % f), -1)[:, :, 3] > 127; xs = np.where(a.any(0))[0]; tx = int(xs.max())
    low = np.array([np.where(a[:, x])[0].max() if a[:, x].any() else -1 for x in range(a.shape[1])]); ty = int(low.max()); p = np.full(104, np.nan)
    for x in range(a.shape[1]):
        if low[x] >= 0 and tx - x < 104: p[tx - x] = low[x] - ty
    P.append(p); piv[f] = [tx, ty]
P = np.array(P); med = np.nanmedian(P, 0); dev = np.nanpercentile(np.abs(P - med), 90, axis=1)
pts = [(float(d), float(v)) for d, v in enumerate(med) if not np.isnan(v)]
hull = []                                              # monotone chain, the side with the largest v (v is down)
for p in pts:
    while len(hull) >= 2 and (hull[-1][0] - hull[-2][0]) * (p[1] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= 0: hull.pop()
    hull.append(p)
json.dump(dict(clip='f97abd9f-8945-512b-adb5-dbf462ac3a40', prints=R, pivot_src={str(k): v for k, v in piv.items()}, p90_dev_src_px={str(f): float(d) for f, d in zip(R, dev)},
               rigid_prints=[f for f, d in zip(R, dev) if d <= 1.1], median_src=[None if np.isnan(v) else float(v) for v in med],
               hull_world=[[u * S2W, v * S2W] for u, v in hull], note='u = distance behind the toe tip along the sole, v = height of the underside relative to the lowest row (negative = above). The notch in the median at u 40..55 source px is a hole in the matte under the instep; the hull bridges it, the picture does not.'),
          open(os.path.join(C, 'layers', 'sole_profile.json'), 'w'), indent=1)
print('hull', [(round(u, 1), round(v, 1)) for u, v in hull], 'rigid prints', sum(dev <= 1.1))
