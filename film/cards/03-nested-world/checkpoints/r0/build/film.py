#!/usr/bin/env python3
"""Card 03 The Nested World: assembly. One picture track, one sound track, hard cuts only.
Picture: pre-encode frame stores of the cells (PNG) where they exist; cell turn has none, so its clip.mp4 is decoded (loss logged).
End card: rest figure drawn from cells/put/world.json, type as ink coverage taken from ref/card.png.
Usage: python3 build/film.py [frames|sound|encode|all]
Writes frames-film/ (git-ignored), sources/film/film.wav, film.mp4, poster.jpg, build/edl.json, build/sound_report.json."""
import os, sys, json, hashlib, subprocess, wave, math
import numpy as np, cv2
from PIL import Image

CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CELLS = os.path.join(CARD, 'cells'); SRC = os.path.join(CARD, 'sources'); OUT = os.path.join(CARD, 'frames-film')
TMP = os.path.join(SRC, 'film'); FPS = 24; W = H = 960; SR = 48000
GEO = json.load(open(os.path.join(CARD, 'ref', 'geometry.json')))
PAPER = tuple(GEO['colours']['paper']); BLACK = tuple(GEO['colours']['black']); OCHRE = tuple(GEO['colours']['ochre']); INNER = tuple(GEO['colours']['inner_paper'])

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

# ---------------------------------------------------------------- the cut (EDL)
# each entry: id, cell, frame store, [first, last+1) cell frame, optional punch-in (k, centre)
PUNCH = dict(k=1.4, c=(520, 420))          # editor's closer station inside cell house (hands on the keys and the screen)
EDL = [
    dict(id='H1', cell='house', store='sources/house/frames-out', span=[0, 48],   note='source shot: woman, remote, set (full frame)'),
    dict(id='H2', cell='house', store='sources/house/frames-out', span=[48, 96],  note='paper stage CLOSE: presses 1-2'),
    dict(id='H3', cell='house', store='sources/house/frames-out', span=[96, 144], punch=PUNCH, note='editor punch-in 1.4x: presses 3-4'),
    dict(id='H4', cell='house', store='sources/house/frames-out', span=[144, 228], note='CLOSE: presses 5-6, sixth finds paper'),
    dict(id='P1', cell='put', store='cells/put/frames-render', span=[0, 60],     note='source shot: cup set on the wheel dish'),
    dict(id='P2', cell='put', store='cells/put/frames-render', span=[60, 220],   note='paper CLOSE: carry, hesitate, release, drop, strike, rock'),
    dict(id='P3', cell='put', store='cells/put/frames-render', span=[220, 252],  note='WIDE: rest (trimmed from 56 to 32 frames)'),
    dict(id='R', cell='refuse', store='cells/refuse/frames-render', span=[0, 288], note='twin A/B and three trials; internal cuts as in cells/refuse/edit/edl.json'),
    dict(id='T', cell='turn', store='DECODE:cells/turn/clip.mp4', span=[0, 270],  note='crank; last 18 near-still frames trimmed'),
    dict(id='L', cell='look-in', store='cells/look-in/frames-render', span=[0, 230], note='rings, mirror, lens, cap; its 10 rest-figure frames replaced by the end card'),
]
END = [('E1', 30, []), ('E2', 24, ['header']), ('E3', 24, ['header', 'wordmark']), ('E4', 42, ['header', 'wordmark', 'sentence'])]

def decode_store(mp4):
    d = os.path.join(TMP, 'dec-' + mp4.split('/')[1]);
    if not os.path.isdir(d) or len(os.listdir(d)) == 0:
        os.makedirs(d, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(CARD, mp4), '-start_number', '0', os.path.join(d, '%04d.png')], check=True)
    return d

def punch(im, k, c):
    """Editor's closer station: crop about c and enlarge k times (Lanczos). A cut, not a move. Loss: resampling."""
    M = np.array([[k, 0, W / 2 - k * c[0]], [0, k, H / 2 - k * c[1]]], np.float32)
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=PAPER[::-1])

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

def end_frames():
    fig, geom = rest_figure(); layers, rep = type_layers(); frames = []
    for sid, n, names in END:
        im = fig.astype(np.float32).copy()
        for nm in names:
            y, A, ink = layers[nm]; reg = im[y:y + A.shape[0]]
            reg[:] = reg * (1 - A[..., None]) + np.array(ink[::-1], np.float32) * A[..., None]
        frames.append((sid, n, np.clip(im + 0.5, 0, 255).astype(np.uint8)))
    return frames, geom, rep

# ---------------------------------------------------------------- picture
def build_frames():
    os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
    n = 0; edl = []; hashes = []
    for e in EDL:
        store = decode_store(e['store'][7:]) if e['store'].startswith('DECODE:') else os.path.join(CARD, e['store'])
        first = n
        for i in range(*e['span']):
            im = cv2.imread(os.path.join(store, '%04d.png' % i))
            assert im is not None and im.shape == (H, W, 3), (store, i)
            if 'punch' in e: im = punch(im, e['punch']['k'], e['punch']['c'])
            cv2.imwrite(os.path.join(OUT, '%05d.png' % n), im, [cv2.IMWRITE_PNG_COMPRESSION, 1]); hashes.append(hashlib.sha256(im.tobytes()).hexdigest()); n += 1
        edl.append(dict(e, film_frames=[first, n], t=[round(first / FPS, 3), round(n / FPS, 3)], source_first_sha256=sha(os.path.join(store, '%04d.png' % e['span'][0])) if not e['store'].startswith('DECODE:') else None))
    ef, geom, rep = end_frames()
    for sid, k, im in ef:
        first = n
        for _ in range(k):
            cv2.imwrite(os.path.join(OUT, '%05d.png' % n), im, [cv2.IMWRITE_PNG_COMPRESSION, 1]); hashes.append(hashlib.sha256(im.tobytes()).hexdigest()); n += 1
        edl.append(dict(id=sid, cell='end', store='handmade: build/film.py end_frames()', film_frames=[first, n], t=[round(first / FPS, 3), round(n / FPS, 3)]))
    json.dump(dict(fps=FPS, frames=n, duration_s=n / FPS, transitions='hard cuts only', segments=edl, end_card=dict(geometry=geom, type=rep),
                   inputs={k: sha(os.path.join(CARD, k)) for k in ('cells/put/world.json', 'ref/card.png', 'ref/geometry.json', 'cells/turn/clip.mp4')},
                   frame_sha256=hashes), open(os.path.join(CARD, 'build', 'edl.json'), 'w'), indent=1)
    print('frames', n, n / FPS, 's')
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
def edge(x, ms=4):
    n = int(SR * ms / 1000); x = x.copy(); r = np.linspace(0, 1, n, dtype=np.float32); x[:n] *= r; x[-n:] *= r[::-1]; return x   # 4 ms declick at cuts (not a crossfade)

