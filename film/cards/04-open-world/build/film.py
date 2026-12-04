"""film.py -- montage editor, card 04 The Open World, REPAIR r1 (the r0 script is kept as film_r0.py).
r1 re-cuts and re-stages the cells here: plan collage shots (map_frame) that put the knocker outside the ring and the row inside it;
cell 2 re-cut with the cuts redrawn so they rise from the raised hands and halt when the arms are down (fix_c2); an outside shot of
the panel sliding away in front of the knocker on the measured stream (out_shot); cell 3 from the grip only; cell 4 trimmed, seam
removed, a closer framing for the toddler (fix_c4); the overhead walker dropped. One film from the five cells, hard cuts only, one sound track.
Run:  python3 build/film.py            (writes film.mp4, poster.jpg, build/edl.json, sources/editor/film.wav)
Picture: prologue and end are rendered here from build/ring.py + build/wall.py (HANDMADE). The five cells are re-cut from each
cell's rendered clip.mp4 (decoded with ffmpeg; frames are not blended, retimed or graded here). The end type is the plate's own
glyph pixels (ref/card.png, Lanczos enlargement) used as a matte and filled with the sampled type ink.
Sound: each cell's own track travels with its frames (so sound is cut where picture is cut); the prologue uses clip 07a81b62
seconds 0-3 low-passed at 380 Hz with the same gain law as cell 1 (cell 1 uses seconds 3-14, so the bed runs on unbroken);
the end uses the street of clip 14c8b94b (3.2 s long; its last 1.25 s then its first 2.25 s) at the level of cell 5's last second. 4 ms declick ramps at joins; 0.5 s fade at the end only.
No dissolve, no picture fade."""
import os, sys, json, subprocess, hashlib, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import wall as W, ring as R
FPS = 24; SR = 48000; SPF = SR // FPS; SIZE = 960
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'
HALL = CLIPS + '07a81b62-169a-5b38-9d37-28979c87bbc3.mp4'; EL = CLIPS + '14c8b94b-5000-5c5d-af14-f107d31f34ef.mp4'
OUT = os.path.join(ROOT, 'sources', 'editor'); os.makedirs(OUT, exist_ok=True)
G = json.load(open(os.path.join(ROOT, 'ref', 'geometry.json')))

def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()

GAIN_DB = {'c1-knock': 4.0, 'c2-show-of-hands': -3.0, 'c4-another-comes-in': 14.0}   # level trims so the bed does not jump at the cuts between cells
# ---------------- handmade shots
def tex():
    return cv2.resize(W.wall_rgba(1.0)[70:860, 60:850, :3], (SIZE, SIZE), interpolation=cv2.INTER_CUBIC)
PAPER = W.paper(); TEX = tex()
def _whole(m):         # the uncut ring is one piece of paper: union of the four masks, so no hairline shows where cuts will come
    return {'upper': np.clip(m['upper'] + m['lower'] + m['left'] + m['right'], 0, 1)}
def ring_closed():      # as in cell 1's plan shot: scale 4.4, centred, all four pieces in place
    return R.draw(PAPER, _whole(R.pieces(4.4)), tex=TEX, order=('upper',))
def ring_flank():       # the cut toward the right flank: same ring, 11.5 px per card px, right gap band centred
    return R.draw(PAPER, _whole(R.pieces(11.5, focus=(250.0, 155.0))), tex=TEX, order=('upper',))
CARD_S = SIZE / 361.0   # card px -> screen px; card is 361x359, so the frame is the card crop
def ring_card():        # the ring registered to the card (build/fitring.py -> build/ringfit.json); gap pieces are not drawn at all
    import fitring
    al = fitring.alpha(json.load(open(os.path.join(HERE, 'ringfit.json')))['fit'])
    return W.over(PAPER.copy(), np.dstack([TEX, al]).astype(np.float32))
