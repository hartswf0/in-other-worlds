#!/usr/bin/env python3
"""Card 01, The Threshold: the film, assembled as one piece from the four cells' pre-encode frames, layers and sound.

Run:  python3 build/film.py            (then build/proofs.py)

What the editor does here (all of it in this file):
  * joins the cells with hard cuts only (no blend frames are ever computed);
  * re-stages ONE man through the whole film: the hinged puppet of cell knock (B2 Reiniger rig, cells/knock/build/world.py)
    replaces the held stand-in still in cell twins and is added to cells call and law. Every pose he takes is committed
    through World.move() (pixel collider against the disc), and every knock is a World.knock() call whose contact pose
    is computed, not keyed. In each run of the push he knocks once, on the same schedule in run A and in run B.
  * builds the coda: registered mark, lens and ring side empty, the man knocks once more at the same rim point (118 deg),
    is stopped, holds; hard cut to the mark alone with the card's own type (a matte of ref/card.png, Lanczos).
  * mixes one sound track: the four cells' tracks end to end, plus handmade dead knocks for the man's added knocks.
Nothing here is generated imagery; no type before the end card; no dissolve; no grading.
"""
import hashlib, json, math, os, subprocess, sys, wave
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(CARD, 'cells', 'knock', 'build'))
import world as w                                    # the knock cell's rig, collider and contract (read, not edited)

SRC = os.path.join(CARD, 'sources'); OUT = os.path.join(SRC, 'film'); os.makedirs(OUT, exist_ok=True)
KEY = os.path.join(CARD, 'frames-film'); os.makedirs(KEY, exist_ok=True)
W = H = 960; FPS = 24; SR = 48000
PAPER = np.array([251, 243, 234], np.float32); BLACK = np.array([28, 28, 26], np.float32)
G = json.load(open(os.path.join(CARD, 'ref', 'geometry.json')))['stage_px']
DISC = (G['disc']['c'][0], G['disc']['c'][1], G['disc']['r'])
RING_REG = G['ring_registered']['c']; RING_R = G['ring_registered']['r']; LINE = float(G['ring_registered']['stroke'])

# ---------- segments (film frames) ----------
SEG = [('knock', 0, 288), ('twins', 288, 624), ('call', 624, 960), ('law', 960, 1296), ('coda', 1296, 1440), ('endcard', 1440, 1536)]
NF = 1536
TW = {'prelude': (0, 72), 'A': (72, 204), 'B': (204, 336)}

# ---------- handmade stage (same analytic edges as cells twins and law) ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def dist(cx, cy): return np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
def fill(cx, cy, r): return np.clip(r - dist(cx, cy) + 0.5, 0, 1)
def line(cx, cy, r, wd=LINE): return np.clip(wd / 2 - np.abs(dist(cx, cy) - r) + 0.5, 0, 1)
DISC_A = fill(*DISC)

def stage(ring_c=None, ring_in_front=True):
    """paper, disc with the lens held out, ring line, the disc's lost edge kept as a line. BGR float."""
    img = np.empty((H, W, 3), np.float32); img[:] = PAPER[::-1]
    def over(col, a): img[:] = img * (1 - a[..., None]) + col[::-1] * a[..., None]
    if ring_c is None:
        over(BLACK, DISC_A); return img
    ring_int = fill(ring_c[0], ring_c[1], RING_R - LINE / 2)
    lens = DISC_A * ring_int if ring_in_front else np.zeros_like(DISC_A)
    over(BLACK, DISC_A * (1 - lens))
    over(BLACK, line(ring_c[0], ring_c[1], RING_R))
    if ring_in_front: over(BLACK, line(DISC[0], DISC[1], DISC[2] - LINE / 2) * ring_int)
    return img

# ---------- the man: one pose track for the whole film ----------
KT = json.load(open(os.path.join(CARD, 'cells', 'knock', 'trace.json')))
XS = [dict(s['pose']) for s in KT['exposure_sheet']]
REST = XS[0]                                           # stands; attends
KSEQ = XS[8:34]                                        # head lifts ... wind-up, strike, KNOCK 1 (26 exposures; contact is the last)

def tip_of(p): return w.transforms(p)[1]['tip']
def lp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def ease(u): return u * u * (3 - 2 * u)

