"""film.py: assembles card 06, The Bridge (repair r1). Rerun: python3 build/span.py && python3 build/film.py [--control]
ONE FILM, not a reel of cells. Picture, in order, hard cuts only (frames are concatenated, never blended):
 bank      cells/bank/clip.mp4 frames 0-239; then WIDE re-made here: the walker shifting his weight at the edge (no frozen wide).
 proposal  cells/proposal/clip.mp4 frames 0-263; in its WIDE (216-263) the walker is laid in, shifting at the edge.
 step      cells/step/clip.mp4 frames 0-261 (the slack step, kept as delivered); then WIDE re-made here with no hand print.
 M haul    re-made here: ONE unbroken mid shot holding both lines, the walker and the hand. The nib draws the span's end wall down the
           ochre rim, hooks it and pulls it right; the band's tension is that pull; both lines rise and draw in. No cut during the change.
 S2 step   re-made here: cells/step's own player, camera, prints and renderer on the same band program at tension 1. The line holds.
 X cross   re-made here on the same band program with cell haul's ARAP hand, MLS cloth and controllers, re-timed: the pull slips back
           (the nib visibly travels back), the line goes down under him, close on the shoes in the V, back to the two-shot BEFORE the
           hand hauls, so the line comes back up with walker and hand both in frame.
 ending    the hand is drawn off right, the feet walk off right, frame by frame; cut to the card: discs, lines, paper, the card's type.
Sound, one track: each cell's own mix under its own pictures; from the step's WIDE on, made here: the shoes clip's sound under the
walker, the Caught Mapping clip's sound under the haul, a band tone pitched by the simulated pull, a creak from the pull's rate of
change, pencil noise from the nib's speed, footfalls on simulated contact frames.
--control builds the S273 control variant (silent, no type): the first try holds (slack step, its WIDE and the haul are left out)."""
import os, sys, json, math, subprocess, hashlib, importlib.util, numpy as np, cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, HERE)
from oneband import band                                   # cells/step/band.py (must be imported before cell haul's renderer puts its own folder on the path)
import stage as st, play
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
_argv = sys.argv; sys.argv = [_argv[0]]
SR = load('step_render', os.path.join(CARD, 'cells', 'step', 'build', 'render.py'))        # cell step's renderer: shoes, cuffs, camera
HR = load('haul_render', os.path.join(CARD, 'cells', 'haul', 'build', 'render.py'))        # cell haul's renderer: ARAP hand, MLS cloth
sys.argv = _argv
SRC = os.path.join(CARD, 'sources', 'film'); os.makedirs(SRC, exist_ok=True)
SR_HZ = 44100; SPF = SR_HZ / 24.0; CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'
SHOES = CLIPS + 'f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4'; CM = CLIPS + 'c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b.mp4'
CONTROL = '--control' in sys.argv
RUN = json.load(open(os.path.join(HERE, 'span_run.json')))
SHOTS = dict(T=dict(cx=196.0, cy=143.0, zoom=2.9), D=dict(cx=188.0, cy=136.0, zoom=6.0), E=dict(cx=211.0, cy=130.0, zoom=4.2),
             G=dict(cx=211.0, cy=130.0, zoom=4.2), H=dict(cx=232.0, cy=143.0, zoom=2.4))
S2_A, S2_B = 62, 190                                       # frames of the tension-1 take shown (reach, touch, bear)
CARD_LW = 2.8                                              # the plate's line weight, measured on the crop (about 22 px at 8x)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def frames_of(clip):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clip, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(960 * 960 * 3)
        if len(b) < 960 * 960 * 3: break
        yield np.frombuffer(b, np.uint8).reshape(960, 960, 3)
    p.wait()