def type_matte():       # the plate's own glyphs: darkness of ref/card.png outside the ring rows, enlarged
    c = np.asarray(Image.open(os.path.join(ROOT, 'ref', 'card.png')).convert('RGB').resize((SIZE, int(round(359 * CARD_S))), Image.LANCZOS)).astype(np.float32)
    pap = np.array(G['colours_rgb']['paper'], np.float32); ink = np.array(G['colours_rgb']['type_ink'], np.float32)
    a = np.clip(((pap - c) @ (pap - ink)) / ((pap - ink) @ (pap - ink)), 0, 1)
    a = np.clip((a - 0.12) / 0.70, 0, 1)                     # drop jpeg/webp mottling of the paper, keep stems solid
    full = np.zeros((SIZE, SIZE), np.float32); full[:a.shape[0]] = a[:SIZE]
    y0 = int(56 * CARD_S); y1 = int(246 * CARD_S); full[y0:y1] = 0      # rows of the ring: no type there on the card
    return full
def card_frame():
    fr = ring_card().astype(np.float32); a = type_matte()[..., None]; ink = np.array(W.INK, np.float32)
    return np.clip(fr * (1 - a) + ink * a, 0, 255).astype(np.uint8)
# ---------------- io
def cell_frames(cell, a, b):
    p = os.path.join(ROOT, 'cells', cell, 'clip.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-i', p, '-vf', 'select=between(n\\,%d\\,%d)' % (a, b - 1), '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE); n = SIZE * SIZE * 3; k = 0
    while True:
        buf = pr.stdout.read(n)
        if len(buf) < n: break
        k += 1; yield np.frombuffer(buf, np.uint8).reshape(SIZE, SIZE, 3)
    pr.wait(); assert k == b - a, (cell, a, b, k)
def audio(p, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss)] if ss is not None else []) + (['-t', str(t)] if t is not None else []) + ['-i', p, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout, np.float32).copy()
def rms(x): return float(np.sqrt((x.astype(np.float64) ** 2).mean())) if len(x) else 0.0


# ================= r1 helpers
PAP = np.array(W.PAPER, np.float32); TEX8 = np.clip(TEX * 255.0, 0, 255).astype(np.uint8)
def greenlike(f):
    f = f.astype(np.int16); return (f[..., 1] > f[..., 0] + 12) & (f[..., 0] < 110)
def paperlike(f):
    return np.abs(f.astype(np.float32) - PAP).sum(-1) < 60
def frames_of(cell, a, b): return list(cell_frames(cell, a, b))
_kn = {}
def knocker(u):          # cell 1's frame-by-frame cut of the man (layers/knocker_rgb.mp4 + knocker_alpha.mp4), frame u
    if not _kn:
        for nm in ('rgb', 'alpha'):
            p = os.path.join(ROOT, 'cells', 'c1-knock', 'layers', 'knocker_%s.mp4' % nm)
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, check=True).stdout
            _kn[nm] = np.frombuffer(raw, np.uint8).reshape(-1, 480, 640, 3)
    a = _kn['alpha'][u][..., 0].astype(np.float32) / 255.; a = np.clip((a - 0.15) / 0.7, 0, 1)
    return _kn['rgb'][u], a
def comp(fr, rgb, al, M):
    r = cv2.warpAffine(rgb, M, (SIZE, SIZE), flags=cv2.INTER_CUBIC); a = cv2.warpAffine(al, M, (SIZE, SIZE), flags=cv2.INTER_LINEAR)[..., None]
    return np.clip(fr * (1 - a) + r.astype(np.float32) * a, 0, 255).astype(np.uint8)

# ---------------- the plan collage ("map"): the ring in plan, the knocker's cut-out outside its right flank, the row's cut-out inside it.
# World units = screen px at zoom 1. A mixed projection, as in cut-paper collage: figures upright on a plan.
P0 = 3.6; RC = (400.0, 440.0); KN_S = 0.8; KN_XY = (572.0, 296.0); CR_S = 0.50; CR_XY = (160.0, 280.0); GROUND = 680.0
def crowd_cut(fr):       # the row as it stands in cell 2's frame: everything below the head line that is neither green nor paper
    m = (~greenlike(fr)) & (~paperlike(fr)); m[:500] = False
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(np.float32)
    return fr, cv2.GaussianBlur(m, (0, 0), 0.8)
