# Card 07, The Palimpsest: branch-global changes

Repair editor, after the two global critics (ranks 8 and 10 of 10). Nobody watched this at speed or listened to it. Everything below comes from frames (contact sheets at 2 and 4 fps, full-size stills at every cut), the EDL and measurements of the delivered file. Labels: **measured**, **judged from frames**.

Build: `python3 branch-global/build/film_global.py` (it runs `build/sound_global.py`). Writes `branch-global/film.mp4`, `edl.json`, `sound.json`, `poster.png` and `work/` (frame symlinks and the wav). Picture material is the r1 film's lossless frames (`sources/edit/frames-film/`) plus the end card already appended to the current film.mp4 (`branch-global/endcard.png` = `superseded/endcard.png`). No frame is re-rendered, blended or filtered, and nothing was re-foraged.

## File, before and after (measured)

| | before (film.mp4) | after (branch-global/film.mp4) |
|---|---|---|
| length | 60.46 s, 1,451 frames | 29.50 s, 708 frames |
| format | 960x960, 24 fps, H.264 + AAC | same; 2.9 MB |
| card | 56.46-60.46 (4.0 s) | 25.50-29.50 (4.0 s), same card frame |
| integrated loudness | -30.0 LUFS, LRA 4.8 | -24.2 LUFS, LRA 6.8, true peak -1.1 dBTP (ebur128 on the AAC) |
| under the card | 4.07 s digital zero | room-and-print layer with an onset on the cut; fade over the last 0.5 s only. silencedetect at -55 dB finds no silence of 0.2 s or more |
| loop | bed laid 3.07 times (r 0.997 at 36.8 s) | no bed second used twice. Highest r of any 1 s window against any other time (0.125 s grid) is 0.61, at 20 s against 23 s: the same 0.32 s rubble onset placed twice (lid down, ant hold). Short onsets do repeat (three rubble and two jar onsets over 12 placements) |
| voicing (80-300 Hz autocorrelation) | 0.5 % of 10 ms frames | 0.07 % |
| longest near-still run before the card | 3.0 s (mark alone, r1 53.4-56.5), then the card | 0.9 s (mark alone, 24.6-25.5); 0.7 s ring alone at 4.9-5.6 |

## Picture, timecoded (after <- before)

