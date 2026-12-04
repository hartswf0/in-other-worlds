#!/usr/bin/env python3
"""Card 09, The Loop: assembly (montage editor).
One film from the four cells' own frames and stems plus the editor's coda (film frames 1272-1439).
Hard cuts only. The line in the coda is the film's own ink mask as left by cell 4 (never redrawn).
Rerun:  python3 build/stuck_render.py; python3 build/cross_restage.py; python3 build/film.py   then   python3 build/measure.py
Reads git-ignored sources/ (cell frames, stems, masks): rebuild the cells first if sources/ is empty.
Segmentation everywhere is cv2.grabCut + alpha matte; no SAM model is installed (B30 not run)."""
import os, sys, json, math, wave, subprocess, hashlib, glob, shutil
import numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = CARD + '/sources'; ED = SRC + '/edit'; FR = ED + '/frames-film'; R2 = ED + '/r2'   # r2 (branch A promoted): cells 2 and 3 come from build/stuck_render.py and build/cross_restage.py, which write under sources/edit/r2/
sys.path.insert(0, CARD + '/cells/round/build')
import score                                           # S020 compiler written by cell 1; used unchanged
FPS = 24; SR = 48000; SPF = 2000; NF = 1440
PAPER = np.array([231, 242, 250], np.float32); BLACK = np.array([24, 29, 30], np.float32)   # BGR, ref/geometry.json
CELLS = [('round', 0, 264, SRC + '/round/frames-main', SRC + '/round/mix.wav'),
         ('stuck', 264, 336, R2 + '/frames-stuck', R2 + '/stuck_mix.wav'),
         ('cross', 600, 360, R2 + '/frames-cross', R2 + '/cross_mix.wav'),
         ('mend', 960, 312, SRC + '/mend/frames-mend', SRC + '/mend/mend_mix.wav')]
CODA0 = 1272
# coda shots (film frames): the last body leaves in a close shot, the camera reads the line back to the crossing, whole sheet at card scale
C_SPIDER = (1272, 1320); C_TRAVEL = (1320, 1368); C_CARD = (1368, 1440)

