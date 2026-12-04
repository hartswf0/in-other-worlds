#!/usr/bin/env python3
"""Cell CALL, card 01: render.  Draws exactly what trace.json says, on the shared stage; writes clip.mp4 (= scene.mp4).
Body rule per pixel, every frame: outside the ring's circle -> photographic cut-out; inside the ring and outside the disc ->
drawn contour of that frame's matte; inside the lens (disc AND ring interior) -> nothing, and no sound.
Run: python3 build/02_runtime.py && python3 build/03_render.py
"""
import cv2, numpy as np, json, os, hashlib, subprocess, wave, math, sys
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
FR = os.path.join(CELL, '..', '..', 'sources', 'call', 'frames-render'); os.makedirs(FR, exist_ok=True)
W = H = 960; FPS = 24; SR = 48000
PAPER = np.array([251, 243, 234], np.float32); BLACK = np.array([28, 28, 26], np.float32)
DISC = (407.6, 404.1, 228.9); RING = (621.3, 397.1, 216.7); LINE = 4.0
MAN = '--man' in sys.argv            # REPAIR r1: the knocker (a held still from cell twins) is left out by default; --man puts him back
CHILD_K = 1.15; CHILD_CY = 365.0; WOMAN_M = 184.0 / 150.0   # REPAIR r1: women 184 px tall (were 115), child lower

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dD = np.sqrt((xx - DISC[0]) ** 2 + (yy - DISC[1]) ** 2); dR = np.sqrt((xx - RING[0]) ** 2 + (yy - RING[1]) ** 2)
DISC_A = np.clip(DISC[2] - dD + 0.5, 0, 1)
RING_LINE = np.clip(LINE / 2 - np.abs(dR - RING[2]) + 0.5, 0, 1)
IN_RING = dR < RING[2]; IN_DISC = dD < DISC[2]
LENS = IN_RING & IN_DISC                                   # drawn by nobody: what is left when the disc is held out
LOST_EDGE = np.clip(LINE / 2 - np.abs(dD - DISC[2]) + 0.5, 0, 1) * IN_RING
def arc_x(y): return RING[0] - math.sqrt(max(RING[2] ** 2 - (y - RING[1]) ** 2, 0.0))

def stage(lens_open):
    a = DISC_A.copy()
    if lens_open: a[IN_RING] = 0                           # the ring is in front: the black is held out of the overlap
    img = PAPER[None, None] * (1 - a[..., None]) + BLACK[None, None] * a[..., None]
    return img
def lines(img, lens_open):
    l = np.maximum(RING_LINE if lens_open else RING_LINE * (1 - DISC_A), LOST_EDGE if lens_open else 0)
    return img * (1 - l[..., None]) + BLACK[None, None] * l[..., None]

def place(layer, x, y):
    """Translate only (integer px) an RGBA float layer to full frame."""
    rgb = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)
    h, w = layer.shape[:2]; x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 > x0 and y1 > y0:
        rgb[y0:y1, x0:x1] = layer[y0 - y:y1 - y, x0 - x:x1 - x, :3]; a[y0:y1, x0:x1] = layer[y0 - y:y1 - y, x0 - x:x1 - x, 3]
    return rgb, a