def map_frame(z, cx, cy, kn=None, crowd=None, dx_right=0.0, whole=True):
    sc = lambda x, y: ((x - cx) * z + 480.0, (y - cy) * z + 480.0)
    m = R.pieces(P0 * z, centre=sc(*RC), dx_right=dx_right * z)
    fr = R.draw(PAPER, _whole(m) if whole else m, tex=TEX, order=('upper',) if whole else ('upper', 'lower', 'left', 'right'))
    if crowd is not None:    # the row stands in the bottom of the ring: its cut-out is held inside the ring's inner edge
        wy, wx = np.mgrid[0:SIZE, 0:SIZE].astype(np.float32); wx = wx / CR_S + 0 ; wy = wy / CR_S
        ex = (CR_XY[0] + np.arange(SIZE) * CR_S - RC[0] - (R.ICX - R.OCX) * P0) / (R.IA * P0); ey = (CR_XY[1] + np.arange(SIZE) * CR_S - RC[1] - (R.ICY - R.OCY) * P0) / (R.IB * P0)
        inside = np.clip((1.0 - (ex[None, :] ** 2 + ey[:, None] ** 2)) * 40.0, 0, 1).astype(np.float32); crowd = (crowd[0], crowd[1] * inside)
        x, y = sc(*CR_XY); fr = comp(fr, crowd[0], crowd[1], np.array([[CR_S * z, 0, x], [0, CR_S * z, y]], np.float32))
    if kn is not None:   # mirrored, so that the arm that strikes reaches toward the ring
        x, y = sc(*KN_XY); fr = comp(fr, kn[0][:, ::-1].copy(), kn[1][:, ::-1].copy(), np.array([[KN_S * z, 0, x], [0, KN_S * z, y]], np.float32))
    return fr
def smooth(t): t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)
ZK = 2.6; CAM_K = (800.0, GROUND - 480.0 / ZK); CAM_C = (400.0, GROUND - 480.0 / ZK)
def shot_P2(n=40):       # the whole plan, man outside, row inside; then one continuous move in to the man at the right flank
    row = frames_of('c2-show-of-hands', 0, n)
    for i in range(n):
        t = smooth((i - 10) / 24.0); z = 1.0 * (ZK / 1.0) ** t
        yield map_frame(z, 480 + (CAM_K[0] - 480) * t, 480 + (CAM_K[1] - 480) * t, knocker(i), crowd_cut(row[i]))
def shot_X1(n=48):       # from the man outside, across the green stroke, to the row inside (one continuous move)
    row = frames_of('c2-show-of-hands', 0, n)
    for i in range(n):
        t = smooth((i - 8) / 30.0)
        yield map_frame(ZK, CAM_K[0] + (CAM_C[0] - CAM_K[0]) * t, CAM_K[1], knocker(171 + i), crowd_cut(row[i]))
def shot_X2(n=30):       # plan, close on the right flank: the freed piece goes out of frame (constant speed; authored, not measured)
    for i in range(n):
        yield map_frame(ZK, 640.0, 445.0, dx_right=(60 + 16.0 * i) / ZK * 1.0, whole=False)

