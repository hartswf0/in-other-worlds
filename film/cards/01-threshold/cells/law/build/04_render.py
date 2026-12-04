#!/usr/bin/env python3
"""Cell LAW, card 01: FALLING OTHERWISE. Frames are rendered from the executed simulation (sim.py) and written to trace.json.
B5  multiplane scene graph: disc z=0, body z=0.5, lens paper z=1 (it is the overlap of the planes either side), ring z=2;
    screen shift = c(t) * z, |c| <= 6 px (ring <= 12 px); the body passes behind the lens plane; depth sets air level.
S084 the law is shown only by what the body does after the boy acts; --control renders the visualization-only twin.
S239 fixed-rule branch (A, theta 0) then alternative-rule branch (B, theta turned by the boy), same launch, same frames.
S217 the outcome found outside the precommitted classes is filmed with the second body (the car).
Run: python3 build/04_render.py            -> frames, trace.json, build/sound.wav, clip.mp4, scene.mp4
     python3 build/04_render.py --control  -> control/ (visualization-only vs controllable, two angles)"""
import cv2, numpy as np, json, os, sys, math, hashlib, subprocess, wave
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); sys.path.insert(0, HERE); import sim
FR = os.path.join(CELL, '..', '..', 'sources', 'law', 'frames-render'); os.makedirs(FR, exist_ok=True)
W = H = 960; FPS = 24; LINE = 4.0
PAPER = np.array([251, 243, 234], np.float32); BLACK = np.array([28, 28, 26], np.float32)
DISC = sim.DISC; RX, RY, RR = sim.RING
Z = {'disc': 0.0, 'body': 0.5, 'lens_paper': 1.0, 'ring': 2.0}; CMAX = 6.0
MARK_DEG0, MARK_L, MARK_W = -20.0, 44.0, 12.0   # BRANCH B: the ring's mark: starts 20 degrees below 3 o'clock (degrees counter-clockwise on screen; kept off row 397, where 05_tests.py measures the ring line), length and width in px
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def dist(cx, cy): return np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
def fill(cx, cy, r): return np.clip(r - dist(cx, cy) + 0.5, 0, 1)
def line(cx, cy, r, w=LINE): return np.clip(w / 2 - np.abs(dist(cx, cy) - r) + 0.5, 0, 1)
DISC_A = fill(*DISC); DISC_HASH = hashlib.sha256(DISC_A.tobytes()).hexdigest()
K5 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
def contour(m): m = (m > 0.5).astype(np.uint8); return (cv2.dilate(m, K5) - cv2.erode(m, K5)).astype(np.float32)

# ---------- cut-outs ----------
DIDX = json.load(open(os.path.join(CELL, 'layers', 'diver', 'index.json')))
DPOSES = [f for f in sorted(int(k) for k in DIDX) if f <= 447]          # 46 frames of the dive
def load_body(d, f=None):
    if d == 'diver':
        im = cv2.imread(os.path.join(CELL, 'layers', 'diver', 'd%04d.png' % f), -1); m = cv2.imread(os.path.join(CELL, 'layers', 'diver', 'm%04d.png' % f), 0)
        an = DIDX[str(f)]['anchor']
    else:
        im = cv2.imread(os.path.join(CELL, 'layers', 'car', 'car.png'), -1); m = cv2.imread(os.path.join(CELL, 'layers', 'car', 'car_matte.png'), 0)
        im = cv2.rotate(im, cv2.ROTATE_90_COUNTERCLOCKWISE); m = cv2.rotate(m, cv2.ROTATE_90_COUNTERCLOCKWISE)   # the car is laid along its travel (quarter turn of the paper scrap)
        im = cv2.resize(im, None, fx=0.8, fy=0.8, interpolation=cv2.INTER_AREA); m = cv2.resize(m, None, fx=0.8, fy=0.8, interpolation=cv2.INTER_AREA)
        ys, xs = np.nonzero(m > 127); an = [float(xs.mean()), float(ys.mean())]
    return {'rgb': im[..., 2::-1].astype(np.float32), 'a': im[..., 3].astype(np.float32) / 255, 'm': (m > 127).astype(np.float32), 'c': contour(m / 255.), 'an': an}
