"""render.py: draws cell haul from ../run.json. Rerun: python3 sim.py && python3 render.py
Shoes: cell A's cut-outs (cells/bank/feet), placed on the simulated line. Trouser cloth: one hand-set polygon cut from clip f97abd9f
frame 131, deformed per frame by RIGID MLS (B35) from handles that follow the shoe and a two-bone IK shin. Hand: cell B's cut-outs
(cells/proposal/layers/hand), bent per frame by ARAP (B9) from tip, shaft, knuckle and wrist handles. Span: st.base() with the simulated
polylines. No SAM 2 (not installed). No dissolves; cuts only. No type."""
import os, sys, json, math, subprocess, hashlib, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.normpath(os.path.join(CELL, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, CARD)
import stage as st, lib
SRC = os.path.join(CARD, 'sources', 'haul'); os.makedirs(SRC, exist_ok=True)
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'; SHOES = CLIPS + 'f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4'; CM = CLIPS + 'c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b.mp4'
RUN = json.load(open(os.path.join(CELL, 'run.json'))); FR = RUN['frames']; SHOTS = RUN['shots']; N = len(FR)
FEET = json.load(open(os.path.join(CARD, 'cells', 'bank', 'feet', 'feet.json'))); FDIR = os.path.join(CARD, 'cells', 'bank', 'feet')
HDIR = os.path.join(CARD, 'cells', 'proposal', 'layers', 'hand'); TRACK = json.load(open(os.path.join(HDIR, 'track.json')))
SRC2W = FEET['src2world']; REFX = FEET['ref_x']; FLOOR = FEET['floor_y_src']; HS = 0.2; SL = st.SHOE_LEN
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def camv(P, shot): k = st.S0 * shot['zoom']; return (np.asarray(P, float) - np.array([shot['cx'], shot['cy']])) * k + np.array([st.W / 2, st.H / 2])
def torn_top(a, x0, x1, depth, amp, seed, feather=1.6, y0=0):
    """HANDMADE torn print edge: where a cut-out ends at the SOURCE FRAME'S OWN EDGE (the body goes on beyond the film frame), the straight crop is
    replaced by an irregular tear fixed in source coordinates (same in every frame). Returns float alpha multiplier (h,w) in 0..1."""
    h, w = a.shape; rng = np.random.RandomState(seed); x = np.arange(w, dtype=float)
    d = np.full(w, float(depth))
    for per, k in ((41.0, 0.45), (17.0, 0.3), (7.3, 0.17)): d += amp * k * np.sin(2 * math.pi * (x / per + rng.rand()))
    d += amp * 0.22 * np.convolve(rng.randn(w + 4), np.ones(5) / 5, 'valid')
    d = np.maximum(d, 1.5); m = np.clip((np.arange(h)[:, None] - (y0 + d[None, :])) / feather, 0, 1).astype(np.float32)
    m[:, :x0] = 1; m[:, x1:] = 1; return m
PROT_W = 400.0          # r1: stiffness of pencil and nail triangles (was 30)
HOLD_SHOT = dict(D1=110)  # r1: shots in which one hand source frame is held (the matte round the pencil tip differs frame to frame at this size)
# ------------------------------------------------------------------ shoes
def good(k, f):
    for d in range(0, 60):
        for g in (f - d, f + d):
            if str(g) in FEET['frames'][k] and FEET['frames'][k][str(g)]['ok']: return g
    return f
def src_index(n):
    s0 = FR[n]['srcR0']
    if s0 is None: s0 = next(f['srcR0'] for f in FR if f['srcR0'] is not None)
    i = 85 + (n - s0); i = max(1, i); i = (i - 1) % 382; i = i if i < 192 else 382 - i - 1
    return i + 1
_sp = {}
def sprite(path):
    if path not in _sp:
        im = cv2.imread(path, -1).astype(np.float32); im[:, :, :3] *= im[:, :, 3:] / 255.0; _sp[path] = im
    return _sp[path]
def shoe_frame(pose):
    """world frame of a shoe: toe point, unit along the sole (heel -> toe), angle."""
    th = math.atan2(pose['toe_y'] - pose['heel_y'], SL) + math.radians(pose['pitch'])
    return np.array([pose['toe'], pose['toe_y']]), th
def shoe_M(k, f, pose, shot):
    # both legs wear the RIGHT-shoe cut-out (the left cut-outs are broken, see proof.md)
    k = 'R'; r = FEET['frames'][k][str(f)]; Pt, th = shoe_frame(pose); s = SRC2W * st.S0 * shot['zoom']; c, sn = math.cos(th), math.sin(th)
    A = s * np.array([[c, -sn], [sn, c]]); piv = np.array([REFX[k], FLOOR[k]]) - np.array(r['crop'][:2]); b = camv(Pt, shot) - A @ piv
    return np.hstack([A, b[:, None]])
# ------------------------------------------------------------------ cloth (B35 MLS)
CL_FRAME = 131; CL_POLY = np.array([(146, 4), (198, 4), (198, 96), (197, 139), (145, 139), (144, 100)], float)
CL_H = np.array([(146, 138), (197, 138), (146, 72), (198, 72), (146, 6), (198, 6)], float)       # handles in source px: hem back/front, mid, top
CL_ANK = np.array([171.5, 138.0])
def cloth_print():
    fr = os.path.join(SRC, 'shoes_%04d.png' % CL_FRAME)
    if not os.path.exists(fr): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SHOES, '-vf', 'select=eq(n\\,%d)' % (CL_FRAME - 1), '-frames:v', '1', fr], check=True)
    im = cv2.imread(fr); m = np.zeros((240 * 4, 320 * 4), np.uint8); cv2.fillPoly(m, [np.round(CL_POLY * 4).astype(np.int32)], 255)
    a = cv2.resize(m, (320, 240), interpolation=cv2.INTER_AREA); a_full = a.copy(); a = np.round(a * torn_top(a, 0, 320, 13.0, 7.0, 6, y0=4)).astype(np.uint8)   # r1: torn top; the trouser runs out of the source frame at y = 4
    rgba = np.dstack([im, a]); rgba[a == 0] = 0
    os.makedirs(os.path.join(CELL, 'layers'), exist_ok=True); cv2.imwrite(os.path.join(CELL, 'layers', 'cloth_print.png'), rgba)
    pm = rgba.astype(np.float32); pm[:, :, :3] *= pm[:, :, 3:] / 255.0
    V, T = lib.grid_mesh(a_full, 8); return pm, a, V, T
