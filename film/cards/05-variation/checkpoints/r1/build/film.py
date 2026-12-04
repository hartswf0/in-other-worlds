"""Card 05, The Variation: the film compiler (B27 Remotion run in Python, no React).
One typed manifest (build/film.json) -> frames -> film.mp4 + one sound track + film_trace.json.
  python3 build/film.py render     compose every frame, hash it, encode, mix sound, mux, poster, side-by-side
  python3 build/film.py hash       compose every frame again in a fresh process and compare hashes with film_trace.json
Picture (repair round 1): every cell shot is re-rendered from the cells' layers by build/restage.py and build/restage_cell3.py
(the editor's re-staging: re-cut cell 2, one-photograph cell 3, the leaving at the end of cell 5, ring birth without a hairline);
the ending is drawn here through build/restage.py (stage.py's schedule, refitted ring places); the type is cut from ref/card.png
(alpha from ink density; a threshold matte, not a matting solver).
Nothing here draws type, labels or arrows before global frame 1500. Hard cuts only: a frame comes from exactly one shot."""
import sys, os, json, hashlib, subprocess, wave, math
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
sys.path.insert(0, CARD)
import stage  # frozen; imported, never copied
sys.path.insert(0, HERE); import restage; restage.patch()
M = json.load(open(os.path.join(HERE, 'film.json')))
W, H, FPS, N = M['format']['width'], M['format']['height'], M['format']['fps'], M['format']['frames']
OUT = os.path.join(CARD, 'sources', 'film'); os.makedirs(OUT, exist_ok=True)
SR = M['audio']['sample_rate']


def P(rel): return os.path.join(CARD, rel)


def shot_at(f):
    for s in M['shots']:
        if s['in'] <= f < s['out']: return s
    raise ValueError(f)


# ---------- the card's type, cut from the card (FORAGED from the plate crop; matte HANDMADE here) ----------
_type = None
def type_layer():
    """-> (alpha 960x960 float 0..1, ink rgb). Alpha = ink density of ref/card.png inside the two type bands only."""
    global _type
    if _type is None:
        c = np.asarray(Image.open(P('ref/card.png')).convert('RGB')).astype(np.float32)
        lum = c.mean(2); paper = float(np.median(lum)); dark = float(np.percentile(lum, 0.3))
        a = np.clip((paper - lum) / (paper - dark), 0, 1)
        band = np.zeros_like(a)
        for y0, y1 in M['shots'][-1]['type_bands_card_px']: band[y0:y1] = 1
        a = a * band
        ink = [int(round(float(np.median(c[..., k][a > 0.85])))) for k in range(3)]
        big = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
        big = np.clip((big - 0.22) / 0.56, 0, 1)      # trimap-like squeeze: paper noise to 0, ink core to 1, edge fractional
        _type = (big, ink)
    return _type


def compose(f):
    """global frame -> RGB uint8 array. Deterministic: depends on f and the manifest only."""
    s = shot_at(f)
    if s['kind'] == 'cell_frames':
        return np.asarray(Image.open(P(s['frames'].format(f - s['in']))).convert('RGB'))
    img = restage.draw_rings_and_disc(Image.new('RGB', (W, H), stage.PAPER), f)
    a = np.asarray(img).astype(np.float32)
    if s['kind'] == 'stage+type':
        al, ink = type_layer(); a = a * (1 - al[..., None]) + np.array(ink, np.float32) * al[..., None]
    return np.clip(a + 0.5, 0, 255).astype(np.uint8)


def frame_hashes(sink=None):
    hs = []
    for f in range(N):
        a = compose(f); b = a.tobytes(); hs.append(hashlib.sha256(b).hexdigest())
        if sink: sink.write(b)
    return hs


# ---------- sound: one track ----------
def read_wav(p):
    w = wave.open(p); n = w.getnframes(); ch = w.getnchannels(); assert w.getframerate() == SR
    x = np.frombuffer(w.readframes(n), '<i2').astype(np.float32) / 32768.0
    return x.reshape(-1, ch).mean(1) if ch > 1 else x


def band(x, lo, hi):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1.0 / SR); X[(fr < lo) | (fr > hi)] = 0; return np.fft.irfft(X, len(x)).astype(np.float32)


