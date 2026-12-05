# Card 03, The Nested World: branch-global changes (repair after the two global critics)

Output: `branch-global/film.mp4`, 836 frames, 34.83 s, 960x960, 24 fps, H.264 High (crf 6) + AAC mono 72k, 6.73 MB.
Built by `branch-global/build/film.py all` (inputs read from the card root, unchanged; every output written under `branch-global/`).
Evidence labels as in assembly.md: measured / judged from frames / judged from spectrograms. Nobody watched or listened in real time.

## Picture: before (r1, 53.71 s) and after (branch, 34.83 s)

| r1 time | what | branch time | change and why |
|---|---|---|---|
| 0:00.00-0:02.00 | H1 woman, remote, set | 0:00.00-0:01.50 | first 0.5 s cut (cell frames 0-11) |
| 0:02.00-0:09.50 | H2, H3, H4 presses; sixth press bare paper | 0:01.50-0:09.00 | unchanged picture (the critics' strongest passage) |
| 0:09.50-0:12.00 | P1 cup on the wheel dish | - | CUT. Grey, low contrast, read as a dead pocket by both critics |
| 0:12.00-0:18.67 | P2 put, CLOSE | 0:09.00-0:12.88 | 6.67 s to 3.88 s. The 8 empty-ring frames at the head are cut (cell 60-67). The hesitation, in which the hand draws back and returns (cell 111-133, 0.96 s), is removed at a matched frame: cell 110 vs 134 differ by 0.02 levels mean (measured), so the splice is invisible on the frames. Out at cell 184, while the disc still rocks, before the settled hold |
| 0:18.67-0:20.00 | P3 WIDE rest, scale jump | - | CUT. The critics called it three seconds of a finished diagram, and the end card shows the same figure |
| 0:20.00-0:22.83 | R.A run A: small into large again | - | CUT. It repeats P2's act (critic 2: "repositions the crescent over and over"). Cost, declared: the plan's twin start (the same first frame, the same reach twice) is no longer shown. What remains: P2 ends nested, then a hard cut to the reset tableau (run A's frame 0 = run B's frame 0), then the reverse act refused |
| 0:22.83-0:23.42 | R.hold, 14 frames | 0:12.88-0:13.29 | 10 frames |
| 0:23.42-0:28.58 | R.B large onto small, refused, rolls off | 0:13.29-0:18.21 | the last 6 frames of empty paper are cut (cell 186-191) |
| 0:28.58-0:29.79 | R.T1 mirror face into port ring | - | CUT. No setup, and the same face is in film 07 |
| 0:29.79-0:32.29 | T.src woman cranks rewind | 0:18.21-0:19.46 | halved (ticks 0-29) |
| 0:32.29-0:37.71 | T.wide crank, lag, settle, hard crank begins | 0:19.46-0:22.96 | out at tick 83, while the disc swings back. The settle and the start of the hard crank (ticks 84-129) are cut; the cut to CLOSE hides the gap |
| 0:37.71-0:41.04 | T.close once round, settle | 0:22.96-0:25.04 | out at tick 179, before the settled hold |
| 0:41.04-0:41.79 | L.A truck wheel | - | CUT. A tyre with no setup (critic 1) |
| 0:41.79-0:42.33 | L.B1 three rings, going in | 0:25.04-0:25.58 | unchanged |
| 0:42.33-0:44.88 | L.B2 hand mirror with face | - | CUT. Arbitrary round thing (critic 2); the face is shared with 07. The rings now cut straight to the ring that opens round the lens (cell 139-141), so the push-in continues into the lens |
| 0:44.88-0:48.71 | L.C lens, hand, white cap | 0:25.58-0:28.42 | 3.83 s to 2.83 s. Cell 138 dropped, 11 static lens frames (cell 153-163, consecutive diffs under 1 level) cut, cap-on hold shortened from 24 to 13 frames |
| 0:48.71-0:53.71 | E end card: figure 20 frames, type one piece every 2 frames, complete 0.42 s before the end | 0:28.42-0:34.83 | Figure alone 12 frames, then one plate piece per frame (46 pieces, 1.92 s). Complete card at 0:30.79, **held 97 frames = 4.04 s** to the end (measured from the build schedule; the last decoded frame is the same frame as r1's, sha256 of the pre-encode frame identical) |

Net: 53.71 s to 34.83 s. Cuts total 18.9 s. Six shots are gone: cup, rest wide, run A, mirror trial, truck wheel and mirror face. Six more are trimmed.

## Sound

| where (branch) | before (r1) | after |
|---|---|---|
| 1.5-9.0 (H2-H4) | Each inner room's own 1.0 s track under its picture, plus a floor from clip 5c34a4f6 16.0 s+. The spectrogram shows harmonic stacks with gliding pitch at syllable spacing through 1.5-7.5 s: voices from the six room films (judged from the spectrogram). The r1 note already said "may contain speech fragments" | Rebuilt as the cell did, minus the speech. d2156bef and a267fee7 sound their most noise-like 1.0 s windows (voicing proxy 0). The other four rooms (491529e4, 1f03935f, 575666be, 45ace48f) are picture only, because every window kept voiced frames. The cell floor is dropped: raised, it showed stacks too. The handmade key clicks are unchanged (same seed and frames). House gain is pinned at r1's -2.885 dB. The house passage is now quieter (H4 -45 dB rms, under the -37 dB bed), so the bed carries it |
| 25.04-28.42 (L.B1, L.C1, L.C2) | Look-in stem. Under the cap shot: clip 7102b861 4.40-8.23 s, the "least voiced" window. The spectrogram of that clip shows narration with formant stacks through 4-12.3 s, so **r1 had narration under the cap shot** that the autocorrelation proxy missed | Clip 7102b861's tail, 12.35-13.45 s (steady hum, no stacks seen), forward then backward, level matched. Sync is lost, as it already was |
| 28.42-34.83 end card | bed only, hard out on a bed transient at 53.2 | bed only. **0.75 s fade at the very end**, so nothing is cut off |
| whole film | -28.1 LUFS, LRA 13.3, max -2.5 dB | **-27.6 LUFS integrated, LRA 16.9 LU, peak -2.4 dBFS** (measured, ebur128). LRA rose because the house passage is quieter. Not normalised to a set target: the set's 9.3 LU spread is for whoever cuts the total film |

The voicing proxy (an autocorrelation measure) reads 0.00-0.06 on every segment now (measured). Speech was judged from spectrograms, not by listening. Whether a word remains audible anywhere is unknown.

## Not repaired (honest)
- The lens still reads as a knob. Both global critics called it a doorknob. Fixing it needs the camera body, which would mean re-foraging. Not done.
- 7.5-9.0: the bare-paper screen is held 1.5 s inside the unchanged room. It is the point of the house passage, so it is kept.
- The film still follows the set's template arc (figure, glyph assembles, glyph settles, card). Cutting to 34.8 s makes the arc shorter but not different.
- The end card's type-on is still a typewriter effect: 1.9 s at one piece per frame.
- The 4:2:0 chroma leaves a thin grey rim on the ochre ring of the card. It was already in r1 (judged from frames).
- Card hold: 4.04 s, matching the set's majority (4.0 s on 01, 05, 06, 07, 08, 09).