def cloth_targets():
    """per frame, per leg: 6 handle targets in world px. Hem follows the shoe (half its pitch); mid and top follow the IK shin; mid lags the ankle's motion."""
    raw = {k: np.zeros((N, 6, 2)) for k in 'RL'}; ank = {k: np.zeros((N, 2)) for k in 'RL'}; ths = {k: np.zeros(N) for k in 'RL'}
    for n, f in enumerate(FR):
        for k in 'RL':
            Pt, th = shoe_frame(f[k]); e = np.array([math.cos(th), math.sin(th)]); nn = np.array([-math.sin(th), math.cos(th)])
            d = (CL_ANK - np.array([REFX['R'], FLOOR['R']])) * SRC2W; ank[k][n] = Pt + d[0] * e + d[1] * nn; ths[k][n] = th
    hipx = (ank['R'][:, 0] + ank['L'][:, 0]) / 2 + 1.0; g = np.exp(-0.5 * (np.arange(-12, 13) / 4.0) ** 2); g /= g.sum()
    hipx = np.convolve(np.pad(hipx, 12, mode='edge'), g, 'valid'); hipy = np.minimum(ank['R'][:, 1], ank['L'][:, 1]) - 66.3; hipy = np.convolve(np.pad(hipy, 12, mode='edge'), g, 'valid')
    knee = {k: np.zeros((N, 2)) for k in 'RL'}; LEG = 34.0
    for k in 'RL':
        vx = np.gradient(ank[k][:, 0])
        for n in range(N):
            A = ank[k][n]; Hh = np.array([hipx[n], hipy[n]]); v = Hh - A; d = min(np.hypot(*v), 2 * LEG - 0.01); ph = math.atan2(v[1], v[0]); a = math.acos(d / (2 * LEG))
            c1 = A + LEG * np.array([math.cos(ph + a), math.sin(ph + a)]); c2 = A + LEG * np.array([math.cos(ph - a), math.sin(ph - a)]); K = c1 if c1[0] > c2[0] else c2   # knee bends forward (+x)
            knee[k][n] = K; u = (K - A) / LEG; pu = np.array([-u[1], u[0]]); pu = pu if pu[0] > 0 else -pu
            th = 0.5 * ths[k][n]; eh = np.array([math.cos(th), math.sin(th)]); hw = 25.5 * SRC2W; lag = np.array([-0.9 * vx[n], 0.0])
            cm = A + u * 66 * SRC2W + lag; ct = A + u * 132 * SRC2W + 0.4 * lag
            raw[k][n] = [A - hw * eh, A + hw * eh, cm - hw * pu, cm + hw * pu, ct - hw * pu, ct + hw * pu]
    g2 = np.exp(-0.5 * (np.arange(-4, 5) / 1.3) ** 2); g2 /= g2.sum()
    sm = {k: np.stack([np.stack([np.convolve(np.pad(raw[k][:, j, c], 4, mode='edge'), g2, 'valid') for c in (0, 1)], 1) for j in range(6)], 1) for k in 'RL'}
    return raw, sm, ank, knee, np.stack([hipx, hipy], 1)