def build_track(world, contact):
    """Returns {film_frame: pose} for frames 288..1439, and a list of knock events. 12 poses/s: one pose per 2 frames."""
    tr = {}; ev = []
    def put(f0, poses):
        for i, p in enumerate(poses):
            tr[f0 + 2 * i] = p; tr[f0 + 2 * i + 1] = p
    # cell twins: prelude at rest; in each run the same schedule: rest, then the knock sequence, contact at run frame 108, hold.
    put(288, [REST] * 36)
    for name in ('A', 'B'):
        f0 = 288 + TW[name][0]
        seq = [REST] * 29 + KSEQ[:-1] + [contact] * (66 - 29 - 25)
        assert len(seq) == 66
        put(f0, seq); ev.append({'what': 'knock', 'segment': 'twins run ' + name, 'film_frame': f0 + 2 * (29 + 25)})
    # cell call: still on the edge; the fist comes off and the arm falls; at the first whistle his head lifts; later it sinks.
    b = dict(contact); n = (math.cos(math.radians(118.0)), math.sin(math.radians(118.0)))
    ct = tip_of(contact); off = (ct[0] + 14 * n[0], ct[1] + 14 * n[1]); hang = tip_of(dict(REST, torso=0.5, neck=5.0, elev=-13, flex=-3))
    seq = []
    for e in range(168):
        if e <= 5: p = dict(contact)
        elif e <= 8: p = w.ik(b, lp(ct, off, ease((e - 5) / 3)))
        elif e <= 15: u = (e - 8) / 7; p = w.ik(b, lp(off, hang, u * u))
        elif e <= 18: u = ease((e - 15) / 3); p = dict(b, elev=-13 + 9 * u, flex=-3 - 7 * u)
        else: p = dict(b, elev=-4, flex=-10)
        if e <= 12: p['neck'] = 5.0; p['torso'] = 0.5
        elif e <= 18: p['neck'] = 5.0 + 9.0 * ease((e - 12) / 6); p['torso'] = 0.5
        elif e <= 60: p['neck'] = 14.0; p['torso'] = 0.5
        elif e <= 68: u = ease((e - 60) / 8); p['neck'] = 14.0 - 23.0 * u; p['torso'] = 0.5 - 2.5 * u
        else: p = dict(REST)
        seq.append(p)
    put(624, seq)
    put(960, [REST] * 168)                             # cell law: he stands
    # coda: stands; the same knock once more; stopped; holds on the edge until the cut.
    seq = [REST] * 10 + KSEQ[:-1] + [contact] * (72 - 10 - 25)
    assert len(seq) == 72
    put(1296, seq); ev.append({'what': 'knock', 'segment': 'coda', 'film_frame': 1296 + 2 * 35})
    return tr, ev

_cache = {}
def man_layer(p):
    k = json.dumps(p, sort_keys=True)
    if k not in _cache:
        ls, pts, gaps = w.layers(p, 'wide')
        body = np.zeros((H, W, 4), np.float32)
        for part in ('head', 'torso', 'upper', 'forearm'):
            l = ls[part]; body = l + body * (1 - l[..., 3:4] / 255.0)
        _cache[k] = (body, max(gaps.values()))
    return _cache[k]

# ---------- cell frames (pre-encode PNGs written by the cells' own renderers) ----------
def cell_frame(cell, i):
    if cell == 'knock': p = os.path.join(SRC, 'knock', 'frames-out', 'e_%03d.png' % (i // 2))
    else: p = os.path.join(SRC, cell, 'frames-render', 'f%04d.png' % i)
    im = cv2.imread(p, cv2.IMREAD_COLOR); assert im is not None and im.shape == (H, W, 3), p
    return im

def decoded(cell):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(CARD, 'cells', cell, 'scene.mp4'), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                       capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)

# ---------- handmade sound ----------
def resonator(burst, f0, tau, dur=0.35):
    t = np.arange(int(dur * SR)) / SR
    return np.convolve(burst, np.exp(-t / tau) * np.sin(2 * np.pi * f0 * t))

def dead_knock(rng):
    """same generator as cell knock: 4 ms noise burst through damped resonators at 88 and 171 Hz, plus a 2 ms tick."""
    n = int(0.004 * SR); b = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.0012 * SR))
    y = resonator(b, 88, 0.030) + 0.45 * resonator(b, 171, 0.014)
    tick = np.convolve(rng.standard_normal(int(0.002 * SR)), np.ones(24) / 24); y[:len(tick)] += 2.0 * tick
    return y / np.abs(y).max()

