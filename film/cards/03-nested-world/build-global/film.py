#!/usr/bin/env python3
"""Card 03 The Nested World: assembly, repair round 1. One picture track, one sound track, hard cuts only.
Picture: lossless PNG frame stores of the cells; cell turn from sources/turn/frames-render plus a re-render of ticks 118-215 (cells/turn/build/render.py on build/turn_scene_r1.json:
  python3 cells/turn/build/render.py build/turn_scene_r1.json film_r1 sources/film/turn-r1 --ticks=118,...,215).
House segments H2/H4 are staged here: the source shot whole, with only the set's screen replaced (house_room()).
End card: rest figure from cells/put/world.json, fixed; type = ink coverage of ref/card.png laid piece by piece.
Encode: 4:2:0 planes made here (to_yuv420) so that paper zones keep paper chroma; x264 zones put the bits on frames that hold the mark.
Usage: python3 build/film.py [frames|sound|encode|all] [crf ...]
Writes frames-film/ (git-ignored), sources/film/film.wav, film.mp4, poster.jpg, build/edl.json, build/sound_report.json."""
import os, sys, json, hashlib, subprocess, wave, math
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

BR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # branch-global: every output goes here
CARD = os.path.dirname(BR)                                                  # inputs are read from the card root, unchanged
CELLS = os.path.join(CARD, 'cells'); SRC = os.path.join(CARD, 'sources'); OUT = os.path.join(BR, 'frames-film'); WK = os.path.join(BR, 'work')
TMP = os.path.join(SRC, 'film'); FPS = 24; W = H = 960; SR = 48000
GEO = json.load(open(os.path.join(CARD, 'ref', 'geometry.json')))
PAPER = tuple(GEO['colours']['paper']); BLACK = tuple(GEO['colours']['black']); OCHRE = tuple(GEO['colours']['ochre']); INNER = tuple(GEO['colours']['inner_paper'])

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

# ---------------------------------------------------------------- the cut (EDL), repair round 1
# each entry: id, cell, frame source kind, [first, last+1) cell frame (also the cell sound stem span), zone=True where the mark's reserved zones are on screen
import geom as GM
EDL = [   # branch-global (global critics' repair): pacing cut, 53.71 s -> about 35 s; see ../changes.md
    dict(id='H1', cell='house', kind='store', store='sources/house/frames-out', span=[12, 48], note='source shot: woman, remote, set (full frame); first 0.5 s trimmed'),
    dict(id='H2', cell='house', kind='house_room', span=[48, 120], note='HER ROOM STAYS: the same source shot, whole frame substituted on the cell hand column (twos); only the set screen is replaced by the scored rooms; presses 1-2'),
    dict(id='H3', cell='house', kind='store', store='sources/house/frames-out', span=[120, 168], note='cell paper stage CLOSE (set and hands as cut-outs): presses 3-4'),
    dict(id='H4', cell='house', kind='house_room', span=[168, 228], note='her room again: press 5, then the sixth press finds bare paper in the set'),
    # P1 (cup on the wheel dish, 2.5 s) CUT: grey, low contrast, read as a dead pocket by both critics
    dict(id='P2a', cell='put', kind='store', store='cells/put/frames-render', span=[68, 111], zone=True, note='paper CLOSE: carry in and lower (empty-ring lead-in trimmed from 8 frames to 0)'),
    dict(id='P2b', cell='put', kind='store', store='cells/put/frames-render', span=[134, 184], zone=True, note='same shot: the hesitation (cell 111-133) removed at a match (cell 110 vs 134 mean diff 0.02 levels); open, drop, strike, rock; out before the settled hold'),
    # P3 (WIDE rest, 1.3 s) CUT: a finished diagram, and the end card shows the same figure
    # R.A (run A, 2.8 s) CUT: the same act as P2 seen again; the reset tableau below is run A's identical first frame
    dict(id='R.hold', cell='refuse', kind='store', store='cells/refuse/frames-render', span=[68, 69], repeat=10, zone=True, mute=True, note='the identical start tableau (= run A frame 0) held 10 frames: the reset'),
    dict(id='R.B', cell='refuse', kind='refuse_b', span=[68, 186], zone=True, trim_middle=True, note='run B: large onto small, refused, pressed, rolls off (last 6 frames of empty paper cut)'),
    # R.T1 (mirror face in port ring, 1.2 s) CUT: arrives without setup; face also in film 07
    dict(id='T.src', cell='turn', kind='store', store='sources/turn/frames-source', pat='s%04d.png', span=[0, 30], note='source shot: woman cranks a film rewind (halved)'),
    dict(id='T.wide', cell='turn', kind='turn', span=[0, 84], zone=True, note='paper WIDE: gentle crank, lag, ride up, swing back; out as it settles'),
    dict(id='T.close', cell='turn', kind='turn', span=[130, 180], zone=True, note='CLOSE from tick 130, 12 ticks into the hard crank: once round, large; out before the settled hold'),
    # L.A (truck wheel, 0.75 s) CUT: no setup (critic 1); L.B2 (face in hand mirror, 2.5 s) CUT: arbitrary round thing, face shared with film 07
    dict(id='L.B1', cell='look-in', kind='store', store='cells/look-in/frames-render', span=[18, 31], note='paper: the three port rings, openings empty, camera going in'),
    dict(id='L.C1', cell='look-in', kind='store', store='cells/look-in/frames-render', span=[139, 153], note='a ring opens round the lens (going in continues); the lens'),
    dict(id='L.C2', cell='look-in', kind='store', store='cells/look-in/frames-render', span=[164, 218], note='lens, hand, cap (static lens cell 153-163 removed); out 0.5 s after the cap is on'),
]
END_FIRST = 12; END_STEP = 1; END_HOLD = 96    # branch-global: figure alone 12 frames, one cut glyph piece per frame, then the finished card held 96 frames (4.0 s)

