#!/usr/bin/env python3
"""Cell 'cross' (film frames 600-959): picture, sound, state, measurements.  Rerun:  python3 build/cut.py && python3 build/render.py
Needs: state/{x,capture,lamp,line,handover_stuck}.json, cells/stuck/line_stuck.json, cells/round/build/score.py (S020 compiler),
(r2: sources/stuck/b3.wav, the dropped 1942 track, is NOT needed; any later mention of it in this docstring is stale)
sources/stuck/b3.wav (foraged bed, cut by cell 2), layers/ from build/cut.py."""
import os, sys, json, math, wave, subprocess, glob
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = CARD + '/sources/cross'; STATE = CARD + '/state'
sys.path.insert(0, HERE); sys.path.insert(0, CARD + '/cells/round/build')
import sim, score
# r1: no constant is overridden here; sim.py reads build/params.json and this file uses sim as it stands.
NF = 360; F0 = 600; SR = 48000; SPF = 2000
PAPER = np.array([231, 242, 250], np.float32); BLACK = np.array([24, 29, 30], np.float32)   # BGR, from ref/card.png
SHOTS = [(0, 50, 'close'), (50, 96, 'wide'), (96, 104, 'close'), (104, 150, 'junction'), (150, 170, 'close'), (170, 236, 'wide'), (236, 258, 'close'), (258, 312, 'junction'), (312, 360, 'wide')]
# r2 (editor): both returns to the junction are shown in ONE sheet-fixed framing ('junction'): the camera does not follow the boot, so the boot is seen to arrive,
# and either bend onto the old track (first return) or change foot and go across (second return). The second foot is the first boot's cut-out mirrored (one pair), not the other 1922 boot.
ZJ = 0.8; JC = np.array([1560.0, 1080.0]); JM = np.hstack([ZJ * np.eye(2), (np.array([480.0, 480.0]) - ZJ * JC).reshape(2, 1)]); SJ = 1.0
WIDE_M = np.array([[1 / 3, 0, -62.0], [0, 1 / 3, 0.0]]); SHIFT_M = np.array([[1.0, 0, -62.0], [0, 1.0, 0.0]])   # wide shots: the whole sheet at 1/3, moved 62 px left so the skate is whole in frame at the far side of the second loop
WS = 0.62      # scale of the cut-outs in the wide shots (layer px -> frame px): the skate is about 300 px long
def shot_of(f): return [s for s in SHOTS if s[0] <= f < s[1]][0]
ZC = 1.25; ANCHOR = np.array([640.0, 620.0]); KB = 1.2

def load(dirname): return [cv2.imread(p, cv2.IMREAD_UNCHANGED) for p in sorted(glob.glob(f'{SRC}/layers/{dirname}/*.png'))]
SK = load('skate')[11:]; CU = load('cuff')[11:]; B2 = HM = None   # r2 (editor): the second 1922 boot and the hem are no longer drawn (layers moved to cells/cross/superseded/)     # skate frames 345-387 (the first 11 are a printing flicker)
def pp(seq, f):                                         # ping-pong through the cut frames: 2n-2 distinct steps
    n = len(seq); k = f % (2 * n - 2); return seq[k if k < n else 2 * n - 2 - k]
TAIL = np.array([435.0, 192.0]); CUFF_OFF = np.array([230.0, -130.0]); CUFF_PIV = np.array([115.0, 150.0])
TAIL2 = np.array([362.0, 345.0]); HEM_OFF = np.array([300.0, -30.0]); HEM_PIV = np.array([30.0, 20.0])   # r1: the hem hangs from the top of the second boot's shaft (shared pivot), behind it

def stamp(mask, a, b, wa, wb):
    r0, r1 = wa / 2, wb / 2
    cv2.circle(mask, (int(round(b[0] * 16)), int(round(b[1] * 16))), int(round(r1 * 16)), 255, -1, cv2.LINE_AA, 4)
    if a is None: return
    d = b - a; L = np.hypot(*d)
    if L < 0.5 or L > 400: return
    n = np.array([-d[1], d[0]]) / L
    poly = np.array([a + n * r0, b + n * r1, b - n * r1, a - n * r0])
    cv2.fillConvexPoly(mask, np.round(poly * 16).astype(np.int32), 255, cv2.LINE_AA, 4)

