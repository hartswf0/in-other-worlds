"""Card 08, The Elsewhere: the assembly (montage editor, repair r1).  Rerun: python3 -B build/hand.py; python3 -B build/film.py
One film, re-staged by the editor from the cells' layers and sources. Every shot change is a cut. No type before 52.0 s.
PICTURE
  room      cells/room raw frames 0-211 and 221-311 as rendered; the boy's way back from the shelf (was 9 frames, three jumps) is
            re-rendered here with the cell's own renderer as 18 frames, six stepped poses.
  reach     RE-MADE by the editor. A: the 1938 toddler (cells/reach/layers/toddler, source frames 26-130 at filmed speed), large, under
            the opening's lower rim. H1, H2: a bare arm (Garden Wise Pt 2, clip 67cff112, build/hand.py) brings a handful of earth in its
            open palm, goes into the opening from the right at mid-height, is cut where it passes the rim, and comes out turned over
            with nothing in it; it leaves the frame inside the shot. E: the bare opening. The pan, the print and the seed of r0 are gone.
  drift     cells/drift raw frames; the stage frames are re-rendered from framelog.json with the dot at ONE radius (stage.DOT_R_WORLD);
            24 more empty frames are held before the dot's first frame; the girl's cut-out is mirrored so she looks the way the dot goes.
  approach  cells/approach scene re-rendered with the cell's own scene.render, WITHOUT the three tracing-paper sheets and WITHOUT
            the boy standee: full colour throughout, one unbroken move on the cell's camera program.
  ending    the approach's last frame with stage.card_type, 96 frames, from 52.0 s.
SOUND one track: foraged room tone below 350 Hz under the whole film (acefc60e, 233bd201; no stretch used twice), the cells' handmade
  shutter sounds and tones over it, handmade palm slaps, drift's 220 Hz carried over the cut, the tone ending with the last frame."""
