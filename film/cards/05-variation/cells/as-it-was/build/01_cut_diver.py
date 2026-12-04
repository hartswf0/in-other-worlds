"""Cut the diver out of the flight (src frames 268-476) and track the camera, so the flight can be put in fixed world coords.
threshold -> hand rule (mast cut line / hand axis seeds) -> cv2.grabCut -> feathered alpha.  No SAM model is installed."""
from common import *
A, B = 274, 477
# hand keyframes for the lit phase (head, feet) in source px, read off enlarged frames
HAND = {448: ((165, 100), (219, 62)), 452: ((160, 105.6), (216, 62)), 460: ((150.4, 119.7), (210, 70.4)), 468: ((146, 130), (205, 73.6)), 476: ((144, 144), (201.6, 80))}
def hand(k):
    ks = sorted(HAND); k = min(max(k, ks[0]), ks[-1])
    for a, b in zip(ks, ks[1:]):
        if a <= k <= b:
            t = (k - a) / (b - a); return [tuple(np.array(HAND[a][i]) * (1 - t) + np.array(HAND[b][i]) * t) for i in (0, 1)]
out = {}; prev = np.array([228.0, 92.0]); cam = np.zeros(2); pg = None; os.makedirs(os.path.join(LAY, 'diver'), exist_ok=True)
for k in range(A, B):
    g = raw(k)
    # --- camera: median LK flow of background features (diver neighbourhood excluded)
    if pg is not None:
        fm = np.full(g.shape, 255, np.uint8); cv2.circle(fm, tuple(int(v) for v in prev), 45, 0, -1); fm[:6] = 0; fm[-6:] = 0
        pts = cv2.goodFeaturesToTrack(pg, 300, 0.01, 4, mask=fm)
        if pts is not None and len(pts) > 5:
            nx, st, _ = cv2.calcOpticalFlowPyrLK(pg, g, pts, None, winSize=(21, 21), maxLevel=3)
            d = (nx - pts)[st.ravel() == 1].reshape(-1, 2)
            if len(d) > 5: dcam = np.median(d, 0)
        cam = cam + dcam
    pg = g
    # --- matte
    if k < 446:
        dark = (g < 150).astype(np.uint8)
        if k < 336:  # hand rule: the body is attached to the mast. Rails/spire are 1-2 px wide: a 1x3 horizontal opening removes them,
            # then the body is regrown inside the dark mask but never to the right of the mast's left rail (found below the feet)
            ys = range(int(prev[1]) + 40, min(239, int(prev[1]) + 75)); xs = [np.nonzero(dark[y, :])[0] for y in ys]
            xs = [x[x > prev[0]].min() for x in xs if (x > prev[0]).any()]
            mx = int(np.median(xs)) if xs else 320
            op = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((1, 4), np.uint8)); op[:, mx - 1:] = 0
            dark = (cv2.dilate(op, np.ones((3, 3), np.uint8)) & dark); dark[:, mx - 1:] = 0
            dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((1, 3), np.uint8))
        n, lab, st, cen = cv2.connectedComponentsWithStats(dark)
        best = None
        for i in range(1, n):
            if st[i, 4] < 40: continue
            dd = np.linalg.norm(cen[i] - prev)
            if dd < 40 and (best is None or st[i, 4] > st[best, 4]): best = i
        m0 = (lab == best).astype(np.uint8) if best else np.zeros_like(dark); sure = None
    else:
        (hx, hy), (fx, fy) = hand(k); m0 = np.zeros(g.shape, np.uint8); sure = np.zeros(g.shape, np.uint8)
        cv2.line(m0, (int(hx), int(hy)), (int(fx), int(fy)), 1, 11); cv2.circle(m0, (int(hx), int(hy)), 7, 1, -1)
        px, py = hx + 0.12 * (fx - hx), hy + 0.12 * (fy - hy); qx, qy = hx + 0.9 * (fx - hx), hy + 0.9 * (fy - hy)
        cv2.line(sure, (int(px), int(py)), (int(qx), int(qy)), 1, 2)
        # threshold help: body is darker or lighter than the local background median
        loc = cv2.medianBlur(g, 31); diff = (np.abs(g.astype(int) - loc) > 22).astype(np.uint8)
        m0 = (m0 & (diff | cv2.dilate(sure, np.ones((3, 3), np.uint8)))).astype(np.uint8)
    if m0.sum() < 40: print('LOST', k); continue
    ys, xs = np.nonzero(m0); box = (max(0, xs.min() - 8), max(0, ys.min() - 8), min(320, xs.max() + 9), min(240, ys.max() + 9))
    L, al = refine(g, m0, box, sure)
    if (al > 127).sum() < 300 or k in (405, 406, 407): print('EMPTY/blurred, dropped', k); continue
    c, ang, ln, wd = axis_of(al)
    cs = np.array([box[0], box[1]]) + c / UP; prev = cs
    save_la(os.path.join(LAY, 'diver', 'f%03d.png' % k), L, al)
    out[k] = dict(src_frame=k, box=[int(v) for v in box], pivot_px=[round(float(c[0]), 2), round(float(c[1]), 2)], centroid_src=[round(float(cs[0]), 2), round(float(cs[1]), 2)],
                  cam=[round(float(cam[0]), 2), round(float(cam[1]), 2)], angle=round(ang, 2), length_src=round(ln / UP, 2), width_src=round(wd / UP, 2),
                  area=int((al > 127).sum()), method='threshold<150 + mast cut line + grabCut' if k < 336 else ('threshold<150 + grabCut' if k < 446 else 'hand axis seeds + local-contrast threshold + grabCut'))
json.dump(out, open(os.path.join(SRC, 'flight_raw.json'), 'w'), indent=0)
# debug sheet
tiles = []
for k in sorted(out)[::4]:
    im = cv2.imread(os.path.join(LAY, 'diver', 'f%03d.png' % k), -1); t = np.full((260, 260, 3), (232, 244, 251), np.uint8)
    h, w = im.shape[:2]; s = min(1.0, 250 / max(h, w)); im = cv2.resize(im, None, fx=s, fy=s); h, w = im.shape[:2]
    a = im[..., 3:4] / 255.0; y0 = (260 - h) // 2; x0 = (260 - w) // 2; t[y0:y0 + h, x0:x0 + w] = (t[y0:y0 + h, x0:x0 + w] * (1 - a) + im[..., :3] * a).astype(np.uint8)
    cv2.putText(t, '%d a%.0f L%.0f' % (k, out[k]['angle'], out[k]['length_src']), (4, 14), 0, 0.45, (0, 0, 200), 1); tiles.append(t)
while len(tiles) % 9: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(os.path.join(SRC, 'dbg_flight.jpg'), np.vstack([np.hstack(tiles[i:i + 9]) for i in range(0, len(tiles), 9)]), [1, 85])
print(len(out), 'cut;', 'cam end', cam)
