"""r1 sound. The r0 bed (Command Performance clip audio) was tested and reads as narration (voiced-frame share 0.55, f0 100-230 Hz gliding), so it is NOT used.
Bed: Men, Steel and Earthquakes (1960) clip 3e715a85 (men shovelling rubble), only its stretches that the same test finds unvoiced, joined with 20 ms crossfades.
Transients: the strongest onsets of that same clip, laid at the two lid landings, the end of the shove and the two holds. They are PLACED, not caused: no sound of the 1942 lid is used.
No synthesis. Then encode clip.mp4 and sheet.jpg."""
import json, os, subprocess, wave
from common import *
IDX = {e['id'][:8]: e for e in json.load(open(os.path.join(KIT, 'index.json')))}; E = IDX['3e715a85']; SR = 48000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
def voiced(x, thr=.5, floor=-50, N=1920, hop=480):
    """per 10 ms: True if a 40 ms window has a strong periodicity at 80-300 Hz (normalised autocorrelation peak > thr) and is above the floor. Speech-band voicing test; music and hum also trip it."""
    out = []
    for i in range(0, len(x) - N, hop):
        f = x[i:i + N] * np.hanning(N); e = 20 * np.log10(np.sqrt((f ** 2).mean()) + 1e-9); S = np.abs(np.fft.rfft(f, 4096)) ** 2; ac = np.fft.irfft(S)[:700]; ac /= ac[0] + 1e-12
        out.append(bool(ac[SR // 300:SR // 80].max() > thr and e > floor))
    return np.array(out)
def syll(x):   # share of envelope modulation energy at 2-8 Hz (syllable rate) within 0.3-30 Hz
    env = np.array([np.sqrt((x[i:i + 480] ** 2).mean()) for i in range(0, len(x) - 480, 480)]); env = env - env.mean(); M = np.abs(np.fft.rfft(env * np.hanning(len(env)))) ** 2; fr = np.fft.rfftfreq(len(env), .01)
    return float(M[(fr >= 2) & (fr <= 8)].sum() / M[(fr > .3) & (fr <= 30)].sum())
a = load(E['media']['clip']); old = load('/home/user/hartswf0/cineosis-lab/lab/clips/b3ef2f32-ea89-5744-8940-c804848c95e0.mp4')
v = voiced(a, thr=.5); bad = np.convolve(v.astype(float), np.ones(7), 'same') > 0     # widen each voiced frame by 30 ms either side
runs = []; i = 0
while i < len(bad):
    if not bad[i]:
        j = i
        while j < len(bad) and not bad[j]: j += 1
        if j - i >= 15: runs.append((i * 480, j * 480))
        i = j
    else: i += 1
X = int(.02 * SR)
def join(chunks):
    out = chunks[0].copy()
    for c in chunks[1:]:
        c = c.copy(); out[-X:] = out[-X:] * np.linspace(1, 0, X) + c[:X] * np.linspace(0, 1, X); out = np.concatenate([out, c[X:]])
    return out
chunks = [a[s:e] for s, e in runs]; need = 13 * SR; seq = list(range(len(chunks))); order = []
while sum(len(chunks[k]) - X for k in order) < need + SR: order += seq; seq = seq[1:] + seq[:1]      # later passes start one chunk further on, so no pass repeats the one before it exactly
bed = join([chunks[k] for k in order])[:need]
g = 10 ** ((-27 - 20 * np.log10(np.sqrt((bed ** 2).mean()))) / 20); bed = bed * g
# transients: strongest onsets in the unvoiced runs (10 ms energy rise), 0.3 s each
env = np.array([np.sqrt((a[i:i + 480] ** 2).mean()) for i in range(0, len(a) - 480, 480)]); rise = np.r_[0, env[1:] - env[:-1]]; rise[bad[:len(rise)] if len(bad) >= len(rise) else np.r_[bad, np.ones(len(rise) - len(bad), bool)]] = 0
pk = []
for k in np.argsort(-rise):
    if all(abs(k - q) > 40 for q in pk): pk.append(int(k))
    if len(pk) == 5: break
log = json.load(open(os.path.join(CELL, 'state/render_log.json'))); S = {str(s['shot']): s for s in log['shots']}; pr = S['3 pressing']; holds = S['3 run']['holds']
events = [('lid lands, close shot (screen frame of first contact: lid fills the opening)', S['2b']['screen'][0] + 2), ('lid down again on the mark', pr['second_landing_frame'] + 3), ('end of the shove', pr['shove'][1] - 1),
          ('hold 1', holds[0]['first_screen_frame']), ('hold 2', holds[1]['first_screen_frame'])]
out = bed.copy(); ev = []
for (name, fr), k in zip(events, pk):
    tr = a[k * 480 - int(.02 * SR):k * 480 + int(.30 * SR)].copy() * g * 1.6; tr[:480] *= np.linspace(0, 1, 480); tr[-2400:] *= np.linspace(1, 0, 2400)
    i = int((fr - 1080) / 24 * SR) - int(.02 * SR); out[i:i + len(tr)] += tr
    ev.append(dict(event=name, screen_frame=fr, at_s=round((fr - 1080) / 24, 3), source_clip_t=round(k * .01, 2), peak_dbfs=round(float(20 * np.log10(np.abs(tr).max() + 1e-9)), 1), status='placed by the maker at this frame; not the sound of what is seen'))
out = np.clip(out, -1, 1)
fr_ = np.array([20 * np.log10(np.sqrt((out[i:i + 480] ** 2).mean()) + 1e-9) for i in range(0, len(out) - 480, 480)])
def longest(th):
    b = c = 0
    for q in fr_ < th: c = c + 1 if q else 0; b = max(b, c)
    return round(b * .01, 2)
wav = os.path.join(SRC, 'sound.wav'); w = wave.open(wav, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
vt = lambda x: dict(voiced_share_thr_0_5=round(float(voiced(x).mean()), 3), voiced_share_thr_0_4=round(float(voiced(x, .4).mean()), 3), longest_voiced_run_s=round(max([0] + [len(r) for r in ''.join('1' if q else '0' for q in voiced(x)).split('0')]) * .01, 2), modulation_2_8Hz_share=round(syll(x), 3))
json.dump(dict(revision='r1', bed=dict(id=E['id'], title=E['title'], year=E.get('year'), source_url=E['page'], start=E.get('start'), end=E.get('end'), what='men shovelling rubble on a demolition site (index description); stands in for the press room',
        unvoiced_runs_clip_s=[[round(s / SR, 2), round(e / SR, 2)] for s, e in runs], unvoiced_material_s=round(sum(e - s for s, e in runs) / SR, 2), passes=len(order) / max(1, len(chunks)), gain_db=round(float(20 * np.log10(g)), 1)),
    transients=ev, speech_test=dict(method='normalised autocorrelation peak at 80-300 Hz in 40 ms windows (voicing), longest voiced run, and share of envelope modulation at 2-8 Hz; numpy only, no VAD library is installed',
        r0_bed_command_performance_clip=vt(old), source_clip_whole=vt(a), delivered_mix=vt(out),
        reading='the r0 bed is voiced in over half its frames with runs of speech length: narration, so it was dropped. The delivered mix is built only from stretches the test finds unvoiced. The test cannot tell a voice from a tonal machine or music, and cannot exclude unvoiced or whispered speech; nobody listened.'),
    rms_dbfs=round(float(20 * np.log10(np.sqrt((out ** 2).mean()))), 1), longest_stretch_below_minus50dbfs_s=longest(-50), longest_stretch_below_minus60dbfs_s=longest(-60), min_10ms_dbfs=round(float(fr_.min()), 1),
    processing='20 ms crossfades between unvoiced stretches; one gain for the whole bed; transients x1.6; no EQ, no synthesis', sync='none: no sound is picture-locked; r0 claimed lock for the narration track',
    evidence='measured (levels, positions, voicing statistics); content unknown'), open(os.path.join(CELL, 'state/sound.json'), 'w'), indent=1)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-start_number', '1080', '-i', os.path.join(SRC, 'frames-press/%04d.png'), '-i', wav, '-c:v', 'libx264', '-crf', '18', '-preset', 'slow',
    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', os.path.join(CELL, 'clip.mp4')], check=True)
idx = list(range(1080, 1144, 6)) + list(range(1144, 1169, 4)) + list(range(1169, 1221, 3)) + list(range(1221, 1320, 4)) + [1330, 1391]
t = [cv2.resize(cv2.imread(os.path.join(SRC, 'frames-press/%04d.png' % i)), (200, 200), interpolation=cv2.INTER_AREA) for i in idx]
while len(t) % 9: t.append(np.full_like(t[0], 255))
cv2.imwrite(os.path.join(CELL, 'sheet.jpg'), np.vstack([np.hstack(t[i:i + 9]) for i in range(0, len(t), 9)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
print(open(os.path.join(CELL, 'state/sound.json')).read()[-2300:])