| after | before (r1/current film) | what | change |
|---|---|---|---|
| 0:00.0-0:03.0 | 0:00.0-0:03.0 | the woman, the cup inside the wheel line | kept (critic 2's "bowl at the lips") |
| — | 0:03.0-0:05.8 | big posterized grey cup close-up | **cut** (critic 1 fail "0-20 grey mush") |
| 0:03.0-0:04.25 | 0:05.8-0:07.1 | wide: her hand goes to the cup | kept, now right after the opening |
| — | 0:07.1-0:08.2 | close posterized cup and arm going up | **cut**. The lift is now a cut from her hand on the cup (wide) to the close where the cup is gone |
| 0:04.25-0:05.6 | 0:08.2-0:09.5 | close: the arm leaves the frame, the ring stays | kept (mark 50) |
| — | 0:09.5-0:21.7 | push-in, cell 2 put-back (exact return, second set-down), push to cover, bare ring | **cut whole**, 12.2 s. Both critics name 8.5-21.5 as empty frames and mush. The r1 readers could not see the beat this was for (review-history r0/r1) |
| 0:05.6-0:10.8 | 0:21.7-0:26.9 | beaker comes in, stream, ochre spreads, scale change at 0:07.5 | kept; it starts as the beaker enters, not on the bare ring |
| — | 0:26.9-0:29.2 | slow spread, no new event | **cut** (critic 1 drag 22-32) |
| 0:10.8-0:11.6 | 0:29.2-0:30.0 | the ochre with the crescent left clear, smaller | kept as the pour's last image (mark 79) |
| — | 0:30.0-0:32.3 | beaker comes back, static ochre | **cut** (critic 2 drag 27-32.5) |
| 0:11.6-0:12.6 | 0:32.9-0:33.9 | X-ray operator | trimmed from 2.0 s to 1.0 s |
| 0:12.6-0:13.5 | 0:34.6-0:35.5 | painted mummy case | trimmed |
| 0:13.5-0:14.5 | 0:35.5-0:36.5 | its X-ray | kept |
| — | 0:36.5-0:39.2 | operator again, closed ochre held, close ochre with nothing on it | **cut** (critic 2 drag 37.5-41) |
| 0:14.5-0:16.9 | 0:39.2-0:41.5 | close: the ring line runs across the ochre, then whole | kept. After the X-ray this is the "seeing through" beat: the line under the cover shows |
| 0:16.9-0:17.6 | 0:42.3-0:44.2 | tilt to plan | every 2nd frame (x2), 10-frame end hold dropped: 1.9 s to 0.75 s |
| 0:17.6-0:20.1 | 0:44.2-0:47.9 | man lifts the press lid, the opening, lid lands | first 1.25 s (man standing) cut |
| 0:20.1-0:21.5 | 0:47.9-0:49.3 | plan: lid down on the ochre, lifted | kept |
| 0:21.5-0:24.6 | 0:49.3-0:53.6 | the run of round prints | 99 frames to 74: P10 hold 18 to 3 frames, P20 hold 18 to 8, **P17 'face in a round mirror' (Going Steady?, 1951) cut: the same still is in card 03** |
| 0:24.6-0:25.5 | 0:53.6-0:56.5 | the mark alone | 3.0 s to 0.9 s |
| 0:25.5-0:29.5 | 0:56.5-0:60.5 | end card (07 THE PALIMPSEST, mark, in other worlds, Every world carries traces of another.) | unchanged picture, 4.0 s; now has sound under it |

Order is unchanged: cup, ring, pour, X-ray, see-through, press, run, card. The critics' suggestion to move the archival pair and the circle run earlier was not followed. The pour and the see-through only read if they come after the ring, and the run is what the press prints. Both critics' main ask was to cut the grey opening and the dead holds, and that is done.

## Sound, before and after

Before: one print-hiss bed (The Unique Contribution II, 1959, acefc60e) looped 3.07 times at -31 dBFS RMS, 16 onsets at -6 to -13 dBFS, then 4 s of digital zero.

After (`sound.json` has every placement):

| film time | layer | source |
|---|---|---|
| 0.0-9.6 | ROOM: a real room, speech-free head of the clip (voicing 0 in 0-9.6 s; voice starts at 9.75 s). Its own handling sound at 1.15 s falls on the cup set-down | All My Babies (1953) 156dc09e, clip 0.0-9.6 |
| 9.2-18.8 | PRINT, part 1 | The Unique Contribution II (1959) acefc60e, clip 0.0-9.6 |
| 17.5-20.3 | PRESS: rubble and shovels under the man and the lid | Men, Steel and Earthquakes (1960) 3e715a85, unvoiced runs 0.00-1.86 and 4.57-5.51 |
| 20.2-29.5 | PRINT, part 2, continuing from where part 1 stopped, under plan, run and card | acefc60e clip 9.6-18.9 |
| onsets | 4.29 hand takes the cup; 5.25 ring alone (jar and rubble layered); 6.63 stream reaches the sheet; 14.13 cut to the X-ray; 15.25 / 16.58 ring line starts / whole; 20.21 lid lands; 20.92 lid down in plan (rubble and jar layered); 21.46 lid lifted; 23.79 ant hold; 25.50 cut to the card | jar: All My Babies; rubble: Men, Steel and Earthquakes clip 4.17, 9.15, 10.63 s |

Onsets are 4-6 dB hotter than r1 against the bed. r1's rubble onsets at clip 5.46 s and 10.13 s measured 71 % and 29 % voiced, so they are no longer used. The room, the print and the rubble each change where the picture changes world: room for 1926 pottery, print for the poured and X-rayed sheet, rubble for the press. They overlap at the joins rather than crossfading to nothing. One global gain brings the mix to -24 LUFS. A look-ahead gain envelope (5 ms, 120 ms release; active about 1.9 s in total, mostly on the room's own onset at 1.1 s and the lid at 20-21 s) keeps the peak at -1.2 dBFS.

Speech: the voicing share is 0.07 %, and no source stretch used measures voiced. The test cannot exclude whispering. Nobody listened.

## What is still weak (judged from frames, brutally)

- The first 5.6 s are still the posterized, upscaled grey cut-outs of the 1926 woman. They are shorter and now carry one act (cup, hand, cup gone, ring), but they remain the lowest-fidelity images in the set. A real fix needs a cleaner re-cut of the POTTERY clip (a better matte at the source resolution), and that was not done here.
- Mark 58 (the cup put back exactly, then beside) is gone with cell 2. The film now argues only "the act leaves a mark, the mark is carried": lift, pour, see-through, press. That is a narrower film than reading.md planned. It is also more honest about what the footage supports (the measured miss was 0.75 px).
- The operator, case and X-ray still sit by juxtaposition only. The cut from the X-ray to the ring line appearing through the ochre is the one tie.
- The run still mixes things (eye, cartoon badge, gauges, tyre, moon, clock). It is now 3.1 s, so it reads as a pulse rather than a sample. It is still not a set of traces in any strict sense.
- About 0.9 s of the mark alone is still held before the card, as in the other nine films' coda pattern, though shorter.
- Unknown: how the hard cut from 0:04.25 (wide, hand on the cup) to the close (arm leaving) reads at speed, and whether the room layer's own sounds at 1-4 s are legible as a room.
