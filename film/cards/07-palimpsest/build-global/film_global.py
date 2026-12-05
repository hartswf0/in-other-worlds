#!/usr/bin/env python3
"""Card 07, The Palimpsest: branch-global re-edit (repair editor after the two global critics).

Picture: a re-cut of the r1 film's own frames (../../sources/edit/frames-film/, the lossless frames
build/film.py wrote for film.mp4 r1) plus the end card that the card step appended
(branch-global/endcard.png = superseded/endcard.png). No frame is re-rendered, blended or
filtered; every new frame is a byte copy of one existing frame. Hard cuts only.
Sound: build/sound_global.py (run from here). Everything this script writes is under branch-global/.

  python3 branch-global/build/film_global.py  -> branch-global/film.mp4, poster.jpg, edl.json, work/
"""
import os, sys, json, hashlib, subprocess, shutil
import numpy as np, cv2

BR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # branch-global/
CARD = os.path.dirname(BR)                                             # 07-palimpsest/
FF = os.path.join(CARD, 'sources', 'edit', 'frames-film', '%04d.png')  # r1 film frames (material)
ENDCARD = os.path.join(BR, 'endcard.png')
FPS = 24
CARD_FRAMES = 96                                                       # 4.0 s card hold

# (label, r1 film frames as a list, what is on screen)
def r(a, b, step=1): return list(range(a, b + 1, step))
EDL = [
    ('lift: woman, cup inside the wheel line',          r(0, 71),            'r1 0:00.0-0:03.0'),
    ('lift: her hand goes to the cup (wide)',           r(140, 169),         'r1 0:05.8-0:07.1'),
    ('lift: close, the arm leaves, the ring stays',     r(196, 227),         'r1 0:08.2-0:09.5'),
    ('cover: beaker in, stream, ochre spreads',         r(521, 645),         'r1 0:21.7-0:26.9'),
    ('cover: ochre with the crescent left clear',       r(700, 719),         'r1 0:29.2-0:30.0'),
    ('see-through: operator',                           r(790, 813),         'r1 0:32.9-0:33.9'),
    ('see-through: painted case',                       r(830, 851),         'r1 0:34.6-0:35.5'),
    ('see-through: its X-ray',                          r(852, 875),         'r1 0:35.5-0:36.5'),
    ('see-through: ring line runs across the ochre',    r(940, 995),         'r1 0:39.2-0:41.5'),
    ('tilt to plan, every 2nd frame (x2 speed)',        r(1014, 1048, 2),    'r1 0:42.3-0:43.7'),
    ('press: man lifts the lid, opening, lid lands',    r(1090, 1148),       'r1 0:45.4-0:47.9'),
    ('plan: lid down on the ochre, lifted',             r(1149, 1183),       'r1 0:47.9-0:49.3'),
    ('run: P16 P23 P07 P24 P15 P00, P10 hold cut 18 -> 3 frames', r(1184, 1201), 'r1 0:49.3-0:50.0'),
    ('run: P06 .. P14, P20 hold cut 18 -> 8 frames; P17 (also in 03) cut', r(1220, 1249), 'r1 0:50.8-0:52.1'),
    ('run: P12 .. P01 and 3 frames of the mark',        r(1260, 1285),       'r1 0:52.5-0:53.6'),
    ('mark alone',                                      r(1286, 1306),       'r1 0:53.6-0:54.5'),
]


def main():
    work = os.path.join(BR, 'work', 'frames')
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    rows = []; segs = []; k = 0
    for label, frames, was in EDL:
        a = k
        for f in frames:
            src = FF % f
            assert os.path.exists(src), src
            os.symlink(src, os.path.join(work, '%04d.png' % k))
            rows.append(dict(film_frame=k, r1_frame=f)); k += 1
        segs.append(dict(label=label, frames=[a, k - 1], t=[round(a / FPS, 3), round(k / FPS, 3)], r1=was))
    a = k
    im = cv2.imread(ENDCARD); assert im.shape == (960, 960, 3)
    for _ in range(CARD_FRAMES):
        os.symlink(ENDCARD, os.path.join(work, '%04d.png' % k)); rows.append(dict(film_frame=k, r1_frame='endcard')); k += 1
    segs.append(dict(label='end card (ref/card.png: header, mark, wordmark, sentence)', frames=[a, k - 1], t=[round(a / FPS, 3), round(k / FPS, 3)], r1='r1 0:56.5-0:60.4'))
    n = k
    json.dump(dict(fps=FPS, frames=n, seconds=n / FPS, segments=segs, frames_table=rows), open(os.path.join(BR, 'edl.json'), 'w'), indent=1)
    for s in segs: print('%6.2f-%6.2f  %s' % (s['t'][0], s['t'][1], s['label']))
    subprocess.run([sys.executable, os.path.join(BR, 'build', 'sound_global.py'), str(n)], check=True)
    wav = os.path.join(BR, 'work', 'film.wav'); mp4 = os.path.join(BR, 'film.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(work, '%04d.png'), '-i', wav,
                    '-c:v', 'libx264', '-crf', '19', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-ac', '1', '-shortest', '-movflags', '+faststart', mp4], check=True)
    shutil.copy(ENDCARD, os.path.join(BR, 'poster.png'))
    print('film', mp4, n, 'frames', n / FPS, 's', os.path.getsize(mp4), 'bytes')


if __name__ == '__main__':
    main()