def punch(im, k, c):
    M = np.array([[k, 0, W / 2 - k * c[0]], [0, k, H / 2 - k * c[1]]], np.float32)
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=PAPER[::-1])

# ---------------------------------------------------------------- house: her room stays, the set's room changes
HS = json.load(open(os.path.join(CELLS, 'house', 'scene.json'))); XS = {x['f']: x for x in HS['xsheet']}
SCR = dict(c=(788.0, 538.0), a=154.0, b=124.0, n=3.0)     # set screen in the 960 crop of clip 5c34a4f6 (crop x 50..290, x4): hand-fitted superellipse, logged as a manual matte
def screen_matte():
    S = 4; yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32); xx = (xx + 0.5) / S; yy = (yy + 0.5) / S
    m = ((np.abs((xx - SCR['c'][0]) / SCR['a']) ** SCR['n'] + np.abs((yy - SCR['c'][1]) / SCR['b']) ** SCR['n']) < 1).astype(np.float32)
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
_SM = None
def house_room(f):
    """Cell frame f (48..227). Outer: clip 5c34a4f6 frame = the cell's hand column (745 pressed .. 778 lifted), whole frame, crop 50..290, Lanczos x4.
    Inner: the room and room frame the cell's xsheet (seeded score + knight tour) names for f, cover-fitted to the screen box; None -> paper."""
    global _SM
    if _SM is None: _SM = screen_matte()
    x = XS[f]; o = Image.open(os.path.join(SRC, 'house', 'tv', '%04d.png' % (x['hand'] + 1))).convert('RGB').crop((50, 0, 290, 240)).resize((W, H), Image.LANCZOS)
    o = np.asarray(o).astype(np.float32)[..., ::-1]
    x0, y0 = int(SCR['c'][0] - SCR['a']) - 2, int(SCR['c'][1] - SCR['b']) - 2; rw, rh = int(2 * SCR['a']) + 4, int(2 * SCR['b']) + 4; x1 = min(W, x0 + rw)
    inner = np.empty((H, W, 3), np.float32); inner[:] = PAPER[::-1]
    if x['room']:
        r = Image.open(os.path.join(SRC, 'house', 'rooms', x['room'], '%04d.jpg' % (x['room_src'] + 1))).convert('RGB'); s = max(rw / r.width, rh / r.height)
        r = r.resize((int(np.ceil(r.width * s)), int(np.ceil(r.height * s))), Image.LANCZOS); ox = (r.width - rw) // 2; oy = (r.height - rh) // 2
        r = np.asarray(r.crop((ox, oy, ox + rw, oy + rh)))[..., ::-1]; inner[y0:y0 + rh, x0:x1] = r[:, :x1 - x0]
    a = _SM[..., None]; return np.clip(o * (1 - a) + inner * a + 0.5, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- refuse run B: the black ring's hollow steadied
_RB = None
def refuse_b(f):
    """Cell frame f (68..191) = run B tick f-68, rendered by the cell's own executor (cells/refuse/build/draw.py, nest.display_list) from world/runB.trace.json at the cell's stations.
    One thing is changed and declared: the position of the black ring's paper hollow. In the cell it is a free pendulum inside the ring and slops from side to side every tick while the hand rams
    (readers saw strobing). Here, from the grab (tick 18) to the slip (tick 88) its direction from the ring's centre is the law's direction low-pass filtered (first-order, 0.1 per tick), at the
    full hang length R-r, so it hangs and turns slowly; from tick 88 it turns with the roll (angle += dx / R). This is an editor's steadying, not the law. Ticks 0-17 are the cell's frames unchanged."""
    global _RB
    if _RB is None:
        sys.path.insert(0, os.path.join(CELLS, 'refuse', 'build')); import nest, draw, things as TG
        tr = json.load(open(os.path.join(CELLS, 'refuse', 'world', 'runB.trace.json'))); L = TG.B['r'] - TG.B['hollow_r']; sv = None; ang = None; px = None; log = []
        for t, st in enumerate(tr['ticks']):
            b = st['objects']['black']; h = st['objects']['black.hollow']; v = np.array([h[0] - b[0], h[1] - b[1]], float)
            if t < 18: sv = v.copy(); px = b[0]; continue
            if t < 88:
                sv = sv + 0.1 * (v - sv); ang = math.atan2(sv[1], sv[0])
            else: ang += (b[0] - px) / TG.B['r']
            px = b[0]; q = [b[0] + L * math.cos(ang), b[1] + L * math.sin(ang)]; log.append(dict(tick=t, law=[h[0], h[1]], shown=q)); st['objects']['black.hollow'] = q + list(h[2:])
        fm = {r['frame']: r for r in json.load(open(os.path.join(CELLS, 'refuse', 'edit', 'framemap.json')))}; ST = json.load(open(os.path.join(CELLS, 'refuse', 'edit', 'edl.json')))['stations']
        _RB = (nest, draw, TG, tr, fm, ST, log)
    nest, draw, TG, tr, fm, ST, log = _RB; rec = fm[f]; assert rec['run'] == 'B' and rec['tick'] == f - 68
    store = cv2.imread(os.path.join(CELLS, 'refuse', 'frames-render', '%04d.png' % f))
    im = draw.render(nest.display_list(tr, TG.THINGS, rec['tick']), draw.view(ST[rec['station']]['k'], ST[rec['station']]['c']), TG.IMAGES)
    if rec['tick'] < 18: assert np.array_equal(im, store), ('executor does not reproduce the cell frame', f)
    return im

# ---------------------------------------------------------------- end card
def rest_figure():
    wj = json.load(open(os.path.join(CELLS, 'put', 'world.json'))); o = {x['id']: x for x in wj['objects']}
    S = 4; im = np.empty((H * S, W * S, 3), np.uint8); im[:] = PAPER[::-1]
    for oid, col in (('black', BLACK), ('hollow', PAPER), ('ochre', OCHRE), ('middle', INNER)):
        p, r = o[oid]['pos'], o[oid]['r']
        cv2.circle(im, (int(round(p[0] * S)), int(round(p[1] * S))), int(round(r * S)), col[::-1], -1, cv2.LINE_8)
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA), {k: dict(pos=o[k]['pos'], r=o[k]['r']) for k in ('black', 'hollow', 'ochre', 'middle')}

