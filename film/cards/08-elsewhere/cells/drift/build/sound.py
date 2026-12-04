"""Sound for cell drift (13 s). Nobody has listened to it: every statement about it is measured from the samples.
FORAGED room: 13 s of the track of clip 233bd201 (Under Western Stars), taken from 16.5 s onward so that it shares
no sample with the window cell reach used (1.5 to 15.5 s); the window with the least energy above 500 Hz; cut above
350 Hz (FFT, raised-cosine roll-off 300 to 400 Hz) and set to -30 dBFS rms, as in cell reach.
HANDMADE tones: two sines a fifth apart, 220 Hz and 330 Hz = K_AUDIO * (F1, F2): the dot's own two oscillators run
K_AUDIO = 550 times faster, with the same phases PHX, PHY. Their loudness is driven by the same oscillators at
picture rate:  tone 1 level = on1(t) * (0.55 + 0.45 * e(t) * cos(2 pi F1 t + PHX))
               tone 2 level = on2(t) * e(t) * (0.5 + 0.5 * cos(2 pi F2 t + PHY))
on1 fades in over the dot's first 0.6 s (one tone alone: sparse); on2 fades in from 1.0 to 2.2 s (two tones whose
swells go in and out of step every 2.5 s: this is amplitude pulsing, not acoustic beating, since pure sines a just
fifth apart do not beat); tone 2 dies with the envelope e(t) and tone 1 is left steady (one tone).
Before the dot (27.0 to 29.5 s) there is the room only. Tone 1 is still sounding at 40.0 s: see handoff.json."""
import os, sys, json, subprocess, wave, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path as P
SR = 48000; DUR = P.NF / P.FPS; N = int(SR * DUR); SRC = os.path.join(P.FILM, 'sources', 'drift')
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/233bd201-4769-5637-9c20-462a82689d3c.mp4'
def lowpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.clip((hi - f) / (hi - lo), 0, 1); g = 0.5 - 0.5 * np.cos(np.pi * g); return np.fft.irfft(X * g, len(x))
def highpass_energy(x, fc): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return float((np.abs(X[f > fc]) ** 2).sum())
def build():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', CLIP, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    cands = [(highpass_energy(x[s:s + N], 500) / (x[s:s + N] ** 2).sum(), s) for s in range(int(16.5 * SR), len(x) - N, SR // 2)]
    s0 = min(cands)[1]; room = lowpass(x[s0:s0 + N], 300, 400); room *= 10 ** (-30 / 20) / np.sqrt((room ** 2).mean())
    t = np.arange(N) / SR - P.ONSET / P.FPS; tt = np.clip(t, 0, None); e = P.env(tt)
    on1 = np.clip(t / 0.6, 0, 1); on1 = on1 * on1 * (3 - 2 * on1); on2 = np.clip((t - 1.0) / 1.2, 0, 1); on2 = on2 * on2 * (3 - 2 * on2)
    l1 = on1 * (0.55 + 0.45 * e * np.cos(2 * np.pi * P.F1 * tt + P.PHX)); l2 = on2 * e * (0.5 + 0.5 * np.cos(2 * np.pi * P.F2 * tt + P.PHY))
    G = 10 ** (-20 / 20)
    tone1 = G * l1 * np.sin(2 * np.pi * P.K_AUDIO * P.F1 * tt + P.PHX); tone2 = G * 0.8 * l2 * np.sin(2 * np.pi * P.K_AUDIO * P.F2 * tt + P.PHY)
    mix = room + tone1 + tone2
    return dict(mix=mix, room=room, l1=l1, l2=l2, s0=s0, t=t, tone1=tone1, tone2=tone2)
if __name__ == '__main__':
    b = build(); mix = b['mix']; assert np.abs(mix).max() < 0.99
    wav = os.path.join(SRC, 'drift.wav')
    with wave.open(wav, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    json.dump(dict(room_source_window_s=[round(b['s0'] / SR, 2), round(b['s0'] / SR + DUR, 2)], peak=float(np.abs(mix).max())), open(os.path.join(P.CELL, 'sound_build.json'), 'w'))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(SRC, 'frames-out', '%04d.png'), '-i', wav, '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    '-crf', '18', '-preset', 'slow', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', os.path.join(P.CELL, 'clip.mp4')], check=True)
    print('room window', b['s0'] / SR, 'peak', np.abs(mix).max(), os.path.getsize(os.path.join(P.CELL, 'clip.mp4')))
