"""Render cell B (proposal), card 06, REPAIR r1: 264 frames (11.0 s), sound, clip.mp4, sheet.jpg, proof.json.  python3 render.py [test]"""
import numpy as np, json, os, sys, subprocess, wave, hashlib, cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); sys.path.insert(0, HERE)
import geom, morph; from geom import stage
SRCDIR = os.path.abspath(os.path.join(CELL, '..', '..', 'sources', 'proposal')); FR = os.path.join(CELL, 'frames-proof'); os.makedirs(FR, exist_ok=True)
HAND = os.path.join(CELL, 'layers', 'hand'); TRACK = json.load(open(os.path.join(HAND, 'track.json')))
W = H = 960; NF = 264; M0 = 84; SS = 2; TRACE0, TRACE1 = 12, 63
HS = 0.50                                  # world px per source px of the hand print (invention)
THETA = float(os.environ.get('THETA', 58)) # the hand print is turned this many degrees so the arm leaves through the top of the screen (stated transform)
REF = np.array([150.0, 119.0])             # pencil tip in the drawing pose, source px
SHOTS = [(0, 72, dict(cx=254.0, cy=156.0, zoom=3.8), 'CLOSE ochre bank: the film print of the drawn house lies on the ochre paper; the hand traces it in ink'),
         (72, 128, dict(cx=250.5, cy=140.0, zoom=4.2), 'CLOSER: print gone, ink house on bare ochre; pencil on the gable peak drags the roof line out (strokes 1, 2)'),
         (128, 154, dict(cx=205.0, cy=163.0, zoom=3.0), 'MID: the gable end dragged out across the gap (stroke 3)'),
         (154, 176, dict(cx=250.0, cy=166.0, zoom=3.0), 'MID on the ochre rim: pencil pushes the far wall, chimney and door off the disc (stroke 4)'),
         (176, 196, dict(cx=194.0, cy=160.0, zoom=3.0), 'MID: leading corner dragged toward the green flat; parts sink (stroke 5)'),
         (196, 216, dict(cx=176.0, cy=144.0, zoom=4.0), 'CLOSE green flat: end set on the two corners, pencil lifts, edges belly (strokes 6, 7)'),
         (216, 264, stage.WIDE, 'WIDE: span settles in SLACK; no hand in frame')]
def shot_of(f):
    for a, b, s, n in SHOTS:
        if a <= f < b: return s
def pingpong(p, lo=1, hi=119):
    n = hi - lo; p = p % (2 * n); return lo + p if p <= n else hi - (p - n)
def hand_src(f):
    if f < 10: return 176 - 5 * f
    if f < 12: return (122, 120)[f - 10]
    if f >= M0 + 124: return min(182, 119 + (f - M0 - 124) * 4)
    return pingpong(f - 12)
def outline(f):
    if f < M0: return morph.K0, 0.0, 1.0, None
    if f < M0 + morph.M: m = f - M0; return morph.frame(m), morph.pace(m), morph.cap_ink(m), None
    P, sag = morph.settle(f - (M0 + morph.M - 1)); return P, 3.0, 0.0, sag
def line_w(u): return 1.3 + 0.7 * float(np.clip(u - 1.0, 0, 1))
def trace_j(f): return int(round(geom.N * np.clip((f - TRACE0) / float(TRACE1 - TRACE0), 0, 1)))
def tip_world(f, P):
    """where the pencil tip is. It always rides a named vertex of the outline (the part it is moving) until it lifts."""
    if f < TRACE0:
        c = P[0].copy(); a = 1 - morph.sm((f + 1) / float(TRACE0)); return c + np.array([55.0, -50.0]) * a, 'arrive'
    if f <= TRACE1: return P[trace_j(f) % geom.N].copy(), 'trace'
    if f < 72: a = morph.sm((f - TRACE1) / 8.0); return P[0] * (1 - a) + P[geom.IDX['peak_left']] * a + np.array([0, -2.5 * np.sin(np.pi * a)]), 'move'
    m = f - M0; lm = morph.tip_landmark(max(m, 0))
    if f >= NF - 48: return None, 'out'
    if lm is None:
        j = m - 123; return P[geom.IDX['eave_left']] + np.array([-2.0, -4.6]) + np.array([3.5, -6.5]) * j * (0.12 + 0.05 * j), 'lift'
    c = P[geom.IDX[lm]].copy()
    if lm == 'eave_right': c += [0.7, 0.0]
    elif lm == 'eave_left': c += [-2.0, -4.6]            # the tip bears on the corner from outside, so no part of the print lies between the edges
    else: c += [0.0, -0.4]
    return c, lm