import os, sys, json, glob, subprocess, wave, math, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD)
import stage
SR = 48000; FPS = 24; W = H = 960
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'
BED_A = CLIPS + 'acefc60e-aea6-533e-ab80-73a1daef5766.mp4'; BED_B = CLIPS + '233bd201-4769-5637-9c20-462a82689d3c.mp4'
OUT = os.path.join(CARD, 'sources', 'film', 'frames'); CHK = os.path.join(CARD, 'frames-editor-r1')
N_ROOM, N_REACH, N_DRIFT, N_APP, NEND = 321, 303, 336, 288, 96   # reach: A 84, H1 60, H2 130, E 29
O_REACH = N_ROOM; O_DRIFT = O_REACH + N_REACH; O_APP = O_DRIFT + N_DRIFT; END0 = O_APP + N_APP; NF = END0 + NEND
assert END0 == 1248
def smooth(k): k = np.clip(k, 0, 1); return k * k * (3 - 2 * k)
def png(p): return np.asarray(Image.open(p).convert('RGB'))
def cellp(cell, sub, f): return os.path.join(CARD, 'sources', cell, sub, '%04d.png' % f)
STATE = []   # per film frame: None or dict(cam, shutter, dot, dot_r)
SHOTS = []
def shot(f, cell, what, scale): SHOTS.append(dict(film_frame=f, t=round(f / FPS, 3), cell=cell, what=what, scale=scale))
# ---------------- room ----------------
def room():
    sys.path.insert(0, os.path.join(CARD, 'cells', 'room', 'build')); import render as RR, engine
    RR.SHELF = RR.shelf_rgba(); sim = engine.simulate('move_shelf'); R, T = sim['rows'], sim['timeline']; Dp = RR.displayed(R, T)
    st = RR.STATIONS
    def state(f): S = Dp[f]['xs'] / 190.0; return dict(cam=st[T[f]['station']], shutter=min(S, 1.0), dot=None, dot_r=None) if S > 0 else None
    for f, (a, b) in zip((0, 35, 72, 230, 272), (('1 WIDE: wall shut, shelf against the cover, boy comes along the wall', 'wide'), ('2 MEDIUM: he pushes; the cover knocks on the shelf and returns', 'medium'),
        ('3 WIDE: four pushes carry the shelf down the rail; he steps back to the cover', 'wide'), ('4 CLOSE: the same source frames; the cover goes, a paper crescent opens', 'medium'), ('5 WIDE: cover runs to the park and settles at 1.5', 'wide'))): shot(f, 'room', a, b)
    for f in range(0, 212): STATE.append(state(f)); yield png(cellp('room', 'render', f))
    ret = []
    for i in range(18):                        # the way back: six stepped poses (8 a second), 35.3 world px each, source frames 171.5 down to 164
        k = i // 3; row = dict(T[212]); row['src'] = 171.5 - 1.5 * k; row['off'] = -212.0 + 212.0 * (k + 1) / 6.0
        q = min(212 + i // 2, 220); im = RR.draw_frame(row, 'WIDE', Dp[q]['xs'], Dp[q]['xsh']); ret.append(dict(i=i, src=row['src'], off=row['off']))
        STATE.append(state(q)); yield np.asarray(im.convert('RGB'))
    json.dump(dict(note='editor re-render of the return from the shelf, cells/room/build/render.draw_frame', poses=ret), open(os.path.join(CARD, 'editor', 'room_return.json'), 'w'))
    for f in range(221, 312): STATE.append(state(f)); yield png(cellp('room', 'render', f))
def clean_wall(c):
    """stage.wall(c, 1.0) with the frozen stage's own ringing pixels (those its absence_report would count on the bare wall:
    1 or 2 px where the rim meets the frame edge) set to paper, as the cells do. Returns the frame and the count."""
    fr = stage.wall(c, 1.0); a = np.asarray(fr).astype(int); e = stage.opening_mask(c, 1.0).copy()
    for _ in range(3): e[1:-1, 1:-1] &= e[:-2, 1:-1] & e[2:, 1:-1] & e[1:-1, :-2] & e[1:-1, 2:]
    bad = e & (np.abs(a - np.array(stage.PAPER)).sum(2) > 28); n = int(bad.sum())
    if n: a[bad] = stage.PAPER; fr = Image.fromarray(a.astype(np.uint8))
    return fr, n
# ---------------- reach (editor) ----------------
CAM_T = stage.cam(181.0, 268.0, 1000.0); CAM_H1 = stage.cam(300.0, 150.0, 1000.0); CAM_H2 = stage.cam(215.0, 150.0, 1000.0); CAM_E = stage.cam(181.0, 143.7, 1250.0)
RIM_BOTTOM = stage.OP['c'][1] + stage.OP['ry']; HAND_Y = 146.0; HAND_PX = 4.0   # screen px per source px for the arm
TODDLER_PX = 472 / 240.0
def toddler_layer(k): return Image.open(os.path.join(CARD, 'cells', 'reach', 'layers', 'toddler', '%04d.png' % k)).convert('RGBA')
def hand_layer(k, M):
    rgb = cv2.cvtColor(cv2.imread(os.path.join(CARD, 'sources', 'film', 'gw', '%04d.png' % k)), cv2.COLOR_BGR2RGB); a = M['f%04d' % k]
    cols = np.where((a > 127).any(0))[0]; xl = int(cols.min()); rows = np.where((a[:, xl:xl + 45] > 127).any(1))[0]; yc = 0.5 * (rows.min() + rows.max())
    return Image.fromarray(np.dstack([rgb, a]), 'RGBA'), xl, yc
def reach():
    log = dict(stations=dict(T=CAM_T, H1=CAM_H1, H2=CAM_H2, E=CAM_E), frames=[]); M = np.load(os.path.join(CARD, 'editor', 'hand_masks.npz'))
    # --- A: toddler ---
    srcs = [26 + int(round(i * 29.97 / 24)) for i in range(84)]
    top = min(int(np.where((np.asarray(toddler_layer(k))[..., 3] > 127).any(1))[0].min()) for k in set(srcs))    # highest opaque row over the shot
    kx = None
    shot(O_REACH, 'reach', 'A: wall with the opening\'s lower half; the toddler below raises his arm up the wall, palm on it, then looks round', 'medium close')
    for i, k in enumerate(srcs):
        L = toddler_layer(k); a = np.asarray(L)[..., 3]
        if kx is None:
            k44 = np.asarray(toddler_layer(44))[..., 3]; r0 = np.where((k44 > 127).any(1))[0].min(); kx = float(np.where(k44[r0:r0 + 6] > 127)[1].mean())   # his raised hand's column: under the opening's centre
        fr, _ = clean_wall(CAM_T); big = L.resize((int(320 * TODDLER_PX), 472), Image.LANCZOS)
        x0 = int(round(480 - kx * TODDLER_PX)); fr.paste(big, (x0, H - 472), big)
        tip = H - 472 + np.where((np.asarray(big)[..., 3] > 127).any(1))[0].min(); rim = stage.project((181, RIM_BOTTOM), CAM_T)[1]
        rep = stage.absence_report(fr, CAM_T, 1.0); assert rep['not_paper_px'] == 0
        log['frames'].append(dict(f=O_REACH + i, shot='A', src=k, fingertip_below_rim_world_px=round((tip - rim) / stage.scale(CAM_T), 2), figure_px_high=int(H - tip), not_paper_px=0))
        STATE.append(dict(cam=CAM_T, shutter=1.0, dot=None, dot_r=None)); yield np.asarray(fr)
    # --- H1, H2: the arm with a handful of earth ---
    def earth(n): j = (n // 2) % 36; return 70 + (j if j < 19 else 36 - j)          # source 70..88 on twos, forward then back (19 distinct)
    def draw(c, k, tipx, cut=True):
        fr, _ = clean_wall(c); L, xl, yc = hand_layer(k, M); big = L.resize((int(320 * HAND_PX), int(240 * HAND_PX)), Image.LANCZOS)
        sx, sy = stage.project((tipx, HAND_Y), c); x0 = int(round(sx - xl * HAND_PX)); y0 = int(round(sy - yc * HAND_PX))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.paste(big, (x0, y0)); a = np.asarray(lay).copy(); vis0 = int((a[..., 3] > 127).sum())
        if cut: a[..., 3][cv2.dilate(stage.opening_mask(c, 1.0).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0    # THE LAW: where it has passed the wall plane inside the opening it is not drawn
        lay = Image.fromarray(a, 'RGBA'); fr.paste(lay, (0, 0), lay); vis = int((a[..., 3] > 127).sum())
        rows = np.where((a[..., 3] > 127).any(1))[0]
        return fr, vis0 - vis, (int(rows.max() - rows.min()) if len(rows) else 0)
    shot(O_REACH + 84, 'reach', 'H1 CLOSE: a bare arm comes in from the right over paper, a handful of earth in its open palm', 'close')
    n = 0
    for i in range(60):
        tx = 470.0 - 183.0 * float(smooth(i / 30.0)); k = earth(n); n += 1
        fr, sw, hh = draw(CAM_H1, k, tx); rep = stage.absence_report(fr, CAM_H1, 1.0); assert rep['not_paper_px'] == 0
        log['frames'].append(dict(f=O_REACH + 84 + i, shot='H1', src=k, tip_world_x=round(tx, 1), swallowed_px=sw, arm_px_high=hh, not_paper_px=0))
        STATE.append(dict(cam=CAM_H1, shutter=1.0, dot=None, dot_r=None)); yield np.asarray(fr)
    shot(O_REACH + 144, 'reach', 'H2: the hand goes into the opening and is cut where it passes the rim; it comes out turned over, empty, and leaves the frame; the opening is bare', 'medium')
    for i in range(130):
        if i < 6: tx = 287.0
        elif i < 44: tx = 287.0 - 127.0 * float(smooth((i - 6) / 38.0))
        elif i < 58: tx = 160.0
        elif i < 84: tx = 160.0 + 140.0 * float(smooth((i - 58) / 26.0))
        elif i < 96: tx = 300.0
        else: tx = 300.0 + 110.0 * ((i - 96) / 16.0) ** 1.5
        if i < 50: k = earth(n); n += 1
        elif i < 84: k = max(57, 64 - (i - 50) // 3)       # inside, unseen, the filmed turn of the hand is run backwards: 64 down to 57
        else: k = min(61, 57 + (i - 84) // 3)             # out and empty: 57 up to 61 as filmed, on threes
        if i >= 112: fr, _ = clean_wall(CAM_H2); sw = hh = 0; k = None
        else: fr, sw, hh = draw(CAM_H2, k, tx)
        rep = stage.absence_report(fr, CAM_H2, 1.0); assert rep['not_paper_px'] == 0, (i, rep)
        tilt = (min(tx, 264.5) - 264.5) * 0.3     # modelled depth of the fingertip: the arm's plane leans through the wall plane at the rim
        log['frames'].append(dict(f=O_REACH + 144 + i, shot='H2', src=k, tip_world_x=round(tx, 1), tip_inside_rim_world_px=round(max(0.0, 264.5 - tx), 1), modelled_tip_depth=round(tilt, 1), swallowed_px=sw, arm_px_high=hh, not_paper_px=0))
        STATE.append(dict(cam=CAM_H2, shutter=1.0, dot=None, dot_r=None)); yield np.asarray(fr)
    shot(O_REACH + 274, 'reach', 'E: the bare opening', 'medium wide')
    e = np.asarray(clean_wall(CAM_E)[0])
    for i in range(29): STATE.append(dict(cam=CAM_E, shutter=1.0, dot=None, dot_r=None)); yield e
    json.dump(log, open(os.path.join(CARD, 'editor', 'reach_log.json'), 'w'))
# ---------------- drift ----------------
def drift():
    log = json.load(open(os.path.join(CARD, 'cells/drift/framelog.json'))); R = stage.DOT_R_WORLD; out = []
    def stage_frame(rec):
        c = rec['cam']; dot = rec.get('world'); fr = stage.wall(c, 1.0, dot, R if dot else None); a = np.asarray(fr).copy()
        if dot:
            x, y = stage.project(dot, c, stage.D_DOT); r = R * stage.scale(c, stage.D_DOT) + 2; yy, xx = np.mgrid[0:H, 0:W]; q = (xx - x) ** 2 + (yy - y) ** 2
            a[(q > r * r) & (q < (r + 6) ** 2)] = stage.PAPER      # the frozen stage's Lanczos ringing beside the dot, reset to paper (as the cell does)
        rep = stage.absence_report(Image.fromarray(a), c, 1.0, dot, R if dot else None); assert rep['not_paper_px'] == 0, rec['f']
        STATE.append(dict(cam=c, shutter=1.0, dot=dot, dot_r=R if dot else None)); return a
    names = {'A_eyes': ('print: a boy\'s lids lift', 'close'), 'O1_opening': ('opening empty 36 frames, then one ochre dot, whole on one frame; it sinks and swings', 'medium'),
             'G_girl': ('girl looks up, her gaze going right (cut-out mirrored)', 'close'), 'O2_opening': ('the dot passes its first place and climbs to the upper right, one size throughout', 'medium'), 'M_man': ('man and girl look up; he points up and right', 'close')}
    prev = None; n = 0
    for rec in log:
        s = rec['shot']
        if s != prev: shot(O_DRIFT + n, 'drift', *names[s]); prev = s
        if s == 'O1_opening' and rec['f'] == 48:
            for _ in range(24): yield stage_frame(rec); n += 1
        if 'cam' in rec: yield stage_frame(rec)
        else:
            a = png(cellp('drift', 'frames-out', rec['f']))
            if s == 'G_girl': a = a[:, ::-1]
            STATE.append(None); yield a
        n += 1
    assert n == N_DRIFT
# ---------------- approach ----------------
def approach():
    sys.path.insert(0, os.path.join(CARD, 'cells', 'approach', 'build')); import scene
    scene.SHEETS.clear(); scene.STANDEES.pop('boy')
    poses = json.load(open(os.path.join(CARD, 'cells/approach/camera.json')))['families']['straight']['poses']; ev = []
    shot(O_APP, 'approach', 'one unbroken move from the back of the room to the card framing, past the watchers\' backs; the parked cover leaves last', 'wide to medium')
    vis = {}
    for p in poses:
        c = stage.cam(p['cx'], p['cy'], p['D']); im, ps = scene.render(c, p['f'])
        rep = stage.absence_report(im, c, 1.0, stage.dot_world()); assert rep['not_paper_px'] == 0, (p['f'], rep)
        for nm in ('row', 'woman'):
            if ps.get(nm + '_px', 0) > 0: vis[nm] = p['f']
        if ps.get('shutter_px', 0) > 0: vis['shutter'] = p['f']
        STATE.append(dict(cam=c, shutter=1.0, dot=list(stage.dot_world()), dot_r=None)); yield np.asarray(im.convert('RGB'))
    json.dump(dict(last_frame_visible=vis, planes='dot -120, wall 0, row 1600, woman 1850; no sheets, no boy (editor r1)'), open(os.path.join(CARD, 'editor', 'approach_r1.json'), 'w'))
def end_frame(): return stage.card_type(stage.wall(stage.CARD, stage.SHUTTER_PARK, stage.dot_world()))
def frames():
    last = None
    for g in (room(), reach(), drift(), approach()):
        for a in g: last = a; yield a
    bare = np.asarray(stage.wall(stage.CARD, stage.SHUTTER_PARK, stage.dot_world()))
    assert int(np.abs(last.astype(int) - bare.astype(int)).max()) == 0, 'approach last frame is not the bare CARD frame'
    shot(END0, 'ending', 'the same frame with the card\'s own type; nothing else', 'card')
    e = np.asarray(end_frame())
    for _ in range(NEND): STATE.append(dict(cam=stage.CARD, shutter=1.0, dot=list(stage.dot_world()), dot_r=None)); yield e
# ---------------- sound ----------------
def rd(path):
    w = wave.open(path); assert w.getframerate() == SR and w.getnchannels() == 1
    return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32767
def dec(clip, ss, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-t', str(t), '-i', clip, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float); n = int(t * SR); return np.pad(x, (0, max(0, n - len(x))))[:n]
def lowpass(x, fc, order=8):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1.0 / SR); return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** (2 * order)), len(x))
def bed(clip, ss, t, db=-30.0):
    x = lowpass(dec(clip, ss, t), 350.0); return x * 10 ** (db / 20) / max(np.sqrt((x ** 2).mean()), 1e-9)
def sound():
    N = NF * SR // FPS; mix = np.zeros(N); info = dict(beds=[], handmade=[]); spf = SR // FPS; rng = np.random.default_rng(81)
    def put(x, f0, ramp=0.004):
        x = x.copy(); k = int(ramp * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); i = f0 * spf; m = min(len(x), N - i); mix[i:i + m] += x[:m]
    def putbed(clip, name, ss, n_frames, f0, db=-30.0):
        put(bed(clip, ss, n_frames / FPS + 0.05, db), f0, 0.05); info['beds'].append(dict(clip=name, clip_s=[ss, round(ss + n_frames / FPS + 0.05, 3)], film_s=[round(f0 / FPS, 3), round((f0 + n_frames) / FPS, 3)], lowpass_hz=350, level_db_rms=db))
    # room: the cell's handmade track, opened at cell frame 212 for the 9 added frames (fresh handmade room noise, same recipe, new seed)
    x = rd(os.path.join(CARD, 'sources/room/room.wav')); cutp = 212 * spf; gap = 9 * spf
    def band(v, lo, hi):
        X = np.fft.rfft(v); fq = np.fft.rfftfreq(len(v), 1 / SR); X[(fq < lo) | (fq > hi)] = 0; return np.fft.irfft(X, len(v))
    fill = band(rng.standard_normal(gap), 60, 900) * 0.012 + band(rng.standard_normal(gap), 900, 5000) * 0.003
    put(x[:cutp], 0); put(fill, 212); put(x[cutp:312 * spf], 221); info['handmade'].append('cells/room handmade track (room tone, rumble, scrape, knock, clicks, soft stop), 0.375 s of new handmade room noise at 8.83 s')
    putbed(BED_A, 'acefc60e', 0.0, N_ROOM, 0, -33.0)
    # reach: foraged tone and two handmade palm slaps (low sine burst + 12 ms noise), at the frames his palm meets the wall
    putbed(BED_B, '233bd201', 1.5, N_REACH, O_REACH)
    for fr_, amp in ((14, 0.22), (59, 0.16)):
        m = int(0.25 * SR); tt = np.arange(m) / SR; put(amp * (np.sin(2 * np.pi * 150 * tt) * np.exp(-tt / 0.03) + 0.5 * rng.standard_normal(m) * np.exp(-tt / 0.012)), O_REACH + fr_, 0.0005)
    info['handmade'].append('two palm slaps at %.2f and %.2f s' % ((O_REACH + 14) / FPS, (O_REACH + 59) / FPS))
    # drift: the cell's track (its own foraged bed 233bd201 s 40-53 below 350 Hz, and the 220/330 Hz tones), opened at cell frame 48 for 24 added frames
    x = rd(os.path.join(CARD, 'sources/drift/drift.wav')); put(x[:48 * spf], O_DRIFT); put(x[48 * spf:312 * spf], O_DRIFT + 72)
    putbed(BED_B, '233bd201', 28.6, 24, O_DRIFT + 48)
    info['beds'].append(dict(clip='233bd201', clip_s=[40.0, 53.0], film_s=[round(O_DRIFT / FPS, 3), round(O_APP / FPS, 3)], lowpass_hz=350, note='inside cells/drift track, split at the added second'))
    info['handmade'].append('cells/drift tones 220 and 330 Hz')
    # approach: foraged tone stepping down as each group leaves, handmade sine 110 -> 220 Hz (the cell's program); no rustles (no sheets)
    poses = json.load(open(os.path.join(CARD, 'cells/approach/camera.json')))['families']['straight']['poses']; n = N_APP * spf; t = np.arange(n) / SR
    room_ = bed(BED_B, 16.5, N_APP / FPS); g = np.ones(n)
    vis = json.load(open(os.path.join(CARD, 'editor', 'approach_r1.json')))['last_frame_visible']
    for (tl, a, b) in (((vis['woman'] + 1) / FPS, 1.0, 0.65), ((vis['row'] + 1) / FPS, 0.65, 0.35), ((vis['shutter'] + 1) / FPS, 0.35, 0.2)):
        g = np.where(t >= tl, a + (b - a) * np.clip((t - tl) / 0.3, 0, 1), g)
    fhz = np.interp(t, [p['t'] for p in poses], [p['sine_hz'] for p in poses]); ph = 2 * np.pi * np.cumsum(fhz) / SR
    sine = np.interp(t, [0, 0.3, 12.0], [0.0, 0.11, 0.055]) * np.sin(ph); put(room_ * g + sine, O_APP)
    info['beds'].append(dict(clip='233bd201', clip_s=[16.5, 28.5], film_s=[O_APP / FPS, END0 / FPS], lowpass_hz=350, level_db_rms=-30.0, steps_at_s=[round(O_APP / FPS + (vis[k] + 1) / FPS, 2) for k in ('woman', 'row', 'shutter')]))
    i0 = O_APP * spf; tt = np.arange(int(1.2 * SR)) / SR; mix[i0:i0 + len(tt)] += 0.055 * np.sin(2 * np.pi * 220 * tt) * (1 - smooth(tt / 1.2))   # drift's 220 Hz let go over the cut
    # ending: the sine has arrived on 220 Hz; held phase-continuous and ended with the last frame; foraged tone under it to the end
    i1 = END0 * spf; seg = mix[i1 - 4096:i1 - 192].copy(); ts = np.arange(-4096, -192) / SR
    A = np.stack([np.sin(2 * np.pi * 220 * ts), np.cos(2 * np.pi * 220 * ts)], 1); c = np.linalg.lstsq(A, seg, rcond=None)[0]; amp = float(np.hypot(*c)); ph0 = float(np.arctan2(c[1], c[0]))
    te = np.arange(N - i1) / SR; mix[i1:] += amp * np.sin(2 * np.pi * 220 * te + ph0) * (1 - smooth((te - 2.0) / 2.0))
    e = bed(BED_A, 14.0, 4.0, -30.0) * 0.2 * (1 - smooth((np.arange(4 * SR) / SR - 2.0) / 2.0)); mix[i1:i1 + len(e)] += e[:N - i1]
    info['beds'].append(dict(clip='acefc60e', clip_s=[14.0, 18.0], film_s=[52.0, 56.0], lowpass_hz=350, note='at the approach\'s last level, down to nothing with the tone'))
    info['end_tone'] = dict(hz=220.0, fitted_level=round(amp, 4), held_s=[52.0, 54.0], ends_s=56.0)
    # HANDMADE: the room cell's paper-room noise (same recipe, new seed, never repeating) goes on under the rest of the film and leaves with the tone
    i2 = N_ROOM * spf; m = N - i2; tn = np.arange(m) / SR; tone_ = band(rng.standard_normal(m), 60, 900) * 0.012 + band(rng.standard_normal(m), 900, 5000) * 0.003
    mix[i2:] += tone_ * smooth(tn / 0.02) * (1 - smooth((tn - (m / SR - 4.0)) / 4.0)); info['handmade'].append('handmade room noise continued from %.2f s to the end' % (N_ROOM / FPS))
    mix *= 0.85; info['master_gain'] = 0.85; info['peak'] = float(np.abs(mix).max()); assert info['peak'] < 0.99
    return mix, info
def write_wav(x, path):
    with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
def film():
    os.makedirs(OUT, exist_ok=True); os.makedirs(CHK, exist_ok=True); os.makedirs(os.path.join(CARD, 'editor'), exist_ok=True)
    out = os.path.join(CARD, 'sources', 'film', 'picture.mp4')
    if len(sys.argv) > 1 and sys.argv[1] == 'sound':      # sound only: remix and remux over the picture already rendered
        wav = os.path.join(CARD, 'sources', 'film', 'film.wav'); mix, info = sound(); write_wav(mix, wav)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', os.path.join(CARD, 'film.mp4')], check=True)
        c = json.load(open(os.path.join(CARD, 'cuts.json'))); c['sound'] = info; json.dump(c, open(os.path.join(CARD, 'cuts.json'), 'w'), indent=1); print('sound', info['peak']); return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x960', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'slow', out], stdin=subprocess.PIPE)
    n = 0
    for a in frames():
        a = np.ascontiguousarray(a, dtype=np.uint8); p.stdin.write(a.tobytes()); Image.fromarray(a).save(os.path.join(OUT, '%04d.png' % n), compress_level=1)
        if n % 6 == 0: Image.fromarray(a).resize((320, 320), Image.LANCZOS).save(os.path.join(CHK, 'f%04d.jpg' % n), quality=85)
        n += 1
    p.stdin.close(); assert p.wait() == 0 and n == NF, n
    json.dump(STATE, open(os.path.join(CARD, 'editor', 'states.json'), 'w'))
    wav = os.path.join(CARD, 'sources', 'film', 'film.wav'); mix, info = sound(); write_wav(mix, wav)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', os.path.join(CARD, 'film.mp4')], check=True)
    Image.open(os.path.join(OUT, '%04d.png' % (O_REACH + 144 + 30))).convert('RGB').save(os.path.join(CARD, 'poster.jpg'), quality=88)
    json.dump(dict(frames=NF, fps=FPS, seconds=NF / FPS, segments=dict(room=[0, N_ROOM], reach=[O_REACH, O_DRIFT], drift=[O_DRIFT, O_APP], approach=[O_APP, END0], ending=[END0, NF]),
                   shots=SHOTS, transitions='cuts only', sound=info, poster='film frame %d' % (O_REACH + 174)), open(os.path.join(CARD, 'cuts.json'), 'w'), indent=1)
    print('film', n, os.path.getsize(os.path.join(CARD, 'film.mp4')), info['peak'])
if __name__ == '__main__': film()