def base_mask():
    m = np.zeros((2880, 2880), np.uint8)
    L = json.load(open(STATE + '/line.json')); prev = None
    for s in L:
        if s.get('cell') != 'round': continue
        b = np.array([s['x'], s['y']]);
        stamp(m, prev[0] if prev is not None and prev[2] == s.get('stroke') else None, b, prev[1] if prev is not None else s['width'], s['width']); prev = (b, s['width'], s.get('stroke'))
    S = json.load(open(CARD + '/cells/stuck/line_stuck.json')); prev = None
    for s in S:
        if s.get('on_old_track'): prev = None; continue
        b = np.array([s['x'], s['y']]); stamp(m, prev[0] if prev is not None else None, b, prev[1] if prev is not None else s['width'], s['width']); prev = (b, s['width'])
    return m

_r = np.random.RandomState(9)
TOOTH = cv2.GaussianBlur(_r.uniform(-1, 1, (2880, 2880)).astype(np.float32), (0, 0), 1.6) * 16      # paper tooth, fixed to the sheet (handmade)
TOOTH += cv2.GaussianBlur(_r.uniform(-1, 1, (2880, 2880)).astype(np.float32), (0, 0), 14) * 26

def rotm(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
def aff(Lm, src_pt, dst_pt): return np.hstack([Lm, (np.asarray(dst_pt) - Lm @ np.asarray(src_pt)).reshape(2, 1)])
def over(fr, rgba, M, cover=None):
    w = cv2.warpAffine(rgba, M.astype(np.float64), (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = w[..., 3:4].astype(np.float32) / 255
    fr[:] = fr * (1 - a) + w[..., :3].astype(np.float32) * a
    if cover is not None: np.maximum(cover, a[..., 0], out=cover)

def render(r, outdir=None, write=None, links_label=''):
    """draws every frame in order (ink accumulates); writes those in `write` (None = all). Returns per-frame measurements."""
    rows = r['rows']; mask = base_mask(); meas = []
    cam = rows[0]['heading']; prev = None; h_old = None; hw = np.array([1.0, 0.0])
    fc = r['f_change']; lift = r['lifted_at']
    for f in range(NF):
        q = rows[f]; p = np.array([q['x'], q['y']]); h = q['heading']
        if q['contact']:
            wq = q['width'] if q['mode'] == 'free' else min(q['width'], 56.0 if q['mode'] == 'captured' else 36.0)
            stamp(mask, prev[0] if prev is not None else None, p, prev[1] if prev is not None else wq, wq)
            prev = (p, wq)
        if fc is None or f < fc - 12: cam += 0.16 * sim.angdiff(h, cam)      # r1: from 12 frames before the change of foot the camera heading is held
        if fc is not None and f >= fc - 12: h_old = rows[fc - 1]['heading']
        if write is not None and f not in write: continue
        kind = shot_of(f)[2]; cover = np.zeros((960, 960), np.float32)
        if kind == 'close':
            R = ZC * rotm(math.pi - cam); anc = ANCHOR + np.array(q['shake'])
            M = aff(R, p, anc)
            mk = cv2.warpAffine(mask, M, (960, 960), flags=cv2.INTER_LINEAR)
            tw = cv2.warpAffine(TOOTH, M, (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        elif kind == 'junction':
            M = JM; anc = JM[:, :2] @ p + JM[:, 2]
            mk = cv2.warpAffine(mask, JM, (960, 960), flags=cv2.INTER_AREA)
            tw = cv2.warpAffine(TOOTH, JM, (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        else:
            M = WIDE_M; anc = p / 3 + WIDE_M[:, 2]
            mk = cv2.warpAffine(cv2.resize(mask, (960, 960), interpolation=cv2.INTER_AREA), SHIFT_M, (960, 960))
            tw = cv2.warpAffine(cv2.resize(TOOTH, (960, 960), interpolation=cv2.INTER_AREA) * 2.2, SHIFT_M, (960, 960), borderMode=cv2.BORDER_REFLECT)
        a = (mk.astype(np.float32) / 255)[..., None]
        fr = (PAPER + tw[..., None] * 0.22) * (1 - a) + BLACK * a
        e = q['env']; show1 = True; show2 = False
        if kind == 'junction':
            def boot(pos, hdg, side, wd, f_, lifted=0.0, dip=0.0):
                hv = np.array([math.cos(hdg), math.sin(hdg)]); nv = side * np.array([hv[1], -hv[0]])
                Lw = SJ * np.array([[-hv[0], -nv[0]], [-hv[1], -nv[1]]])
                Ms = aff(Lw, TAIL + np.array([0, 6.0]), JM[:, :2] @ pos + JM[:, 2] + nv * (wd * ZJ / 2 + 4.0 + lifted - 5.0 * dip))
                over(fr, pp(SK, f_), Ms, cover)
                Lc = Ms[:, :2] @ rotm(q['cuff']); Mc = aff(Lc, CUFF_PIV, Ms[:, :2] @ (CUFF_PIV + CUFF_OFF) + Ms[:, 2]); over(fr, pp(CU, f_), Mc, cover)
            if fc is None or f < fc:
                boot(p, h, 1.0, q['width'], f, dip=e)
                if fc is not None and f >= fc - 10:                      # the other foot comes down beside the line, already turned by the foot angle
                    s_ = (f - (fc - 10)) / 10.0; q2 = rows[fc]
                    boot(np.array([q2['x'], q2['y']]), rows[fc - 1]['heading'] + math.radians(sim.FOOT_ANGLE_DEG), -1.0, q2['width'], f + 7, lifted=380.0 * (1 - s_) ** 2); show2 = True
            else:
                t = f - fc + 1; qo = rows[fc - 1]
                if t < 18: boot(np.array([qo['x'], qo['y']]), qo['heading'], 1.0, qo['width'], fc - 1, lifted=5.0 * t + 2.4 * t * t)   # the first foot lifts off while the second is down: both in frame
                else: show1 = False
                boot(p, h, -1.0, q['width'], f + 7, dip=e); show2 = True
        elif kind == 'close':
            yaw = max(-0.7, min(0.7, sim.angdiff(h if (fc is None or f < fc) else h_old, cam)))
            off1 = np.array([0.0, 7.0 * e])
            if fc is not None and f >= fc + 1: t = f - fc; off1 = off1 + np.array([10.0 * t, 5.0 * t + 2.6 * t * t]); show1 = t < 16   # r2 (editor): the first foot lifts away slowly while the second is down, so both boots are in frame together for 15 frames   # the first foot is taken straight out of frame, off the junction
            if lift is not None and f >= lift: show1 = False
            if show1:
                Ms = aff(KB * rotm(yaw - 0.07 * e), TAIL, anc + off1)
                over(fr, pp(SK, f), Ms, cover)
                Lc = Ms[:, :2] @ rotm(q['cuff']); Mc = aff(Lc, CUFF_PIV, Ms[:, :2] @ (CUFF_PIV + CUFF_OFF) + Ms[:, 2])
                over(fr, pp(CU, f), Mc, cover)
            if fc is not None and f >= fc - 10:
                s_ = min(1.0, (f - (fc - 10)) / 10.0); s_ = s_ * s_
                off2 = np.array([-50.0 * (1 - s_), -460.0 * (1 - s_) + 7.0 * e])
                if lift is not None and f >= lift: off2 = off2 + np.array([-10.0, -58.0]) * (f - lift + 1)
                yaw2 = max(-1.2, min(1.2, sim.angdiff(h if f >= fc else h_old + math.radians(sim.FOOT_ANGLE_DEG), cam))) + 0.25 * (1 - s_)
                Mb = aff(KB * rotm(yaw2), TAIL2, anc + off2)
                Lh = Mb[:, :2] @ rotm(q['hem']); Mh = aff(Lh, HEM_PIV, Mb[:, :2] @ (HEM_PIV + HEM_OFF) + Mb[:, 2])
                over(fr, pp(B2, f), Mb, cover); show2 = True   # r2 (editor): the hem flap is no longer drawn; it read as a detached square of cloth
        elif q['foot'] == 'first' and q['contact']:
            hv = np.array([math.cos(h), math.sin(h)]); nv = np.array([hv[1], -hv[0]])            # outward normal of the clockwise lobe
            Lw = WS * np.array([[-hv[0], -nv[0]], [-hv[1], -nv[1]]])
            Ms = aff(Lw, TAIL + np.array([0, 6.0]), anc + nv * (q['width'] / 6 + 9.0))
            over(fr, pp(SK, f), Ms, cover)
            Lc = Ms[:, :2] @ rotm(q['cuff']); Mc = aff(Lc, CUFF_PIV, Ms[:, :2] @ (CUFF_PIV + CUFF_OFF) + Ms[:, 2]); over(fr, pp(CU, f), Mc, cover)
        elif q['foot'] == 'second' and (lift is None or f < lift + 16):
            # the second boot glides up the outside of the ring's line (the ring runs anticlockwise, so its outside is on the blade's right; the cut-out is mirrored for that) and is lifted away outwards
            if lift is None or f < lift: hw = np.array([math.cos(h), math.sin(h)])
            hv = hw; nv = np.array([-hv[1], hv[0]])
            Lw = WS * np.array([[-hv[0], -nv[0]], [-hv[1], -nv[1]]])
            away = nv * 34.0 * max(0, f - lift + 1) if lift is not None else 0.0
            Mb = aff(Lw, TAIL2 + np.array([0, 4.0]), anc + nv * (q['width'] / 6 + 8.0) + away)
            Lh = Mb[:, :2] @ rotm(q['hem']); Mh = aff(Lh, HEM_PIV, Mb[:, :2] @ (HEM_PIV + HEM_OFF) + Mb[:, 2])
            Mb = aff(Lw, TAIL + np.array([0, 6.0]), anc + nv * (q['width'] / 6 + 9.0) + away)
            over(fr, pp(SK, f + 7), Mb, cover); Lc = Mb[:, :2] @ rotm(q['cuff']); Mc = aff(Lc, CUFF_PIV, Mb[:, :2] @ (CUFF_PIV + CUFF_OFF) + Mb[:, 2]); over(fr, pp(CU, f + 7), Mc, cover); show2 = True   # r2 (editor): same boot, mirrored; no hem
        fr = fr * q['lamp']
        xs = np.nonzero(cover.max(0) > 0.5)[0]
        meas.append(dict(f=f, film=f + F0, shot=kind, body_width_px=int(xs.max() - xs.min() + 1) if len(xs) else 0, lamp=round(q['lamp'], 4), boot1=bool(show1 and kind == 'close'), boot2=show2))
        if outdir:
            cv2.imwrite(f'{outdir}/{f:04d}.png', np.clip(fr, 0, 255).astype(np.uint8))
            if kind == 'wide': cv2.imwrite(f'{outdir}/cover_{f:04d}.png', (cover * 255).astype(np.uint8))
    return meas, mask

BED = CARD + '/sources/cross/bed_e3bb83b5.wav'
def get_bed():
    if not os.path.exists(BED):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/home/user/hartswf0/cineosis-lab/lab/clips/e3bb83b5-32cd-56ae-a49f-b377cc6853f2.mp4', '-vn', '-ac', '1', '-ar', str(SR), BED], check=True)
def wav_read(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    return x, w.getframerate()
def click(dur, f_hz, dec, noise, seed):
    m = int(dur * SR); tt = np.arange(m) / SR; rr = np.random.default_rng(seed)
    return (np.sin(2 * np.pi * f_hz * tt) * (1 - noise) + rr.normal(0, 1, m) * noise) * np.exp(-tt / dec)

def sound(r):
    n = NF * SPF; rows = r['rows']; get_bed()
    nibs = json.load(open(STATE + '/nibs.json')); nibs['skate'] = sim.NIB
    loc = [dict(s, frame=s['frame'] - F0, i=i) for i, s in enumerate(r['ink'])]
    tone = score.render_tone(loc, n, nibs)                                    # S020: cell 1's compiler, mapping A, same score as the picture
    up = lambda key: np.interp(np.arange(n) / SPF, np.arange(NF) + 0.5, [q[key] for q in rows])
    tg = up('tone_gain'); ev = up('env'); spd = up('speed'); con = np.interp(np.arange(n) / SPF, np.arange(NF) + 0.5, [1.0 if q['contact'] else 0.0 for q in rows])
    arc = np.cumsum(spd) / SPF
    g = score._grain(arc / 1.1); g = g - np.convolve(g, np.ones(40) / 40, 'same')                # the sheet's tooth read at the blade's speed
    scrape = g * (0.05 + 0.55 * np.minimum(ev, 1.0) ** 1.5) * np.minimum(1.5, spd / 20) * con       # one envelope: the same one that moves the body
    knock = np.zeros(n)
    def place(x, at, gain):
        a = int(at); b = min(n, a + len(x)); knock[a:b] += x[:b - a] * gain
    if r['f_change'] is not None: place(click(0.40, 150, 0.08, 0.15, 60) + 0.7 * click(0.40, 1500, 0.02, 0.6, 61), r['f_change'] * SPF, 0.7)
    if r['cross'] is not None and r['cross'].get('foot') == 'second': place(click(0.16, 1900, 0.016, 0.5, 62), r['cross']['f'] * SPF, 0.55)
    # r1: the 1942 track is dropped (cell 2 found speech-like statistics in it). Bed = the same foraged stretch cell 2 now uses:
    # optical-track surface noise from 'Going Steady?' (1951), clip 5.0-6.5 s, laid forward, backward, forward. Checked in measure.py (speech_check).
    gs, sr = wav_read(BED); assert sr == SR
    q0 = gs[int(5.0 * SR):int(6.5 * SR)].copy(); pal = []; cur = q0
    while sum(len(x) for x in pal) < n + len(q0): pal.append(cur); cur = cur[::-1]
    bed = np.concatenate(pal)[len(q0) // 2:len(q0) // 2 + n].copy(); bed *= 0.035 / (np.sqrt((bed ** 2).mean()) + 1e-9)
    stems = dict(tone=tone * tg, scrape=scrape * 0.30 * tg, knock=knock, bed=bed)
    mix = sum(stems.values()); mix *= min(1.0, 0.97 / np.abs(mix).max())
    return mix, stems, loc, nibs

def encode(frames_dir, wav, out, crf=27):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', frames_dir + '/%04d.png']
    if wav: cmd += ['-i', wav, '-c:a', 'aac', '-b:a', '128k', '-shortest']
    subprocess.run(cmd + ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', str(crf), '-preset', 'slow', out], check=True)

if __name__ == '__main__':
    FR = SRC + '/frames-cross'; os.makedirs(FR, exist_ok=True)
    for p in glob.glob(FR + '/*.png'): os.remove(p)
    r = sim.run()
    meas, mask = render(r, FR)
    cv2.imwrite(SRC + '/final_mask.png', mask)
    mix, stems, loc, nibs = sound(r)
    w = wave.open(SRC + '/cross_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    np.savez_compressed(SRC + '/stems.npz', **stems)
    encode(FR, SRC + '/cross_mix.wav', CELL + '/clip.mp4')
    json.dump(dict(rows=r['rows'], events=r['events'], capture=r['capture'], cross=r['cross'], crossings=r['crossings'], ring_capture=r['ring_capture'], f_change=r['f_change'], lifted_at=r['lifted_at'], shots=SHOTS,
                   params=dict(file='build/params.json', values=sim.PAR, RATIO=sim.RATIO, PHI=sim.PHI, A=sim.A, B=sim.B, OMEGA0=sim.OMEGA0, WN=sim.WN, ZETA=sim.ZETA, foot_angle_deg=sim.FOOT_ANGLE_DEG, pushes=[p for p in sim.PUSHES if p < NF], theta_c=sim.THETA_C)),
              open(CELL + '/oscillator_state.json', 'w'))
    json.dump(r['ink'], open(CELL + '/line_cross.json', 'w'))
    json.dump(meas, open(CELL + '/frame_measures.json', 'w'))
    # controls: links off (kept as a clip), exception off at the second arrival (kept as frames for the pair sheet)
    FR2 = SRC + '/frames-links-off'; os.makedirs(FR2, exist_ok=True)
    r_off = sim.run(links=False); render(r_off, FR2, write=set(range(236, 312)))
    for i, f in enumerate(range(236, 312)): os.replace(f'{FR2}/{f:04d}.png', f'{FR2}/n{i:04d}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', FR2 + '/n%04d.png', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '27', CELL + '/control_links_off.mp4'], check=True)
    FR3 = SRC + '/frames-switch-off'; os.makedirs(FR3, exist_ok=True)
    r_no = sim.run(switch_second=False); render(r_no, FR3, write=set(range(264, 312)))
    json.dump(dict(rows=r_no['rows'], events=r_no['events']), open(SRC + '/switch_off_state.json', 'w'))
    print('rendered', len(meas))