def type_layers():
    """Ink coverage of the three type rows of ref/card.png, enlarged by the stage scale. Pixels of the plate, not set type."""
    card = np.asarray(Image.open(os.path.join(CARD, 'ref', 'card.png')).convert('RGB')).astype(np.float32)
    s = GEO['stage_px']['scale']; out = {}; rep = {}
    for name, (y0, y1) in GEO['type_rows_card_px'].items():
        crop = card[y0:y1]; lum = crop.mean(2)
        lp = float(np.percentile(lum, 90)); lk = float(np.percentile(lum, 0.5)); a = np.clip((lp - 6 - lum) / max(1.0, lp - 6 - lk), 0, 1)
        ink = crop[lum < lk + 25].mean(0) if (lum < lk + 25).any() else np.array(BLACK, np.float32)
        hh = int(round((y1 - y0) * s)); A = cv2.resize(a, (W, hh), interpolation=cv2.INTER_LANCZOS4).clip(0, 1)
        out[name] = (int(round(y0 * s)), A, ink); rep[name] = dict(card_rows=[y0, y1], stage_y=[int(round(y0 * s)), int(round(y0 * s)) + hh], paper_lum=lp, ink_lum=lk, ink_rgb=[float(v) for v in ink], ink_px=int((A > 0.5).sum()))
    return out, rep

def glyph_groups():
    """Column runs of ink in each type row of ref/card.png: the cut pieces. The sentence's last two runs (d and the full stop) are one piece."""
    card = np.asarray(Image.open(os.path.join(CARD, 'ref', 'card.png')).convert('RGB')).astype(np.float32); out = []
    for name in ('header', 'wordmark', 'sentence'):
        y0, y1 = GEO['type_rows_card_px'][name]; lum = card[y0:y1].mean(2); cols = (lum < lum.max() - 60).any(0); runs = []; s = None
        for x, c in enumerate(list(cols) + [False]):
            if c and s is None: s = x
            if not c and s is not None: runs.append([s, x]); s = None
        if name == 'sentence': runs[-2][1] = runs[-1][1]; runs.pop()
        out += [(name, a, b) for a, b in runs]
    return out
