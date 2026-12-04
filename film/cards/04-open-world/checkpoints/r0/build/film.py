"""film.py -- montage editor, card 04 The Open World. One film from the five cells, hard cuts only, one sound track.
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

# ---------------- edit decision list: (id, kind, cell, first cell frame, last cell frame exclusive, note)
EDL = [
 ('P1', 'made', None, 0, 36, 'plan: the closed ring, whole'),
 ('P2', 'made', None, 0, 36, 'plan, close on the right flank, closed'),
 ('K', 'cell', 'c1-knock', 0, 264, 'outside: the man slaps and pounds; wall flexes, stays shut (cell 1 complete, on timeline.json frames 72-336)'),
 ('H', 'cell', 'c2-show-of-hands', 34, 264, 'inside: row arms down under knocks; close arms up; row arms up, two cuts run down (first 34 frames trimmed)'),
 ('S', 'cell', 'c3-slide', 0, 94, 'inside: the boy slides the freed panel; plan insert; both hands, open'),
 ('E', 'cell', 'c4-another-comes-in', 0, 215, 'inside: schoolgirls, the young man, the toddler who does not cross; empty opening'),
 ('G1', 'cell', 'c5-second-gap', 0, 103, 'inside: the boy walks the far panel open'),
 ('G2', 'cell', 'c5-second-gap', 103, 133, 'the second opening, nobody (hold trimmed from 52 identical frames to 30)'),
 ('G3', 'cell', 'c5-second-gap', 155, 216, 'plan: left piece slides out on push2'),
 ('G4', 'cell', 'c5-second-gap', 216, 302, 'tight plan: the man from above crosses the right gap'),
 ('G5', 'cell', 'c5-second-gap', 302, 326, 'plan: two gaps, nobody'),
 ('Z1', 'made', None, 0, 30, 'the ring at the card\'s size and place, two gaps, nobody, no type'),
 ('Z2', 'made', None, 0, 54, 'the same with the card\'s three lines of type'),
]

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
MADE = {'P1': ring_closed, 'P2': ring_flank, 'Z1': ring_card, 'Z2': card_frame}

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

def build_sound(edl):
    cells = {}; parts = []; log = []
    for sid, kind, cell, a, b, _ in edl:
        if kind == 'cell' and cell not in cells: cells[cell] = audio(os.path.join(ROOT, 'cells', cell, 'clip.mp4'))
    # prologue bed: cell 1's law (render.py lines 80-83) applied to clip seconds 0-14, then seconds 0-3 taken
    raw = audio(HALL, 0, 14.0); n = len(raw); F = np.fft.rfft(raw); f = np.fft.rfftfreq(n, 1 / SR); F *= 1 / (1 + (f / 380.0) ** 4)
    hall = np.fft.irfft(F, n).astype(np.float32); c1seg = hall[3 * SR:14 * SR]
    hall *= 0.5 / max(1e-6, np.percentile(np.abs(c1seg), 99.5)) * 0.55
    k1 = cells['c1-knock']; lvl = rms(k1[:SR // 4]) / max(1e-9, rms(hall[3 * SR:3 * SR + SR // 4]))   # cell 1 normalised its mix: match its opening level
    pro = hall[:3 * SR] * min(lvl, 3.0)
    el = audio(EL); c5 = cells['c5-second-gap']; tail = rms(c5[-SR:])
    gains = {}
    pos = 0; el_ref = rms(el)      # the El clip is 3.2 s long: Z1 takes its last 1.25 s, Z2 its first 2.25 s (the clip's own wrap falls on the cut)
    for c in GAIN_DB:                                    # one fixed gain per cell (a level trim, no compression); cell 4 limited by its own peak
        g = 10 ** (GAIN_DB[c] / 20.0); g = min(g, 0.7 / max(1e-6, float(np.abs(cells[c]).max()))) if g > 1 else g
        cells[c] = cells[c] * g; gains[c] = round(20 * np.log10(g), 2)
    pro = pro * 10 ** (gains['c1-knock'] / 20.0); tail = rms(cells['c5-second-gap'][-SR:])
    for sid, kind, cell, a, b, _ in edl:
        n = (b - a) * SPF
        if kind == 'cell':
            seg = cells[cell][a * SPF:b * SPF]; seg = np.pad(seg, (0, n - len(seg))); src = cell + ' own track, cell frames %d-%d' % (a, b - 1)
        elif sid in ('P1', 'P2'):
            off = 0 if sid == 'P1' else 36 * SPF; seg = pro[off:off + n]; src = 'clip 07a81b62 audio s %.2f-%.2f, low-pass 380 Hz' % (off / SR, (off + n) / SR)
        else:
            el_pos = len(el) - n if sid == 'Z1' else 0
            seg = el[el_pos:el_pos + n].copy(); seg *= tail / max(1e-9, el_ref)
            src = 'clip 14c8b94b audio s %.2f-%.2f, gain to cell 5 tail rms' % (el_pos / SR, (el_pos + n) / SR)
        seg = seg.astype(np.float32).copy(); r = int(0.004 * SR); ramp = np.linspace(0, 1, r, dtype=np.float32)
        continuous = sid in ('P2', 'K')      # same bed running on across this cut: no declick needed, none applied
        if not continuous: seg[:r] *= ramp
        if sid not in ('P1', 'P2'): seg[-r:] *= ramp[::-1]
        parts.append(seg); log.append({'seg': sid, 'from_sample': pos, 'samples': n, 'source': src, 'rms': rms(seg)}); pos += n
    mix = np.concatenate(parts); fade = SR // 2; mix[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    pk = float(np.abs(mix).max())
    if pk > 0.89: mix *= 0.89 / pk
    log.append({'cell_gain_db_applied': gains})
    return mix, log

def main():
    total = sum(b - a for _, _, _, a, b, _ in EDL)
    mix, alog = build_sound(EDL); assert len(mix) == total * SPF
    wav = os.path.join(OUT, 'film.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', wav], input=mix.tobytes(), check=True)
    crf = sys.argv[1] if len(sys.argv) > 1 else '24'
    out = os.path.join(ROOT, 'film.mp4')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (SIZE, SIZE), '-r', str(FPS), '-i', '-',
                            '-i', wav, '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-pix_fmt', 'yuv420p', '-g', '48', '-c:a', 'aac', '-b:a', '112k',
                            '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    f = 0; edl_out = []
    for sid, kind, cell, a, b, note in EDL:
        f0 = f
        if kind == 'made':
            fr = MADE[sid]()
            cv2.imwrite(os.path.join(OUT, 'made_%s.png' % sid), fr[..., ::-1])
            for _ in range(b - a): enc.stdin.write(fr.tobytes()); f += 1
        else:
            for fr in cell_frames(cell, a, b): enc.stdin.write(fr.tobytes()); f += 1
        edl_out.append({'seg': sid, 'kind': kind, 'cell': cell, 'cell_frames': [a, b - 1] if kind == 'cell' else None, 'film_frames': [f0, f - 1],
                        't_s': [round(f0 / FPS, 3), round(f / FPS, 3)], 'note': note,
                        'input_sha256': sha(os.path.join(ROOT, 'cells', cell, 'clip.mp4')) if kind == 'cell' else None})
    enc.stdin.close(); enc.wait()
    json.dump({'fps': FPS, 'frames': f, 'duration_s': f / FPS, 'crf': crf, 'transitions': 'hard cuts only', 'segments': edl_out, 'sound': alog,
               'inputs': {'build/ring.py': sha(os.path.join(HERE, 'ring.py')), 'build/wall.py': sha(os.path.join(HERE, 'wall.py')),
                          'ref/card.png': sha(os.path.join(ROOT, 'ref', 'card.png')), 'hall_clip': sha(HALL), 'el_clip': sha(EL)}},
              open(os.path.join(HERE, 'edl.json'), 'w'), indent=1)
    print('frames', f, 'dur', f / FPS, 'bytes', os.path.getsize(out))
if __name__ == '__main__':
    main()