# ------------------------------------------------------------------ hand (B9 ARAP)
def hand_src(n):
    f = FR[n]
    if f['shot'] in HOLD_SHOT: return HOLD_SHOT[f['shot']]
    if f['hphase'] == 'release': return min(118 + f['rel'], 165)
    if n < 14: return 138 - n
    if n < 16: return (122, 120)[n - 14]
    i = (n - 16) % 44; return 118 - (i if i < 22 else 44 - i)
_hm = {}
def hand_rig(i):
    if i not in _hm:
        if len(_hm) > 80: _hm.clear()
        im = cv2.imread(os.path.join(HDIR, '%04d.png' % i), -1); a = im[:, :, 3]; V, T = lib.grid_mesh(a, 12, thr=8)
        tr = TRACK[str(i)]; tip = np.array(tr['tip']); lift = tr['phase'] != 'draw'
        hp = [tip + (5, -2.5), tip + ((34, -12) if lift else (30, -15)), tip + (70, 8), np.array([314, tip[1] - 40.0]), np.array([314, tip[1] + 55.0])]
        hid = []
        for p in hp:
            j = int(np.argmin(((V - p) ** 2).sum(1)))
            while j in hid:
                dd = ((V - p) ** 2).sum(1); dd[hid] = 1e9; j = int(np.argmin(dd))
            hid.append(j)
        cen = V[T].mean(1); a0 = tip; b0 = tip + ((44, -15.5) if lift else (42, -21)); ab = b0 - a0
        tt = np.clip(((cen - a0) @ ab) / (ab @ ab), 0, 1); dseg = np.hypot(*(cen - (a0 + tt[:, None] * ab)).T)
        nail = tip + ((72, -32) if lift else (45, -18)); prot = (dseg < 9) | (np.hypot(*(cen - nail).T) < (16 if lift else 13))
        wt = np.where(prot, PROT_W, 1.0); pm = im.astype(np.float32); pm[:, :, 3] *= torn_top(a, 0, 320, 11.0, 6.0, 9)   # r1: torn top where the hand leaves the source frame (y = 0)
        pm[:, :, :3] *= pm[:, :, 3:] / 255.0
        _hm[i] = dict(V=V, T=T, hid=hid, prot=prot, arap=lib.Arap(V, T, wt, hid), pm=pm, tip=tip, lift=lift, a=a)
    return _hm[i]
B_END = np.array(st.B_BOT, float)
def hand_state(n):
    """source frame, grip g, lean (the pull) and tip target in world px for film frame n."""
    f = FR[n]; i = hand_src(n); g = f['g']; lean = f['h']; tgt = B_END + (1.0, 0.7)
    if n < 14: tgt = tgt + (1 - ease(n / 13.0)) * np.array([5.0, -9.0])
    if f['hphase'] == 'release':
        r = f['rel']; k = 1 - ease(r / 10.0); lean *= k; g *= k
        tgt = tgt + HS * (np.array(TRACK[str(i)]['tip']) - np.array(TRACK['118']['tip'])) * ease(r / 6.0) + np.array([0.12, -0.10]) * r; tgt[0] = max(tgt[0], B_END[0] + 1.0 + 0.12 * r)      # the clip's own lift of the pencil, plus a small authored drift
    return i, g, lean, tgt
