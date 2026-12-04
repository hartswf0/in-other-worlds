"""Card 08, The Elsewhere: the assembly (montage editor, checkpoint r0).  Rerun: python3 -B build/film.py [film|controls|all]
PICTURE: the four cells' raw rendered frames (sources/<cell>/..., made by cells/<cell>/build) in order, every shot change a cut,
  then the ending: the approach's last frame (= stage.wall(CARD, 1.5, dot)) with stage.card_type, held 96 frames.
SOUND: one track. FORAGED bed under the room cell (clip acefc60e, unfiltered, gain only), the cells' own mixes (their
  foraged bed is the track of clip 233bd201 cut above 350 Hz), HANDMADE: drift's 220 Hz tone carried 1.2 s over the
  cut at 40 s, and the 220 Hz tone held from 52 s and ending with the last frame.
CONTROLS (S198): the room segment with the shelf never moved; the drift segment with the dot under room gravity."""
import os, sys, json, glob, subprocess, wave, random, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD)
import stage
SR = 48000; FPS = 24
CELLS = [('room', 'sources/room/render', 0, 312), ('reach', 'sources/reach/frames-out', 312, 336),
         ('drift', 'sources/drift/frames-out', 648, 312), ('approach', 'sources/approach/raw', 960, 288)]
END0, NEND = 1248, 96; NF = END0 + NEND
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'
BED = CLIPS + 'acefc60e-aea6-533e-ab80-73a1daef5766.mp4'
SHOTS = [  # film frame of each shot's first frame, cell, name, scale
 (0, 'room', '1 WIDE: wall shut, shelf in slot L1, boy comes along the wall', 'wide'),
 (35, 'room', '2 MEDIUM: boy pushes the cover; it knocks on the shelf and returns', 'medium'),
 (72, 'room', '3 WIDE: four pushes carry the shelf down the rail; boy returns', 'wide'),
 (221, 'room', '4 CLOSE: the same source frames; the cover goes, a paper crescent opens', 'medium'),
 (263, 'room', '5 WIDE: cover runs to the park and settles at 1.5; boy stands left of the opening', 'wide'),
 (312, 'reach', 'A wall and whole opening, toddler below reaches, palm on wall, looks round', 'medium'),
 (413, 'reach', 'C print: hand lifts out of the tin pan of seeds', 'close'),
 (445, 'reach', 'D hand with seed rises past the pan, is cut at the rim, comes back', 'medium'),
 (600, 'reach', 'E bare opening', 'medium'),
 (648, 'drift', 'A_eyes print: a boy\'s lids lift', 'close'),
 (696, 'drift', 'O1 opening empty 12 frames, then one ochre dot; it sinks and swings', 'medium'),
 (798, 'drift', 'G girl cut-out looks up', 'close'),
 (823, 'drift', 'O2 dot passes its first place, swells, climbs upper right', 'medium'),
 (924, 'drift', 'M man and girl look up; he points up-right', 'close'),
 (960, 'approach', 'one move from WIDE_ROOM to CARD past the watchers and three paper sheets', 'wide to medium'),
]
def cell_paths():
    out = []
    for name, d, off, n in CELLS:
        fs = sorted(glob.glob(os.path.join(CARD, d, '*.png'))); assert len(fs) == n, (name, len(fs)); out += fs
    return out
def end_frame():
    return stage.card_type(stage.wall(stage.CARD, stage.SHUTTER_PARK, stage.dot_world()))
def frames():
    ps = cell_paths()
    for p in ps: yield np.asarray(Image.open(p).convert('RGB'))
    last = np.asarray(Image.open(ps[-1]).convert('RGB')); bare = np.asarray(stage.wall(stage.CARD, stage.SHUTTER_PARK, stage.dot_world()))
    assert int(np.abs(last.astype(int) - bare.astype(int)).max()) == 0, 'handoff D to ending: approach last frame is not the bare CARD frame'
    e = np.asarray(end_frame())
    for _ in range(NEND): yield e
# ---------------- sound ----------------
def rd(path):
    w = wave.open(path); assert w.getframerate() == SR and w.getnchannels() == 1
    return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32767