def end_frames():
    """Figure fixed and clean for all END_N frames. Type arrives as cut work: one piece of plate ink (a column run of ref/card.png) is laid every END_STEP frames, in reading order, hard, no fade."""
    fig, geom = rest_figure(); layers, rep = type_layers(); s = GEO['stage_px']['scale']; groups = glyph_groups(); frames = []; im = fig.astype(np.float32).copy(); laid = 0; sched = []
    END_N = END_FIRST + END_STEP * (len(groups) - 1) + 1 + END_HOLD
    for k in range(END_N):
        while laid < len(groups) and k >= END_FIRST + END_STEP * laid:
            nm, a, b = groups[laid]; y, A, ink = layers[nm]; xa, xb = int(np.floor((a - 1.5) * s)), int(np.ceil((b + 1.5) * s)); reg = im[y:y + A.shape[0], xa:xb]; AA = A[:, xa:xb, None]
            reg[:] = reg * (1 - AA) + np.array(ink[::-1], np.float32) * AA; sched.append(dict(frame=k, row=nm, card_cols=[a, b], ink_px=int((A[:, xa:xb] > 0.5).sum()))); laid += 1
        frames.append(np.clip(im + 0.5, 0, 255).astype(np.uint8))
    rep['pieces'] = sched; return frames, geom, rep

# ---------------------------------------------------------------- picture
def trim_middle(im, cell, idx, log):
    """Matte correction (B29/B31): in cell refuse the pinching thumb's antialiased tip crosses 2-3 px into the ochre disc's reserved middle on a few frames.
    The cut-out is trimmed at the middle's edge: pixels inside the middle (shrunk 2 px) that are not paper are returned to paper. Counted and logged; refused if large."""
    z = GM.zones(cell, idx)
    if z is None: return im
    yy, xx = np.mgrid[0:H, 0:W]; mid = np.hypot(xx - z[3][0][0], yy - z[3][0][1]) < z[3][1] - 2
    bad = mid & (np.abs(im[..., ::-1].astype(np.int16) - np.array(PAPER, np.int16)).max(2) > 6); n = int(bad.sum())
    if n:
        assert n <= 60, ('trim too large to be an edge correction', cell, idx, n); im = im.copy(); im[bad] = PAPER[::-1]; log.append(dict(cell=cell, cell_frame=idx, px=n))
    return im
def build_frames():
    os.makedirs(OUT, exist_ok=True); os.makedirs(WK, exist_ok=True)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
    n = 0; edl = []; hashes = []; fmap = []; trims = []
    def put(im, cell, idx):
        nonlocal n
        assert im is not None and im.shape == (H, W, 3), (cell, idx)
        cv2.imwrite(os.path.join(OUT, '%05d.png' % n), im, [cv2.IMWRITE_PNG_COMPRESSION, 1]); hashes.append(hashlib.sha256(im.tobytes()).hexdigest()); fmap.append([cell, idx]); n += 1
    for e in EDL:
        first = n
        for i in range(*e['span']):
            if e['kind'] == 'store': im = cv2.imread(os.path.join(CARD, e['store'], e.get('pat', '%04d.png') % i)); key = e['cell']
            elif e['kind'] == 'house_room': im = house_room(i); key = 'house_room'
            elif e['kind'] == 'refuse_b': im = refuse_b(i); key = 'refuse'
            elif e['kind'] == 'turn': im = cv2.imread(os.path.join(SRC, 'turn', 'frames-render', 'p%04d.png' % i) if i < 118 else os.path.join(TMP, 'turn-r1', 'p%04d.png' % i)); key = 'turn_paper'
            if e.get('trim_middle'): im = trim_middle(im, e['cell'], i, trims)
            for _ in range(e.get('repeat', 1)): put(im, key if e['id'] != 'T.src' else 'turn_src', i)
        edl.append(dict(e, film_frames=[first, n], t=[round(first / FPS, 3), round(n / FPS, 3)]))
    ef, geom, rep = end_frames(); first = n
    for k, im in enumerate(ef): put(im, 'end', k)
    edl.append(dict(id='E', cell='end', kind='handmade', store='handmade: build/film.py end_frames()', film_frames=[first, n], t=[round(first / FPS, 3), round(n / FPS, 3)], first_type_frame=first + END_FIRST,
                    note='rest figure from world.json, clean and fixed; plate type laid piece by piece on hard steps'))
    json.dump(dict(fps=FPS, frames=n, duration_s=n / FPS, transitions='hard cuts only', revision='branch-global', segments=edl, frame_map=fmap, matte_trims=trims, refuse_b_hollow=(_RB[6] if _RB else None), house_screen_matte=SCR, turn_edit=GM.TSC['edits'][GM.TEDIT],
                   end_card=dict(geometry=geom, type=rep),
                   inputs={k: sha(os.path.join(CARD, k)) for k in ('cells/put/world.json', 'ref/card.png', 'ref/geometry.json', 'cells/turn/scene.json', 'build/turn_scene_r1.json')},
                   frame_sha256=hashes), open(os.path.join(BR, 'build', 'edl.json'), 'w'), indent=1)
    print('frames', n, n / FPS, 's', 'trims', trims)
    return n

