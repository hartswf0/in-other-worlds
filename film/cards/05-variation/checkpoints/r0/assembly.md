# Assembly — card 05, The Variation (r0)

`film.mp4`: 960x960, 24 fps, H.264 + AAC, 1536 frames, 64.0 s, 6.84 MB. Compiled by `build/film.py` from `build/film.json`.
Nobody played the film in real time or listened to it. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown.

## Sequence

Hard cuts only. Ledger IDs are in `ledger.json` (film level); source frames and sprites are in each cell's `ledger.json` and `trace.json`.

| time | global frames | shot | what is on the paper | ledger IDs | SCIONs enacted there |
|---|---|---|---|---|---|
| 0:00.0 | 0-59 | close | a man climbs the ladder mast | R-as-it-was, L-as-it-was, F-55c605ed, W-as-it-was | B39, S003, B29, B31 |
| 0:02.5 | 60-199 | wide | he hangs out from the mast head, lets go and turns down an arc to the ochre disc; every 12th pose stays as an open green outline | same | B39 (turn by substitution), S003 (trace ids), S096 (kernel) |
| 0:08.3 | 200-311 | close on disc | the body goes in behind the disc edge; handmade jets; ring 1 slips out at 240; the attendant stands | same, H-stage | S096 |
| 0:13.0 | 312-335 | wide | the same stand again, run 1 on the paper as outlines | R-let-go, L-as-it-was, W-let-go | S270 (same prefix) |
| 0:14.0 | 336-383 | close at mast head | he lets go with less push; the filled body drops behind the old outlines | same | S270 (deed replaced), B38 |
| 0:16.0 | 384-479 | wide | the body peels away inside and below the old curve, laying its own trail | same | S218 (swerve 0.45), B38 |
| 0:20.0 | 480-551 | close on disc | nothing arrives: no jets, no new ring; the attendant waits | same | S270 (recomputed end) |
| 0:23.0 | 552-599 | wide | the body leaves by the bottom edge; two trails, one ring | same | S270 |
| 0:25.0 | 600-647 | wide | three boys are pushed in along a plank | R-other-bodies, L-other-bodies, F-652e9a2d, W-other-bodies | S064 (lines and slots) |
| 0:27.0 | 648-699 | close at plank end | the front boy springs, reaches for a flight he cannot join, comes down | same | S064 (refused join 1.753) |
| 0:29.2 | 700-771 | wide | he walks back and starts again from the same approach | same | S065, B14 (dwell timing) |
| 0:32.2 | 772-798 | close, travelling | the flight and entry are other boys' bodies; each waiting boy empties to an outline | same | S064 (CBBA), B14 |
| 0:33.3 | 799-887 | wide | behind the disc, jets, ring 2 at 840 | same, H-stage | S065 |
| 0:37.0 | 888-943 | wide | one diver at the mast head; two rings parked | R-chorus, L-as-it-was, L-let-go, L-other-bodies, W-chorus | S129 |
| 0:39.3 | 944-977 | field x1.45 | sixteen open outlines leave with him | same | B6 (3:2:1), S129 |
| 0:40.8 | 978-1009 | close x2.5 | the fast group sweeps through the one filled body | same | B6 |
| 0:42.1 | 1010-1059 | field x1.45 | the outlines scatter, sag toward the short arc, close up | same | S102 |
| 0:44.2 | 1060-1139 | close x2.2 | all outlines land on the body at 1074; entry; jets; ring 3 at 1128 | same, H-stage | B6 (reunion) |
| 0:47.5 | 1140-1175 | wide | empty mast, three rings | same | |
| 0:49.0 | 1176-1231 | close on disc | backwards: jets fall back into the disc, the body comes out feet first | R-world-otherwise, L-as-it-was, W-world-otherwise | B17 (re-blocking), S233 |
| 0:51.3 | 1232-1271 | wide | backwards: he flies up the arc; outlines are taken back; the three rings stay out | same | S231, S233 |
| 0:53.0 | 1272-1303 | close at mast head | backwards: he is back on the mast | same | B17 |
| 0:54.3 | 1304-1329 | close at mast head | forwards: he leaves again from the same drawing | same | S231 (W-again) |
| 0:55.4 | 1330-1415 | close on disc | entry, jets, ring 4 at 1380 | same, H-stage | B17 |
| 0:59.0 | 1416-1475 | wide | only the disc and four rings; the rings travel on twos to the card's places | E-stage, H-stage, A-rings | B27 |
| 1:01.5 | 1476-1499 | wide | hold | E-stage | |
| 1:02.5 | 1500-1535 | wide | the card's own type comes on by hard cut | E-type, F-card | B31 (type matte), B27 |

