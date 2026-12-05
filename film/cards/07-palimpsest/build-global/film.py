#!/usr/bin/env python3
"""Card 07, The Palimpsest: assembly (montage editor, checkpoint r1).

One film on one sheet. Cells 1, 3 and 4 and the first three shots of cell 5 are the cells' lossless
build frames. Cell 2, the two camera moves on the bare ring (m12, m23), the tilt to plan and the
plan-view part of cell 5 are re-made by the editor (build/cell2.py, build/cell5.py, run first by
this script) from the cells' mattes, layers and states, on one ring 1 and one ring-to-ochre vector.
Hard cuts and camera moves only; nothing is dissolved, faded, tinted or filtered. One sound track
(build/sound.py). A film frame is a byte-for-byte copy of one build frame.

  python3 build/film.py            -> film.mp4, poster.jpg, state/edl.json, sources/edit/frames-film/
  python3 build/film.py --control  -> sources/edit/control.mp4 (S273/S198 control: every warm-black
                                      line removed from every frame after cell 1; silent)
The EDL below is the whole editorial decision. Each row: cell, frame pattern, first and last build
frame (inclusive), step. Rows are played in order; a row boundary is a hard cut.
"""
import os, sys, json, hashlib, subprocess, shutil
import numpy as np, cv2

CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(CARD, 'sources')
OUT = os.path.join(SRC, 'edit')
FPS = 24
EDL = [
    # cell          frame pattern (under sources/)          first last
    ('lift',        'lift/frames-lift/%04d.png',               0,  243),
    ('move 1-2',    'edit/r1/m12/%04d.png',                    0,   19),
    ('put-back',    'edit/r1/c2/%04d.png',                     0,  225),
    ('move 2-3',    'edit/r1/m23/%04d.png',                    0,   19),
    ('cover',       'cover/frames-cover/%04d.png',             0,  263),
    ('see-through', 'see-through/work/frames/%04d.png',      840, 1079),
    ('tilt',        'edit/r1/tilt/%04d.png',                   0,   45),
    ('press',       'edit/r1/c5/%04d.png',                     0,  294),
]
PAPER = (249, 241, 230)


def frame_list():
    out = []
    for cell, pat, a, b in EDL:
        for i in range(a, b + 1):
            out.append((cell, os.path.join(SRC, pat % i), i))
    return out


def remove_lines(bgr):
    """Control only. Mask every warm-black line pixel (the line colour is 29,22,7: darker than
    any ochre and warmer than the neutral greys of the photographs), widen by 4 px to take the
    antialiased edge, and fill from the surround (cv2.inpaint, Telea). The picture is otherwise
    untouched. This removes ring 1 and also the wheel line and the older-mark line: a stronger
    control than 'ring 1 only', stated in state/predictions-film.json."""
    b, g, r = [bgr[..., k].astype(np.int16) for k in range(3)]
    m = ((r < 90) & (r - b >= 10) & (r - b <= 40) & (r >= g) & (g >= b)).astype(np.uint8)
    # keep only thin structures: a line is at most ~30 px thick, a dark photograph area is not
    thick = cv2.erode(m, np.ones((41, 41), np.uint8))
    thick = cv2.dilate(thick, np.ones((61, 61), np.uint8))
    m = m & (1 - thick)
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    if not m.any():
        return bgr
    return cv2.inpaint(bgr, m * 255, 5, cv2.INPAINT_TELEA)


def main():
    control = '--control' in sys.argv
    if '--no-remake' not in sys.argv and not control:
        for sc in ('cell2.py', 'cell5.py'): subprocess.run([sys.executable, os.path.join(CARD, 'build', sc)], check=True)
    fl = frame_list()
    n = len(fl)
    name = 'frames-control' if control else 'frames-film'
    fd = os.path.join(OUT, name)
    shutil.rmtree(fd, ignore_errors=True)
    os.makedirs(fd)
    rows = []
    first_after_cell1 = next(i for i, f in enumerate(fl) if f[0] != 'lift')
    for k, (cell, p, i) in enumerate(fl):
        im = cv2.imread(p, cv2.IMREAD_COLOR)
        assert im is not None and im.shape == (960, 960, 3), (p, None if im is None else im.shape)
        dst = os.path.join(fd, '%04d.png' % k)
        if control and k >= first_after_cell1:
            cv2.imwrite(dst, remove_lines(im))
        else:
            cv2.imwrite(dst, im, [cv2.IMWRITE_PNG_COMPRESSION, 1])
        rows.append(dict(film_frame=k, cell=cell, build_frame=i, src=os.path.relpath(p, CARD),
                         sha256_pixels=hashlib.sha256(im.tobytes()).hexdigest()))
    if control:
        mp4 = os.path.join(OUT, 'control.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fd, '%04d.png'),
                        '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-an', mp4], check=True)
        print('control', mp4, n, 'frames')
        return
    # cut list and distinct-frame runs
    cuts = []
    start = 0
    for cell, pat, a, b in EDL:
        cuts.append(dict(cell=cell, film_first=start, film_last=start + b - a, t0=round(start / FPS, 3),
                         t1=round((start + b - a + 1) / FPS, 3)))
        start += b - a + 1
    os.makedirs(os.path.join(CARD, 'state'), exist_ok=True)
    json.dump(dict(fps=FPS, frames=n, seconds=n / FPS, cells=cuts, transitions='hard cuts and three rendered camera moves (m12, m23, tilt); no frame is a blend of two',
                   frames_table=rows), open(os.path.join(CARD, 'state', 'edl.json'), 'w'), indent=0)
    wav = os.path.join(OUT, 'film.wav')
    if True:
        subprocess.run([sys.executable, os.path.join(CARD, 'build', 'sound.py')], check=True)
    mp4 = os.path.join(CARD, 'film.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fd, '%04d.png'), '-i', wav,
                    '-c:v', 'libx264', '-crf', '19', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '112k', '-ar', '48000', '-ac', '1', '-shortest', '-movflags', '+faststart', mp4], check=True)
    # poster: the last frame (the mark alone)
    last = cv2.imread(os.path.join(fd, '%04d.png' % (n - 1)))
    cv2.imwrite(os.path.join(CARD, 'poster.jpg'), last, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print('film', mp4, n, 'frames', n / FPS, 's', os.path.getsize(mp4), 'bytes')


if __name__ == '__main__':
    main()
