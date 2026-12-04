"""Cut the three boys out of clip 652e9a2d. Backbone 29 GrabCut / 31 alpha matting (feathered alpha); 30 SAM 2 is NOT installed: replaced by
pan-compensated background difference + cv2.grabCut. Writes layers/cut/<boy>_<frame>.png (grey+alpha, 4x) and sources/other-bodies/cut.json."""
from common import *
os.makedirs(os.path.join(LAY, 'cut'), exist_ok=True)
N = 197; G = [raw(k) for k in range(N)]
# camera pan: phase correlation on the far bank + sky band (static scenery), frame to frame, accumulated
cam = [np.zeros(2)]
for k in range(1, N):
    a = G[k - 1][18:112, 40:].astype(np.float32); b = G[k][18:112, 40:].astype(np.float32)
    (dx, dy), _ = cv2.phaseCorrelate(a, b, cv2.createHanningWindow(a.shape[::-1], cv2.CV_32F))
    if abs(dx) > 12 or abs(dy) > 6: dx, dy = 0.0, 0.0
    cam.append(cam[-1] + (dx, dy))
cam = np.array(cam)   # scenery point at x in frame 0 sits at x + cam[k] in frame k
def warp_to(j, k):    # frame j resampled into frame k's coordinates
    d = cam[k] - cam[j]; M = np.float32([[1, 0, d[0]], [0, 1, d[1]]])
    return cv2.warpAffine(G[j], M, (320, 240), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
out = {'cam': cam.round(3).tolist(), 'frames': {}}; dbg = []
for b, (k0, k1) in BOYS.items():
    for k in range(k0, k1 + 1):
        offs = [o for o in (-22, -16, -11, 11, 16, 22) if 0 <= k + o < N]
        bg = np.median(np.stack([warp_to(k + o, k) for o in offs]), 0)
        df = cv2.GaussianBlur(np.abs(G[k].astype(np.float32) - bg), (0, 0), 0.8)
        hx, hy = hint(b, k)
        yy, xx = np.mgrid[0:240, 0:320]; near = ((xx - hx) ** 2 + (yy - hy) ** 2) < 48 ** 2
        m = ((df > 16) & near & (xx > (9 if b == 'C' else 3))).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 1), np.uint8))   # hand rule: drop 1-2 px horizontal fence/plank lines
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
        n, lab, st, cen = cv2.connectedComponentsWithStats(m)
        if n < 2: continue
        # keep components close to the hint, weighted by area
        keep = np.zeros_like(m); best = max(range(1, n), key=lambda i: st[i, 4] / (1 + np.hypot(cen[i, 0] - hx, cen[i, 1] - hy) / 12.0))
        bc = cen[best]
        for i in range(1, n):
            if i == best or (st[i, 4] >= 6 and np.hypot(cen[i, 0] - bc[0], cen[i, 1] - bc[1]) < 30): keep[lab == i] = 1
        ys, xs = np.nonzero(keep); x0, x1, y0, y1 = max(0, xs.min() - 8), min(320, xs.max() + 9), max(0, ys.min() - 8), min(240, ys.max() + 9)
        g = cv2.resize(G[k][y0:y1, x0:x1], None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
        mm = cv2.resize(keep[y0:y1, x0:x1].astype(np.float32), None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR)
        dd = cv2.resize(df[y0:y1, x0:x1], None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR)
        gm = np.full(mm.shape, cv2.GC_BGD, np.uint8); wide = cv2.dilate((mm > 0.3).astype(np.uint8), np.ones((13, 13), np.uint8))
        gm[wide > 0] = cv2.GC_PR_BGD; gm[mm > 0.5] = cv2.GC_PR_FGD; gm[cv2.erode((mm > 0.6).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = cv2.GC_FGD
        feat = np.dstack([g, np.clip(dd * 4, 0, 255).astype(np.uint8), g])      # grey + difference channel so the cut follows the moving body
        try:
            cv2.grabCut(feat, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 2, cv2.GC_INIT_WITH_MASK)
            a = ((gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)).astype(np.uint8)
        except cv2.error: a = (mm > 0.5).astype(np.uint8)
        if a.sum() < 0.5 * (mm > 0.5).sum() or a.sum() > 1.8 * (mm > 0.5).sum(): a = (mm > 0.5).astype(np.uint8)
        a = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        nn, ll, ss, _ = cv2.connectedComponentsWithStats(a)
        if nn > 2:
            big = 1 + int(np.argmax(ss[1:, 4])); a = np.isin(ll, [i for i in range(1, nn) if ss[i, 4] >= 0.12 * ss[big, 4]]).astype(np.uint8)
        al = np.clip(cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.3) * 255, 0, 255).astype(np.uint8)
        if (al > 127).sum() < 200: continue
        c, ang, ln, wd = axis_of(al)
        cv2.imwrite(os.path.join(LAY, 'cut', '%s_%03d.png' % (b, k)), np.dstack([g, g, g, al]))
        out['frames']['%s_%03d' % (b, k)] = dict(boy=b, src_frame=k, box=[int(x0), int(y0), int(x1), int(y1)], pivot_px=[round(float(c[0]), 2), round(float(c[1]), 2)],
            centroid_src=[round(x0 + c[0] / UP, 2), round(y0 + c[1] / UP, 2)], centroid_scene=[round(x0 + c[0] / UP - cam[k][0], 2), round(y0 + c[1] / UP - cam[k][1], 2)],
            angle=round(ang, 2), length=round(ln / UP, 2), width=round(wd / UP, 2), area=int((al > 127).sum() / UP ** 2), mean_grey=round(float(g[al > 127].mean()), 1))
        if k % 2 == 0:
            t = cv2.cvtColor(cv2.resize(G[k], (320, 240)), cv2.COLOR_GRAY2BGR); cnt, _ = cv2.findContours((cv2.resize(al, None, fx=1 / UP, fy=1 / UP) > 127).astype(np.uint8), 0, 1)
            for cc in cnt: cv2.drawContours(t, [cc + (x0, y0)], -1, (0, 255, 0), 1)
            cv2.putText(t, '%s%d' % (b, k), (4, 14), 0, 0.5, (0, 255, 255), 1)
            pp = np.full((240, 240, 3), 232, np.uint8); s = min(230 / g.shape[1], 230 / g.shape[0], 1.0); gg = cv2.resize(g, None, fx=s, fy=s); aa = cv2.resize(al, None, fx=s, fy=s)[..., None] / 255.0
            pp[:gg.shape[0], :gg.shape[1]] = pp[:gg.shape[0], :gg.shape[1]] * (1 - aa) + gg[..., None] * aa
            dbg.append(np.hstack([t, pp]))
json.dump(out, open(os.path.join(SRC, 'cut.json'), 'w'))
while len(dbg) % 6: dbg.append(np.zeros_like(dbg[0]))
rows = [np.hstack(dbg[i:i + 6]) for i in range(0, len(dbg), 6)]
h = len(rows) // 2; cv2.imwrite(os.path.join(SRC, 'dbg_cut1.jpg'), np.vstack(rows[:h])); cv2.imwrite(os.path.join(SRC, 'dbg_cut2.jpg'), np.vstack(rows[h:]))
print(len(out['frames']), cam[::20].round(1).tolist())