def mix():
    A = M['audio']; n = N * SR // FPS; out = np.zeros(n, np.float32); rng = np.random.default_rng(M['seed'])
    fade = int(A['stem_edge_fade_ms'] * SR / 1000); ramp = 0.5 - 0.5 * np.cos(np.pi * np.arange(fade) / fade)
    for st in A['stems']:
        x = read_wav(P(st['wav'])) * st.get('gain', 1.0); x[:fade] *= ramp; x[-fade:] *= ramp[::-1]
        for sw in st.get('swells', []):          # a reversed event is made to swell in and stop: gain rises as u^p over the window, then the stem returns to 1
            a, b = [int((g - st['at']) * SR / FPS) for g in sw['frames']]; u = np.linspace(0, 1, b - a); x[a:b] *= sw['floor'] + (1 - sw['floor']) * u ** sw['power']
            k = int(0.02 * SR); x[b - k:b] *= np.linspace(1, 0, k); x[b:b + k] *= np.linspace(0, 1, k)
        if 'tail_fade_s' in st: k = int(st['tail_fade_s'] * SR); x[-k:] *= np.linspace(1, 0, k) ** 2
        i = st['at'] * SR // FPS; out[i:i + len(x)] += x[:n - i]
    b = A['bed']; bed = band(rng.standard_normal(n).astype(np.float32), *b['band_hz'])
    bed *= (1 + b['swell_depth'] * np.sin(2 * np.pi * b['swell_hz'] * np.arange(n) / SR))
    bed *= 10 ** (b['rms_dbfs'] / 20.0) / np.sqrt(np.mean(bed ** 2)); out += bed          # never restarts, never fades at a cut
    r = A['ring_travel']; i0 = r['from'] * SR // FPS; i1 = (r['to'] + 8) * SR // FPS; t = np.arange(i1 - i0) / SR; ff = r['from'] + t * FPS
    fk = np.arange(r['from'], r['to'] + 10)
    for k in range(4):
        st = np.array([restage.ring_state(int(g))[k][:3] for g in fk]); rad = np.interp(ff, fk, st[:, 2])
        sp = np.hypot(np.gradient(st[:, 0]), np.gradient(st[:, 1])); sp = np.interp(ff, fk, sp / max(sp.max(), 1e-6))
        ph = 2 * np.pi * np.cumsum(30000.0 / rad) / SR; out[i0:i1] += (r['gain'] * sp * np.sin(ph)).astype(np.float32)
    e = int(0.06 * SR); out[-e:] *= np.linspace(1, 0.2, e)
    out = np.clip(out, -0.98, 0.98)
    p = os.path.join(OUT, 'film.wav'); w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype('<i2').tobytes()); w.close()
    return p, hashlib.sha256((out * 32767).astype('<i2').tobytes()).hexdigest()


def encode(crf):
    vid = os.path.join(OUT, 'video.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf), '-threads', '4', '-g', '48', '-bf', '2',
           '-x264-params', 'aq-mode=3:deblock=1,1:psy-rd=0.2,0:trellis=2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
           '-color_range', 'tv', '-movflags', '+faststart', vid]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE); hs = frame_hashes(pr.stdin); pr.stdin.close(); assert pr.wait() == 0
    return vid, hs


def render():
    crf = int(sys.argv[2]) if len(sys.argv) > 2 else 17
    vid, hs = encode(crf); wav, ah = mix()
    film = P(M['outputs']['film'])
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '96k', '-ac', '1',
                           '-shortest', '-movflags', '+faststart', film])
    vmd5 = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', film, '-map', '0:v', '-c', 'copy', '-f', 'md5', '-']).decode().strip()
    cuts = sorted({s['in'] for s in M['shots']} | {c[0] for s in M['shots'] for c in s.get('subshots', [])}); cuts = [c for c in cuts if c > 0]
    Image.fromarray(compose(M['outputs']['poster_frame'])).save(P(M['outputs']['poster']), quality=90)
    last = Image.fromarray(compose(N - 1)); ref = Image.open(P('ref/card.png')).convert('RGB').resize((W, H), Image.LANCZOS)
    side = Image.new('RGB', (W * 2 + 24, H), stage.PAPER); side.paste(last, (0, 0)); side.paste(ref, (W + 24, 0)); side.save(P(M['outputs']['side_by_side']), quality=90)
    json.dump(dict(manifest_sha256=hashlib.sha256(open(os.path.join(HERE, 'film.json'), 'rb').read()).hexdigest(), crf=crf, frames=N,
                   frames_digest=hashlib.sha256(''.join(hs).encode()).hexdigest(), distinct_frames=len(set(hs)), audio_pcm_sha256=ah,
                   video_stream_md5=vmd5, cuts=cuts, bytes=os.path.getsize(film), frame_sha256=hs), open(P(M['outputs']['trace']), 'w'))
    print('rendered', film, os.path.getsize(film), 'bytes; distinct frames', len(set(hs)))


def rehash():
    t = json.load(open(P(M['outputs']['trace']))); hs = frame_hashes()
    diff = [i for i, (a, b) in enumerate(zip(hs, t['frame_sha256'])) if a != b]
    print(json.dumps(dict(second_pass_frames=len(hs), differing=len(diff), first=diff[:5])))
    t['second_pass'] = dict(differing_frames=len(diff), evidence='measured: frames composed again in a fresh process, sha256 compared'); json.dump(t, open(P(M['outputs']['trace']), 'w'))


if __name__ == '__main__':
    {'render': render, 'hash': rehash}[sys.argv[1] if len(sys.argv) > 1 else 'render']()