def audio_of(clip, n=None, t0=0.0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vn', '-ac', '2', '-ar', str(SR_HZ), '-f', 's16le', '-'], stdout=subprocess.PIPE, check=True).stdout
    a = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768
    if n is None: return a
    L = int(round(n * SPF)); out = np.zeros((L, 2), np.float32); m = min(L, len(a)); out[:m] = a[:m]
    if m < L: out[m:] = a[m - (L - m) - 1:m - 1][::-1]
    return out
# ------------------------------------------------------------------ B3 as amended (see amendments.md): disc pixels excluded, inset perpendicular to the ink
def neck_mask(top, bot, shot, lw=2.0):
    """the reserved absence: the polygon between the two curves, minus the ink itself (the curves stroked at lw + 0.4 world px + 3 screen px,
    i.e. an inset PERPENDICULAR to each line), minus both discs (0.6 world px margin)."""
    k = st.S0 * shot['zoom']; pt = [st.cam(p, **shot) for p in top]; pb = [st.cam(p, **shot) for p in bot]
    m = Image.new('L', (st.W, st.H), 0); d = ImageDraw.Draw(m); d.polygon(pt + pb[::-1], fill=255)
    wd = int(math.ceil((lw + 0.4) * k + 3))
    for pl in (pt, pb):
        d.line(pl, fill=0, width=wd, joint='curve')
        for x, y in (pl[0], pl[-1]): d.ellipse([x - wd / 2, y - wd / 2, x + wd / 2, y + wd / 2], fill=0)
    m = np.asarray(m) > 0; yy, xx = np.mgrid[0:st.H, 0:st.W]; wx = (xx - st.W / 2) / k + shot['cx']; wy = (yy - st.H / 2) / k + shot['cy']
    m &= (np.hypot(wx - st.OC[0], wy - st.OC[1]) > st.OR_ + 0.6) & (wx > st.CHORD_X + 0.6)
    return m
def b3(img_bgr, top, bot, shot, lw=2.0):
    m = neck_mask(top, bot, shot, lw); n = int(m.sum())
    if n == 0: return None
    bad = int((np.abs(img_bgr[m].astype(int) - np.array(st.PAPER[::-1])).max(1) > 18).sum())
    asw = st.neck_interior_mask(top, bot, shot); bw = float((np.abs(img_bgr[asw].astype(int) - np.array(st.PAPER[::-1])).max(1) > 18).mean()) if asw.any() else 0.0
    T = np.array(top); Bt = np.array(bot); xs = np.linspace(st.A_TOP[0], st.B_TOP[0], 120); gap = float(np.min(np.interp(xs, Bt[:, 0], Bt[:, 1]) - np.interp(xs, T[:, 0], T[:, 1])))
    return dict(px=n, bad=bad, frac=bad / n, frac_as_written=bw, gap=gap)
# ------------------------------------------------------------------ the walker in cell step's prints (wides)
def legs(canvas, q, shot):
    n = q['n']; fR = SR.src_frame('R', n, False); fL = SR.SEQ['L'][4]
    SR.put(canvas, SR.sprite(os.path.join(SR.FEET, 'R', '%04d.png' % fR)), SR.shoe_M('R', fR, q['R_toe'], q['R_rot'], shot))
    for k, a, kn in (('R', q['R_ankle'], q['R_knee']),):
        SR.put(canvas, SR.sprite(os.path.join(SR.C, 'layers', SR.CUFF[k]['file'])), SR.cuff_M(a, kn, shot, k, up=62 * SR.S2W)); SR.put(canvas, SR.sprite(os.path.join(SR.C, 'layers', SR.CUFF[k]['file'])), SR.cuff_M(a, kn, shot, k))
    SR.put(canvas, SR.sprite(os.path.join(SR.FEET, 'L', '%04d.png' % fL)), SR.shoe_M('L', fL, q['L_toe'], q['L_rot'], shot))
    SR.put(canvas, SR.sprite(os.path.join(SR.C, 'layers', SR.CUFF['L']['file'])), SR.cuff_M(q['L_ankle'], q['L_knee'], shot, 'L', up=62 * SR.S2W)); SR.put(canvas, SR.sprite(os.path.join(SR.C, 'layers', SR.CUFF['L']['file'])), SR.cuff_M(q['L_ankle'], q['L_knee'], shot, 'L'))
def shift(n, Lx, ph=0.0):
    """the walker waiting at the edge: weight goes from foot to foot, the back heel lifts and settles, the front toe lifts once. Handmade, frame by frame."""
    u = n / 24.0; sway = math.sin(2 * math.pi * (u / 1.9 + ph)); tap = math.sin(math.pi * min(1.0, max(0.0, (n - 20) / 12.0)))
    toe = (play.R_HOME, play.FLOOR - 1.6 * tap); rR = -9.0 * tap; Lt = (Lx, play.FLOOR + 5.0); rL = 16.0 * max(0.0, sway) ** 1.5
    hx = play.HIP_X0 + (Lx - 152.0) * 0.5 + 5.0 * sway; aR = play.ankle(toe, rR); aL = play.ankle(Lt, rL)
    hy = play.HIP_Y0 + 1.5 * (1 - abs(sway)); hy = max(hy, aR[1] - math.sqrt(max(0.0, play.REACH ** 2 - (aR[0] - hx) ** 2)), aL[1] - math.sqrt(max(0.0, play.REACH ** 2 - (aL[0] - hx) ** 2)))
    kR = play.two_bone((hx, hy), aR)[0]; kL = play.two_bone((hx, hy), aL)[0]
    return dict(n=n, R_toe=toe, R_rot=rR, L_toe=Lt, L_rot=rL, R_ankle=aR, R_knee=kR, L_ankle=aL, L_knee=kL, heel_down=bool(sway <= 0))
# ------------------------------------------------------------------ cell haul's renderer, driven by the editor's runs
_tails = dict(v=[], shot=None); _base0 = st.base
def base_with_tails(shot=st.WIDE, top=st.TOP, bot=st.BOT, **kw):
    im = _base0(shot=shot, top=top, bot=bot, **kw)
    if _tails['v']:                                         # the end wall / bridle the nib holds: ink on the ochre disc, right of the anchors (outside the reserved paper)
        k = 2; z = st.S0 * shot['zoom'] * k; a = Image.new('L', (st.W * k, st.H * k), 0); d = ImageDraw.Draw(a); wd = max(2, int(round(2.0 * z)))
        for pl in _tails['v']:
            P = [(x * k, y * k) for x, y in (st.cam(p, **shot) for p in pl)]; d.line(P, fill=255, width=wd, joint='curve')
            for x, y in P: d.ellipse([x - wd / 2, y - wd / 2, x + wd / 2, y + wd / 2], fill=255)
        a = a.resize((st.W, st.H), Image.LANCZOS); im = Image.composite(Image.new('RGB', (st.W, st.H), st.INK), im, a)
    return im
_mw0 = HR.lib.meshwarp; _cloth = {}
def meshwarp2(tex, Vs, Vd, T, size):
    w = _mw0(tex, Vs, Vd, T, size)
    if tex is _cloth.get('pm'):                             # the trouser print again further up the shin, under the first, so the leg goes on out of frame (as cell step lays its cuff)
        top = Vd[Vs[:, 1] < Vs[:, 1].min() + 6].mean(0); bot = Vd[Vs[:, 1] > Vs[:, 1].max() - 6].mean(0); sh = (top - bot) * 0.78
        for j in (1, 2, 3, 4):
            if (Vd + sh * j)[:, 1].max() < 0: break
            w2 = _mw0(_cloth['full'], Vs, Vd + sh * j, T, size); w = w + w2 * (1 - w[:, :, 3:] / 255.0)
    return w
def setup_haul():
    HR.CELL = os.path.join(SRC, 'haulcell'); os.makedirs(os.path.join(HR.CELL, 'layers'), exist_ok=True)   # cloth_print() writes its layer here, not into the cell
    cl = HR.cloth_print(); tt = HR.torn_top; HR.torn_top = lambda a, *x, **k: np.ones(a.shape, np.float32); full = HR.cloth_print()[0]; HR.torn_top = tt
    _cloth['pm'] = cl[0]; _cloth['full'] = full; HR.lib.meshwarp = meshwarp2; st.base = base_with_tails; HR.SHOTS = SHOTS
    HR.hand_state = lambda n: (HR.FR[n]['hsrc'], HR.FR[n]['g'], HR.FR[n]['lean'], np.array(HR.FR[n]['tip'], float))
    return cl
def haul_segment(frames, cl, src0):
    for i, f in enumerate(frames): f['srcR0'] = -src0; f['n'] = i
    HR.FR = frames; HR.N = len(frames); raw, sm, ank, knee, hip = HR.cloth_targets(); out = []
    for n, f in enumerate(frames):
        _tails['v'] = f['tails']; im, info = HR.render(n, cl, sm); _tails['v'] = []
        m = b3(im, f['top'], f['bot'], SHOTS[f['shot']]); info['b3'] = m; out.append((im, info))
    return out
# ------------------------------------------------------------------ the ending
def ending_frames(last, NG=36, NH=48):
    """G: close on the ochre end, the hand (already let go) is drawn off right, the feet start to walk. H: the feet walk right across the ochre disc and out of frame."""
    GY = st.B_TOP[1]; SL = st.SHOE_LEN; top, bot = last['top'], last['bot']
    foot = dict(R=dict(toe=last['R']['toe'], lift=0.0, pitch=0.0), L=dict(toe=last['L']['toe'], lift=0.0, pitch=0.0)); contacts = []
    def swing(k, x1, dur):
        f = foot[k]; x0 = f['toe']
        for i in range(dur):
            u = (i + 1) / dur; f['toe'] = x0 + (x1 - x0) * ease(u); f['lift'] = 0.6 + 3.4 * math.sin(math.pi * u * 0.80); f['pitch'] = -10 * math.sin(math.pi * u); yield None
        while f['lift'] > 0:
            f['lift'] = max(0.0, f['lift'] - 0.62)
            if f['lift'] > 0: yield None
        f['pitch'] = 0.0; yield ('contact', k, round(f['toe'], 2))
    def script():
        for i in range(4): yield None
        k = 'L'; x = dict(R=foot['R']['toe'], L=foot['L']['toe'])
        while True:
            o = 'R' if k == 'L' else 'L'; x[k] = x[o] + 21.0; yield from swing(k, x[k], 10); k = o
    g = script(); fr = []; tip0 = np.array(last['tip'])
    for n in range(NG + NH):
        ev = next(g)
        if ev: contacts.append(dict(n=n, foot=ev[1], toe=ev[2]))
        def ground(xx): return GY if xx >= st.B_TOP[0] else float(np.interp(xx, [p[0] for p in top], [p[1] for p in top]))
        pose = {}
        for k in 'RL':
            f = foot[k]; toe = f['toe']; ty = ground(toe); hy = ground(toe - SL); hy = min(hy, GY + 5.5) if toe - SL < st.B_TOP[0] else hy
            pose[k] = dict(toe=round(toe, 3), toe_y=round(ty - f['lift'], 3), heel_y=round(hy - f['lift'], 3), pitch=round(f['pitch'], 2))
        u = min(1.0, (n + 1) / 30.0); tip = tip0 + np.array([70.0 * u * u, -8.0 * u]) if n < NG else tip0 + (400.0, 0.0)
        fr.append(dict(shot='G' if n < NG else 'H', top=top, bot=bot, R=pose['R'], L=pose['L'], hsrc=min(165, last['hsrc'] + 1 + n), tip=[float(tip[0]), float(tip[1])], lean=0.0, g=0.0, tails=[], seg='ending'))
    return fr, contacts
def type_layer():
    """the card's own type: alpha from the darkness of ref/card.png outside the mark, Lanczos-scaled to the WIDE framing (S0 = 960/363)."""
    c = np.asarray(Image.open(os.path.join(CARD, 'ref', 'card.png')).convert('RGB')).astype(np.float32)
    lum = c.mean(2); pl = float(np.mean(st.PAPER)); il = float(np.mean(st.INK)); a = np.clip((pl - 8 - lum) / (pl - 8 - il), 0, 1); a[62:232, :] = 0
    h, w = a.shape; A = np.clip(cv2.resize(a, (st.W, int(round(h * st.S0))), interpolation=cv2.INTER_LANCZOS4), 0, 1)
    full = np.zeros((st.H, st.W), np.float32); y0 = max(0, int(round(st.cam((0, 0))[1]))); hh = min(A.shape[0], st.H - y0); full[y0:y0 + hh] = A[:hh]; return full
def card_image(with_type=True):
    """the end mark, closer to the plate: stage's discs and curves (unchanged), the plate's heavier line (2.8 world px), and the green FLARE at the
    chord corners: the part of the green disc right of the chord and outside the two lines stays green, so the lines grow out of the disc as on the plate."""
    k = 2; z = st.S0 * k; im = _base0(lines=False).resize((st.W * k, st.H * k), Image.LANCZOS); a = np.asarray(im).copy()
    yy, xx = np.mgrid[0:st.H * k, 0:st.W * k]; wx = (xx + 0.5) / z - st.W / 2 / st.S0 + st.WIDE['cx']; wy = (yy + 0.5) / z - st.H / 2 / st.S0 + st.WIDE['cy']
    T = np.array(st.TOP); B = np.array(st.BOT); yt = np.interp(wx, T[:, 0], T[:, 1]); yb = np.interp(wx, B[:, 0], B[:, 1])
    fl = (np.hypot(wx - st.GC[0], wy - st.GC[1]) <= st.GR) & (wx >= st.CHORD_X - 0.3) & ((wy < yt) | (wy > yb)); a[fl] = st.GREEN
    im = Image.fromarray(a); d = ImageDraw.Draw(im); wd = int(round(CARD_LW * z))
    for pl in (st.TOP, st.BOT):                               # each line runs 3 world px on along its end tangents, under the discs, so it meets both rims cleanly (no butt ends)
        q = np.array(pl); e0 = q[0] - 3.0 * (q[1] - q[0]) / np.hypot(*(q[1] - q[0])); e1 = q[-1] + 3.0 * (q[-1] - q[-2]) / np.hypot(*(q[-1] - q[-2]))
        d.line([((x - st.WIDE['cx']) * z + st.W * k / 2, (y - st.WIDE['cy']) * z + st.H * k / 2) for x, y in [e0] + pl + [e1]], fill=st.INK, width=wd, joint='curve')
    a = np.asarray(im).copy(); a[(np.hypot(wx - st.GC[0], wy - st.GC[1]) <= st.GR) & (wx < st.CHORD_X)] = st.GREEN; a[np.hypot(wx - st.OC[0], wy - st.OC[1]) <= st.OR_] = st.OCHRE; im = Image.fromarray(a)
    base = np.asarray(im.resize((st.W, st.H), Image.LANCZOS))[:, :, ::-1].astype(np.float32)
    if not with_type: return np.clip(base + 0.5, 0, 255).astype(np.uint8), int(fl.sum() / k / k)
    A = type_layer(); ink = np.array(st.INK[::-1], np.float32)
    return np.clip(base * (1 - A[:, :, None]) + ink * A[:, :, None] + 0.5, 0, 255).astype(np.uint8), int(fl.sum() / k / k)
# ------------------------------------------------------------------ sound for everything made here
def tail_sound(track, t0f):
    """track: per-frame dicts (seg, pull, tipv, contacts) for the frames made here; returns stereo float mix."""
    n = len(track); L = int(round(n * SPF)); t = np.arange(L); fi = np.clip(t / SPF, 0, n - 1); rng = np.random.default_rng(606)
    shoes = audio_of(SHOES); cm = audio_of(CM); shoes = shoes / (np.abs(shoes).max() + 1e-9); cm = cm / (np.abs(cm).max() + 1e-9)
    seg = np.array([f['seg'] for f in track]); segs = seg[np.minimum(n - 1, fi.astype(int))]
    bed = np.zeros((L, 2), np.float32); bed_log = []
    for name in ('W1', 'M', 'S2', 'X', 'ending', 'card'):
        idx = np.where(segs == name)[0]
        if not len(idx): continue
        i0, i1 = idx[0], idx[-1] + 1
        if name == 'M': src, off, gn, lab = cm, int(0.3 * SR_HZ), 0.30, 'c3c494ef from 0.3 s'
        else: src, off, gn, lab = shoes, int((1.0 + 0.9 * len(bed_log)) * SR_HZ), (0.30 if name != 'card' else 0.30), 'f97abd9f from %.1f s, looped' % (1.0 + 0.9 * len(bed_log))
        bed[i0:i1] = src[(np.arange(i1 - i0) + off) % len(src)] * gn; bed_log.append(dict(seg=name, clip=lab, t0=round(t0f / 24 + i0 / SR_HZ, 2), t1=round(t0f / 24 + i1 / SR_HZ, 2)))
    ci = np.where(segs == 'card')[0]
    if len(ci): bed[ci] *= (1.0 - 0.45 * np.clip((ci - ci[0]) / (1.0 * SR_HZ), 0, 1))[:, None]       # under the card the bed is lowered, not removed
    pull = np.interp(fi, np.arange(n), [f['pull'] for f in track]); f0 = 58.0 * np.sqrt(np.maximum(pull, 20.0) / 133.0); ph = 2 * np.pi * np.cumsum(f0) / SR_HZ
    amp = 0.06 * np.ones(L)
    if len(ci): amp[ci] *= 0.4 + 0.6 * np.exp(-(ci - ci[0]) / (1.2 * SR_HZ))
    tone = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph + 0.4)) * amp
    dp = np.abs(np.gradient(pull)) * SPF; dp = np.clip(dp / 60.0, 0, 1); z = rng.standard_normal(L); kk = np.exp(-np.arange(400) / 60.0) * np.sin(2 * np.pi * 950 * np.arange(400) / SR_HZ)
    cr = np.convolve(z, kk, 'same'); cr = cr / np.abs(cr).max() * 0.20 * np.sqrt(dp) * (np.sin(2 * np.pi * 23 * t / SR_HZ + 3 * np.sin(2 * np.pi * 1.7 * t / SR_HZ)) > 0.2)
    tv = np.interp(fi, np.arange(n), [f['tipv'] for f in track]); z2 = rng.standard_normal(L); z2 = z2 - np.convolve(z2, np.ones(24) / 24, 'same'); pen = z2 * 0.05 * np.clip(tv / 1.2, 0, 1)   # pencil noise: follows the nib's speed
    mix = bed + (tone + cr + pen)[:, None]
    falls = []
    for i, f in enumerate(track):
        for amp_c in f['contacts']:
            Ln = int(0.16 * SR_HZ); tt = np.arange(Ln) / SR_HZ; zz = np.convolve(rng.standard_normal(Ln), np.ones(40) / 40, 'same')
            th = (0.5 * np.sin(2 * np.pi * 90 * tt) * np.exp(-tt * 40) + 1.6 * zz * np.exp(-tt * 70)) * 0.30 * amp_c; j = int(i * SPF); e = min(L, j + Ln); mix[j:e] += th[:e - j, None]; falls.append(t0f + i)
    return np.clip(mix, -1, 1), dict(beds=bed_log, tone_hz=[round(float(f0.min()), 1), round(float(f0.max()), 1)], footfall_frames=falls)

