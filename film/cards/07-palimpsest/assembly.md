# Card 07, The Palimpsest: assembly, branch-global

This is the repair editor's re-edit of checkpoint r1 plus the end card, made after the global critics. The r1 assembly (`../assembly.md`) still describes how every frame used here was made. Nobody played this film at speed or listened to it. Evidence: still frames, the EDL (`edl.json`) and the sound file's measurements (`sound.json`). Labels: measured / judged from frames / unknown.

**File.** `branch-global/film.mp4`: 29.50 s, 708 frames, 960x960, 24 fps, H.264 + AAC mono 48 kHz, 2.9 MB (measured). `poster.png` is the end card.

**Build.** `python3 branch-global/build/film_global.py`, which runs `build/sound_global.py`. The other scripts in `branch-global/build/` are r1's, copied unchanged and not run by this branch. Picture: each film frame is a symlink to one r1 film frame (`../sources/edit/frames-film/NNNN.png`) or to `endcard.png`. Hard cuts only. The one retime is the tilt, at every second frame.

## Sequence

r1 frame numbers refer to `../state/edl.json`. The full map is in `edl.json` `frames_table`.

| Time | Frames | On screen | r1 frames | SCIONs / marks |
|---|---|---|---|---|
| 0:00.0-0:03.0 | 0-71 | Woman in profile, cup inside the wheel line | 0-71 | cell lift |
| 0:03.0-0:04.25 | 72-101 | Wide: her hand goes to the cup | 140-169 | cell lift |
| 0:04.25-0:05.6 | 102-133 | Close: the arm leaves the frame, the ring stays | 196-227 | mark 50, 51 |
| 0:05.6-0:10.8 | 134-258 | Beaker in, stream, ochre spreads; scale change at 0:07.5 | 521-645 | cell cover, mark 79 |
| 0:10.8-0:11.6 | 259-278 | The ochre, the crescent of ring left clear | 700-719 | mark 79, 62 |
| 0:11.6-0:14.5 | 279-348 | Operator; painted case; hard cut to its X-ray | 790-813, 830-875 | cell see-through |
| 0:14.5-0:16.9 | 349-404 | Close: the ring line runs on across the ochre, then whole | 940-995 | see-through |
| 0:16.9-0:17.6 | 405-422 | Tilt to plan (x2) | 1014-1048 step 2 | S215 step 5 |
| 0:17.6-0:20.1 | 423-481 | Man lifts the press lid; opening; lid lands | 1090-1148 | cell press, mark 49 |
| 0:20.1-0:21.5 | 482-516 | Plan: lid down on the ochre, lifted; ring A laid | 1149-1183 | mark 49, 75 |
| 0:21.5-0:24.6 | 517-590 | The run, 25 prints (P17 cut, P10 and P20 holds shortened) | 1184-1201, 1220-1249, 1260-1285 | B4, mark 75 |
| 0:24.6-0:25.5 | 591-611 | The mark alone | 1286-1306 | mark 80 |
| 0:25.5-0:29.5 | 612-707 | End card: 07 THE PALIMPSEST, mark, in other worlds, Every world carries traces of another. (ref/card.png) | appended card | - |

## Sound

There are four layers, and no bed second is used twice (measured; see `changes.md` and `sound.json`):
- ROOM, All My Babies (1953), 0.0-9.6.
- PRINT, The Unique Contribution II (1959), once, split at its own 9.6 s: 9.2-18.8 and 20.2-29.5.
- PRESS, the unvoiced rubble of Men, Steel and Earthquakes (1960), 17.5-20.3.
- 12 placed onsets.

Measured: -24.2 LUFS integrated, LRA 6.8 LU, true peak -1.1 dBTP, voicing 0.07 %, no silence of 0.2 s or more at -55 dB. Only the last 0.5 s fades. Not a recorded room for the whole film; nothing is synchronised to picture except by frame number; nobody listened.

## Bar, as far as this branch changes it

- **Cut**: cell 2 (put-back) entirely, so mark 58 and the B2 staging are not in this film. B2 is not attempted here.
- **B3 and the reserved absences** are unchanged, because the frames are r1's. The end card is the plate.
- **B6 sound clause**: there is now a real room under the 1926 material. It is still not the room of what is seen.
- **Not done**: no new mattes for the posterized opening, no reader test of this cut, no re-forage.