def read_wav(p):
    f = wave.open(p); assert f.getnchannels() == 1 and f.getframerate() == SR and f.getsampwidth() == 2, p
    return np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def main():
    log = {'film': 'card 01 The Threshold', 'frames': NF, 'fps': FPS, 'segments': [], 'checks': {}}
    # ---- the man's contact pose, computed again here by the contract call (not copied) ----
    Wd = w.World(); h0 = Wd.hash(); Wd.move(dict(REST))
    base = dict(XS[28])                                # torso 0.5, neck 5.0: the stance he knocks from in cell knock
    K = Wd.knock('man', 'disc', 118.0, 'fist', base)
    assert K['result'] == 'stopped_at_edge', K['result']
    contact = dict(K['contact_pose'])
    d = max(abs(contact[k] - XS[33][k]) for k in ('torso', 'neck', 'elev', 'flex'))
    log['checks']['coda_contact_pose_vs_cell_knock_trace_e33_max_deg'] = d; assert d < 0.01
    ENTER = Wd.enter('man', 'disc')
    track, events = build_track(Wd, contact)
    # commit every pose through the collider, in film order
    committed = {}; rejected = []; prev = None
    for f in range(288, 1440):
        p = track[f]
        if p is not prev:
            q, res = Wd.move(p)
            if res == 'rejected': rejected.append(f)
            last = q
        committed[f] = last; prev = p
    assert not rejected, rejected
    disc_mask = w.disc_mask('wide')
    distinct = {}
    for f in range(288, 1440): distinct.setdefault(json.dumps(committed[f], sort_keys=True), f)
    max_in_disc = 0; max_gap = 0.0
    for k, f in distinct.items():
        body, gap = man_layer(committed[f]); max_in_disc = max(max_in_disc, int(((body[..., 3] > 0) & disc_mask).sum())); max_gap = max(max_gap, gap)
    log['checks'].update({'man_distinct_poses_outside_cell_knock': len(distinct), 'man_matte_px_inside_disc_max': max_in_disc,
                          'man_joint_gap_px_max': max_gap, 'man_moves_rejected': len(rejected), 'enter(man,disc)': ENTER['result'],
                          'world_hash_unchanged_by_enter': ENTER['state_before'] == ENTER['state_after'], 'disc_mask_sha256': Wd.disc_sha(),
                          'disc_mask_sha256_equals_cell_knock': Wd.disc_sha() == KT['disc_mask_sha256_final']})
    assert max_in_disc == 0 and max_gap < 1e-6

    # ---- twins stand-in man: the region to give back to the stage ----
    sm = cv2.imread(os.path.join(CARD, 'cells', 'twins', 'layers', 'man', 'man_held.png'), -1)
    sa = np.zeros((H, W), np.float32); x, y = -70, 960 - 430; hh, ww = sm.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + ww, W), min(y + hh, H)
    sa[y0:y1, x0:x1] = sm[y0 - y:y1 - y, x0 - x:x1 - x, 3] / 255.0
    standin = sa > 0
    plain = stage(None)                                 # paper and disc only: what lies under the stand-in
    t0 = cell_frame('twins', 0).astype(np.float32)
    # outside the stand-in the twins renderer and this stage must agree on paper and disc (ring excluded)
    far = (~cv2.dilate(standin.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)) & (xx < 600)
    log['checks']['stage_vs_twins_frame0_max_abs_diff_left_of_x600'] = float(np.abs(t0 - plain)[far].max())

    # ---- end card: the card's own type, as a matte of the plate crop ----
    card = cv2.imread(os.path.join(CARD, 'ref', 'card.png'), cv2.IMREAD_COLOR)
    s = 960 / card.shape[0]
    big = cv2.resize(card, (int(round(card.shape[1] * s)), 960), interpolation=cv2.INTER_LANCZOS4)
    xo = int(round((big.shape[1] - 960) / 2)); big = big[:, xo:xo + 960]
    lum = big.astype(np.float32).mean(2); pl = float(np.median(lum))
    ta = np.clip((pl - lum) / (pl - float(BLACK.mean())), 0, 1); ta = np.clip((ta - 0.06) / 0.94, 0, 1)
    rows = np.zeros((H, 1), np.float32)
    for a, b in ((10, 40), (230, 340)): rows[int(a * s):int(b * s)] = 1          # header; wordmark and sentence (geometry.json 'type')
    ta = ta * rows
    reg = stage(RING_REG, True)
    endcard = reg * (1 - ta[..., None]) + BLACK[::-1] * ta[..., None]
    cv2.imwrite(os.path.join(KEY, 'type_matte.png'), (ta * 255).astype(np.uint8))

    # ---- picture ----
    vid = os.path.join(OUT, 'video.mp4')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '960x960', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-g', '48', vid], stdin=subprocess.PIPE)
    keep = {0, 360, 492, 468, 600, 623, 491, 1295, 1296, 1366, 1439, 1440, 1535}
    kept = {}; under_man = {'call': 0, 'law': 0}; sha_frames = hashlib.sha256()
    dec = {c: decoded(c) for c in ('knock', 'twins', 'call', 'law')}; cellcheck = {}
    for name, a, b in SEG:
        for f in range(a, b):
            i = f - a
            if name in ('knock', 'twins', 'call', 'law'):
                im = cell_frame(name, i)
                if i % 12 == 0:
                    dd = float(np.abs(im.astype(np.int16) - dec[name][i].astype(np.int16)).mean()); cellcheck.setdefault(name, []).append(dd)
                im = im.astype(np.float32)
                if name == 'twins': im[standin] = plain[standin]
            elif name == 'coda': im = reg.copy()
            else: im = endcard.copy()
            if f in committed and name != 'endcard':
                body, _ = man_layer(committed[f]); al = body[..., 3:4] / 255.0
                if name in under_man:
                    m = body[..., 3] > 0
                    under_man[name] = max(under_man[name], int((np.abs(im[m] - PAPER[::-1]).max(1) > 12).sum()) if m.any() else 0)
                im = body[..., :3] + im * (1 - al)
            out = np.clip(im + 0.5, 0, 255).astype(np.uint8)
            if f in keep: kept[f] = out.copy(); cv2.imwrite(os.path.join(KEY, 'pre_%04d.png' % f), out)
            sha_frames.update(out.tobytes()); enc.stdin.write(out.tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    log['checks']['cell_png_vs_cell_scene_mp4_mean_abs_diff_max'] = {k: max(v) for k, v in cellcheck.items()}
    log['checks']['px_under_man_not_paper_max'] = under_man
    log['checks']['runA_first_vs_runB_first_pre_encode_max_abs_diff'] = int(np.abs(kept[360].astype(np.int16) - kept[492].astype(np.int16)).max())
    log['checks']['pre_encode_frames_sha256'] = sha_frames.hexdigest()

    # ---- sound: one track ----
    parts = [read_wav(os.path.join(SRC, 'knock', 'sound.wav'))] + [read_wav(os.path.join(CARD, 'cells', c, 'build', 'sound.wav')) for c in ('twins', 'call', 'law')]
    assert [len(p) for p in parts] == [288 * 2000, 336 * 2000, 336 * 2000, 336 * 2000]
    N = NF * SR // FPS; mix = np.zeros(N); pos = 0
    for p in parts: mix[pos:pos + len(p)] = p; pos += len(p)
    rng = np.random.default_rng(190141)                 # seed for the editor's handmade knocks
    snd = []
    for ev in events:
        g = 0.50 if ev['segment'] == 'coda' else 0.36
        y = dead_knock(rng) * g; i0 = ev['film_frame'] * SR // FPS; mix[i0:i0 + len(y)] += y
        snd.append(dict(ev, sound='dead knock (handmade)', peak=g, t=ev['film_frame'] / FPS))
    # coda: cloth, one short swish per pose change, level from joint travel (as in cell knock), nothing after the knock
    noise = rng.standard_normal(6 * SR); F = np.fft.rfft(noise); fr = np.fft.rfftfreq(len(noise), 1 / SR)
    F[(fr < 500) | (fr > 3200)] = 0; cloth = np.fft.irfft(F, len(noise)); cloth /= np.abs(cloth).max(); env = np.zeros(len(noise))
    for f in range(1298, 1366, 2):
        pa, pb = committed[f - 2], committed[f]
        mv = abs(pb['elev'] - pa['elev']) + abs(pb['flex'] - pa['flex']) + 4 * abs(pb['torso'] - pa['torso']) + abs(pb['neck'] - pa['neck'])
        if mv > 0.01:
            i0 = (f - 1296) * SR // FPS; n = int(0.09 * SR); t = np.arange(n) / SR
            env[i0:i0 + n] += min(1.0, mv / 40.0) * np.exp(-t / 0.03) * (1 - np.exp(-t / 0.004))
    mix[1296 * 2000:1296 * 2000 + len(noise)] += 0.055 * cloth * env
    peak = float(np.abs(mix).max()); assert peak < 0.99, peak
    wavp = os.path.join(OUT, 'sound.wav')
    wf = wave.open(wavp, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); wf.close()
    film = os.path.join(CARD, 'film.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', wavp, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '112k', '-ac', '2',
                    '-movflags', '+faststart', film], check=True)
    cv2.imwrite(os.path.join(CARD, 'poster.jpg'), kept[600], [cv2.IMWRITE_JPEG_QUALITY, 90])

    # ---- film trace: what every frame range was rendered from ----
    def rng_poses(a, b):
        outp = []; lastk = None
        for f in range(a, b, 2):
            if f not in committed: continue
            k = json.dumps(committed[f], sort_keys=True)
            outp.append({'film_frame': f, 'pose': {kk: (round(v, 3) if not isinstance(v, str) else v) for kk, v in committed[f].items()}, 'new': k != lastk}); lastk = k
        return outp
    for name, a, b in SEG:
        log['segments'].append({'segment': name, 'film_frames': [a, b], 't': [a / FPS, b / FPS],
                                'picture_from': ({'knock': 'sources/knock/frames-out/e_%03d.png (each exposure twice), written by cells/knock/build/02_film.py from cells/knock/trace.json',
                                                  'twins': 'sources/twins/frames-render/f%04d.png, written by cells/twins/build/03_render.py from cells/twins/trace.json; stand-in man region returned to the stage, puppet composited',
                                                  'call': 'sources/call/frames-render/f%04d.png, written by cells/call/build/03_render.py from cells/call/trace.json; puppet composited',
                                                  'law': 'sources/law/frames-render/f%04d.png, written by cells/law/build/04_render.py from cells/law/trace.json; puppet composited',
                                                  'coda': 'build/film.py stage() registered + puppet from World.knock()/World.move()',
                                                  'endcard': 'build/film.py stage() registered + type matte of ref/card.png'}[name]),
                                'man_poses': rng_poses(a, b)})
    log['man'] = {'rig': 'cells/knock/layers + cells/knock/build/world.py (B2)', 'knock_call': {k: v for k, v in K.items() if k != 'failed_traversal'},
                  'failed_traversal': K['failed_traversal'], 'enter_call': ENTER, 'events': snd, 'world_hash_initial': h0, 'world_hash_final': Wd.hash()}
    log['sound'] = {'file': 'sources/film/sound.wav', 'sha256': sha(wavp), 'peak': peak,
                    'parts': ['sources/knock/sound.wav', 'cells/twins/build/sound.wav', 'cells/call/build/sound.wav', 'cells/law/build/sound.wav'],
                    'added': snd, 'coda_cloth': 'band-limited noise 500-3200 Hz, 90 ms per pose change, frames 1298-1364', 'seed': 190141}
    log['inputs_sha256'] = {p: sha(os.path.join(CARD, p)) for p in ['cells/knock/trace.json', 'cells/twins/trace.json', 'cells/call/trace.json', 'cells/law/trace.json',
                                                                   'cells/knock/scene.mp4', 'cells/twins/scene.mp4', 'cells/call/scene.mp4', 'cells/law/scene.mp4', 'ref/card.png', 'ref/geometry.json']}
    json.dump(log, open(os.path.join(CARD, 'film_trace.json'), 'w'), indent=1)
    print(json.dumps(log['checks'], indent=1)); print('size', os.path.getsize(film))


if __name__ == '__main__':
    main()