def rotm(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
def aff(Lm, src_pt, dst_pt): return np.hstack([Lm, (np.asarray(dst_pt, float) - Lm @ np.asarray(src_pt, float)).reshape(2, 1)])
def over(fr, rgba, M, cover):
    w = cv2.warpAffine(rgba, M, (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = (w[..., 3:4].astype(np.float32) / 255); a = np.clip((a - 0.25) / 0.5, 0, 1)        # hard paper edge, as in cell 4
    fr[:] = fr * (1 - a) + w[..., :3].astype(np.float32) * a; np.maximum(cover, a[..., 0], out=cover)
def tooth():
    r = np.random.RandomState(9)                       # the same handmade paper tooth as cells 3 and 4 (same seed, same recipe)
    t = cv2.GaussianBlur(r.uniform(-1, 1, (2880, 2880)).astype(np.float32), (0, 0), 1.6) * 16
    t += cv2.GaussianBlur(r.uniform(-1, 1, (2880, 2880)).astype(np.float32), (0, 0), 14) * 26
    return t
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
def rd(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; w.close(); return x
def smooth(t): t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def card_view(mask):
    """whole sheet at card scale: the ink's bounding box is mapped, uniformly, onto the card mark's box (ref/geometry.json frame_960)."""
    g = json.load(open(CARD + '/ref/geometry.json')); k = g['frame_960']['scale']; b = g['mark_bbox_card_px']
    ys, xs = np.nonzero(mask > 127); bw = xs.max() - xs.min() + 1
    s = (b['w'] * k) / bw
    c_src = [(xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2]; c_dst = [(b['x0'] + b['x1']) / 2 * k, (b['y0'] + b['y1']) / 2 * k]
    return aff(s * np.eye(2), c_src, c_dst), s

def coda(mask, TOOTH):
    """returns frames (list of BGR uint8), per-frame measures, and the camera's reading of the line (score samples for S020)."""
    hm = json.load(open(CARD + '/state/handover_mend.json'))
    sm = json.load(open(CARD + '/cells/mend/layers/mattes.json'))['spider']['frames']
    spd = [(m['src'], cv2.imread(f"{CARD}/cells/mend/layers/spider/{m['src']:04d}.png", cv2.IMREAD_UNCHANGED)) for m in sm]
    spd = [(k, im) for k, im in spd if im is not None]                                  # all kept mattes in source order (41 loaded, 27 distinct used): off the line no reach band is needed
    lc = json.load(open(CARD + '/cells/cross/line_cross.json'))
    hx = json.load(open(CARD + '/cells/cross/handover_cross.json'))
    frames = []; meas = []
    # ---- shot 1: close, static. The spider steps off the line onto bare paper and walks out of frame.
    body0 = np.array(hm['nib']['body'], float); SS = 1.9
    cam = body0 + np.array([170.0, -150.0]); M1 = aff(np.eye(2), cam, [480.0, 480.0])
    hd0 = np.array([0.094, -0.996]); hd1 = np.array([0.80, -0.60])                      # from 'up the outside of the loop' (handover heading) turning away from the line
    pos = body0.copy(); ang_s = None; trav = 0.0
    mk1 = cv2.warpAffine(mask, M1, (960, 960), flags=cv2.INTER_LINEAR); tw1 = cv2.warpAffine(TOOTH, M1, (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    base1 = (PAPER + tw1[..., None] * 0.22) * (1 - (mk1 / 255.0)[..., None]) + BLACK * (mk1 / 255.0)[..., None]
    for f in range(C_SPIDER[0], C_SPIDER[1]):
        k = f - C_SPIDER[0]; u = smooth(k / 14.0)
        hd = hd0 * (1 - u) + hd1 * u; hd /= np.hypot(*hd)
        v = 11.0 + 18.0 * smooth(k / 16.0)                                              # handover speed 11 sheet px/frame, quickening once off the line
        step = v * (0.75 + 0.25 * math.sin(2 * math.pi * trav / 54.0))                  # gait: the body surges once per stride
        pos = pos + hd * step; trav += step
        fr = base1.copy(); cover = np.zeros((960, 960), np.float32)
        idx = int(trav / 12.0) % len(spd); src_k, img = spd[idx]
        ang = math.atan2(hd[0], -hd[1]); ang_s = ang if ang_s is None else ang_s + 0.3 * (ang - ang_s)
        over(fr, img, aff(SS * rotm(ang_s + 0.05 * math.sin(2 * math.pi * trav / 54.0)), [170.0, 175.0], M1[:, :2] @ pos + M1[:, 2]), cover)
        xs = np.nonzero(cover.max(0) > 0.5)[0]
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
        meas.append(dict(film=f, shot='coda close: spider leaves', spider_src=src_k, body_w=int(xs.max() - xs.min() + 1) if len(xs) else 0, body_px=int((cover > 0.5).sum()), lamp=1.0))
    # ---- shot 2: close, travelling. No body: the camera goes back along the line from below the mend to the crossing.
    P = np.array([[s['x'], s['y']] for s in lc[105:132]] + [hx['crossing']['at']], float)
    arc = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); read = []
    n2 = C_TRAVEL[1] - C_TRAVEL[0]; prev = None
    for f in range(C_TRAVEL[0], C_TRAVEL[1]):
        k = f - C_TRAVEL[0]; s_ = arc[-1] * smooth((k + 1) / n2)
        c = np.array([np.interp(s_, arc, P[:, 0]), np.interp(s_, arc, P[:, 1])])
        M = aff(np.eye(2), c, [480.0, 480.0])
        mk = cv2.warpAffine(mask, M, (960, 960), flags=cv2.INTER_LINEAR); tw = cv2.warpAffine(TOOTH, M, (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        a = (mk / 255.0)[..., None]; fr = (PAPER + tw[..., None] * 0.22) * (1 - a) + BLACK * a
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
        j = int(np.argmin(np.hypot(P[:-1, 0] - c[0], P[:-1, 1] - c[1]))); src = lc[105 + j]
        spd_cam = 0.0 if prev is None else float(np.hypot(*(c - prev))); prev = c
        read.append(dict(i=len(read), frame=f, sub=0, nsub=1, x=float(c[0]), y=float(c[1]), width=src['width'], heading=src['heading'], stroke=100, nib_id='skate', contact=False,
                         speed=spd_cam, osc=src.get('osc', 0.0), arc=float(s_), read_from=dict(file='cells/cross/line_cross.json', index=105 + j)))
        meas.append(dict(film=f, shot='coda close: travelling along the line to the crossing', body_px=0, lamp=1.0, cam=[round(float(c[0]), 1), round(float(c[1]), 1)]))
    # ---- shot 3: whole sheet at card scale, line and paper only, held.
    M3, s3 = card_view(mask)
    mk = cv2.warpAffine(mask, M3, (960, 960), flags=cv2.INTER_AREA); tw = cv2.warpAffine(cv2.GaussianBlur(TOOTH, (0, 0), 1.2), M3, (960, 960), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT) * 2.2
    a = (mk / 255.0)[..., None]; fr3 = np.clip((PAPER + tw[..., None] * 0.22) * (1 - a) + BLACK * a, 0, 255).astype(np.uint8)
    for f in range(C_CARD[0], C_CARD[1]):
        frames.append(fr3); meas.append(dict(film=f, shot='coda whole sheet at card scale', body_px=0, lamp=1.0))
    cv2.imwrite(ED + '/final_mask_960.png', mk)
    return frames, meas, read, dict(card_view=dict(M=M3.tolist(), scale=s3), spider_mattes=len(spd), spider_cam=cam.tolist())

def coda_sound(read):
    """foraged bed (the 1951 optical surface noise cells 2-4 use) + the handmade tone compiled by cell 1's score.py from line samples."""
    n = (NF - CODA0) * SPF; t = np.arange(n) / SR
    bed = rd(SRC + '/mend/bed_e3bb83b5.wav'); seg = bed[int(5.0 * SR):int(6.5 * SR)]
    pal = np.concatenate([seg, seg[::-1]]); b = np.tile(pal, n // len(pal) + 1)[:n]
    b = b * (10 ** (-33 / 20) / (np.sqrt(np.mean(b ** 2)) + 1e-9))
    nibs = dict(pencil=json.load(open(CARD + '/state/nibs.json'))['pencil'], skate=json.load(open(CARD + '/cells/cross/nib_skate.json')))
    # shot 2: the camera's reading of the second loop's ink (re-timed samples; level from width, pitch from the oscillator phase, scratch from camera speed)
    loc = [dict(s, frame=s['frame'] - CODA0) for s in read]
    tone2 = score.render_tone(loc, n, nibs)
    # shot 3: both loops read once, whole, in the 72 held frames: the ring's samples (220 Hz nib) and the second loop's (440 Hz nib), then left to die away
    ring = [q for q in json.load(open(CARD + '/state/line.json')) if q.get('cell') == 'round']
    lc = [q for q in json.load(open(CARD + '/cells/cross/line_cross.json')) if not q.get('on_old_track')]
    f3 = C_CARD[0] - CODA0; nfr = C_CARD[1] - C_CARD[0]; tones = []
    for S in (ring, lc):
        per = int(math.ceil(len(S) / nfr)); L = []
        for i, q in enumerate(S):
            L.append(dict(q, i=i, frame=f3 + i // per, sub=i % per, nsub=per, stroke=0, speed=0.0, arc=0.0))
        tones.append(score.render_tone(L, n, nibs))
    env3 = np.where(t >= f3 / FPS, np.exp(-(t - f3 / FPS) / 0.85), 0.0)
    tail = np.clip((n / SR - t) / 0.25, 0, 1)
    mix = b + 0.55 * tone2 + 0.9 * env3 * (tones[0] + 0.8 * tones[1])
    # spider steps in shot 1: none synthesized here; the bed carries it (declared in notes)
    return mix.astype(np.float32), dict(bed_rms_dbfs=-33.0, ring_samples=len(ring), loop2_samples=len(lc), read_samples=len(read))

def main():
    os.makedirs(ED, exist_ok=True)
    if os.path.isdir(FR): shutil.rmtree(FR)
    os.makedirs(FR)
    inputs = {}
    for name, f0, n, d, wav in CELLS:
        fs = sorted(p for p in glob.glob(d + '/[0-9][0-9][0-9][0-9].png'))
        assert len(fs) == n, (name, len(fs), n)
        for i, p in enumerate(fs): os.link(p, f'{FR}/{f0 + i:04d}.png')
        inputs[name] = dict(frames=n, frames_dir=os.path.relpath(d, CARD), first_sha=sha(fs[0]), last_sha=sha(fs[-1]), stem=os.path.relpath(wav, CARD), stem_sha=sha(wav))
    mask = cv2.imread(SRC + '/mend/final_mask.png', 0); inputs['final_mask'] = dict(file='sources/mend/final_mask.png', sha=sha(SRC + '/mend/final_mask.png'))
    T = tooth()
    frames, meas, read, info = coda(mask, T)
    for i, fr in enumerate(frames): cv2.imwrite(f'{FR}/{CODA0 + i:04d}.png', fr)
    # ---- one sound track: the cells' stems end to end on the picture cuts, then the coda
    stems = [rd(w) for *_, w in CELLS]
    for (name, f0, n, d, w), x in zip(CELLS, stems): assert len(x) == n * SPF, (name, len(x))
    cs, cinfo = coda_sound(read)
    mix = np.concatenate(stems + [cs]); assert len(mix) == NF * SPF
    pk = float(np.abs(mix).max()); mix = mix / max(1.0, pk / 0.97)
    w = wave.open(ED + '/film_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    # ---- encode: two-pass H.264 to stay under 8 MB, AAC
    out = CARD + '/film.mp4'; vb = '770k'
    common = ['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', FR + '/%04d.png']
    subprocess.run(common + ['-c:v', 'libx264', '-preset', 'slow', '-b:v', vb, '-pix_fmt', 'yuv420p', '-pass', '1', '-passlogfile', ED + '/x264', '-an', '-f', 'mp4', '/dev/null'], check=True)
    subprocess.run(common + ['-i', ED + '/film_mix.wav', '-c:v', 'libx264', '-preset', 'slow', '-b:v', vb, '-pix_fmt', 'yuv420p', '-pass', '2', '-passlogfile', ED + '/x264',
                             '-c:a', 'aac', '-b:a', '112k', '-ar', '48000', '-movflags', '+faststart', out], check=True)
    cv2.imwrite(CARD + '/poster.jpg', frames[-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
    json.dump(dict(inputs=inputs, coda=dict(info, sound=cinfo, shots=dict(spider=C_SPIDER, travel=C_TRAVEL, card=C_CARD)), coda_frames=meas, coda_read=read,
                   peak_before_normalise=pk, bytes=os.path.getsize(out)), open(CARD + '/build/film_run.json', 'w'), indent=1)
    print('film.mp4', os.path.getsize(out), 'bytes')

if __name__ == '__main__':
    main()
