"""film.py: assembles card 06, The Bridge (58 s). Rerun: python3 build/ending.py && python3 build/film.py [--control]
Picture: the four cells' rendered scenes (cells/<name>/clip.mp4, each rebuilt by that cell's build script from its layers and sources) are decoded
and joined to the editor's ending (sources/film/ending/*.png from build/ending.py) by HARD CUTS: frames are concatenated, never blended.
Sound: one track. Each cell's own mix (its clip's sound under its own footage, band tone from its simulation, footfalls on its contact frames)
is decoded and joined with a 6 ms declick at each join; the ending's sound is made here (shoes clip bed, footfalls on the ending's contact frames,
band tone at the pull of the simulation's last state, falling to a floor under the card).
--control builds the S273 control variant (silent): the first try holds, i.e. the step cell is replaced by cell haul from its frame 70 on."""
import os, sys, json, subprocess, hashlib, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD)
import stage as st
SRC = os.path.join(CARD, 'sources', 'film'); os.makedirs(SRC, exist_ok=True)
CELLS = [('bank', 264), ('proposal', 264), ('step', 312), ('haul', 336)]; NEND = 216; SR = 44100; SPF = SR / 24.0
SHOES = '/home/user/hartswf0/cineosis-lab/lab/clips/f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4'
CONTROL = '--control' in sys.argv
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def frames_of(clip):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clip, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(960 * 960 * 3)
        if len(b) < 960 * 960 * 3: break
        yield np.frombuffer(b, np.uint8).reshape(960, 960, 3)
    p.wait()
def audio_of(clip, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vn', '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], stdout=subprocess.PIPE, check=True).stdout
    a = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768; L = int(round(n * SPF)); out = np.zeros((L, 2), np.float32); m = min(L, len(a)); out[:m] = a[:m]
    if m < L: out[m:] = a[m - (L - m) - 1:m - 1][::-1]            # a few ms of AAC padding shortfall: mirror the tail, never silence
    return out
def ending_sound():
    log = json.load(open(os.path.join(HERE, 'ending_log.json'))); L = int(round(NEND * SPF)); t = np.arange(L); rng = np.random.default_rng(60)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', SHOES, '-vn', '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], stdout=subprocess.PIPE, check=True).stdout
    shoes = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768
    bed = shoes[(t + int(2.0 * SR) + int(336 * SPF)) % len(shoes)]                       # the shoes clip's own sound, carried on from where cell haul's bed stood
    walk_end = 120 * SPF; g = np.where(t < walk_end, 0.6, 0.6 - 0.32 * np.clip((t - walk_end) / (1.0 * SR), 0, 1))   # under the card the bed is lowered over 1 s to 0.28, not to nothing
    mix = bed * g[:, None]
    pull = 678.48; f0 = 58.0 * np.sqrt(pull / 133.0); ph = 2 * np.pi * f0 * t / SR      # band tone: same mapping as cell haul, at the pull of the simulation's last state
    amp = 0.055 * np.where(t < walk_end, 1.0, 0.35 + 0.65 * np.exp(-(t - walk_end) / (1.2 * SR)))
    mix += ((np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph + 0.4)) * amp)[:, None]
    for c in log['contacts']:                                                           # footfalls on the ending's contact frames (cell A's bank footfall)
        Ln = int(0.11 * SR); tt = np.arange(Ln) / SR; z = rng.standard_normal(Ln); z = np.convolve(z, np.ones(40) / 40, 'same')
        th = (0.5 * np.sin(2 * np.pi * 90 * tt) * np.exp(-tt * 45) + 1.6 * z * np.exp(-tt * 70)) * 0.24 * (1.0 if c['n'] < 48 else 0.6)
        i = int(c['n'] * SPF); mix[i:i + Ln] += th[:, None]
    return np.clip(mix, -1, 1), dict(contacts=[c['n'] for c in log['contacts']], tone_hz=round(float(f0), 1))