if __name__ == '__main__':
    name = 'control_first_step_holds' if CONTROL else 'film'; silent = os.path.join(SRC, name + '_silent.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '960x960', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'slow', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    FD = os.path.join(CARD, 'frames-control' if CONTROL else 'frames-film'); os.makedirs(FD, exist_ok=True)
    for f in os.listdir(FD): os.remove(os.path.join(FD, f))
    segs = []; cuts = []; plog = []; track = []; auds = []; n0 = [0]; KEEP = set()
    def emit(fr, seg, info=None):
        ff.stdin.write(np.ascontiguousarray(fr).tobytes()); n = n0[0]
        if n % 3 == 0 or n in KEEP: cv2.imwrite(os.path.join(FD, '%04d.jpg' % n), fr, [cv2.IMWRITE_JPEG_QUALITY, 86])
        if info is not None: info = dict(info); info['film_frame'] = n; info['seg'] = seg; plog.append(info)
        n0[0] += 1
    def begin(seg, source, shot_cuts=()):
        if segs: segs[-1]['n_frames'] = n0[0] - segs[-1]['first_frame']
        segs.append(dict(segment=seg, first_frame=n0[0], t0=round(n0[0] / 24.0, 3), source=source))
        if n0[0]: cuts.append(n0[0])
    cl = setup_haul(); slack_take = json.load(open(os.path.join(CARD, 'cells', 'step', 'traces', 'take_H3.json')))['frames']
    # ---- bank
    begin('bank', 'cells/bank/clip.mp4 frames 0-239 + editor WIDE (24 frames)')
    for j, fr in enumerate(frames_of(os.path.join(CARD, 'cells', 'bank', 'clip.mp4'))):
        if j < 240: emit(fr, 'bank')
    cuts.append(n0[0]); bg = np.asarray(_base0(lines=False), np.float32)[:, :, ::-1]
    for j in range(24):
        c = bg.copy(); q = shift(j, 141.0, 0.3); legs(c, q, st.WIDE); emit(np.clip(c + 0.5, 0, 255).astype(np.uint8), 'bank', dict(wide='bank', heel_down=q['heel_down']))
    if not CONTROL: auds.append(audio_of(os.path.join(CARD, 'cells', 'bank', 'clip.mp4'), 264))
    # ---- proposal
    begin('proposal', 'cells/proposal/clip.mp4 frames 0-263; walker laid into its WIDE (216-263)')
    for j, fr in enumerate(frames_of(os.path.join(CARD, 'cells', 'proposal', 'clip.mp4'))):
        if j >= 216:
            c = fr.astype(np.float32); q = shift(j - 216 + 24, 141.0, 0.3); legs(c, q, st.WIDE); fr = np.clip(c + 0.5, 0, 255).astype(np.uint8)
            emit(fr, 'proposal', dict(wide='proposal', b3=b3(fr, st.SLACK_TOP, st.SLACK_BOT, st.WIDE)) if j >= 246 else None)
        else: emit(fr, 'proposal')
    if not CONTROL: auds.append(audio_of(os.path.join(CARD, 'cells', 'proposal', 'clip.mp4'), 264))
    t_tail = None
    if not CONTROL:
        # ---- step (slack), as delivered
        begin('step', 'cells/step/clip.mp4 frames 0-261 (the slack step, cell step take H3)')
        for j, fr in enumerate(frames_of(os.path.join(CARD, 'cells', 'step', 'clip.mp4'))):
            if j < 262: q = slack_take[j]; emit(fr, 'step', dict(take_frame=j, state=q['state'], sink=q['sink'], line_y=q['line_y'], b3=b3(fr, q['top'], q['bot'], SR.shot_of(j))))
        auds.append(audio_of(os.path.join(CARD, 'cells', 'step', 'clip.mp4'), 312)[:int(round(262 * SPF))])
        t_tail = n0[0]
        # ---- W1: WIDE, slack span, the walker shifting at the edge, no hand print
        begin('W1', 'editor: stage.base(SLACK) + walker (cell step prints)'); bgs = np.asarray(_base0(top=st.SLACK_TOP, bot=st.SLACK_BOT), np.float32)[:, :, ::-1]
        for j in range(26):
            c = bgs.copy(); q = shift(j + 6, 152.0, 0.55); legs(c, q, st.WIDE); fr = np.clip(c + 0.5, 0, 255).astype(np.uint8)
            emit(fr, 'W1', dict(b3=b3(fr, st.SLACK_TOP, st.SLACK_BOT, st.WIDE))); track.append(dict(seg='W1', pull=RUN['M'][0]['pull'], tipv=0.0, contacts=[0.5] if j == 14 else []))
        # ---- M: the haul, one unbroken shot
        begin('M', 'editor: build/span.py run_M, drawn with cell haul\'s renderer'); prev = None
        for (im, info), f in zip(haul_segment(RUN['M'], cl, 40), RUN['M']):
            tv = 0.0 if prev is None else math.hypot(f['tip'][0] - prev[0], f['tip'][1] - prev[1]); prev = f['tip']
            info.update(tension=f['tension'], tip=f['tip'], waist_gap=f['waist_gap'], pull=f['pull']); emit(im, 'M', info); track.append(dict(seg='M', pull=f['pull'], tipv=tv, contacts=[]))
    # ---- S2: the same step on the hauled span
    begin('S2', 'editor: cells/step play.play + render.draw on build/oneband at tension 1, take frames %d-%d' % (S2_A, S2_B - 1)); S2 = RUN['S2']
    if CONTROL: S2_A = 10
    for j in range(S2_A, S2_B):
        q = S2[j]; im, info = SR.draw(q, 'H3t1'); info.update(take_frame=j, state=q['state'], sink=q['sink'], line_y=q['line_y'], b3=b3(im, q['top'], q['bot'], SR.shot_of(j))); emit(im, 'S2', info)
        cs = []
        if q['state'] == 'touch' and S2[j - 1]['state'] != 'touch': cs.append(0.5)
        if q['state'] == 'bear' and S2[j - 1]['state'] != 'bear': cs.append(0.9)
        track.append(dict(seg='S2', pull=q['pull'], tipv=0.0, contacts=cs))
    # ---- X: the crossing
    begin('X', 'editor: build/span.py Cross, drawn with cell haul\'s renderer'); X = RUN['X']; con = {c['n']: c for c in RUN['info']['X']['contacts']}; pshot = None; prev = None
    for (im, info), f in zip(haul_segment(X, cl, 0), X):
        if pshot is not None and f['shot'] != pshot: cuts.append(n0[0])
        pshot = f['shot']; tv = 0.0 if prev is None else math.hypot(f['tip'][0] - prev[0], f['tip'][1] - prev[1]); prev = f['tip']
        info.update(tension=f['tension'], tip=f['tip'], yballL=f['yballL'], wstage=f['wstage'], hphase=f['hphase'], pull=f['pull']); emit(im, 'X', info)
        track.append(dict(seg='X', pull=f['pull'], tipv=tv, contacts=[1.0] if f['n'] in con else []))
    # ---- ending
    begin('ending', 'editor: hand drawn off right, feet walk off right (cell haul\'s renderer); then the card'); EF, econ = ending_frames(X[-1]); ec = {c['n'] for c in econ}; pshot = 'E'
    for i, ((im, info), f) in enumerate(zip(haul_segment(EF, cl, len(X)), EF)):
        if f['shot'] != pshot: cuts.append(n0[0])
        pshot = f['shot']; emit(im, 'ending', info); track.append(dict(seg='ending', pull=X[-1]['pull'], tipv=0.0, contacts=[0.9 if i < 60 else 0.5] if i in ec else []))
    cuts.append(n0[0]); st.base = _base0; card, flare_px = card_image(not CONTROL); cv2.imwrite(os.path.join(SRC, 'card_type.png' if not CONTROL else 'card_notype.png'), card); cardlog = b3(card, st.TOP, st.BOT, st.WIDE, CARD_LW)
    begin('card', 'editor: stage discs and curves, plate line weight and flare, the card\'s own type cut from ref/card.png')
    for j in range(96): emit(card, 'card', dict(b3=cardlog) if j == 0 else None); track.append(dict(seg='card', pull=X[-1]['pull'], tipv=0.0, contacts=[]))
    segs[-1]['n_frames'] = n0[0] - segs[-1]['first_frame']; ff.stdin.close(); ff.wait(); total = n0[0]
    for s in segs: s['t1'] = round((s['first_frame'] + s['n_frames']) / 24.0, 3)
    if CONTROL:
        json.dump(dict(variant='control: the first try holds (the slack step, its WIDE and the haul are left out; silent; no type)', segments=segs, frames=total, cuts=cuts), open(os.path.join(HERE, 'control_log.json'), 'w'), indent=1)
        print('control', total, 'frames'); sys.exit()
    ts, tinfo = tail_sound(track, t_tail); auds.append(ts); mix = np.concatenate(auds); d = int(0.006 * SR_HZ); pos = 0
    for a in auds[:-1]:
        pos += len(a); r = np.linspace(0, 1, d)[:, None]; mix[pos - d:pos] *= (1 - 0.85 * r); mix[pos:pos + d] *= (0.15 + 0.85 * r)        # 6 ms declick at each join (sound only)
    mix = mix[:int(round(total * SPF))]; (mix * 32767).astype(np.int16).tofile(os.path.join(SRC, 'film_mix.raw')); out = os.path.join(CARD, 'film.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-f', 's16le', '-ar', str(SR_HZ), '-ac', '2', '-i', os.path.join(SRC, 'film_mix.raw'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '112k', '-shortest', '-movflags', '+faststart', out], check=True)
    hw = int(SR_HZ * 0.5); rms = [float(np.sqrt((mix[i:i + hw] ** 2).mean())) for i in range(0, len(mix) - hw + 1, hw)]; db = [20 * np.log10(max(v, 1e-9)) for v in rms]
    json.dump(dict(segments=segs, cuts=sorted(set(cuts)), frames=total, duration_s=total / 24.0, size_bytes=os.path.getsize(out), shots=SHOTS, card=dict(line_weight_world_px=CARD_LW, flare_px=flare_px),
                   sound=dict(half_second_dbfs_min=round(min(db), 1), half_second_dbfs_max=round(max(db), 1), windows_below_minus50=int(sum(v < -50 for v in db)), half_second_dbfs=[round(v, 1) for v in db], tail=tinfo, tail_from_frame=t_tail, joins_declick_ms=6),
                   film_sha256=sha(out)), open(os.path.join(HERE, 'film_log.json'), 'w'), indent=1)
    json.dump(plog, open(os.path.join(HERE, 'frame_log.json'), 'w'))
    print('film', total, 'frames', os.path.getsize(out), 'bytes; min half-second dBFS', round(min(db), 1), [(s['segment'], s['first_frame']) for s in segs])
