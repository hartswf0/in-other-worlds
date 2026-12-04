"""Render cell C, the step (card 06): python3 build/render.py [take]   take in H3 (default, the film), H1, H2 (unshown takes -> sources/step/)
Writes clip.mp4 (= scene.mp4), frames-proof/, traces/, sheet.jpg, scene_log.json. No SAM 2: cut-outs are cv2.grabCut + matte (cell A's feet set; this cell's cuff)."""
import sys, os, json, math, subprocess, wave, hashlib
import numpy as np, cv2
from PIL import Image
B = os.path.dirname(os.path.abspath(__file__)); C = os.path.dirname(B); CARD = os.path.abspath(os.path.join(C, '..', '..')); SRC = os.path.join(CARD, 'sources', 'step')
sys.path.insert(0, C); sys.path.insert(0, CARD)
import band, hypotheses, play; from band import st
TAKE = sys.argv[1] if len(sys.argv) > 1 else 'H3'
FEET = os.path.join(CARD, 'cells', 'bank', 'feet'); FJ = json.load(open(os.path.join(FEET, 'feet.json'))); S2W = FJ['src2world']
HAND = os.path.join(CARD, 'cells', 'proposal', 'layers', 'hand')
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4'
SHOT_A = dict(cx=152.0, cy=122.0, zoom=5.0); SHOT_B = dict(cx=161.0, cy=129.0, zoom=8.0)
def shot_of(n): return SHOT_A if n < 40 else SHOT_B if n < play.T_WIDE else st.WIDE
SOLE = json.load(open(os.path.join(C, 'layers', 'sole_profile.json'))); RIGID = SOLE['rigid_prints']
# ---- source frames: only frames where the shoe stands flat (so the print's own motion never contradicts the pose it is given)
def flat(k):
    fr = FJ['frames'][k]; fl = FJ['floor_y_src'][k]; ws = [r['body_bbox'][2] - r['body_bbox'][0] for r in fr.values() if r['ok']]; mw = float(np.median(ws))
    return sorted(int(f) for f, r in fr.items() if r['ok'] and abs(r['body_bbox'][3] - 2 - fl) <= 1.0 and abs(r['body_bbox'][2] - r['body_bbox'][0] - mw) <= 3)