Sound, one track (A-bed under everything, W-* stems, A-rings): all handmade. Splash bursts at 212, about 805, 1100 and 1354; none in 312-599.

## What the editor did, and did not do

- Did: compiled the manifest; kept every cell's frames as delivered (lossless PNG, no re-encode of cell clips); drew the ending from `stage.py`; cut the type from `ref/card.png`; mixed one sound track with one continuous bed; lowered cell 3's stem 4.4 dB; measured the released file; built the provenance graph.
- Did not: re-cut or re-time any cell. The rings are baked into cell frames at global frame numbers, so a re-time would break the ring schedule (amendment 5). The cell faults the critics listed are still in the film.
- Moved, not deleted: `cells/other-bodies/layers/boys` (superseded first cut, 18 MB) to `cells/other-bodies/superseded/boys`, which is git-ignored.

## Constraint proof table (S273)

| bar | evidence | result | value |
|---|---|---|---|
| B1 no type before 1500 | structurally verified | holds | no text call in any scene renderer (4 calls, all in debug sheets); frames 1416-1499 equal a bare stage render (mean difference 1.1 levels after decoding) |
| B1 blind reader can say "done again, came out differently" | unknown | **not tested** | no blind reader was available |
| B2 parting seen, body a third of the frame, over 24 frames | perceptually judged (editor, not blind) | **not proven** | close at mast head is 48 frames, body about a third of the frame; S198 trial not run |
| B3 disc and ring interiors empty | measured | **not met as written** | rendered frames: disc interior identical and exact ochre on 769 of 769 wide frames. Decoded frames, 4 px inside edges: 769 of 134 million disc pixels and 788 of 27 million ring pixels over 6 levels (worst 16), just after ring emits |
| B3 ring edges open on the right | perceptually judged | **fails briefly** | hairline dark rim on the disc for a few frames after each emit (stage.py; amendment 1) |
| B3 one filled diving body | structurally verified by the cells | holds per cell traces | not re-measured by the editor |
| B3 from 1416 only disc, rings, type | structurally verified | holds | ending is drawn from stage.py alone; type from 1500 |
| B4 material in ledger, real, cut | structurally verified | holds with limits | ledger.json: 30 entities, 11 activities, 56 edges, acyclic, no orphan, 0 problems; rights are the archive's statement only |
| B4 each cell's SCIONs run | structurally verified | partly | each proof.json holds its tests; cell 2's S270 whole-frame prefix is 1.78 against 1.0 (not met), push 0.45 is outside the plan's range |
| B5 disc fixed | measured | holds | worst 0.63 px on 769 decoded wide frames (bar 2) |
| B5 last frame against the card | measured | **ring 1 not met** | rings 2-4: centre 7.0, 4.8, 2.4 px, radius 4.0, 1.7, 3.1 px. Ring 1: centre 14.5, radius 8.7 px (short-arc fit). Disc within 2.1 px. Colours within 4 levels |
| B5 ring count 1,0,1,1,1 | measured + structural | holds | green ring edges on each cell's last frame: 1, 1, 2, 3, 4 |
| B5 format | measured | holds | 960x960, 24 fps, 1536 frames, 64.0 s, 6,843,441 bytes |
| B6 no silence | measured | holds | quietest 10 ms block -49.1 dBFS; nothing below -60 |
| B6 four splashes, none in cell 2 | measured | holds | 2.5-7 kHz band rises to -34, -39, -34, -35 dB after the four entries; cell 2's loudest 12-frame window is -43.9 dB (the wind tone) |
| B6 foraged sound only where clean | measured by the cells | holds, by absence | every candidate was rejected; no foraged sound is audible |
| B6 bed does not restart | measured | partly | one continuous editor bed; the cells' own beds still change under it; level steps 0.1, 2.1, 2.2, 0.8, 0.1 dB at the five cuts |
| A1 five different things | perceptually judged (editor, from sheets) | plausible | untested by a stranger |
| A2 nameable man, mast, splash, attendant | perceptually judged | weak | the climber is a soft blob; the jets may read as spikes |
| A3 ending like the card | perceptually judged | close | see side-by-side.jpg: film ring strokes are thinner and ring 1 sits a little right |
| A4 size and re-render | measured | partly | 43 MB of committable files, no wavs; frames re-composed in a second process: 0 of 1536 hashes differ. A clean checkout must run the cell builds first; two full encodes were not compared |