def hand_solve(n):
    i, g, lean, tgt = hand_state(n); R = hand_rig(i); V = R['V']; hid = R['hid']; tip = R['tip']; H0 = V[hid]
    a = math.radians(-5.0 * lean); c, s = math.cos(a), math.sin(a); d = H0[1] - tip
    T = H0.copy(); T[1] = tip + np.array([c * d[0] - s * d[1], s * d[0] + c * d[1]])
    T[2] = H0[2] + g * np.array([-7.0, 2.0]) + lean * np.array([9.0, 2.0]); T[3] = H0[3] + lean * np.array([24.0, 6.0]); T[4] = H0[4] + lean * np.array([24.0, 12.0])
    P, en = R['arap'].solve(T); ptip = lib.bary_map(tip + (1.0, -0.5), V, P, R['T'])
    if ptip is None: ptip = P[hid[0]] - (H0[0] - tip)
    Wd = tgt + HS * (P - ptip)                                            # deformed mesh in world px, true tip on its target
    ar0 = lib.area(V, R['T']); ar1 = lib.area(P, R['T'])
    return dict(i=i, R=R, P=P, W=Wd, energy=en, inverted=int((ar1 * np.sign(ar0) <= 0).sum()), prot_area=float(np.abs(ar1[R['prot']] / ar0[R['prot']] - 1).max()) if R['prot'].any() else 0.0,
                prot_n=int(R['prot'].sum()), handle_err=float(np.hypot(*(P[hid] - T).T).max()), tgt=tgt, lean=lean, g=g, ntri=len(R['T']), nvert=len(V))
# ------------------------------------------------------------------ frame
_base = {}
def render(n, cl, sm, want_layers=False):
    f = FR[n]; shot = SHOTS[f['shot']]; top, bot = f['top'], f['bot']
    c = np.asarray(st.base(shot=shot, top=top, bot=bot))[:, :, ::-1].astype(np.float32).copy()
    inner = st.neck_interior_mask(top, bot, shot, shrink=0.0); info = dict(n=n, shot=f['shot']); lay = np.zeros((st.H, st.W), np.float32)
    pm_cl, a_cl, Vc, Tc = cl
    for k in 'RL':
        fs = good('R', src_index(n) if k == 'R' else max(1, min(192, 193 - src_index(n)))); M = shoe_M(k, fs, f[k], shot)
        w = cv2.warpAffine(sprite(os.path.join(FDIR, 'R', '%04d.png' % fs)), M, (st.W, st.H), flags=cv2.INTER_LANCZOS4, borderValue=0)
        info['clip_' + k] = float(w[:, :, 3][inner].sum() / 255.0); w[inner] = 0; lib.over(c, w); lay = np.maximum(lay, w[:, :, 3]); info['src_' + k] = fs
        q = sm[k][n]; Wv, _ = lib.mls(Vc * SRC2W, CL_H * SRC2W, q, 'rigid'); D = camv(Wv, shot)      # rigid MLS in world units (source px x SRC2W)
        if D[:, 0].max() > 0 and D[:, 0].min() < st.W and D[:, 1].max() > 0:
            w = lib.meshwarp(pm_cl, Vc, D, Tc, (st.W, st.H)); info['clipc_' + k] = float(w[:, :, 3][inner].sum() / 255.0); w[inner] = 0; lib.over(c, w); lay = np.maximum(lay, w[:, :, 3])
        hp = np.array([lib.bary_map(p + ((0.01, -0.01) if j % 2 == 0 else (-0.01, -0.01)) + ((0, 0.02) if j >= 4 else (0, 0)), Vc, Wv, Tc) for j, p in enumerate(CL_H)])
        info['mls_err_' + k] = float(np.hypot(*(camv(hp, shot) - camv(q, shot)).T).max())
    hs = hand_solve(n); D = camv(hs['W'], shot); R = hs['R']
    wh = lib.meshwarp(R['pm'], R['V'], D, R['T'], (st.W, st.H)); info['hand_in_neck'] = float(wh[:, :, 3][inner].sum() / 255.0); wh[inner] = 0; lib.over(c, wh); lay = np.maximum(lay, wh[:, :, 3])
    info.update(hand_src=hs['i'], arap_inverted=hs['inverted'], arap_prot_area=round(hs['prot_area'], 5), arap_energy=round(hs['energy'], 3), arap_handle_err_src=round(hs['handle_err'], 4),
                hand_px=int((wh[:, :, 3] > 128).sum()), hand_sil=None, arap_tris=hs['ntri'], arap_prot_n=hs['prot_n'])
    out = np.clip(c + 0.5, 0, 255).astype(np.uint8)
    m = st.neck_interior_mask(top, bot, shot, shrink=1.8)
    oc = camv(st.OC, shot); yy, xx = np.mgrid[0:st.H, 0:st.W]; m &= (np.hypot(xx - oc[0], yy - oc[1]) > st.OR_ * st.S0 * shot['zoom'] + 2)
    if m.any(): info['neck_px'] = int(m.sum()); info['neck_nonpaper'] = int((np.abs(out[m].astype(int) - np.array(st.PAPER[::-1])).max(1) > 18).sum()); info['neck_layer_alpha'] = float(lay[m].sum() / 255.0)
    # shoe width on screen, for the scale bar
    info['shoe_px'] = round(SL * st.S0 * shot['zoom'], 1)
    return (out, info, wh, hs) if want_layers else (out, info)