def load(path, scale):
    im = cv2.imread(path, -1)
    im = cv2.resize(im, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    out = im.astype(np.float32); out[..., :3] = out[..., 2::-1]; out[..., 3] /= 255.0
    return out
K5 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
def contour(a):
    m = (a > 0.5).astype(np.uint8)
    return (cv2.dilate(m, K5) - cv2.erode(m, K5)).astype(np.float32)        # ~4 px line from this frame's matte outline

# ---------------- clips (nested): child frames, women's walk cycles
CI = json.load(open(os.path.join(CELL, 'layers', 'child', 'index.json')))
def child_pose(frame):
    f = int(round(min(max(frame, 1), 154))); d = CI[str(f)]; k = CHILD_K
    # contact constraint: once the hand is up, the hand tip sits on the lens's left edge (3 px short of the line)
    ff = max(f, 56); hs = [CI[str(g)]['hand_src'] for g in range(max(56, ff - 3), min(154, ff + 3) + 1)]
    hx = float(np.median([h[0] for h in hs])); hy = float(np.median([h[1] for h in hs]))
    cx = arc_x(CHILD_CY + k * hy) - 3 + k * hx
    lay = load(os.path.join(CELL, 'layers', 'child', 'c%04d.png' % f), k / 1.6)
    # (r0 trimmed a scrap of lit door here by rule; r1 masks the door in 01_matte.py instead)
    return lay, cx - k * d['src_box'][2], CHILD_CY + k * d['src_box'][1], (cx - k * hx, CHILD_CY + k * hy)

WI = {n: json.load(open(os.path.join(CELL, 'layers', n, 'index.json'))) for n in ('dark', 'light')}
WF = sorted(int(k) for k in WI['dark'])
def legs(n, f):
    d = WI[n][str(f)]; im = cv2.imread(os.path.join(CELL, 'layers', n, '%s%04d.png' % (n[0], f)), -1)[..., 3]
    h = im.shape[0]; return cv2.resize(im[int(h * 0.68):], (48, 32)).astype(np.float32) / 255
def find_loop(n):
    L = {f: legs(n, f) for f in WF}; best = None
    for a in WF[:20]:
        for b in range(a + 22, min(a + 44, WF[-1] - 2)):
            e = sum(np.abs(L[a + i] - L[b + i]).mean() for i in range(3))
            if best is None or e < best[0]: best = (e, a, b)
    return best
LOOPS = {n: find_loop(n) for n in ('dark', 'light')}
def woman_pose(n, phase, x, y, scale):
    e, a, b = LOOPS[n]; f = a + int(round(phase * 2.5)) % (b - a)
    d = WI[n][str(f)]; m = WOMAN_M * scale
    lay = load(os.path.join(CELL, 'layers', n, '%s%04d.png' % (n[0], f)), m)
    r = d['rect_src']; bx = d['src_box']; s = d['scale'] * m
    ax = ((r[0] + r[2]) / 2 - bx[0]) * s; ay = (r[3] - bx[1]) * s
    return lay, x - ax, y - ay, f

def render(trace='trace.json', FR=FR, t0=0, t1=10 ** 9, logname='render_log.json'):
    tr = json.load(open(os.path.join(CELL, trace)))
    man = None
    mp = os.path.join(CELL, '..', 'twins', 'layers', 'man', 'man_held.png')
    if MAN and os.path.exists(mp):
        m = cv2.imread(mp, -1).astype(np.float32); m[..., :3] = m[..., 2::-1]; m[..., 3] /= 255; man = place(m, -70, 960 - 430)
    log = []; lens_body_px = 0
    for row in tr['ticks']:
        t = row['tick']; lo = row['lens_open']
        if not t0 <= t < t1: continue
        img = stage(lo)
        photo_ok = ~IN_RING if lo else np.ones((H, W), bool)          # where a body may be a photograph
        cont_ok = IN_RING & ~IN_DISC if lo else np.zeros((H, W), bool)  # where a body may only be a line
        bodies = []
        for n in ('dark', 'light'):
            a = row[n]; lay, px, py, f = woman_pose(n, a['phase'], a['x'], a['y'], a['scale']); bodies.append((n, lay, px, py, f))
        lay, px, py, hand = child_pose(row['child']['frame']); bodies.append(('child', lay, px, py, int(round(row['child']['frame']))))
        conts = np.zeros((H, W), np.float32); rec = {}
        for n, lay, px, py, f in bodies:
            rgb, al = place(lay, px, py)
            if n == 'child': al = al * IN_DISC                        # clipped by the disc as by a window
            ap = al * photo_ok
            img = img * (1 - ap[..., None]) + rgb * ap[..., None]
            conts = np.maximum(conts, contour(al) * cont_ok)
            drawn = (ap > 0.02) | (contour(al) * cont_ok > 0)
            lens_body_px += int((drawn & LENS).sum()) if lo else 0
            rec[n] = dict(src_frame=f, x=round(float(px), 1), y=round(float(py), 1), photo_px=int((ap > 0.5).sum()),
                          contour_px=int((contour(al) * cont_ok > 0).sum()), matte_px_in_lens_not_drawn=int(((al > 0.5) & LENS).sum()) if lo else 0)
        img = img * (1 - conts[..., None]) + BLACK[None, None] * conts[..., None]
        img = lines(img, lo)
        if man is not None: img = img * (1 - man[1][..., None]) + man[0] * man[1][..., None]
        out = np.clip(img + 0.5, 0, 255).astype(np.uint8)[..., ::-1]
        for k in (0, 1): cv2.imwrite(os.path.join(FR, 'f%04d.png' % ((t - t0) * 2 + k)), out)
        log.append(dict(tick=t, **rec))
    json.dump(dict(loops={n: dict(err=float(v[0]), start=v[1], end=v[2]) for n, v in LOOPS.items()}, lens_body_px_drawn=lens_body_px, ticks=log),
              open(os.path.join(CELL, logname), 'w'), indent=0)
    return tr, lens_body_px

# ---------------- sound: foraged whistle (the word, twice, same samples) + handmade footsteps and one hand pat
def sound(tr, stem_dir=None, out=None, evname='sound_events.json'):
    stem_dir = stem_dir or os.path.join(CELL, 'stems'); out = out or os.path.join(HERE, 'sound.wav')
    n = len(tr['ticks']) * SR // 12
    word = np.fromfile(os.path.join(HERE, 'whistle_word.pcm'), np.int16)
    wst = np.zeros(n, np.int16); spans = []
    for e in tr['events']:
        if e['kind'] == 'utterance':
            i = e['tick'] * SR // 12; j = min(n, i + len(word)); wst[i:j] = word[:j - i]; spans.append([i, j, e['id']])
    rng = np.random.RandomState(1938)
    def step(f0, dur, hp, gain):
        m = int(dur * SR); tt = np.arange(m) / SR; nz = rng.randn(m)
        y = np.zeros(m); b1 = 2 * math.exp(-math.pi * 90 / SR) * math.cos(2 * math.pi * f0 / SR); b2 = -math.exp(-2 * math.pi * 90 / SR)
        for i in range(m):                                           # damped two-pole resonator driven by a short noise burst
            y[i] = nz[i] * math.exp(-tt[i] * 90) + (b1 * y[i - 1] if i > 0 else 0) + (b2 * y[i - 2] if i > 1 else 0)
        y += 0.5 * nz * np.exp(-tt * 400)                            # heel click
        if hp: y = y - np.convolve(y, np.ones(48) / 48, 'same')      # thinner: the low body of the step removed
        return gain * y / np.abs(y).max()
    fst = np.zeros(n); events = []
    prev = {'light': None, 'dark': None}
    for row in tr['ticks']:
        for who, f0 in (('light', 210.0), ('dark', 150.0)):
            a = row[who]; k = int(a['phase'] // 5)
            if prev[who] is not None and k != prev[who] and a['state'] in ('walk', 'slow', 'cross'):
                side = a['side']; ev = dict(tick=row['tick'], who=who, side=side, audible=side != 'lens')
                if side != 'lens':
                    thin = side == 'ring'
                    y = step(f0, 0.09 if thin else 0.16, thin, (0.10 if thin else 0.26) * a['scale'] ** 2)
                    i = row['tick'] * SR // 12; fst[i:i + len(y)] += y[:max(0, n - i)]
                    ev.update(thin=thin, gain=round((0.10 if thin else 0.26) * a['scale'] ** 2, 4))
                events.append(ev)
            prev[who] = k
    for e in tr['events']:
        if e['kind'] == 'transition' and e['agent'] == 'child' and e['to'] == 'touch':
            y = step(320.0, 0.05, False, 0.12); i = e['tick'] * SR // 12; fst[i:i + len(y)] += y; events.append(dict(tick=e['tick'], who='child', what='hand pat', audible=True))
    mix = np.clip(wst.astype(np.float64) / 32768 * 3.2 + fst, -1, 1)
    def wr(path, x):
        w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes()); w.close()
    os.makedirs(stem_dir, exist_ok=True)
    wr(os.path.join(stem_dir, 'whistle.wav'), wst); wr(os.path.join(stem_dir, 'footsteps.wav'), (fst * 32767).astype(np.int16))
    wr(out, (mix * 32767).astype(np.int16))
    json.dump(dict(whistle_spans=spans, word_sha256=hashlib.sha256(word.tobytes()).hexdigest(), whistle_gain_in_mix=3.2, events=events),
              open(os.path.join(CELL, evname), 'w'), indent=0)

def encode(frames, wav, out, ss=None, t=None):
    cut = (['-ss', '%.4f' % ss, '-t', '%.4f' % t] if ss is not None else [])
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(frames, 'f%04d.png')] + cut + ['-i', wav,
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-shortest', out])

if __name__ == '__main__':
    tr, lb = render(); sound(tr)
    out = os.path.join(CELL, 'clip.mp4')
    encode(FR, os.path.join(HERE, 'sound.wav'), out)
    subprocess.check_call(['cp', out, os.path.join(CELL, 'scene.mp4')])
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'select=not(mod(n\\,21)),scale=320:-1,tile=4x4', '-frames:v', '1', os.path.join(CELL, 'sheet.jpg')])
    # REPAIR r1 (optional item): the other outcome, filmed. Profile 2 (only the dark woman's utilities changed), ticks 26-74 = 4.0 s:
    # both arrive, both consent, both go into the lens. Same code, same layers, same whistle; a spare take for the editor, not part of clip.mp4.
    FR2 = FR + '-profile2'; os.makedirs(FR2, exist_ok=True)
    tr2, lb2 = render('trace_profile2.json', FR2, 26, 74, 'render_log_profile2.json')
    w2 = os.path.join(HERE, 'sound_profile2.wav'); sound(tr2, os.path.join(CELL, 'stems', 'profile2'), w2, 'sound_events_profile2.json')
    encode(FR2, w2, os.path.join(CELL, 'otherwise-profile2.mp4'), 26 / 12.0, 48 / 12.0)
    print('loops', LOOPS, 'lens body px drawn', lb, lb2, os.path.getsize(out))