## The instruction actually run, per cell (S274)

- **as-it-was** (B39, S003, S096). Run: cut the climber, diver, mast and attendant from 55c605ed by threshold, hand rules and GrabCut; write a trace and draw only from it; turn by substitution through five orientation states; lay every 12th pose as an open outline; handmade splash, handmade sound. Not as instructed: outlines every 12th not 6th; path is a handmade ballistic curve; splash not foraged; climb fails the scale-pop test; kit published late.
- **let-go** (S270, S218, B38). Run: re-render run 1 from cell 1's kit as an immutable revision; branch at the push-off; scale only horizontal speed; sweep the scale and keep the rejected values; decode poses with holds of 6-18 frames. Not as instructed: scale 0.45 used, outside the plan's range; whole-frame prefix test not met; no drawing steeper than source 476.
- **other-bodies** (S064, S065, B14). Run: cut three boys from 652e9a2d; split each dive into four lines; enumerate 81 combinations under a stated join threshold; show the refused join as a balk and the valid CBBA as the dive; time it from a Viterbi path. Not as instructed: threshold not swept; the most-unlike flight is not in any valid dive; attendant left out.
- **chorus** (B6, S102, S129). Run: three oscillators at 3:2:1; sixteen outlines picked from a 165-matte corpus by phase and seeded hash; seeded scatter rising with index; reunion on a computed frame; detuned, zero and second-seed controls kept. Not as instructed: three rates not two; 6.7 s not 12 s; seed found by a declared sweep.
- **world-otherwise** (B17, S231, S233). Run: three stage templates and five `block(version, blocking, direction)` calls; reversal by one field; five versions registered; three instruments built, one shown. Not as instructed: the middle of the flight is cut from both versions; no mouth shapes or dialogue; source texts not read.
- **editor** (below).

## Editor SCIONs

| SCION | run for real | not run |
|---|---|---|
| B27 Remotion | typed manifest; frame-indexed compile; seed; frames hashed in two separate processes (0 of 1536 differ); cuts on the listed frames; audio decoded back from the export (64.0 s) | no React or browser; no landscape/portrait or second casting; no second machine; the two encodes were not compared byte for byte |
| B29 GrabCut | by cells 1 and 3 (cv2.grabCut with hand seeds) | the editor cut nothing; no failure masks exported; its engraving proof scene not made |
| B30 SAM 2 | not run: no model installed | all of it |
| B31 Alpha Matting | feathered alpha in the cells; the type matte here (fractional alpha from ink density) | no trimap files, no foreground decontamination, no hair/lace proof scene |
| B54, S183, S215 | `build/provenance.py`: file and folder hashes, used/generated edges, validator (acyclic, no orphan, files exist), stated losses per step | events were not collected independently of the builders: the graph is written after the fact from files and scripts, which S183 warns against; a rebuild from the ledger alone was not attempted |
| S273 | the table above, with controls kept by the cells | blind critics naming the rule from the artifact: not run |
| S274 | the instructions as run, above | no versioned instruction registry |
| S198 | hypothesis, rival, prediction, falsifier and control written before any trial; strips built (`s198/`) | the reader trial: not run. The control is wide-only, so the strips also differ in framing |

## Cast SCIONs not enacted, or only in part

- **B30 SAM 2**: no model installed.
- **B17 South Park**: no speech, so no mouth shapes or phoneme chart; only the shape kit, templates and re-blocking.
- **B27 Remotion**: no React renderer; no aspect-ratio re-render.
- **B39**: its own proof scene (head turn with blink) not made; climb drawings fail the scale test.
- **B14 Pose2Pose**: the decoded path timed the dive but did not choose its lines.
- **S064, S065**: slot combinatorics only; no poem, sources not consulted.
- **S231, S233**: Goodman and the Variantology essays not read; operation names are working labels.
- **S003**: no engine; one tracked archive performance stands in for the authoritative execution.
- **S129**: selection at build time; the viewer of one mp4 gets one realization.
- **S096**: the independent pass over all five strips was done only by cell 1's critic, from frames.
- **S198**: contract only; no readers.