SEQ = {k: flat(k) for k in 'LR'}
def src_frame(k, n, rigid=False):
    s = RIGID if (rigid and k == 'R') else SEQ[k]; m = len(s); i = (n // 2) % (2 * m - 2); i = i if i < m else 2 * m - 2 - i; return s[i]     # each print held 2 frames, ping-pong through the flat set
_sp = {}
def sprite(path):
    if path not in _sp:
        im = cv2.imread(path, -1).astype(np.float32); im[:, :, :3] *= im[:, :, 3:] / 255.0; _sp[path] = im
    return _sp[path]
def put(canvas, spr, M):
    w = cv2.warpAffine(spr, M, (st.W, st.H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = np.clip(w[:, :, 3:] / 255.0, 0, 1); canvas[:] = np.clip(w[:, :, :3], 0, 255) + canvas * (1 - a); return a[:, :, 0]
def M_about(piv_src, world_pt, deg, scale, shot):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th); A = scale * st.S0 * shot['zoom'] * np.array([[c, -s], [s, c]])
    P = np.array(st.cam(world_pt, **shot)); return np.hstack([A, (P - A @ np.array(piv_src, float))[:, None]])
CUFF = json.load(open(os.path.join(C, 'layers', 'cuff.json')))
_piv = {}
def shoe_M(k, f, toe, deg, shot):
    if (k, f) not in _piv:                                       # register every print at its own toe tip: rightmost and lowest opaque pixel of its matte
        a = cv2.imread(os.path.join(FEET, k, '%04d.png' % f), -1)[:, :, 3] > 127; _piv[(k, f)] = (float(np.where(a.any(0))[0].max()) + 1.0, float(np.where(a.any(1))[0].max()) + 1.0)
    return M_about(_piv[(k, f)], toe, deg, S2W, shot)
def cuff_M(ank, knee, shot, leg='R', up=0.0):
    deg = math.degrees(math.atan2(knee[0] - ank[0], -(knee[1] - ank[1]))); d = math.hypot(knee[0] - ank[0], knee[1] - ank[1])
    p = (ank[0] + (up - 1.2) * (knee[0] - ank[0]) / d, ank[1] + (up - 1.2) * (knee[1] - ank[1]) / d)                           # the hem sits at the ankle joint (1.2 world px below it), clear of the vamp
    return M_about(CUFF[leg]['hem_pivot'], p, deg, S2W, shot)
def hand_layer(canvas, n, shot):
    i = max(134, 182 - max(0, n - play.T_WIDE - 1)); h = Image.open(os.path.join(HAND, '%04d.png' % i)).convert('RGBA')
    k = st.S0 * shot['zoom']; s = 0.2 * k; hr = h.resize((int(round(320 * s)), int(round(240 * s))), Image.LANCZOS)
    u = 1 - play.ease((n - play.T_WIDE - 4) / 30.0)                 # the hand comes down to the ochre end from 13 world px up and out (handmade move of the foraged prints)
    sx, sy = st.cam((st.B_BOT[0] + 6.3 + 7.0 * u, st.B_BOT[1] + 1.5 - 13.0 * u), **shot); ox, oy = int(round(sx - 150.0 * s)), int(round(sy - 119.0 * s))
    im = Image.fromarray(canvas.astype(np.uint8)); im.paste(hr, (ox, oy), hr); canvas[:] = np.asarray(im, np.float32); return i
def draw(q, world_name):
    n = q['n']; shot = shot_of(n)
    canvas = np.asarray(st.base(shot=shot, top=q['top'], bot=q['bot']), np.float32)[:, :, ::-1].copy()
    fR, fL = src_frame('R', n, q.get('on_line', False)), (SEQ['L'][4] if q['L_locked'] else src_frame('L', n)); info = dict(n=n, fR=fR, fL=fL)   # one left print while the toe is locked: the planted foot is one print, pivoted
    MR = shoe_M('R', fR, q['R_toe'], q['R_rot'], shot); ML = shoe_M('L', fL, q['L_toe'], q['L_rot'], shot)
    aR = put(canvas, sprite(os.path.join(FEET, 'R', '%04d.png' % fR)), MR)
    paper_line = canvas.copy()
    put(canvas, sprite(os.path.join(C, 'layers', CUFF['R']['file'])), cuff_M(q['R_ankle'], q['R_knee'], shot, 'R', up=62 * S2W))    # the same print again, 62 source px up the shin, under the first: the leg goes on out of frame
    put(canvas, sprite(os.path.join(C, 'layers', CUFF['R']['file'])), cuff_M(q['R_ankle'], q['R_knee'], shot, 'R'))
    aL = put(canvas, sprite(os.path.join(FEET, 'L', '%04d.png' % fL)), ML)
    put(canvas, sprite(os.path.join(C, 'layers', CUFF['L']['file'])), cuff_M(q['L_ankle'], q['L_knee'], shot, 'L', up=62 * S2W))    # the same print again, 62 source px up the shin, under the first: the leg goes on out of frame
    put(canvas, sprite(os.path.join(C, 'layers', CUFF['L']['file'])), cuff_M(q['L_ankle'], q['L_knee'], shot, 'L'))
    if q.get('on_line'):                                         # B33 contact, measured on the rendered pixels: per screen column of the shoe, the paper between its underside and the ink below it
        g = paper_line.mean(2); gaps = []
        for x in np.where(aR.max(0) > 0.5)[0]:
            y = int(np.where(aR[:, x] > 0.5)[0].max()) + 1; col = g[y:y + 160, x]; ink = np.where(col < 90)[0]; col_paper = col > 200
            gaps.append(int(col_paper[:ink[0]].sum()) if len(ink) else 999)
        gaps = np.array(gaps); info['sole_cols'] = int(len(gaps)); info['gap_lt6_frac'] = float((gaps < 6).mean()); info['gap_median'] = float(np.median(gaps)); info['gap_p90'] = float(np.percentile(gaps, 90)); info['gap_max_lt999'] = int(gaps[gaps < 999].max()) if (gaps < 999).any() else None; info['gap_no_ink_frac'] = float((gaps == 999).mean())
    if shot is st.WIDE: info['hand_src'] = hand_layer(canvas, n, shot)
    xs = np.where(aR.max(0) > 0.5)[0]; info['R_shoe_w_px'] = int(xs.max() - xs.min() + 1) if len(xs) else 0
    xl = np.where(aL.max(0) > 0.5)[0]; yl = np.where(aL.max(1) > 0.5)[0]
    info['L_toe_tip_px'] = [int(xl.max()), int(yl.max())] if len(xl) else None
    info['L_pivot_px'] = [float(v) for v in st.cam(q['L_toe'], **shot)]
    out = np.clip(canvas, 0, 255).astype(np.uint8)
    m = st.neck_interior_mask(q['top'], q['bot'], shot); px = out[m][:, ::-1].astype(int)
    if len(px):
        bad = (np.abs(px - np.array(st.PAPER)).max(1) > 18); info['interior_px'] = int(len(px)); info['interior_bad_frac'] = float(bad.mean())
        yy, xx = np.where(m); k = st.S0 * shot['zoom']; wx = (xx - st.W / 2) / k + shot['cx']; wy = (yy - st.H / 2) / k + shot['cy']
        disc = (np.hypot(wx - st.OC[0], wy - st.OC[1]) <= st.OR_ + 0.6) | (wx <= st.CHORD_X + 0.6)
        info['interior_bad_frac_excl_discs'] = float(bad[~disc].mean()) if (~disc).any() else 0.0
    return out, info
if __name__ == '__main__':
    world = hypotheses.worlds()[TAKE]; SNAP = os.path.join(C, 'traces', 'snapshot.json')
    if not os.path.exists(SNAP):                                 # S001: ONE saved world state; every take restores it before frame 0
        b = hypotheses.H3Band(0.0).snapshot(); json.dump(dict(tension=b['tension'], t=b['t'], P=[p.tolist() for p in b['P']], V=[v.tolist() for v in b['V']], sole=None), open(SNAP, 'w'))
    sn = json.load(open(SNAP)); sn['P'] = [np.array(p) for p in sn['P']]; sn['V'] = [np.array(v) for v in sn['V']]; world.restore(sn)
    snap_hash = hashlib.sha256(np.array(world.top() + world.bot()).round(6).tobytes()).hexdigest()[:16]
    recs = play.play(world); film = TAKE == 'H3'
    os.makedirs(os.path.join(C, 'traces'), exist_ok=True); os.makedirs(SRC, exist_ok=True)
    json.dump(dict(world=world.name, take=TAKE, shown_in_film=film, snapshot_sha=snap_hash, input_trace=dict(attempt_1=[play.command(n)[:3] for n in range(play.NFR)], attempt_2_relative=[(lambda c: c[:3])(play.command(play.ATT[1]['t0'] + i)) for i in range(60)], attempt_2_started_at=play.ATT[1]['t0']), frames=recs), open(os.path.join(C, 'traces', 'take_%s.json' % TAKE), 'w'))
    FR = os.path.join(C, 'frames-proof') if film else os.path.join(SRC, 'frames-take-%s' % TAKE); os.makedirs(FR, exist_ok=True)
    silent = os.path.join(SRC, 'silent_%s.mp4' % TAKE)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '960x960', '-r', '24', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'slow', silent], stdin=subprocess.PIPE)
    logs = []; thumbs = []
    for q in recs:
        out, info = draw(q, TAKE); ff.stdin.write(out.tobytes()); info['state'] = q['state']; logs.append(info)
        cv2.imwrite(os.path.join(FR, '%04d.jpg' % q['n']), out, [cv2.IMWRITE_JPEG_QUALITY, 92])
        if q['n'] % 8 == 4: thumbs.append(cv2.resize(out, (240, 240), interpolation=cv2.INTER_AREA))
    ff.stdin.close(); ff.wait()
    rows = [np.hstack(thumbs[i:i + 8] + [np.full((240, 240, 3), 255, np.uint8)] * (8 - len(thumbs[i:i + 8]))) for i in range(0, len(thumbs), 8)]
    cv2.imwrite(os.path.join(C, 'sheet.jpg') if film else os.path.join(C, 'takes', 'sheet_%s.jpg' % TAKE) if os.makedirs(os.path.join(C, 'takes'), exist_ok=True) is None else '', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
    json.dump(dict(take=TAKE, shots=dict(A=SHOT_A, B=SHOT_B, cuts_at=[40, play.T_WIDE]), source_frames=SEQ, per_frame=logs), open(os.path.join(C, 'scene_log.json') if film else os.path.join(C, 'takes', 'log_%s.json' % TAKE), 'w'))
    if film:
        subprocess.run([sys.executable, os.path.join(B, 'sound.py')], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', os.path.join(SRC, 'scene.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', os.path.join(C, 'clip.mp4')], check=True)
        import shutil; shutil.copyfile(os.path.join(C, 'clip.mp4'), os.path.join(C, 'scene.mp4'))
    print(TAKE, 'frames', len(recs), 'R shoe px in close', min(l['R_shoe_w_px'] for l in logs[40:play.T_WIDE]), 'distinct src', len(SEQ['R']), len(SEQ['L']))