if __name__ == '__main__':
    name = 'control_first_step_holds' if CONTROL else 'film'; silent = os.path.join(SRC, name + '_silent.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '960x960', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'slow',
                           '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    segs = []; n0 = 0; auds = []; FD = os.path.join(CARD, 'frames-film' if not CONTROL else 'frames-control'); os.makedirs(FD, exist_ok=True)
    for cell, n in CELLS:
        clip = os.path.join(CARD, 'cells', cell, 'clip.mp4'); k = 0; skip = 0
        if CONTROL and cell == 'step': continue
        if CONTROL and cell == 'haul': skip = 70
        for j, fr in enumerate(frames_of(clip)):
            if j < skip: continue
            ff.stdin.write(fr.tobytes())
            if (n0 + k) % 6 == 0: cv2.imwrite(os.path.join(FD, '%04d.jpg' % (n0 + k)), fr, [cv2.IMWRITE_JPEG_QUALITY, 88])
            k += 1
        assert k == n - skip, (cell, k)
        segs.append(dict(segment=cell, first_frame=n0, n_frames=k, t0=round(n0 / 24.0, 3), t1=round((n0 + k) / 24.0, 3), source='cells/%s/clip.mp4' % cell, sha256=sha(clip)))
        if not CONTROL: auds.append(audio_of(clip, n))
        n0 += k
    for j in range(NEND):
        fr = cv2.imread(os.path.join(SRC, 'ending', '%04d.png' % j)); ff.stdin.write(fr.tobytes())
        if CONTROL and j >= 120: fr = cv2.imread(os.path.join(SRC, 'ending', '0119.png'))     # the reader runs carry no type
        if (n0 + j) % 6 == 0: cv2.imwrite(os.path.join(FD, '%04d.jpg' % (n0 + j)), fr, [cv2.IMWRITE_JPEG_QUALITY, 88])
    segs.append(dict(segment='ending', first_frame=n0, n_frames=NEND, t0=round(n0 / 24.0, 3), t1=round((n0 + NEND) / 24.0, 3), source='build/ending.py'))
    ff.stdin.close(); ff.wait(); total = n0 + NEND
    if CONTROL:
        json.dump(dict(variant='control: the first try holds (step cell removed, cell haul entered at its frame 70; silent; no type)', segments=segs, frames=total), open(os.path.join(HERE, 'control_log.json'), 'w'), indent=1)
        print('control', total, 'frames'); sys.exit()
    es, einfo = ending_sound(); auds.append(es); mix = np.concatenate(auds); d = int(0.006 * SR); pos = 0
    for a in auds[:-1]:
        pos += len(a); r = np.linspace(0, 1, d)[:, None]; mix[pos - d:pos] *= (1 - 0.85 * r); mix[pos:pos + d] *= (0.15 + 0.85 * r)        # 6 ms declick at each join (sound only)
    (mix * 32767).astype(np.int16).tofile(os.path.join(SRC, 'film_mix.raw'))
    out = os.path.join(CARD, 'film.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', os.path.join(SRC, 'film_mix.raw'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '112k',
                    '-shortest', '-movflags', '+faststart', out], check=True)
    hw = int(SR * 0.5); rms = [float(np.sqrt((mix[i:i + hw] ** 2).mean())) for i in range(0, len(mix) - hw + 1, hw)]; db = [20 * np.log10(max(v, 1e-9)) for v in rms]
    json.dump(dict(segments=segs, frames=total, duration_s=total / 24.0, size_bytes=os.path.getsize(out), sound=dict(half_second_dbfs_min=round(min(db), 1), half_second_dbfs_max=round(max(db), 1),
              windows_below_minus50=int(sum(v < -50 for v in db)), ending=einfo, joins_declick_ms=6), film_sha256=sha(out)), open(os.path.join(HERE, 'film_log.json'), 'w'), indent=1)
    print('film', total, 'frames', os.path.getsize(out), 'bytes; min half-second dBFS', round(min(db), 1))