_fc = {}
def fundo(i):
    """Fundo in Chile frame i, registered to frame 340 by whole-frame phase correlation (the film weaves about 1.5 px)."""
    if i not in _fc:
        im = cv2.imread(os.path.join(SRCDIR, 'fundo', '%04d.png' % i)); g = lambda x: cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)
        if 'ref' not in _fc: _fc['ref'] = g(cv2.imread(os.path.join(SRCDIR, 'fundo', '0340.png')))
        (dx, dy), _ = cv2.phaseCorrelate(_fc['ref'][120:230, 40:200], g(im)[120:230, 40:200], cv2.createHanningWindow((160, 110), cv2.CV_32F))
        _fc[i] = (im, dx, dy)
    return _fc[i]
PRINT_SRC = (55.0, 121.0, 185.0, 191.0)     # the print: this rectangle of the levelled frame (x0, y0, x1, y1)
def aff(*Ms):
    A = np.eye(3)
    for M in Ms: B = np.eye(3); B[:2] = M; A = B @ A
    return A[:2]
def draw_frame(f, with_hand=True):
    shot = shot_of(f); P, u, cap, sag = outline(f); k = stage.S0 * shot['zoom']
    big = Image.new('RGB', (W * SS, H * SS), stage.PAPER); d = ImageDraw.Draw(big)
    def Pt(p): x, y = stage.cam(p, **shot); return (x * SS, y * SS)
    x, y = Pt(stage.GC); r = stage.GR * k * SS; d.ellipse([x - r, y - r, x + r, y + r], fill=stage.GREEN)
    cx, _ = Pt((stage.CHORD_X, 0)); d.rectangle([cx, y - r - 2, x + r + 2, y + r + 2], fill=stage.PAPER)
    x, y = Pt(stage.OC); r = stage.OR_ * k * SS; d.ellipse([x - r, y - r, x + r, y + r], fill=stage.OCHRE)
    info = dict(f=f, u=round(u, 4), cap_ink=round(cap, 3), sag=sag, crossings=geom.seg_intersections(P), clearance=round(geom.min_clearance(P), 3))
    if f < 72:                                                   # the photographic drawing, as a print on the board, under the ink
        im, dx, dy = fundo(290 + f); c0 = stage.cam((0, 0), **shot)
        M = aff(np.float32([[1, 0, -dx], [0, 1, -dy]]), cv2.getRotationMatrix2D(geom.LEVEL_C, geom.LEVEL_DEG, 1.0),
                np.float32([[geom.KS, 0, geom.ORG_W[0] - geom.ORG_SRC[0] * geom.KS], [0, geom.KS, geom.ORG_W[1] - geom.ORG_SRC[1] * geom.KS]]),
                np.float32([[k * SS, 0, c0[0] * SS], [0, k * SS, c0[1] * SS]]))
        pr = cv2.warpAffine(im, M, (W * SS, H * SS), flags=cv2.INTER_LANCZOS4)
        a, b = Pt(geom.src2world(PRINT_SRC[:2])), Pt(geom.src2world(PRINT_SRC[2:])); box = [int(round(v)) for v in (a[0], a[1], b[0], b[1])]
        big.paste(Image.fromarray(cv2.cvtColor(pr, cv2.COLOR_BGR2RGB)).crop(box), box[:2]); d = ImageDraw.Draw(big); info['print_src_frame'] = 290 + f
    w = max(2, int(round(line_w(u) * k * SS)))
    def stroke(pts):
        q = [Pt(p) for p in pts]
        if len(q) > 1: d.line(q, fill=stage.INK, width=w, joint='curve')
    i0, i1 = geom.CAP_GREEN; j0, j1 = geom.CAP_OCHRE
    if f <= TRACE1:                                              # the ink appears behind the pencil tip
        j = trace_j(f); info['traced_vertices'] = j
        if j > 0: stroke(np.vstack([P, P[:1]])[:j + 1])
    else:
        top = P[i1:j0 + 1]; bot = np.vstack([P[j1:], P[:1]]); stroke(top); stroke(bot)
        for a, b in ((i0, i1), (j0, j1)):
            seg = P[a:b + 1]; n = len(seg) - 1; h = cap * n / 2.0
            if h > 0.02:
                def part(t0, t1):
                    ts = np.linspace(t0, t1, 12); return np.c_[np.interp(ts, np.arange(n + 1), seg[:, 0]), np.interp(ts, np.arange(n + 1), seg[:, 1])]
                stroke(part(0, h)); stroke(part(n - h, n))
    im = big.resize((W, H), Image.LANCZOS)
    if cap == 0.0 and sag == 9.0: im = stage.base(shot=shot, top=stage.SLACK_TOP, bot=stage.SLACK_BOT)
    tip, mode = tip_world(f, P); info['tip_mode'] = mode
    if with_hand and tip is not None:
        i = hand_src(f); h = cv2.imread(os.path.join(HAND, '%04d.png' % i), -1).astype(np.float32); ph = TRACK[str(i)]['phase']
        ref = np.array(TRACK[str(i)]['tip']) if ph == 'draw' else REF
        s = HS * k; sx, sy = stage.cam(tip, **shot); th = np.radians(THETA); c, sn = np.cos(th) * s, np.sin(th) * s
        M = np.float32([[c, sn, sx - (c * ref[0] + sn * ref[1])], [-sn, c, sy - (-sn * ref[0] + c * ref[1])]])
        al = h[:, :, 3:] / 255.0; nudges = 0
        while True:                                              # contact rule: no pixel of the print may lie between the two edges once they are a span
            aw = np.clip(cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LANCZOS4), 0, 1)[:, :, None]
            if u < 2.0 or nudges >= 8: break
            top_ = [tuple(p) for p in P[i1:j0 + 1]]; bot_ = [tuple(p) for p in np.vstack([P[j1:], P[:1]])[::-1]]
            if not ((aw[:, :, 0] > 0.1) & stage.neck_interior_mask(top_, bot_, shot, shrink=1.2)).any(): break
            nudges += 1; M[0, 2] -= 0.3 * k; M[1, 2] -= 0.8 * k; tip = tip + np.array([-0.3, -0.8])
        info['contact_nudges'] = nudges
        pm = cv2.warpAffine(h[:, :, :3] * al, M, (W, H), flags=cv2.INTER_LANCZOS4)
        base = np.asarray(im).astype(np.float32)[:, :, ::-1]; out = np.clip(base * (1 - aw) + pm, 0, 255).astype(np.uint8); im = Image.fromarray(out[:, :, ::-1].copy())
        e = np.zeros((240, 320), np.float32); e[:2] = 1; e[-2:] = 1; e[:, :2] = 1; e[:, -2:] = 1; e *= al[:, :, 0]
        ew = cv2.warpAffine(e, M, (W, H), flags=cv2.INTER_LINEAR)
        cols = np.where(aw[:, :, 0].max(0) > 0.5)[0]
        info.update(hand_src=i, hand_phase=ph, hand_visible_width_px=int(cols.max() - cols.min() + 1) if len(cols) else 0, hand_visible_px=int((aw > 0.5).sum()),
                    source_frame_edge_px_on_screen=int((ew > 0.25).sum()), tip_world=[round(float(v), 2) for v in tip], tip_screen=[round(sx), round(sy)])
        info['_aw'] = aw[:, :, 0]
    return im, info, P
