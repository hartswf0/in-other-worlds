"""Sound: Command Performance (1942) clip audio only, unprocessed apart from 10 ms joins. Picture-locked for shots 1-2; the room continues under the run; the clip's own loudest
transient near the lid landing is laid again on each hold. No synthesis, no speech added. Then encode clip.mp4 and sheet.jpg."""
import json, os, subprocess, wave
from common import *
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'; SR = 48000; FPS_SRC = 29.97
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', CLIP, '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
log = json.load(open(os.path.join(CELL, 'state/render_log.json')))
seg = lambda t0, t1: a[int(t0 * SR):int(t1 * SR)]
t_s1 = 361 / FPS_SRC; parts = [('shots 1-2, in step with the picture at the start of each shot', t_s1, t_s1 + 4.0), ('room continues', t_s1 + 4.0, len(a) / SR - 0.02), ('room, earlier in the same clip', 4.0, 12.0)]
need = 13 * SR; out = np.zeros(0, np.float32); used = []
for name, t0, t1 in parts:
    s = seg(t0, t1).copy(); k = int(.01 * SR)
    if len(out): s[:k] *= np.linspace(0, 1, k); out[-k:] *= np.linspace(1, 0, k)
    used.append(dict(what=name, clip_t=[round(t0, 3), round(t1, 3)], at_s=round(len(out) / SR, 3))); out = np.concatenate([out, s])
assert len(out) >= need - SR, len(out) / SR
if len(out) < need: s = seg(2.0, 2.0 + (need - len(out)) / SR + .01).copy(); used.append(dict(what='room, earlier', clip_t=[2.0, 2.0 + len(s) / SR], at_s=round(len(out) / SR, 3))); out = np.concatenate([out, s])
out = out[:need]
# transient: the loudest 0.35 s window onset in the clip between the lid frames (clip frames 444-500)
w0, w1 = int(444 / FPS_SRC * SR), int(500 / FPS_SRC * SR); env = np.convolve(np.abs(a[w0:w1]), np.ones(480) / 480, 'same'); pk = w0 + int(env.argmax())
tr = a[pk - int(.03 * SR):pk + int(.32 * SR)].copy(); tr[:240] *= np.linspace(0, 1, 240); tr[-2400:] *= np.linspace(1, 0, 2400)
ev = []
for h in log['shots'][2]['holds']:
    i = int((h['first_screen_frame'] - 1080) / 24 * SR); out[i:i + len(tr)] += tr; ev.append(dict(screen_frame=h['first_screen_frame'], at_s=round(i / SR, 3), source_clip_t=round(pk / SR, 3)))
out = np.clip(out, -1, 1)
fr = np.array([np.sqrt((out[i:i + 480] ** 2).mean()) for i in range(0, len(out) - 480, 480)]); quiet = fr < 10 ** (-60 / 20); best = cur = 0
for q in quiet: cur = cur + 1 if q else 0; best = max(best, cur)
wav = os.path.join(SRC, 'sound.wav'); w = wave.open(wav, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
json.dump(dict(source='b3ef2f32 Command Performance (1942) clip audio, mono 48 kHz', segments=used, transients=ev, transient_peak_dbfs=round(float(20 * np.log10(np.abs(tr).max())), 1),
    rms_dbfs=round(float(20 * np.log10(np.sqrt((out ** 2).mean()))), 1), longest_stretch_below_minus60dbfs_s=best * .01, processing='10 ms linear joins; no EQ, no gain change',
    unknown='what the transient is and whether the track carries narration cannot be established here: nobody listened. The index heuristic says "sound, no speech rhythm".',
    evidence='measured (levels, positions); content unknown'), open(os.path.join(CELL, 'state/sound.json'), 'w'), indent=1)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-start_number', '1080', '-i', os.path.join(SRC, 'frames-press/%04d.png'), '-i', wav, '-c:v', 'libx264', '-crf', '18', '-preset', 'slow',
    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', os.path.join(CELL, 'clip.mp4')], check=True)
idx = list(range(1080, 1176, 8)) + list(range(1176, 1320, 5)) + [1330, 1391]; idx = idx[:42]
t = [cv2.resize(cv2.imread(os.path.join(SRC, 'frames-press/%04d.png' % i)), (240, 240), interpolation=cv2.INTER_AREA) for i in idx]
while len(t) % 7: t.append(np.full_like(t[0], 255))
cv2.imwrite(os.path.join(CELL, 'sheet.jpg'), np.vstack([np.hstack(t[i:i + 7]) for i in range(0, len(t), 7)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
print(open(os.path.join(CELL, 'state/sound.json')).read()[:900])