# ---------------------------------------------------------------- sound
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    assert w.getframerate() == SR, p
    return a.reshape(-1, w.getnchannels()).mean(1)
def clip_audio(cid):
    """mono 48 kHz track of an archive-cache clip, decoded by ffmpeg into sources/film/"""
    idx = {c['id'][:8]: c for c in json.load(open(os.path.join(SRC, 'clips.json')))}
    p = os.path.join(TMP, cid + '.wav')
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', idx[cid]['media']['clip'], '-vn', '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', p], check=True)
    return rd(p)
def voicing(x, win=0.04):
    """fraction of 40 ms windows whose autocorrelation peak in 80-300 Hz exceeds 0.6: a proxy for voiced sound, not a speech detector"""
    n = int(SR * win); v = []
    for i in range(0, len(x) - n, n):
        s = x[i:i + n] - x[i:i + n].mean()
        if np.sqrt((s ** 2).mean()) < 10 ** (-45 / 20): v.append(0.0); continue
        ac = np.correlate(s, s, 'full')[n - 1:]; ac /= ac[0] + 1e-9; v.append(float(ac[SR // 300:SR // 80].max()))
    return float((np.array(v) > 0.6).mean()) if v else 0.0
def db(x): return float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9))
def least_voiced(src, n, min_db=-40.0, step=0.1):
    best = None
    for i in range(0, len(src) - n, int(SR * step)):
        s = src[i:i + n]
        if db(s) < min_db: continue
        k = (voicing(s), -db(s))
        if best is None or k < best[0]: best = (k, i)
    return best[1], best[0][0]
def flattest(src, n, min_db=-45.0, step=0.05, unvoiced=False):
    """branch-global: the 1 s window of a track that is most noise-like (highest median spectral flatness, 200-4000 Hz, 43 ms frames): room tone rather than voice or music.
    least_voiced() still let gliding harmonic stacks through (judged from the spectrogram), so the rooms are chosen by flatness instead."""
    best = None; m = 2048; fr = np.fft.rfftfreq(m, 1 / SR); band = (fr > 200) & (fr < 4000); win = np.hanning(m)
    for i in range(0, len(src) - n, int(SR * step)):
        s = src[i:i + n]
        if db(s) < min_db or (unvoiced and voicing(s) > 0): continue
        fl = []
        for j in range(0, n - m, m // 2):
            p = np.abs(np.fft.rfft(s[j:j + m] * win))[band] ** 2 + 1e-12; fl.append(np.exp(np.log(p).mean()) / p.mean())
        k = float(np.median(fl))
        if best is None or k > best[0]: best = (k, i)
    return best[1]
def edge(x, ms=4):
    n = int(SR * ms / 1000); x = x.copy(); r = np.linspace(0, 1, n, dtype=np.float32); x[:n] *= r; x[-n:] *= r[::-1]; return x   # 4 ms declick at cuts (not a crossfade)

def build_sound():
    edl = json.load(open(os.path.join(BR, 'build', 'edl.json'))); N = edl['frames']; total = int(N * SR / FPS)
    stems = dict(house=rd(os.path.join(SRC, 'house', 'house_mix.wav')), put=rd(os.path.join(SRC, 'put', 'put.wav')), refuse=rd(os.path.join(SRC, 'refuse', 'refuse_mix.wav')),
                 turn=rd(os.path.join(SRC, 'turn', 'turn_mix.wav')), **{'look-in': rd(os.path.join(SRC, 'look-in', 'mix.wav'))})
    rep = dict(sample_rate=SR, replacements=[], segments=[])
    fs = lambda f: int(round(f * SR / FPS))
    # replacements inside the stems, made before cutting (cell time):
    # (a) house source shot 0-2 s: least-voiced 2 s of the same clip's own track (5c34a4f6), out of sync, declared
    tv = rd(os.path.join(SRC, 'house', 'tv.wav')); n = fs(48); i, vf = least_voiced(tv, n, -32.0)
    before = voicing(stems['house'][:n]); seg = tv[i:i + n] * 10 ** ((db(stems['house'][:n]) - db(tv[i:i + n])) / 20); stems['house'][:n] = edge(seg)
    rep['replacements'].append(dict(where='house 0-2.0 s (source shot)', with_='clip 5c34a4f6 own track %.2f-%.2f s (least voiced 2 s window), level matched' % (i / SR, (i + n) / SR), voiced_before=before, voiced_after=vf, sync='lost'))
    # (b) turn source shot 1.05-2.5 s: the clip's crank sound 0.234-1.034 s repeated (cell turn amendment 4)
    t = stems['turn']; a, b = int(1.05 * SR), int(2.5 * SR); loop = edge(t[int(0.234 * SR):int(1.034 * SR)].copy()); before = voicing(t[a:b])
    rpt = np.tile(loop, 3)[:b - a]; t[a:b] = edge(rpt)
    rep['replacements'].append(dict(where='turn 1.05-2.5 s (source shot)', with_='clip 77a0080e own track 0.234-1.034 s repeated', voiced_before=before, voiced_after=voicing(t[a:b]), sync='lost after 1.05 s'))
    # (c) look-in shot C (cell frames 138-230): least-voiced window of the camera-room clip's own track (7102b861)
    cam = rd(os.path.join(SRC, 'look-in', '7102b861.wav')); a, b = fs(138), fs(230); i, vf = least_voiced(cam, b - a, -45.0)
    L = stems['look-in']; before = voicing(L[a:b]); seg = cam[i:i + b - a] * 10 ** ((db(L[a:b]) - db(cam[i:i + b - a])) / 20); L[a:b] = edge(seg)
    rep['replacements'].append(dict(where='look-in 5.75-9.58 s (cap shot)', with_='clip 7102b861 own track %.2f-%.2f s (least voiced window), level matched' % (i / SR, (i + b - a) / SR), voiced_before=before, voiced_after=vf, sync='lost'))
    # (e) branch-global: the camera-room clip (7102b861) is a narrated film: its spectrogram shows formant stacks at syllable spacing through most of 4-12.3 s, including the
    # r1 'least voiced' window 4.40-8.23 s that sat under the cap shot (judged from frames of the spectrogram; the autocorrelation proxy missed it). Only 12.35-13.45 s (the clip's tail)
    # shows a steady hum without stacks. Under the new look-in cut (L.B1, L.C1, L.C2 = 3.375 s) that tail is played forward, backward, forward... (as the bed is), level matched.
    L = stems['look-in']; w = cam[int(12.35 * SR):int(13.45 * SR)]; pal = np.concatenate([w, w[::-1]]); need = fs(13) + fs(14) + fs(54); room = np.tile(pal, need // len(pal) + 1); o = 0
    for nm, (c0, c1) in (('L.B1', (18, 31)), ('L.C1', (139, 153)), ('L.C2', (164, 218))):
        a, b = fs(c0), fs(c1); before = voicing(L[a:b]); seg = room[o:o + b - a]; o += b - a
        L[a:b] = edge(seg * 10 ** ((db(L[a:b]) - db(seg)) / 20))
        rep['replacements'].append(dict(where='look-in cell frames %d-%d (film %s)' % (c0, c1, nm), with_='clip 7102b861 own track 12.35-13.45 s (tail hum, no formant stacks seen), palindromed, level matched', voiced_before=before, voiced_after=voicing(L[a:b]), sync='lost'))
    # (d) branch-global: the inner rooms' own tracks under H2-H4 (cell frames 48-228) carried harmonic stacks with gliding pitch at syllable spacing (judged from the spectrogram:
    # voices from the six films in the set). Rebuilt here as the cell did (cells/house/build/scene.py sound()), except that each room now sounds its LEAST VOICED 1.0 s window
    # of its own track instead of the 1.0 s under its picture. Floor (clip 5c34a4f6 from 16.0 s, -44 dB rms) and the handmade key clicks (same seed, same frames) are as in the cell.
    def nrm(a, d): return a * (10 ** (d / 20) / (np.sqrt((a ** 2).mean()) + 1e-9))
    def edg(a, k):
        a = a.copy(); k = min(k, len(a) // 2); a[:k] *= np.linspace(0, 1, k); a[-k:] *= np.linspace(1, 0, k); return a
    HSC = json.load(open(os.path.join(CELLS, 'house', 'scene.json'))); h = stems['house']; a0 = fs(48); before = voicing(h[a0:fs(228)])
    hm = np.zeros(len(h) - a0, np.float32); t = 0; rooms = []     # the cell's floor (clip 5c34a4f6 from 16.0 s) is dropped too: raised, it showed harmonic stacks; the film's room-tone bed keeps the track from silence
    for s in HSC['world']['states']:
        ln = fs(s['frames'])
        if s['clip']:
            rw = rd(os.path.join(SRC, 'house', 'rooms', s['clip'] + '.wav')); i = flattest(rw, ln, -45.0); vf = voicing(rw[i:i + ln])
            keep = vf == 0.0     # rooms whose flattest window still has voiced frames (and showed harmonic stacks in the spectrogram) are left out: floor and click only
            if keep: hm[t:t + ln] += edg(nrm(rw[i:i + ln], -25), 72)
            rooms.append(dict(clip=s['clip'], window_s=[round(i / SR, 2), round((i + ln) / SR, 2)], voiced=vf, used=keep))
        t += ln
    rng = np.random.default_rng(3057)
    for pf in HSC['world']['press_frames']:
        k = fs(pf) - a0; m = int(0.035 * SR); tt = np.arange(m) / SR
        c = (rng.standard_normal(m) * np.exp(-tt / 0.004) * 0.5 + np.sin(2 * np.pi * 2300 * tt) * np.exp(-tt / 0.009) * 0.35 + np.sin(2 * np.pi * 310 * tt) * np.exp(-tt / 0.012) * 0.4) * 0.28
        hm[k:k + m] += c.astype(np.float32)
    h[a0:] = np.clip(hm, -0.98, 0.98)
    rep['replacements'].append(dict(where='house cell 2.0-9.5 s (film H2-H4): the six inner rooms\' sound', with_='each room clip\'s least voiced 1.0 s window of its own track; handmade clicks as in the cell; rooms that kept voiced frames and the cell floor dropped (the bed remains)', rooms=rooms, voiced_before=before, voiced_after=voicing(h[a0:fs(228)]), sync='lost (room tone, not the room under the picture)'))
    # one level for one track: each cell stem is set so that its floor (10th percentile of 100 ms rms) sits at FLOOR dB; put's +18 dB room tone no longer steps at its cuts
    FLOOR = -43.0; win = int(0.1 * SR)
    def floor_db(x): return float(np.percentile([db(x[i:i + win]) for i in range(0, len(x) - win, win)], 10))
    used = {c: np.concatenate([stems[c][fs(s['span'][0]):fs(s['span'][1])] for s in edl['segments'] if s['cell'] == c and not s.get('mute')]) for c in stems}
    gain = {c: float(np.clip(FLOOR - floor_db(used[c]), -14.0, 6.0)) for c in stems}; gain['refuse'] = max(gain['refuse'], -3.0); gain['house'] = -2.885     # branch-global: house pinned to its r1 gain (its floor was removed, so the floor rule would push it +10 dB)     # refuse: the press knocks were nearly absent at -7 dB
    rep['cell_gain_db'] = gain; rep['cell_floor_db_before_gain'] = {c: floor_db(used[c]) for c in stems}
    mix = np.zeros(total, np.float32)
    for s in edl['segments']:
        if s['cell'] == 'end' or s.get('mute'): continue
        x = stems[s['cell']][fs(s['span'][0]):fs(s['span'][1])] * 10 ** (gain[s['cell']] / 20); o = fs(s['film_frames'][0])
        x = edge(x); mix[o:o + len(x)] += x[:total - o]
        rep['segments'].append(dict(id=s['id'], t=s['t'], stem=s['cell'], cell_s=[s['span'][0] / FPS, s['span'][1] / FPS], rms_db=db(x), floor_db=floor_db(x) if len(x) > 2 * win else None, voiced_fraction=voicing(x)))
    # bridge bed: room tone, All My Babies (1953) clip 156dc09e 0.3-9.3 s, played forward then backward so the join has no step; under everything and alone under the end card
    bed = clip_audio('156dc09e')[int(0.3 * SR):int(9.3 * SR)]; pal = np.concatenate([bed, bed[::-1]]); bedt = np.tile(pal, total // len(pal) + 1)[:total]
    bg = -37.0 - db(bed); bedt = bedt * 10 ** (bg / 20); mix += bedt
    rep['bed'] = dict(clip='156dc09e All My Babies (1953) 0.3-9.3 s', gain_db=bg, level_db=db(bedt), voiced_fraction=voicing(bed), palindrome_period_s=len(pal) / SR, note='room tone bridge across every cut; the only sound under the end card; hard out')
    fo = int(0.75 * SR); mix[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32) ** 2   # branch-global: the bed fades out over the last 0.75 s of the held card instead of a hard out
    rep['end_fade_s'] = 0.75
    pk = float(np.abs(mix).max());
    if pk > 0.89: mix *= 0.89 / pk
    rep['peak_before_scale'] = pk
    win = int(0.1 * SR); r = [db(mix[i:i + win]) for i in range(0, total - win, win)]
    rep['min_100ms_rms_db'] = min(r); rep['max_100ms_rms_db'] = max(r); rep['longest_run_below_-60dB_s'] = 0.1 * max([0] + [len(g) for g in ''.join('1' if v < -60 else '0' for v in r).split('0')])
    # foraged share by duration: every stem is foraged except handmade layers inside the cell mixes (see cells' sound logs)
    w = wave.open(os.path.join(WK, 'film.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(rep, open(os.path.join(BR, 'build', 'sound_report.json'), 'w'), indent=1); print(json.dumps({k: rep[k] for k in ('replacements', 'bed', 'min_100ms_rms_db', 'peak_before_scale')}, indent=1))

# ---------------------------------------------------------------- encode
KR, KB = 0.2126, 0.0722
def to_yuv420(im, paper_stage):
    """BGR frame -> BT.709 limited-range planar 4:2:0, made here so that the reserved paper survives subsampling.
    On paper-stage frames: (1) pixels already within 6 levels of paper are written as exact paper (they pass the bar before encoding; this removes sub-threshold antialias residue);
    (2) chroma is taken from a copy in which paper is grown 4 px into its neighbours, so no ochre or black chroma sample is averaged into, or interpolated across, a paper zone.
    Cost, declared: a 2-4 px rim of black, ochre and cut-outs next to paper carries paper chroma (slightly desaturated edge). Luma is untouched."""
    f = im[..., ::-1].astype(np.float32); P = np.array(PAPER, np.float32); cs = f
    if paper_stage:
        dev = np.abs(f - P).max(2); f = np.where((dev <= 6)[..., None], P, f); cs = f.copy()
        pm = cv2.dilate((dev <= 8).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); cs[pm > 0] = P
    def conv(g):
        R, G, B = g[..., 0], g[..., 1], g[..., 2]; Y = KR * R + (1 - KR - KB) * G + KB * B; return Y, (B - Y) / (2 * (1 - KB)), (R - Y) / (2 * (1 - KR))
    Y = conv(f)[0]; _, U, V = conv(cs)
    q = lambda p, o, s: np.clip(np.round(o + s * p / 255), 0, 255).astype(np.uint8)
    return q(Y, 16, 219).tobytes() + q(cv2.resize(U, (W // 2, H // 2), interpolation=cv2.INTER_AREA), 128, 224).tobytes() + q(cv2.resize(V, (W // 2, H // 2), interpolation=cv2.INTER_AREA), 128, 224).tobytes()
def encode():
    out = os.path.join(BR, 'film.mp4'); edl = json.load(open(os.path.join(BR, 'build', 'edl.json'))); N = edl['frames']
    FULL = ('H1', 'H2', 'H4', 'T.src')                       # full-frame archive footage: no paper stage, coarser
    stage = np.ones(N, bool); zones = []
    for s in edl['segments']:
        a, b = s['film_frames']
        if s['id'] in FULL: stage[a:b] = False
        if not (s.get('zone') or s['cell'] == 'end'): zones.append('%d,%d,b=%s' % (a, b - 1, '0.12' if s['id'] in FULL else '0.2'))   # bits go to the frames that hold the mark's reserved zones
    yuvp = os.path.join(WK, 'film.yuv')
    with open(yuvp, 'wb') as fh:
        for i in range(N): fh.write(to_yuv420(cv2.imread(os.path.join(OUT, '%05d.png' % i)), bool(stage[i])))
    tried = []
    for crf in (float(a) for a in (sys.argv[2:] or ['6', '7', '8', '9', '10', '11', '12', '14', '16'])):
        x264 = 'keyint=24:psy-rd=0,0:aq-mode=0:chroma-qp-offset=-4:zones=' + '/'.join(zones)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', yuvp, '-i', os.path.join(WK, 'film.wav'),
                        '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                        '-x264-params', x264, '-c:a', 'aac', '-b:a', '72k', '-ac', '1', '-movflags', '+faststart', '-shortest', out], check=True)
        size = os.path.getsize(out); print('crf', crf, size, flush=True); tried.append([crf, size])
        if size < 7.9e6: break
    os.remove(yuvp)
    edl['encode'] = dict(crf=crf, tried=tried, bytes=size, preset='slow', x264_params=x264, audio='aac 72k mono', yuv='made in build/film.py to_yuv420 (paper-preserving chroma on paper-stage frames)')
    json.dump(edl, open(os.path.join(BR, 'build', 'edl.json'), 'w'), indent=1)
    # poster: the moment after the strike in cell put (ochre rocking in the hollow, hand just gone), from the pre-encode frames
    pf = [s for s in edl['segments'] if s['id'] == 'P2b'][0]['film_frames'][0] + 16
    cv2.imwrite(os.path.join(BR, 'poster.jpg'), cv2.imread(os.path.join(OUT, '%05d.png' % pf)), [cv2.IMWRITE_JPEG_QUALITY, 90])

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('frames', 'all'): build_frames()
    if what in ('sound', 'all'): build_sound()
    if what in ('encode', 'all'): encode()