BODIES = {f: load_body('diver', f) for f in DPOSES}; CAR = load_body('car')
_bp = list(range(165, 194, 2)); BOY_POSES = _bp + _bp[-2:0:-1];   # 15 clean mattes, there and back
BOY_SCALE = 0.5; ALPHA0 = 28.0; FOOT_R = RR - 14
def load_boy(f):
    im = cv2.imread(os.path.join(CELL, 'layers', 'boy', 'b%04d.png' % f), -1)
    a = cv2.resize(im[..., 3], None, fx=BOY_SCALE, fy=BOY_SCALE, interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    ys, xs = np.nonzero(a > 0.5); bot = ys.max(); fx = float(np.nonzero(a[bot - 5:bot + 1] > 0.5)[1].mean())
    return a, (fx, float(bot))
BOYS = {f: load_boy(f) for f in BOY_POSES}
def place(layer, x, y):
    out = np.zeros((H, W) + layer.shape[2:], np.float32); h, w = layer.shape[:2]; x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 > x0 and y1 > y0: out[y0:y1, x0:x1] = layer[y0 - y:y1 - y, x0 - x:x1 - x]
    return out
def boy_matte(pose, theta, c):
    a, foot = BOYS[pose]; al = math.radians(ALPHA0)
    fxs, fys = RX + FOOT_R * math.sin(al), RY + FOOT_R * math.cos(al)          # stands on the rim, upright under the ring's law at theta 0
    up = place(a, fxs - foot[0], fys - foot[1]); t = math.radians(theta); co, si = math.cos(t), math.sin(t)
    # rigid turn with the ring about its centre: (0,1) -> (sin t, cos t), the same matrix that turns the law
    M = np.array([[co, si, RX - co * RX - si * RY + Z['ring'] * c], [-si, co, RY + si * RX - co * RY]], np.float32)
    return cv2.warpAffine(up, M, (W, H), flags=cv2.INTER_LINEAR)

def composite(c, theta, boy_pose, body=None):
    """c = camera drift (px per unit depth); body = (cutout, world x, world y) or None. Returns frame, record."""
    rcx = RX + Z['ring'] * c
    ring_int = fill(rcx, RY, RR - LINE / 2); lens = DISC_A * ring_int; ring_only = ring_int * (1 - DISC_A)
    img = np.empty((H, W, 3), np.float32); img[:] = PAPER
    def over(rgb, a):
        nonlocal img; img = img * (1 - a[..., None]) + (rgb if rgb.ndim == 3 else rgb[None, None, :]) * a[..., None]
    order = ['paper', 'disc(holdout lens)']
    over(BLACK, DISC_A * (1 - lens))
    rec = {'photo_px': 0.0, 'contour_px': 0.0, 'held_out_px': 0.0}
    if body is not None:
        b, wx, wy = body; px, py = wx + Z['body'] * c - b['an'][0], wy - b['an'][1]
        A = place(b['a'], px, py); RGB = place(b['rgb'], px, py); C = place(b['c'], px, py); Mm = place(b['m'], px, py)
        over(RGB, A * (1 - ring_int)); order.append('body photograph (holdout ring interior)')
        rec = {'photo_px': round(float((A * (1 - ring_int)).sum()), 1), 'contour_px': round(float((C * ring_only).sum()), 1),
               'held_out_px': round(float((A * lens).sum()), 1), 'matte_px_in_lens': round(float((Mm * lens).sum()), 1), 'matte_px': round(float(Mm.sum()), 1),
               'draw_xy': [int(round(px)), int(round(py))]}
    over(BLACK, line(rcx, RY, RR)); order.append('ring line')
    # BRANCH B: one handmade mark fixed to the ring line (a bar standing outward from it), turned by the same theta as the law.
    # It lies wholly outside the ring's interior, so it can never be in the lens; where the ring line runs inside the disc it is black on black.
    ph = math.radians(MARK_DEG0 + theta); ux, uy = math.cos(ph), -math.sin(ph)
    al_ = (xx - rcx) * ux + (yy - RY) * uy; pe_ = np.abs(-(xx - rcx) * uy + (yy - RY) * ux)
    mark = np.clip(MARK_W / 2 - pe_ + 0.5, 0, 1) * np.clip(al_ - (RR - LINE / 2) + 0.5, 0, 1) * np.clip(RR + MARK_L - al_ + 0.5, 0, 1)
    over(BLACK, mark); order.append('ring mark (rotates with the ring)')
    rec['mark_deg'] = round(MARK_DEG0 + theta, 3); rec['mark_px_in_ring_interior'] = round(float((mark * ring_int).sum()), 2); rec['mark_px_on_paper'] = round(float((mark * (1 - DISC_A)).sum()), 1)
    over(BLACK, line(DISC[0], DISC[1], DISC[2] - LINE / 2) * ring_int); order.append('lost edge')
    bm = boy_matte(boy_pose, theta, c); bc = contour(bm)
    over(BLACK, bc * ring_only); order.append('boy contour (ring interior only)')
    rec['boy_contour_px'] = round(float((bc * ring_only).sum()), 1); rec['boy_px_outside_ring'] = round(float((bm * (1 - ring_int)).sum()), 1)
    rec['boy_px_in_lens'] = round(float((bm * lens).sum()), 1)
    if body is not None: over(BLACK, C * ring_only); order.append('body contour (ring interior only)')
    ys, xs = np.nonzero(lens > 0.5)
    rec.update({'order': order, 'lens_area': round(float(lens.sum()), 1), 'lens_centroid_x': round(float(xs.mean()), 3), 'ring_cx': round(rcx, 3), 'disc_layer_sha': DISC_HASH})
    return np.clip(img + 0.5, 0, 255).astype(np.uint8), rec

# ---------- timeline ----------
N = 336; SPEED = 275.0; STEP_DEG = 10.0
A0, A_LEN = 12, 84; T1_0, T1_STEPS = 112, 9; B0, B_LEN = 158, 78; T2_0, T2_STEPS = 238, 13; C0, C_LEN = 280, 54
CAR_STATE = (1010.0, 375.0, -350.0, 0.0)
def tri(k, n): u = k / float(n); return max(0.0, 1 - abs(2 * u - 1)) if 0 <= u <= 1 else 0.0
def cam(f):
    for s0, n in ((A0, 78), (B0, 78), (C0, 48)):
        if s0 <= f < s0 + n: k = ((f - s0) // 3) * 3; return round(CMAX * tri(k, n), 3)       # stepped at 8 positions a second
    return 0.0
def schedule():
    """The boy's act drives the rule: theta is a function of the walking poses he has made."""
    st = []; theta = 0.0; walked = 0; pose_i = 0
    for f in range(N):
        act = None
        for t0, steps in ((T1_0, T1_STEPS), (T2_0, T2_STEPS)):
            if t0 <= f < t0 + steps * 3:
                k = f - t0
                if k % 2 == 0: pose_i += 1; act = 'walk_pose'                     # 12 poses a second
                if k % 3 == 0: theta += STEP_DEG; walked += 1; act = (act + '+' if act else '') + 'ring_step'   # 8 ring steps a second, only while he walks
        st.append({'frame': f, 'theta_deg': theta, 'boy_pose': BOY_POSES[pose_i % len(BOY_POSES)], 'boy_act': act, 'ring_steps_total': walked, 'cam_c': cam(f)})
    return st
def body_track(theta, state, n, every):
    tr, edge = sim.run(theta, state); out = []
    for k in range(n):
        ks = (k // every) * every; i = min(int(round(ks / FPS / sim.DT)), len(tr) - 1); r = tr[i]
        out.append({'k': k, 't_sim': round(r[0], 4), 'x': round(r[1], 3), 'y': round(r[2], 3), 'vx': round(r[3], 3), 'vy': round(r[4], 3), 'region': r[5]})
    return out, sim.seq(tr), edge

def hand_path(k, n):
    """visualization-only control: the body is moved by hand along a drawn path (three hand-set points, quadratic Bezier). No law."""
    P = [(255.0, 250.0), (640.0, 150.0), (830.0, 640.0)]; u = min(((k // 2) * 2) / float(n), 1.0)
    return tuple((1 - u) ** 2 * P[0][i] + 2 * u * (1 - u) * P[1][i] + u * u * P[2][i] for i in (0, 1))

def synth(trace):
    sr = 48000; n = N * sr // FPS; rng = np.random.RandomState(1933)
    def band(lo, hi, m):
        x = rng.randn(m); X = np.fft.rfft(x); fq = np.fft.rfftfreq(m, 1 / sr); X[(fq < lo) | (fq > hi)] = 0; y = np.fft.irfft(X, m); return y / np.abs(y).max()
    air = band(350, 2600, n); gain = np.zeros(n); spf = sr // FPS
    LEVEL = {'D': 0.40, 'P': 0.65, 'R': 1.0, 'L': 0.0}        # depth sets the level: disc plane far, field between, ring plane near; nothing in the lens
    for fr in trace:
        b = fr.get('body')
        g = 0.0 if not b else LEVEL[b['region']] * min(math.hypot(b['vx'], b['vy']) / 700.0, 1.0) * (1.0 if b['on_screen'] else 0.0)
        fr['air_gain'] = round(g, 4); gain[fr['frame'] * spf:(fr['frame'] + 1) * spf] = g
    ker = np.ones(240) / 240; gain = np.convolve(gain, ker, 'same')                      # 5 ms ramps, no clicks
    for fr in trace:                                                                     # hard silence in the lens after smoothing
        if fr.get('body') and fr['body']['region'] == 'L': gain[fr['frame'] * spf:(fr['frame'] + 1) * spf] = 0
    out = air * gain * 0.5
    m = int(0.115 * sr); env = np.minimum(np.arange(m) / 200.0, 1) * np.exp(-np.arange(m) / (0.045 * sr)) * (1 + 0.5 * np.sin(2 * np.pi * 37 * np.arange(m) / sr))
    for fr in trace:
        if fr['boy_act'] and 'ring_step' in fr['boy_act'] and fr['boy_audible']:
            s = fr['frame'] * spf; out[s:s + m] += band(1500, 6500, m) * env * 0.33
    return np.clip(out, -1, 1), sr

def main(control=False):
    sch = schedule(); thA = 0.0; thB = sch[B0]['theta_deg']; thC = sch[C0]['theta_deg']
    trA, seqA, edA = body_track(thA, sim.launch(SPEED), A_LEN, 2); trB, seqB, edB = body_track(thB, sim.launch(SPEED), B_LEN, 2)
    trC, seqC, edC = body_track(thC, CAR_STATE, C_LEN, 3)
    if control:
        os.makedirs(os.path.join(CELL, 'control'), exist_ok=True); res = {}; tiles = {}
        for mode in ('controllable', 'visualization_only'):
            for th in (0.0, thB):
                tr, _, _ = body_track(th, sim.launch(SPEED), B_LEN, 2); hs = []; row = []
                for k in range(0, B_LEN, 6):
                    pose = DPOSES[min(k // 2, len(DPOSES) - 1)]
                    xy = (tr[k]['x'], tr[k]['y']) if mode == 'controllable' else hand_path(k, B_LEN)
                    # the control keeps the boy and ring picture fixed so that only the body's response to the angle is compared
                    img, _ = composite(0.0, 0.0, BOY_POSES[0], (BODIES[pose], xy[0], xy[1]))
                    hs.append(hashlib.sha256(img.tobytes()).hexdigest()); row.append(cv2.resize(img, (240, 240), interpolation=cv2.INTER_AREA))
                res['%s_theta%g' % (mode, th)] = hs; tiles[(mode, th)] = np.hstack(row)
                cv2.imwrite(os.path.join(CELL, 'control', '%s_theta%g.jpg' % (mode, th)), tiles[(mode, th)][..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 80])
        ctl = {'frames_k': list(range(0, B_LEN, 6)), 'angles': [0.0, thB], 'hashes': res,
               'controllable_changes_with_angle': res['controllable_theta0'] != res['controllable_theta%g' % thB],
               'n_controllable_frames_differing': sum(a != b for a, b in zip(res['controllable_theta0'], res['controllable_theta%g' % thB])),
               'visualization_only_changes_with_angle': res['visualization_only_theta0'] != res['visualization_only_theta%g' % thB]}
        json.dump(ctl, open(os.path.join(CELL, 'control', 'control.json'), 'w'), indent=1)
        print('control: controllable changes', ctl['controllable_changes_with_angle'], ctl['n_controllable_frames_differing'], '| viz-only changes', ctl['visualization_only_changes_with_angle']); return
    trace = []
    for fr in sch:
        f = fr['frame']; body = None; b = None
        for name, s0, n, tr, kind, every in (('A_fixed_rule', A0, A_LEN, trA, 'diver', 2), ('B_alternative_rule', B0, B_LEN, trB, 'diver', 2), ('C_transfer_second_body', C0, C_LEN, trC, 'car', 3)):
            if s0 <= f < s0 + n:
                k = f - s0; r = dict(tr[k]); r['branch'] = name; r['kind'] = kind
                if kind == 'diver': r['pose_src_frame'] = DPOSES[min(k // 2, len(DPOSES) - 1)]; cut = BODIES[r['pose_src_frame']]
                else: cut = CAR
                r['law_theta_deg'] = {'A_fixed_rule': thA, 'B_alternative_rule': thB, 'C_transfer_second_body': thC}[name]
                body = (cut, r['x'], r['y']); b = r
        img, rec = composite(fr['cam_c'], fr['theta_deg'], fr['boy_pose'], body)
        if b: b['on_screen'] = (rec['photo_px'] + rec['contour_px'] + rec['held_out_px']) > 0; b['drawn_px'] = round(rec['photo_px'] + rec['contour_px'], 1)
        fr['body'] = b; fr['render'] = rec; fr['boy_audible'] = rec['boy_contour_px'] > 0
        fr['planes'] = {p: round(Z[p] * fr['cam_c'], 3) for p in Z}; fr['ring_law'] = [round(v, 4) for v in sim.ring_law(fr['theta_deg'])]
        cv2.imwrite(os.path.join(FR, 'f%04d.png' % f), img[..., ::-1]); trace.append(fr)
    snd, sr = synth(trace)
    with wave.open(os.path.join(HERE, 'sound.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((snd * 32767).astype(np.int16).tobytes())
    out = {'cell': 'law', 'state_type': 'force law per region + option space', 'fps': FPS, 'n_frames': N,
           'scene_graph': {'planes_z': Z, 'camera': 'drift c(t) px per unit depth, |c|<=%g, stepped every 3 frames, 0 outside the falls' % CMAX, 'screen_shift': 'c * z, horizontal'},
           'laws': {'disc': [0, sim.G], 'lens': [0, 0], 'paper': [0, sim.G], 'ring': 'disc law turned by theta_deg (counter-clockwise on screen)'},
           'launch': {'point': sim.P0, 'direction_deg': -33, 'speed': SPEED, 'state': sim.launch(SPEED)}, 'car_launch': CAR_STATE,
           'branches': {'A_fixed_rule': {'theta': thA, 'frames': [A0, A0 + A_LEN - 1], 'seq': seqA, 'exit': edA}, 'B_alternative_rule': {'theta': thB, 'frames': [B0, B0 + B_LEN - 1], 'seq': seqB, 'exit': edB},
                        'C_transfer_second_body': {'theta': thC, 'frames': [C0, C0 + C_LEN - 1], 'seq': seqC, 'exit': edC}},
           'rule_changes': [{'frames': [T1_0, T1_0 + T1_STEPS * 3 - 1], 'by': 'boy walks the rim', 'turn_deg': T1_STEPS * STEP_DEG}, {'frames': [T2_0, T2_0 + T2_STEPS * 3 - 1], 'by': 'boy walks the rim', 'turn_deg': T2_STEPS * STEP_DEG}],
           'frames': trace}
    json.dump(out, open(os.path.join(CELL, 'trace.json'), 'w'))
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(FR, 'f%04d.png'), '-i', os.path.join(HERE, 'sound.wav'),
                           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'slow', '-c:a', 'aac', '-b:a', '128k', '-shortest', os.path.join(CELL, 'clip.mp4')])
    import shutil; shutil.copy(os.path.join(CELL, 'clip.mp4'), os.path.join(CELL, 'scene.mp4'))
    print('A', seqA, edA, '| B', thB, seqB, edB, '| C', thC, seqC, edC)
if __name__ == '__main__': main('--control' in sys.argv)