def dec(clip):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
def smooth(k): k = np.clip(k, 0, 1); return k * k * (3 - 2 * k)
def sound():
    N = NF * SR // FPS; mix = np.zeros(N); info = {}
    for name, _, off, n in CELLS:
        x = rd(os.path.join(CARD, 'sources', name, name + '.wav')); m = n * SR // FPS; x = np.pad(x, (0, max(0, m - len(x))))[:m].copy()
        k = int(0.004 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k)      # 4 ms edge ramps: no click at a sound cut
        mix[off * SR // FPS: off * SR // FPS + m] += x
    # FORAGED bed under the room cell: clip acefc60e, clip seconds 0 to 13.3, no filter, one gain; it leaves over 0.3 s after the cut
    b = dec(BED); nb = int(13.3 * SR); b = b[:nb]; g = 10 ** (-33 / 20) / np.sqrt((b ** 2).mean()); b = b * g
    t = np.arange(nb) / SR; b *= smooth(t / 0.05) * (1 - smooth((t - 13.0) / 0.3)); mix[:nb] += b
    info['bed'] = dict(clip='acefc60e', clip_s=[0.0, 13.3], film_s=[0.0, 13.3], gain_db=round(20 * np.log10(g), 1), filter=None)
    # HANDMADE: drift's settled 220 Hz tone (phase 0 at 40.0 s, level 0.055: cells/drift/handoff.json) carried across the cut and let go
    t = np.arange(int(1.2 * SR)) / SR; i0 = 40 * SR; mix[i0:i0 + len(t)] += 0.055 * np.sin(2 * np.pi * 220 * t) * (1 - smooth(t / 1.2))
    # HANDMADE: the approach's sine arrives on 220 Hz at 52.0 s; it is held, phase-continuous, and ends with the last frame
    i1 = 52 * SR; seg = mix[i1 - 4096:i1 - 192]; ts = (np.arange(-4096, -192)) / SR
    A = np.stack([np.sin(2 * np.pi * 220 * ts), np.cos(2 * np.pi * 220 * ts)], 1); c = np.linalg.lstsq(A, seg, rcond=None)[0]
    amp = float(np.hypot(*c)); ph = float(np.arctan2(c[1], c[0])); t = np.arange(N - i1 + 192) / SR - 192 / SR
    tone = amp * np.sin(2 * np.pi * 220 * t + ph) * (1 - smooth((t - 2.0) / 2.0))
    k = 192; mix[i1 - k:i1] = mix[i1 - k:i1] * np.linspace(1, 0, k) + tone[:k] * np.linspace(0, 1, k); mix[i1:] = tone[k:]
    info['end_tone'] = dict(hz=220.0, fitted_level=round(amp, 4), fitted_phase_rad=round(ph, 3), held_s=[52.0, 54.0], ends_s=56.0)
    mix *= 0.85; info['master_gain'] = 0.85      # one gain on the whole track: the room cell's knocks peak at 0.98 before the bed is added
    info['peak'] = float(np.abs(mix).max()); assert info['peak'] < 0.99
    return mix, info
def write_wav(x, path):
    with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
def encode(gen, out, wav=None, size=960, crf=16):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x960', '-r', str(FPS), '-i', '-']
    if wav: cmd += ['-i', wav]
    cmd += ['-vf', 'scale=%d:%d:flags=lanczos' % (size, size), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', str(crf), '-preset', 'slow']
    if wav: cmd += ['-c:a', 'aac', '-b:a', '128k', '-shortest']
    else: cmd += ['-an']
    cmd += ['-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); n = 0
    for a in gen: p.stdin.write(np.ascontiguousarray(a, dtype=np.uint8).tobytes()); n += 1
    p.stdin.close(); assert p.wait() == 0; return n
def film():
    os.makedirs(os.path.join(CARD, 'sources', 'film'), exist_ok=True); wav = os.path.join(CARD, 'sources', 'film', 'film.wav')
    mix, info = sound(); write_wav(mix, wav)
    n = encode(frames(), os.path.join(CARD, 'film.mp4'), wav); assert n == NF
    ps = cell_paths(); Image.open(ps[312 + 212]).convert('RGB').save(os.path.join(CARD, 'poster.jpg'), quality=88)
    json.dump(dict(frames=NF, fps=FPS, seconds=NF / FPS, cells=[dict(cell=c, frames_dir=d, film_frame0=o, frames=k) for c, d, o, k in CELLS],
                   ending=dict(film_frame0=END0, frames=NEND, frame='stage.card_type(stage.wall(CARD, 1.5, dot_world()))', cut=False,
                               note='same frame as the approach\'s last; the card\'s type comes on at 52.0 s'),
                   shots=[dict(film_frame=f, t=round(f / FPS, 3), cell=c, what=w, scale=s) for f, c, w, s in SHOTS], transitions='cuts only', sound=info,
                   poster='reach cell frame 212 (film frame 524)'), open(os.path.join(CARD, 'cuts.json'), 'w'), indent=1)
    print('film', n, os.path.getsize(os.path.join(CARD, 'film.mp4')), info)
# ---------------- controls (S198) ----------------
def control_gravity():
    """drift segment, dot under room gravity: same first frame and place, then free fall (1 world px = 1 cm, as cells/reach/handoff.json
    assumes for its 'falls' candidate: 980 cm/s2 = 1.70 px/frame2), restitution 0.3, comes to rest at the bottom of the opening."""
    log = json.load(open(os.path.join(CARD, 'cells/drift/framelog.json'))); ps = cell_paths()[648:960]
    r = log[60]['r_world']; x, y = log[60]['world']; rest = stage.dot_world((181.0, stage.OP['c'][1] + stage.OP['ry'] - 2.0 - 8.7))[1]
    v = 0.0; g = 980.0 / FPS ** 2; track = []
    for f, rec in enumerate(log):
        if 'cam' not in rec: yield np.asarray(Image.open(ps[f]).convert('RGB')); continue
        dot = None
        if f >= 60:
            dot = (x, y); track.append([f, x, y]); v += g; y += v
            if y >= rest: y = rest; v = -0.3 * v if abs(v) > 1.5 else 0.0
        fr = stage.wall(rec['cam'], 1.0, dot, r if dot else None); a = np.asarray(fr).copy()
        if dot:
            sx, sy = stage.project(dot, rec['cam'], stage.D_DOT); rr = r * stage.scale(rec['cam'], stage.D_DOT) + 1.0
            yy, xx = np.mgrid[0:960, 0:960]; q = (xx - sx) ** 2 + (yy - sy) ** 2; a[(q > rr * rr) & (q < (rr + 6) ** 2) & stage.opening_mask(rec['cam'], 1.0)] = stage.PAPER
        yield a
    json.dump(dict(g_world_px_per_frame2=g, rest_world_y=rest, track=track), open(os.path.join(CARD, 'controls', 'gravity_track.json'), 'w'))
def control_shelf():
    """room segment, shelf never moved: shots 1 and 2 as in the film, shot 3 (the shelf pushes) left out, then shots 4 and 5 from the
    cell's own isolated control simulation engine.simulate('leave_shelf')."""
    sys.path.insert(0, os.path.join(CARD, 'cells', 'room', 'build')); import render as RR, engine
    RR.SHELF = RR.shelf_rgba(); sim = engine.simulate('move_shelf'); T = sim['timeline']; ctl = engine.simulate('leave_shelf'); DC = RR.displayed(ctl['rows'], T)
    ps = cell_paths()
    for f in range(0, 72): yield np.asarray(Image.open(ps[f]).convert('RGB'))
    for f in range(221, 312): yield np.asarray(RR.draw_frame(T[f], T[f]['station'], DC[f]['xs'], DC[f]['xsh']).convert('RGB'))
def controls():
    C = os.path.join(CARD, 'controls'); os.makedirs(C, exist_ok=True); ps = cell_paths()
    rnd = random.Random(8); key = {}
    for pair, film_gen, ctl_gen in (('room', lambda: (np.asarray(Image.open(p).convert('RGB')) for p in ps[0:312]), control_shelf),
                                    ('drift', lambda: (np.asarray(Image.open(p).convert('RGB')) for p in ps[648:960]), control_gravity)):
        names = ['X', 'Y']; rnd.shuffle(names)
        for nm, gen, what in ((names[0], film_gen, 'film'), (names[1], ctl_gen, 'control')):
            out = os.path.join(C, 'pair_%s_%s.mp4' % (pair, nm)); n = encode(gen(), out, None, 480, 24); key['pair_%s_%s.mp4' % (pair, nm)] = dict(what=what, frames=n)
    json.dump(dict(note='KEY: do not show to blind readers. Silent, 480 px, no type.', key=key), open(os.path.join(C, 'key.json'), 'w'), indent=1); print(key)
if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('film', 'all'): film()
    if what in ('controls', 'all'): controls()