# ---------------- cell 2 re-staged: inside look (the green runs to the frame edge) and the cuts redrawn from the hands upward
C2 = json.load(open(os.path.join(ROOT, 'cells', 'c2-show-of-hands', 'records', 'run.json')))
TALLY = [0 if v is None else int(v) for v in C2['OPEN']['counts']]; T_MAJ = int(C2['T']); HOLD = int(C2['hold'])
KNOCK_F = [int(round(t * FPS)) for t in C2['knocks_scene_s']]
SLIT_X = (310, 650); SLIT_Y0 = 640
_rs = np.random.RandomState(11); _wob = [cv2.GaussianBlur(_rs.randn(SIZE, 1).astype(np.float32), (0, 0), 9).ravel() * 14 for _ in SLIT_X]
_c2ref = [None]
def c2_inside(fr, cut_px, f_cell, dent=True):
    fr = fr.copy()
    if _c2ref[0] is None: _c2ref[0] = frames_of('c2-show-of-hands', 100, 101)[0]
    ref = _c2ref[0]
    # (1) the cell's own top-down slits are taken out again (clean pixels of the same wall, cell frame 100)
    for x0 in SLIT_X:
        sl = (slice(0, 700), slice(x0 - 16, x0 + 17)); m = (~greenlike(fr[sl])) & greenlike(ref[sl])
        m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & greenlike(ref[sl]); fr[sl][m] = ref[sl][m]
    # (2) inside look: the wall goes on round, so the green runs out to the frame edge on three sides
    mg = np.zeros((SIZE, SIZE), bool); mg[:58] = True; mg[:, :58] = True; mg[:, 902:] = True
    g = greenlike(fr); keep = np.zeros((SIZE, SIZE), bool); keep[470:] = (~paperlike(fr[470:])) & (~g[470:]) | (g[470:] & False)
    edge = mg & ~keep; fr[edge] = TEX8[edge]
    # (3) the knocks arrive on this face: a bulge toward us at the mirrored contact point, lit from upper left (handmade shading)
    if dent:
        a = 0.0
        for k in KNOCK_F:
            if 0 <= f_cell - k < 12: a = max(a, np.exp(-(f_cell - k) / 3.5) * np.cos((f_cell - k) * 0.9))
        if abs(a) > 0.02:
            ys, xs = np.mgrid[0:SIZE, 0:SIZE].astype(np.float32); cx, cy = 959 - W.CONTACT[0], W.CONTACT[1]
            bump = np.exp(-((xs - cx) ** 2 + (ys - cy) ** 2) / (2 * 150.0 ** 2)); slope = ((xs - cx) * 0.7 + (ys - cy) * 0.7) / 150.0 * bump
            shade = 1.0 - 1.3 * a * slope + 0.55 * a * bump; gg = greenlike(fr)
            fr[gg] = np.clip(fr[gg].astype(np.float32) * shade[gg][:, None], 0, 255).astype(np.uint8)
    # (4) the cuts: two paper slits that start at the raised hands and run up; never drawn over a body
    if cut_px > 0:
        y1 = SLIT_Y0; y0 = max(0, int(round(SLIT_Y0 - cut_px))); g = greenlike(fr)
        for j, x0 in enumerate(SLIT_X):
            for y in range(y0, y1):
                x = int(round(x0 + _wob[j][y])); wd = 3 if (y - y0) < 6 else 5
                s = slice(x - wd // 2, x - wd // 2 + wd); mm = g[y, s]; fr[y, s][mm] = PAPER[y, s][mm]
    return fr
class Gate:              # cell 2's rule (gate.py) applied to the frames in the order shown: majority held 12 frames, then cut += gain * tally; holds below majority
    def __init__(self, gain): self.gain = gain; self.run = 0; self.open = False; self.cut = 0.0; self.log = []
    def feed(self, f_cell, visible=True):
        t = TALLY[f_cell]
        if visible:
            self.run = self.run + 1 if t >= T_MAJ else 0
            if self.run >= HOLD: self.open = True
            if self.open and t >= T_MAJ and self.run > HOLD: self.cut = min(SLIT_Y0 + 0.0, self.cut + self.gain * t)
        self.log.append({'cell_frame': f_cell, 'tally': t, 'cut_px': round(self.cut, 2), 'gate_open': self.open}); return self.cut
H_RANGES = [('H1', 48, 100), ('H2', 176, 220), ('H3', 100, 130), ('H4', 130, 176), ('H5', 220, 264)]
def _gain():             # authored: the gain is set so that the cut reaches the top 8 frames before the last shot ends
    g = Gate(1.0)
    for sid, a, b in H_RANGES:
        if sid == 'H4': continue
        for f in range(a, b - (8 if sid == 'H5' else 0)): g.feed(f)
    return SLIT_Y0 / max(1.0, g.cut)
GATE = Gate(_gain())
def shot_H(sid, a, b):
    for i, fr in enumerate(cell_frames('c2-show-of-hands', a, b)):
        if sid == 'H4': yield fr; continue      # the close shot: no wall edge in frame, nothing redrawn
        yield c2_inside(fr, GATE.feed(a + i), a + i)

# ---------------- the outside shot of the opening: the knocker, head dropped, and the panel in front of him sliding away on push1
P1S = {d['src_frame']: d['travel_src_px'] for d in json.load(open(os.path.join(ROOT, 'cells', 'c3-slide', 'streams', 'push1.json')))['frames']}
def out_shot(n=35):
    L1 = W.wall_rgba(1.0); x0, y0, x1, y1 = W.PANEL
    for i in range(n):
        w = int(round((x1 - x0) * P1S[100 + i] / P1S[134]))      # opening width = measured travel, full width at source frame 134
        lay = L1.copy(); lay[y0:y1, x1 - w:x1] = 0
        for xe in (x1 - w, x0 - w):                               # the panel's two cut edges, lying over the standing wall: a light edge and its shadow
            if xe > W.WALL[0] + 4:
                lay[y0:y1, xe - 2:xe, :3] = np.clip(lay[y0:y1, xe - 2:xe, :3] * 1.9, 0, 1); lay[y0:y1, xe - 7:xe - 2, :3] *= 0.62
        fr = W.over(PAPER, lay); rgb, al = knocker(171 + i)
        yield comp(fr, rgb, al, np.array([[2, 0, -160], [0, 2, 0]], np.float32))

# ---------------- cell 4: the threshold seam taken out, the post above the toddler's head taken out, a closer framing for him
_c4plate = [None]
def fix_c4(fr, close=False):
    if _c4plate[0] is None: _c4plate[0] = frames_of('c4-another-comes-in', 0, 1)[0]
    pl = _c4plate[0]; fr = fr.copy(); fr[948:] = fr[936:948]
    if close:
        op = fr[:, 64:512]; body = (~paperlike(op)) & (~greenlike(op)); wd = cv2.morphologyEx(body.astype(np.uint8), cv2.MORPH_OPEN, np.ones((1, 61), np.uint8)).any(1)
        if wd.any():
            top = int(np.argmax(wd)); fr[:top, 64:512] = pl[:top, 64:512]         # nothing above his head: paper (the plate) is put back there
        fr = cv2.resize(fr[320:960, 0:640], (SIZE, SIZE), interpolation=cv2.INTER_CUBIC)
    return fr
def shot_cell(cell, a, b, post=None):
    for fr in cell_frames(cell, a, b): yield post(fr) if post else fr
def still(fn, n):
    fr = fn()
    for _ in range(n): yield fr

# ---------------- edit decision list: (id, picture generator factory, frames, audio spec, note, cell, cell frame range)
A = lambda cell, a, b: ('cell', cell, a, b)
EDL = [
 ('P1', lambda: still(ring_closed, 24), 24, ('pro', 0), 'plan: the closed ring, whole', None, None),
 ('P2', lambda: shot_P2(40), 40, ('pro', 24), 'plan collage: the man outside the right flank, the row inside the ring; one continuous move in to the man', 'c1+c2 layers', None),
 ('K', lambda: shot_cell('c1-knock', 0, 264), 264, A('c1-knock', 0, 264), 'outside: the man slaps and pounds; wall flexes, stays shut (cell 1 complete)', 'c1-knock', (0, 264)),
 ('X1', lambda: shot_X1(48), 48, A('c2-show-of-hands', 0, 48), 'plan collage: one continuous move from the man outside, across the stroke, to the row inside', 'c1+c2 layers', None),
 ('H1', lambda: shot_H('H1', 48, 100), 52, A('c2-show-of-hands', 48, 100), 'inside: the row, arms down; the knocks bulge this face of the wall', 'c2-show-of-hands', (48, 100)),
 ('H2', lambda: shot_H('H2', 176, 220), 44, A('c2-show-of-hands', 176, 220), 'inside: arms up; after 12 frames of majority two cuts start at the hands and run up', 'c2-show-of-hands', (176, 220)),
 ('H3', lambda: shot_H('H3', 100, 130), 30, A('c2-show-of-hands', 100, 130), 'inside: arms down (earlier frames, re-ordered by the editor); the cuts halt', 'c2-show-of-hands', (100, 130)),
 ('H4', lambda: shot_H('H4', 130, 176), 46, A('c2-show-of-hands', 130, 176), 'inside, close: arms, hats, notebooks go up', 'c2-show-of-hands', (130, 176)),
 ('H5', lambda: shot_H('H5', 220, 264), 44, A('c2-show-of-hands', 220, 264), 'inside: arms up; the cuts run on to the top; the panel is free', 'c2-show-of-hands', (220, 264)),
 ('S1', lambda: shot_cell('c3-slide', 36, 51), 15, A('c3-slide', 15, 30), 'inside: the boy has the panel edge in his hand and pushes (from the grip, source f98)', 'c3-slide', (36, 51)),
 ('O', lambda: out_shot(35), 35, A('c3-slide', 30, 65), 'outside: the man, head dropped; the panel in front of him slides away on the measured stream; bare paper', 'c1 layers + push1', None),
 ('S2', lambda: shot_cell('c3-slide', 65, 94), 29, A('c3-slide', 65, 94), 'inside: both hands on the edge, second push, open', 'c3-slide', (65, 94)),
 ('X2', lambda: shot_X2(30), 30, ('el',), 'plan, close on the right flank: the freed piece goes out of frame', None, None),
 ('E0', lambda: shot_cell('c4-another-comes-in', 6, 18, fix_c4), 12, A('c4-another-comes-in', 6, 18), 'inside: the opening, empty', 'c4-another-comes-in', (6, 18)),
 ('E1', lambda: shot_cell('c4-another-comes-in', 18, 42, fix_c4), 24, A('c4-another-comes-in', 18, 42), 'schoolgirls come through (cut before their matte widens)', 'c4-another-comes-in', (18, 42)),
 ('E2', lambda: shot_cell('c4-another-comes-in', 73, 114, fix_c4), 41, A('c4-another-comes-in', 73, 114), 'the young man comes through', 'c4-another-comes-in', (73, 114)),
 ('E3', lambda: shot_cell('c4-another-comes-in', 126, 154, lambda f: fix_c4(f, True)), 28, A('c4-another-comes-in', 126, 154), 'closer: the toddler, palm up at the jamb, turns, looks at us, does not cross', 'c4-another-comes-in', (126, 154)),
 ('E4', lambda: shot_cell('c4-another-comes-in', 191, 215, fix_c4), 24, A('c4-another-comes-in', 191, 215), 'the opening, empty', 'c4-another-comes-in', (191, 215)),
 ('G1', lambda: shot_cell('c5-second-gap', 0, 103), 103, A('c5-second-gap', 0, 103), 'inside: the boy walks the far panel open; nobody comes', 'c5-second-gap', (0, 103)),
 ('G2', lambda: shot_cell('c5-second-gap', 103, 133), 30, A('c5-second-gap', 103, 133), 'the second opening, nobody', 'c5-second-gap', (103, 133)),
 ('G3', lambda: shot_cell('c5-second-gap', 155, 216), 61, A('c5-second-gap', 155, 216), 'plan: left piece slides out on push2', 'c5-second-gap', (155, 216)),
 ('G5', lambda: shot_cell('c5-second-gap', 302, 326), 24, A('c5-second-gap', 302, 326), 'plan: two gaps, nobody', 'c5-second-gap', (302, 326)),
 ('Z1', lambda: still(ring_card, 30), 30, ('el',), 'the ring at the card\'s size and place, two gaps, nobody, no type', None, None),
 ('Z2', lambda: still(card_frame, 72), 72, ('el',), 'the same with the card\'s three lines of type', None, None),
]

def build_sound(edl):
    cells = {}; parts = []; log = []
    for e in edl:
        if e[3][0] == 'cell' and e[3][1] not in cells: cells[e[3][1]] = audio(os.path.join(ROOT, 'cells', e[3][1], 'clip.mp4'))
    raw = audio(HALL, 0, 14.0); n = len(raw); F = np.fft.rfft(raw); f = np.fft.rfftfreq(n, 1 / SR); F *= 1 / (1 + (f / 380.0) ** 4)
    hall = np.fft.irfft(F, n).astype(np.float32); c1seg = hall[3 * SR:14 * SR]
    hall *= 0.5 / max(1e-6, np.percentile(np.abs(c1seg), 99.5)) * 0.55
    k1 = cells['c1-knock']; lvl = rms(k1[:SR // 4]) / max(1e-9, rms(hall[3 * SR:3 * SR + SR // 4]))
    pro = hall[:3 * SR] * min(lvl, 3.0)
    el = audio(EL); el = np.concatenate([el] * 4); gains = {}
    for c in GAIN_DB:
        g = 10 ** (GAIN_DB[c] / 20.0); g = min(g, 0.7 / max(1e-6, float(np.abs(cells[c]).max()))) if g > 1 else g
        cells[c] = cells[c] * g; gains[c] = round(20 * np.log10(g), 2)
    pro = pro * 10 ** (gains['c1-knock'] / 20.0); el_ref = rms(el); pos = 0; el_pos = 0; prev = None
    for e in edl:
        sid, n, spec = e[0], e[2] * SPF, e[3]
        if spec[0] == 'cell':
            seg = cells[spec[1]][spec[2] * SPF:spec[3] * SPF]; seg = np.pad(seg, (0, n - len(seg))); src = spec[1] + ' own track, cell frames %d-%d' % (spec[2], spec[3] - 1)
            nxt = cells[spec[1]][max(0, (spec[3] - 1)) * SPF:spec[3] * SPF]
        elif spec[0] == 'pro':
            off = spec[1] * SPF; seg = pro[off:off + n]; src = 'clip 07a81b62 audio s %.2f-%.2f, low-pass 380 Hz' % (off / SR, (off + n) / SR)
        else:                # the street clip (3.2 s) laid end to end, taken up where the last such segment left off; level of the neighbouring cell
            lvl_ref = rms(cells['c4-another-comes-in'][:SR]) if sid == 'X2' else rms(cells['c5-second-gap'][-SR:])
            seg = el[el_pos:el_pos + n].copy() * (lvl_ref / max(1e-9, el_ref)); src = 'clip 14c8b94b audio (3.2 s, laid end to end) from sample %d' % el_pos; el_pos += n
        seg = seg.astype(np.float32).copy(); r = int(0.004 * SR); ramp = np.linspace(0, 1, r, dtype=np.float32)
        cont = prev is not None and ((spec[0] == 'cell' and prev[0] == 'cell' and prev[1] == spec[1] and prev[3] == spec[2]) or (spec[0] == prev[0] and spec[0] in ('pro', 'el')) or (sid == 'K'))
        if not cont:
            seg[:r] *= ramp
            if parts: parts[-1][-r:] *= ramp[::-1]
        parts.append(seg); log.append({'seg': sid, 'from_sample': pos, 'samples': n, 'source': src, 'rms': rms(seg), 'continuous_with_previous': bool(cont)}); pos += n; prev = spec
    mix = np.concatenate(parts)
    # r1: the constant tones near 15.7 and 16.5 kHz (television line whistle carried in the source clips) are removed: everything above 13.5 kHz is taken out
    F = np.fft.rfft(mix); f = np.fft.rfftfreq(len(mix), 1 / SR); F *= 1 / (1 + (f / 13500.0) ** 24); mix = np.fft.irfft(F, len(mix)).astype(np.float32)
    fade = SR // 2; mix[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    pk = float(np.abs(mix).max())
    if pk > 0.89: mix *= 0.89 / pk
    log.append({'cell_gain_db_applied': gains, 'lowpass_hz': 13500})
    return mix, log

def main():
    total = sum(e[2] for e in EDL)
    mix, alog = build_sound(EDL); assert len(mix) == total * SPF
    wav = os.path.join(OUT, 'film.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', wav], input=mix.tobytes(), check=True)
    crf = sys.argv[1] if len(sys.argv) > 1 else '24'
    out = os.path.join(ROOT, 'film.mp4')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (SIZE, SIZE), '-r', str(FPS), '-i', '-',
                            '-i', wav, '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-pix_fmt', 'yuv420p', '-g', '48', '-c:a', 'aac', '-b:a', '112k',
                            '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    f = 0; edl_out = []; only = os.environ.get('ONLY')
    for sid, gen, n, spec, note, cell, rng in EDL:
        f0 = f; k = 0
        for fr in gen():
            enc.stdin.write(np.ascontiguousarray(fr).tobytes()); f += 1; k += 1
        assert k == n, (sid, k, n)
        edl_out.append({'seg': sid, 'kind': 'cell' if rng else 'made', 'cell': cell if rng else None, 'uses': cell, 'cell_frames': [rng[0], rng[1] - 1] if rng else None, 'film_frames': [f0, f - 1],
                        't_s': [round(f0 / FPS, 3), round(f / FPS, 3)], 'note': note, 'audio': list(spec),
                        'input_sha256': sha(os.path.join(ROOT, 'cells', cell, 'clip.mp4')) if rng else None})
        print(sid, f0, f - 1, flush=True)
    enc.stdin.close(); enc.wait()
    json.dump({'fps': FPS, 'frames': f, 'duration_s': f / FPS, 'crf': crf, 'transitions': 'hard cuts only', 'segments': edl_out, 'sound': alog,
               'gate': {'rule': 'cell 2 gate.py: majority (T=%d of 5) held %d frames, then cut += gain*tally; holds below majority' % (T_MAJ, HOLD), 'gain_px_per_vote': GATE.gain,
                        'gain_note': 'authored so that the cut completes 8 frames before the last shot ends', 'slit_x': SLIT_X, 'slit_start_y': SLIT_Y0, 'per_frame': GATE.log},
               'inputs': {'build/ring.py': sha(os.path.join(HERE, 'ring.py')), 'build/wall.py': sha(os.path.join(HERE, 'wall.py')),
                          'ref/card.png': sha(os.path.join(ROOT, 'ref', 'card.png')), 'hall_clip': sha(HALL), 'el_clip': sha(EL),
                          'knocker_rgb': sha(os.path.join(ROOT, 'cells', 'c1-knock', 'layers', 'knocker_rgb.mp4')), 'knocker_alpha': sha(os.path.join(ROOT, 'cells', 'c1-knock', 'layers', 'knocker_alpha.mp4')),
                          'push1': sha(os.path.join(ROOT, 'cells', 'c3-slide', 'streams', 'push1.json')), 'c2_run': sha(os.path.join(ROOT, 'cells', 'c2-show-of-hands', 'records', 'run.json'))}},
              open(os.path.join(HERE, 'edl.json'), 'w'), indent=1)
    print('frames', f, 'dur', f / FPS, 'bytes', os.path.getsize(out))
if __name__ == '__main__':
    main()