if __name__ == '__main__':
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    cl = cloth_print(); raw, sm, ank, knee, hip = cloth_targets()
    if only:
        for n in only:
            im, info = render(n, cl, sm); cv2.imwrite(os.path.join(SRC, 'test_%04d.jpg' % n), im); print(info)
        sys.exit()
    PF = os.path.join(CELL, 'frames-proof'); os.makedirs(PF, exist_ok=True)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '960x960', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow',
                           '-pix_fmt', 'yuv420p', os.path.join(SRC, 'silent.mp4')], stdin=subprocess.PIPE)
    infos = []; prev = None; hashes = set()
    for n in range(N):
        im, info, wh, hs = render(n, cl, sm, True); sil = wh[:, :, 3] > 128
        if prev is not None and FR[n]['shot'] == FR[n - 1]['shot'] and sil.any() and prev.any(): info['hand_sil'] = round(float((sil & prev).sum() / max(1, (sil | prev).sum())), 4)
        prev = sil; infos.append(info); hashes.add(hashlib.md5(im.tobytes()).hexdigest()); ff.stdin.write(im.tobytes())
        cv2.imwrite(os.path.join(PF, '%04d.jpg' % n), im, [cv2.IMWRITE_JPEG_QUALITY, 90])
        if n in (30, 60, 205, 320):                              # reusable layers: the bent hand as RGBA at screen scale
            a = np.clip(wh[:, :, 3:], 1e-3, 255); rgba = np.dstack([np.clip(wh[:, :, :3] * 255.0 / a, 0, 255), wh[:, :, 3]]).astype(np.uint8)
            ys, xs = np.where(rgba[:, :, 3] > 0)
            if len(xs): cv2.imwrite(os.path.join(CELL, 'layers', 'hand_arap_%04d.png' % n), rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    ff.stdin.close(); ff.wait()
    json.dump(dict(frames=infos, distinct_frames=len(hashes), cloth=dict(source_frame=CL_FRAME, polygon=CL_POLY.tolist(), handles_src=CL_H.tolist(), raw=np.round(raw['R'], 3).tolist(), smooth=np.round(sm['R'], 3).tolist(),
              rawL=np.round(raw['L'], 3).tolist(), smoothL=np.round(sm['L'], 3).tolist(), ankleR=np.round(ank['R'], 3).tolist(), kneeR=np.round(knee['R'], 3).tolist(), hip=np.round(hip, 3).tolist())),
              open(os.path.join(CELL, 'render_log.json'), 'w'))
    print('rendered', N, 'distinct', len(hashes))