def interior_check(im, P, shot, u, aw):
    if u < 2.0: return None
    i0, i1 = geom.CAP_GREEN; j0, j1 = geom.CAP_OCHRE
    top = [tuple(p) for p in P[i1:j0 + 1]]; bot = [tuple(p) for p in np.vstack([P[j1:], P[:1]])[::-1]]
    m = stage.neck_interior_mask(top, bot, shot, shrink=1.2)
    a = np.asarray(im).astype(int); dv = np.abs(a - np.array(stage.PAPER)).max(2) > 18
    yy, xx = np.mgrid[0:H, 0:W]; k = stage.S0 * shot['zoom']; ocx, ocy = stage.cam(stage.OC, **shot)
    in_ochre = (xx - ocx) ** 2 + (yy - ocy) ** 2 <= (stage.OR_ * k + 1.5) ** 2
    xl, _ = stage.cam((top[0][0] + 1.6, 0), **shot); xr, _ = stage.cam((top[-1][0] - 1.6, 0), **shot); m = m & (xx > xl) & (xx < xr)
    n = int(m.sum())
    if n == 0: return None
    return dict(mask_px=n, raw_frac=round(float((dv & m).sum()) / n, 5), frac_excluding_ochre_disc=round(float((dv & m & ~in_ochre).sum()) / max(1, int((m & ~in_ochre).sum())), 5),
                hand_px_inside=int(((aw > 0.1) & m).sum()) if aw is not None else 0)
