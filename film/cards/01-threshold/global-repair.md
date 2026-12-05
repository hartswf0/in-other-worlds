# Card 01, The Threshold: branch-global changes (from r2 film.mp4)

Built by `branch-global/build/film.py`, a copy of `build/film.py` with paths redirected and an edit list added. Inputs come from the card
folder and are unchanged: cells, mattes, puppet and sounds. The r2 timeline is still rendered frame by frame as before, and only the ranges below are
encoded. Nothing was re-foraged or generated. Nothing was played in real time. Picture statements come from decoded frames (contact sheets at 2
and 4 fps, plus full-size stills). Sound statements are measurements.

Before: 60.92 s, 1462 frames, 2 800 614 bytes. After: 37.79 s, 907 frames, 2 149 048 bytes. Both are 960x960, 24 fps, H.264 High and AAC 48 kHz stereo.

## Picture: cut list (before = r2 time; after = new time)

| after | before (r2 frames) | camera | what | change |
|---|---|---|---|---|
| 0:00.0-0:03.0 | 1.67-4.67 (40-112) | wide | the man raises his fist and raps three times at one rim point; the lean begins | 0:00-1.67 (standing) and 4.67-12.0 cut: the second and third sets of raps, two listening holds and the arm drop (9 s) |
| 0:03.0-0:07.8 | 12.25-17.08 (294-410) | wide | run A: the push, dull stop, slip, arms drop; the overlap stays black | 0.25 s lead-in and the 2 s end hold (17.1-19.0) cut |
| 0:07.8-0:11.9 | 19.25-23.33 (462-560) | wide | hard cut back to the identical frame (pre-encode max diff 0, frames 294 and 462), run B: the lens opens | the slip/arm-drop tail and the 2.7 s hold (23.3-26.0) cut |
| 0:11.9-0:22.7 | 26.67-37.42 (640-898) | **medium** (new) | the children in the disc, the child's hand at the lens edge, the whistle, the women, the crossing and the halt, the contour in the ring, the child looks at us, the whistle again | 26.0-26.67 and 37.4-40.0 cut (the contour walks off). Closer camera station, 1.4x on (508, 412) |
| 0:22.7-0:26.4 | 40.0-43.71 (960-1049) | wide | the first dive | |
| 0:26.4-0:30.6 | 44.5-48.75 (1068-1170) | wide | the ring turns; the same dive ends otherwise | 43.7-44.5 (empty hold) and 48.75-49.9 cut |
| 0:30.6-0:33.8 | 51.0-54.17 (1224-1300) | wide | coda: raise, three raps at the same point, stopped; hard cut on the fist at the rim | 49.9-51.0 (standing) and 54.2-56.9 (lean, arm drop, standing) cut |
| 0:33.8-0:37.8 | 56.92-60.92 (1366-1462) | wide | end card, unchanged: mark, header, wordmark and sentence from ref/card.png, held 4.0 s | none (last frame vs r2 last frame: mean abs diff 0.11/255, encode noise) |

Scale: the film used to be one wide frame from start to card. Now it is wide, then medium for the call, then wide again. The medium is a hard cut
to one closer camera station, not a zoom, because plan.md asks for a locked camera, at most one closer station, and a disc that never scales in the
world. In that station the paper, disc, lens, ring line and lost edge are drawn analytically at full resolution. The bodies are the cell's
960 px render, enlarged 1.4x with bicubic filtering, because the call renderer has no camera parameter. This departs from plan.md's
"rendered at full resolution (not an enlargement)" for the cut-outs and contours, and it is recorded here. The lens stays bare paper. The man is
seen only as a shoulder at the bottom-left corner of the medium.

## Sound

| what | before | after |
|---|---|---|
| digital zero | 26.0-27.0, 29.5-34.3 (4.8 s), 39.4-40.5, 41.2-42.5, 47.3-48.5 (about 9.5 s); the 12 frames of exact silence at the lens opening | none: silencedetect at -60 dB / 0.2 s finds nothing. One continuous bed under the whole film. Body sounds still stop while a body is in the lens (the lens gates are unchanged). |
| bed | 0.75 s of optical-track hiss (Let Yourself Go, 1940), a fixed loop under the knock, coda and card, plus a 0.5 s fixed loop under the push | The same hiss laid as random-length, random-start grains (no fixed period), -42 dBFS pre-gain, under everything. The push bed also uses grains now (branch push.py). |
| periodicity | envelope autocorrelation peak 2-10 s: r 0.31 (measured here on r2) | r 0.22 at 7.85 s. This is the intended A/B repeat of the push. |
| levelling | none | one compressor (ffmpeg acompressor threshold -28 dBFS, ratio 4, attack 10 ms, release 250 ms), then linear gain +11.1 dB |
| loudness | -21.6 LUFS, LRA 18.0 LU (critic measurement) | -23.3 LUFS integrated, LRA 13.5 LU, peak -5.4 dBFS (ebur128 on the mp4) |
| joins | n/a | a 6 ms fade at every cut, under the continuous bed |
| speech | none found | none: knocks, cloth, steps, slip and scrape are handmade, and the whistle is the same samples twice |

## Not repaired

- The diver's light-grey matte halo inside the disc at 0:23.1-0:24.2 and 0:28.4-0:29.6 is still there (critic 2). Fixing it means re-matting
  the diver in cells/law, which was not done.
- The man's knock is still hard to read as an action in picture. A close-up was tried on stills and showed the puppet arm as a blocky
  dark mass, which is worse. So the knock stays wide and short, and the three knock sounds carry it.
- In the closer station the contour lines of bodies are about 1.4x heavier than the ring line, because they are enlarged.
- The striped boy (also in 04 and 08) and the cast overlap with other films were not changed. That is a set-level decision.
- The bed now plays continuously at about -33 LUFS momentary in the quiet stretches. The film never goes dead, but there is audible hiss throughout.
- proofs.py was not re-run on this branch. Re-run checks are in film_trace.json (`checks`, `edit`).