def build_sound():
    edl = json.load(open(os.path.join(CARD, 'build', 'edl.json'))); N = edl['frames']; total = int(N * SR / FPS)
    stems = dict(house=rd(os.path.join(SRC, 'house', 'house_mix.wav')), put=rd(os.path.join(SRC, 'put', 'put.wav')), refuse=rd(os.path.join(SRC, 'refuse', 'refuse_mix.wav')),
                 turn=rd(os.path.join(SRC, 'turn', 'turn_mix.wav')), **{'look-in': rd(os.path.join(SRC, 'look-in', 'mix.wav'))})
    gain = dict(house=0.0, put=9.0, refuse=-7.0, turn=-2.0, **{'look-in': -1.0})      # dB, one level for one track
    rep = dict(sample_rate=SR, cell_gain_db=gain, replacements=[], segments=[])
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
    mix = np.zeros(total, np.float32)
    for s in edl['segments']:
        if s['cell'] == 'end': continue
        x = stems[s['cell']][fs(s['span'][0]):fs(s['span'][1])] * 10 ** (gain[s['cell']] / 20); o = fs(s['film_frames'][0])
        x = edge(x); mix[o:o + len(x)] += x[:total - o]
        rep['segments'].append(dict(id=s['id'], t=s['t'], stem=s['cell'], cell_s=[s['span'][0] / FPS, s['span'][1] / FPS], rms_db=db(x), voiced_fraction=voicing(x)))
    # bridge bed: room tone, All My Babies (1953) clip 156dc09e 0.3-9.3 s, played forward then backward so the join has no step; under everything and alone under the end card
    bed = clip_audio('156dc09e')[int(0.3 * SR):int(9.3 * SR)]; pal = np.concatenate([bed, bed[::-1]]); bedt = np.tile(pal, total // len(pal) + 1)[:total]
    bg = -37.0 - db(bed); bedt = bedt * 10 ** (bg / 20); mix += bedt
    rep['bed'] = dict(clip='156dc09e All My Babies (1953) 0.3-9.3 s', gain_db=bg, level_db=db(bedt), voiced_fraction=voicing(bed), palindrome_period_s=len(pal) / SR, note='room tone bridge across every cut; the only sound under the end card; hard out')
    pk = float(np.abs(mix).max());
    if pk > 0.89: mix *= 0.89 / pk
    rep['peak_before_scale'] = pk
    win = int(0.1 * SR); r = [db(mix[i:i + win]) for i in range(0, total - win, win)]
    rep['min_100ms_rms_db'] = min(r); rep['max_100ms_rms_db'] = max(r); rep['longest_run_below_-60dB_s'] = 0.1 * max([0] + [len(g) for g in ''.join('1' if v < -60 else '0' for v in r).split('0')])
    # foraged share by duration: every stem is foraged except handmade layers inside the cell mixes (see cells' sound logs)
    w = wave.open(os.path.join(TMP, 'film.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(rep, open(os.path.join(CARD, 'build', 'sound_report.json'), 'w'), indent=1); print(json.dumps({k: rep[k] for k in ('replacements', 'bed', 'min_100ms_rms_db', 'peak_before_scale')}, indent=1))

# ---------------------------------------------------------------- encode
def encode():
    out = os.path.join(CARD, 'film.mp4')
    for crf in (15, 16, 17, 18, 19, 20, 21, 22, 23, 24):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(OUT, '%05d.png'), '-i', os.path.join(TMP, 'film.wav'),
                        '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                        '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709', '-g', '24', '-c:a', 'aac', '-b:a', '112k', '-ac', '1', '-movflags', '+faststart', '-shortest', out], check=True)
        size = os.path.getsize(out); print('crf', crf, size)
        if size < 7.7e6: break
    edl = json.load(open(os.path.join(CARD, 'build', 'edl.json'))); edl['encode'] = dict(crf=crf, bytes=size, preset='slow', tune='animation', gop=24, audio='aac 112k mono'); json.dump(edl, open(os.path.join(CARD, 'build', 'edl.json'), 'w'), indent=1)
    # poster: the moment after the strike in cell put (ochre rocking in the hollow, hand just gone), from the pre-encode frames
    pf = [s for s in edl['segments'] if s['id'] == 'P2'][0]['film_frames'][0] + (60 + 100 - 60)
    cv2.imwrite(os.path.join(CARD, 'poster.jpg'), cv2.imread(os.path.join(OUT, '%05d.png' % pf)), [cv2.IMWRITE_JPEG_QUALITY, 90])

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('frames', 'all'): build_frames()
    if what in ('sound', 'all'): build_sound()
    if what in ('encode', 'all'): encode()