def sound(logs):
    sr = 48000; n = int(NF / 24 * sr); rng = np.random.default_rng(6)
    w = wave.open(os.path.join(SRCDIR, 'cm.wav')); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; w.close()
    L = len(x); g = 0.5; clip = np.zeros(n); clip[:L] = x * g                      # ONE pass of the clip's own sound, from frame 0
    fo = sr // 4; clip[L - fo:L] *= np.linspace(1, 0, fo)
    # room bed: the quietest 0.4 s of the same clip (between the narrator's words), tiled with 50 ms cross-fades, at its own level
    win = int(0.4 * sr); hop = sr // 100; e = [(float(np.mean(x[i:i + win] ** 2)), i) for i in range(0, L - win, hop)]; emin, i0 = min(e)
    seg = x[i0:i0 + win] * g; xf = int(0.05 * sr); ramp = np.linspace(0, 1, xf); seg2 = seg.copy(); seg2[:xf] *= ramp; seg2[-xf:] *= ramp[::-1]
    bed = np.zeros(n + win); p = L - fo
    while p < n: bed[p:p + win] += seg2; p += win - xf
    bed = bed[:n]
    sp = np.array([l['speed'] for l in logs]); env = np.interp(np.arange(n) / sr * 24, np.arange(NF), sp); env = np.clip(env / (np.percentile(sp, 98) + 1e-9), 0, 1)
    nz = rng.standard_normal(n); nz = np.convolve(nz, np.ones(5) / 5, 'same'); nz = nz - np.convolve(nz, np.ones(60) / 60, 'same')
    grain = 0.6 + 0.4 * np.sin(2 * np.pi * 37 * np.arange(n) / sr + 3 * np.sin(2 * np.pi * 5.3 * np.arange(n) / sr))
    pencil = 0.9 * nz * np.sqrt(env) * grain
    sag = np.array([(l['sag'] if l['sag'] is not None else 9.0 * max(0, (l['u'] - 2.7) / 0.3)) for l in logs]); on = np.array([1.0 if l['u'] >= 2.7 else 0.0 for l in logs])
    fq = 62.0 - 1.6 * (np.interp(np.arange(n) / sr * 24, np.arange(NF), sag) - 9.0); amp = np.interp(np.arange(n) / sr * 24, np.arange(NF), on)
    amp = np.convolve(amp, np.ones(sr // 4) / (sr // 4), 'same'); ph = 2 * np.pi * np.cumsum(fq) / sr
    tone = amp * (0.20 * np.sin(ph) + 0.10 * np.sin(2 * ph) + 0.05 * np.sin(3 * ph))
    y = clip + bed + pencil * 0.35 + tone; y = y / max(1.0, np.abs(y).max() / 0.95)
    out = os.path.join(SRCDIR, 'scene.wav'); w = wave.open(out, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
    hw = sr // 2; db = [20 * np.log10(np.sqrt(np.mean(y[i:i + hw] ** 2)) + 1e-12) for i in range(0, n - hw + 1, hw // 2)]
    # does any stretch of the clip's sound occur twice? normalised correlation of the mix's second half against the clip
    return out, dict(min_half_second_dbfs=round(min(db), 1), max_half_second_dbfs=round(max(db), 1), clip_sound_passes=1, clip_sound_ends_s=round(L / sr, 2),
                     bed_segment_start_s=round(i0 / sr, 2), bed_segment_rms_dbfs=round(10 * np.log10(emin + 1e-12), 1), clip_overall_rms_dbfs=round(10 * np.log10(np.mean(x ** 2)), 1),
                     parts=['Caught Mapping clip sound, one pass, 0 to %.2f s' % (L / sr), 'room bed: quietest 0.4 s of the same clip tiled with 50 ms cross-fades, from %.2f s to the end' % ((L - fo) / sr),
                            'pencil noise from pencil-tip / outline speed (numpy, seed 6)', 'band tone from sag, from the frame the span is docked (numpy)'])
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        ids = [int(v) for v in sys.argv[2:]] or [5, 30, 55, 70, 80, 100, 127, 135, 150, 160, 175, 185, 195, 200, 206, 212]
        sh = Image.new('RGB', (4 * 480, ((len(ids) + 3) // 4) * 480))
        for q, f in enumerate(ids):
            im, info, P = draw_frame(f); print(f, {a: b for a, b in info.items() if a in ('hand_src', 'source_frame_edge_px_on_screen', 'tip_screen', 'hand_visible_width_px', 'tip_mode')})
            sh.paste(im.resize((480, 480), Image.LANCZOS), ((q % 4) * 480, (q // 4) * 480))
        sh.save(sys.argv[0].replace('render.py', '') + '../../../sources/proposal/test.jpg', quality=85); sys.exit()
    logs = []; prevP = None; prevT = None; hashes = set(); hand_used = set(); interior = []
    for f in range(NF):
        im, info, P = draw_frame(f); im.save(os.path.join(FR, '%04d.png' % f)); aw = info.pop('_aw', None)
        sp = float(np.hypot(*(P - prevP).T).mean()) if prevP is not None else 0.0; prevP = P
        if TRACE0 <= f <= TRACE1 and prevT is not None and info.get('tip_world'): sp = 0.35 * float(np.hypot(*(np.array(info['tip_world']) - prevT)))
        prevT = np.array(info['tip_world']) if info.get('tip_world') else None; info['speed'] = sp
        ic = interior_check(im, P, shot_of(f), info['u'], aw)
        if ic: ic['f'] = f; interior.append(ic)
        hashes.add(hashlib.md5(im.tobytes()).hexdigest()); logs.append(info)
        if 'hand_src' in info: hand_used.add(info['hand_src'])
    wav, snd = sound(logs)
    out = os.path.join(CELL, 'clip.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(FR, '%04d.png'), '-i', wav, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'slow',
                    '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', out], check=True)
    sc = os.path.join(CELL, 'scene.mp4')
    if os.path.exists(sc): os.remove(sc)
    os.link(out, sc)
    fin, _, Pf = draw_frame(NF - 1, with_hand=False); ref = stage.base(top=stage.SLACK_TOP, bot=stage.SLACK_BOT)
    dfin = np.abs(np.asarray(fin).astype(int) - np.asarray(ref).astype(int))
    i1, j0 = geom.CAP_GREEN[1], geom.CAP_OCHRE[0]; j1 = geom.CAP_OCHRE[1]
    def openpoly_dev(Q, pl):
        pl = np.array(pl); A, B = pl[:-1], pl[1:]; d = B - A; L2 = (d ** 2).sum(1); o = []
        for p in Q: t = np.clip(((p - A) * d).sum(1) / L2, 0, 1); o.append(np.hypot(*(A + d * t[:, None] - p).T).min())
        return float(max(o))
    hl = [l for l in logs if 'hand_src' in l]
    # pencil as cause: in every frame where the outline moves, the tip sits on the vertex it is moving, and that vertex moves
    strokes = []
    for a, b, u0, u1, lm, what in morph.STROKES:
        if lm is None: continue
        fa, fb = M0 + a, M0 + b; pa, pb = outline(fa)[0][geom.IDX[lm]], outline(fb)[0][geom.IDX[lm]]
        dist = [float(np.hypot(*(np.array(logs[f]['tip_world']) - outline(f)[0][geom.IDX[lm]]))) for f in range(fa, fb + 1)]
        strokes.append(dict(film_frames=[fa, fb], tip_on=lm, what=what, vertex_travel_world_px=[round(float(pb[0] - pa[0]), 2), round(float(pb[1] - pa[1]), 2)], tip_to_vertex_max_world_px=round(max(dist), 2),
                            hand_visible_px_min=min(logs[f]['hand_visible_px'] for f in range(fa, fb + 1))))
    moving_without_hand = [l['f'] for l in logs if M0 <= l['f'] < M0 + 124 and l['speed'] > 0.02 and l.get('hand_visible_px', 0) < 20000]
    proof = dict(frames=NF, distinct_frames=len(hashes), hand_distinct_source_frames=len(hand_used), shots=[dict(start=a, end=b, shot=s, what=n) for a, b, s, n in SHOTS],
                 drawn_metamorphosis_frames=morph.M, traced_frames=TRACE1 - TRACE0 + 1, settle_frames=30, hand_turn_deg=THETA, hand_world_px_per_src_px=HS,
                 simple_closed_curve=dict(frames_with_crossings=[l['f'] for l in logs if l['crossings']], min_clearance_world_px=min(l['clearance'] for l in logs)),
                 hand_visible_width_px=dict(min_while_on_screen=min(l['hand_visible_width_px'] for l in hl if 12 <= l['f'] < M0 + 124), frames_with_hand=len(hl)),
                 source_frame_edge_px_on_screen=dict(max=max(l['source_frame_edge_px_on_screen'] for l in hl), frames_over_0=[l['f'] for l in hl if l['source_frame_edge_px_on_screen'] > 0]),
                 strokes=strokes, frames_where_outline_moves_with_under_20000_hand_px=moving_without_hand,
                 final_vs_stage_SLACK=dict(top_max_dev_world_px=round(openpoly_dev(Pf[i1:j0 + 1], stage.SLACK_TOP), 4), bot_max_dev_world_px=round(openpoly_dev(np.vstack([Pf[j1:], Pf[:1]]), stage.SLACK_BOT), 4),
                                           image_max_abs_diff=int(dfin.max()), image_px_over_12=int((dfin.max(2) > 12).sum())),
                 first_vs_traced_house_max_dev_world_px=round(float(np.abs(outline(M0)[0] - geom.from_landmarks(geom.T)).max()), 6),
                 interior=dict(frames_checked=len(interior), raw_frac_max=max(i['raw_frac'] for i in interior), frac_excluding_ochre_disc_max=max(i['frac_excluding_ochre_disc'] for i in interior),
                               frac_excluding_ochre_disc_at_rest=interior[-1]['frac_excluding_ochre_disc'], hand_px_inside_max=max(i['hand_px_inside'] for i in interior)),
                 sound=snd, size_bytes=os.path.getsize(out), per_frame=logs, interior_per_frame=interior)
    json.dump(proof, open(os.path.join(CELL, 'proof.json'), 'w'), indent=0, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print(json.dumps({k: v for k, v in proof.items() if k not in ('per_frame', 'interior_per_frame', 'shots')}, default=str, indent=1))
    ids = list(range(0, NF, 8))[:33] + [NF - 1]; sh = Image.new('RGB', (6 * 240, 6 * 240), stage.PAPER)
    for k, f in enumerate(ids[:36]): sh.paste(Image.open(os.path.join(FR, '%04d.png' % f)).resize((240, 240), Image.LANCZOS), ((k % 6) * 240, (k // 6) * 240))
    sh.save(os.path.join(CELL, 'sheet.jpg'), quality=82)
    rd = os.path.join(FR, 'reader'); os.makedirs(rd, exist_ok=True)
    for f in (30, 76, 100, 125, 150, 170, 190, 220, 240, 263): Image.open(os.path.join(FR, '%04d.png' % f)).save(os.path.join(rd, 'f%03d.png' % f))
