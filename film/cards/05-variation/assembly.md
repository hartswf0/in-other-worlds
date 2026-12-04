# Assembly — card 05, The Variation (r1, repair round 1)

`film.mp4`: 960x960, 24 fps, H.264 (4:2:0) + AAC, 1536 frames, 64.0 s, 7.45 MB. Compiled by `build/film.py` from `build/film.json`; every shot is re-rendered from the cells' layers by `build/restage.py` and `build/restage_cell3.py`. `build/rebuild_all.sh` runs the whole chain from committed files.
Nobody played the film in real time or listened to it. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown.

## Sequence

Hard cuts only. Ledger IDs are in `ledger.json` (film level); source frames and sprites are in each cell's `ledger.json` and `trace.json`. B-restage (the editor's re-staging scripts) is used by every cell shot.

| time | global frames | shot | what is on the paper | ledger IDs | SCIONs enacted there |
|---|---|---|---|---|---|
| 0:00.0 | 0-59 | close | a man climbs the mast, on twos (man-only cut-out on the solid stage mast) | R-as-it-was, L-as-it-was, F-55c605ed, W-as-it-was | B39, S003, B29 |
| 0:02.5 | 60-199 | wide | he hangs out from the mast head, lets go and turns down an arc to the ochre disc; every 12th pose stays as an open green outline | same | B39 (turn by substitution), S003 (trace ids), S096 (kernel) |
| 0:08.3 | 200-311 | close on disc | the body goes in behind the disc edge; handmade jets; ring 1 slips out at 240; the attendant stands | same, H-stage | S096 |
| 0:13.0 | 312-335 | wide | the same stand again, run 1 on the paper as outlines | R-let-go, L-as-it-was, W-let-go | S270 (same prefix) |
| 0:14.0 | 336-443 | travelling close | he lets go with less push; the camera stays on the body while it falls out of the old outlines; body 34-43 % of frame width, poses on twos to sixes | same | S270 (deed replaced), S218 (swerve 0.45), B38 (decoder, denser library) |
| 0:18.5 | 444-479 | wide | both trails; the body is below the old curve | same | S218 |
| 0:20.0 | 480-563 | close left of the disc | the body passes the attendant and the rim with paper between them and leaves the bottom of the frame; no jets, no new ring | same | S270 (recomputed end) |
| 0:23.5 | 564-599 | wide | the body leaves by the bottom edge; two trails, one ring | same | S270 |
| 0:25.0 | 600-647 | wide | one boy is pushed in along a plank; two more come as open outlines | R-other-bodies, L-other-bodies, F-652e9a2d, W-other-bodies | S064 (lines and slots) |
| 0:27.0 | 648-699 | close at plank end | he springs, reaches for a flight he cannot join, comes down | same | S064 (refused join 1.753) |
| 0:29.2 | 700-771 | wide | he walks back and starts again; an outline travels 12 frames to the join and is taken up | same | S065, B14 (dwell timing) |
| 0:32.2 | 772-798 | close, travelling | flight and entry are other boys' bodies; the second outline travels to its join | same | S064 (CBBA), B14 |
| 0:33.3 | 799-825 | wide | behind the disc, jets | same, H-stage | S065 |
| 0:34.4 | 826-869 | close on disc | ring 2 slips out at 840 | same, H-stage | |
| 0:36.3 | 870-887 | wide | plank with empty outlines, two rings | same | |
| 0:37.0 | 888-943 | wide | one diver at the mast head; two rings parked | R-chorus, L-as-it-was, L-mattes-c4, W-chorus | S129 |
| 0:39.3 | 944-977 | field x1.45 | sixteen open outlines leave with him | same | B6 (3:2:1), S129 |
| 0:40.8 | 978-1009 | close x2.5 | the fast group sweeps through the one filled body | same | B6 |
| 0:42.1 | 1010-1059 | field x1.45 | the outlines scatter, sag toward the short arc, close up | same | S102 |
| 0:44.2 | 1060-1139 | close x2.2 | all outlines land on the body at 1074; entry; jets; ring 3 at 1128 | same, H-stage | B6 (reunion) |
| 0:47.5 | 1140-1175 | wide | empty mast, three rings | same | |
| 0:49.0 | 1176-1231 | close on disc | backwards: jets fall back into the disc, the body comes out feet first | R-world-otherwise, L-as-it-was, W-world-otherwise | B17 (re-blocking), S233 |
| 0:51.3 | 1232-1271 | wide | backwards: he flies up the arc; outlines are taken back; the three rings stay out | same | S231, S233 |
| 0:53.0 | 1272-1303 | close at mast head | backwards: he is back on the mast | same | B17 |
| 0:54.3 | 1304-1329 | close at mast head | forwards: he leaves again from the same drawing | same | S231 (W-again) |
| 0:55.4 | 1330-1397 | close on disc | entry, jets, ring 4 at 1380 | same, H-stage | B17 |
| 0:58.3 | 1398-1415 | wide | the cut-outs are taken off the paper on twos: outlines lifted one by one, the mast slid off left, the attendant off the bottom | same (handmade blocking by the editor) | B27 |
| 0:59.0 | 1416-1475 | wide | only the disc and four rings; the rings travel on twos to the card's places and their edges thicken to the card's weight | E-stage, H-stage, B-restage, A-rings | B27 |
| 1:01.5 | 1476-1499 | wide | hold | E-stage | |
| 1:02.5 | 1500-1535 | wide | the card's own type comes on by hard cut | E-type, F-card | B27 |

Sound, one track (A-bed under everything, W-* stems, A-rings): all handmade. Splash bursts at 212, 805, 1100 and 1354; none in 312-599. The reversed splash (1176-1210) is made to swell in and stop.

## What changed in repair round 1

Kept: the fixed disc, the empty disc and ring interiors, the first dive staying on the paper as outlines, the miss told with no splash and no ring, one ring per completed entry, the rewind in which the ring stays, type held back to 1500.

- **Cell 2 re-cut** (B2). The parting is held in one travelling close of 108 frames (336-443). The miss is a new close left of the disc (480-563) in which the body crosses the frame at about a third of its width. The clock is unchanged.
- **One black for the diver.** Every flight drawing is printed down to one level, so the body no longer turns grey after the parting or at the entry.
- **Ring birth.** A ring's edge is drawn only where the ring stands clear of the disc: the hairline round the disc is gone.
- **Ring places.** Refitted on the plate crop; stroke weight 10 px as on the card; the oldest ring's interior moved toward the card's.
- **Cell 3.** One boy is a photograph at any moment; hand-overs take 12 frames; three bad approach mattes replaced; ring 2 in close.
- **The leaving** (1398-1415) before the ending, so that 1416 is not a jump.
- **Climb close** on the solid stage mast, on twos; the pale attendant drawing left out.
- **Sound.** The reversed splash swells in and stops. The four forward splashes were measured and already decay (table below); they were not changed.
- **Re-render.** `build/rebuild_all.sh` rebuilds the stems, every shot and the film from committed files; the five stems came out bit-identical when re-run.
- **Cell 4's 28 missing mattes** re-pointed (20 kept as alpha only in `build/mattes_c4`; 8 replaced by cell 1's matte of the same source frame). Its outlines differ slightly from r0.
- **Rights.** The plate is credited as of unknown origin and licence.
- Not edited: `plan.json`, `stage.py`, anything in `cells/`. All changes are in `build/` and are listed in `amendments.md` (editor, repair round 1).

## Constraint proof table (S273)

| bar | evidence | result | value |
|---|---|---|---|
| B1 no type before 1500 | structurally verified | holds | no text call in any scene renderer (calls exist only in debug sheets); frames 1416-1499 equal a bare stage render (mean difference 1.1 levels after decoding) |
| B1 blind reader can say "done again, came out differently" | reported by the r0 review | held at r0 | two blind readers of the r0 film said so; r1 has not been read by anyone blind |
| B2 parting seen | reported by the r0 review | held at r0 | both r0 readers placed the parting and the two endings |
| B2 body a third of the frame in a close of the parting, change over 24 frames | structurally verified; perceptually judged by the editor (not blind) from `frames-r1/c2_part.jpg` | holds by measure | close 336-443; body length 326 px or more (34 % of frame width); body centre more than 120 px clear of the old arc from frame 404, with 40 close frames after that; 25 distinct poses, longest hold 6 frames |
| B3 disc and ring interiors empty | measured | **not met as written** | rendered frames: disc interior identical and exact ochre on 671 of 671 wide frames. Decoded frames, 4 px inside edges: disc 375 of 133 million pixels over 6 levels on 53 of 1286 frames (worst 13); ring interiors 755 of 25.7 million pixels on 146 of 1104 frames (worst 21). No photographic pixel is drawn there; the remainder is H.264 4:2:0 near edges (amendment 4) |
| B3 ring edges open on the right; no rim on the disc | structurally verified; perceptually judged from sheets | holds | edge width is limited to 0.75 of the ring's clearance from the disc |
| B3 one filled diving body | structurally verified | holds | one `draw_body` per frame in cells 1, 2, 4, 5; in cell 3 the waiting boys are outlines throughout. The attendant is a second photograph (allowed by the plan as a non-diving figure) |
| B3 from 1416 only disc, rings, type | structurally verified | holds | ending is drawn from the stage alone; frame 1415 already holds only disc and rings |
| B4 material in ledger, real, cut | structurally verified | holds with limits | ledger.json: 32 entities, 12 activities, 64 edges, acyclic, no orphan, 0 problems; the validator now opens every sprite named by the cell 4 corpus, the kit trace and the cell 3 engine (28 re-pointed, listed). Clip rights are the archive's statement only; the plate's origin is unknown |
| B4 each cell's SCIONs run | structurally verified | partly | each proof.json holds its tests for the cell's own clip. The film's cell 2 uses a different shot list and pose library from the one its proof describes; cell 2's whole-frame prefix test is still not met as written |
| B5 disc fixed | measured | holds | worst 0.64 px on 671 decoded wide frames (bar 2) |
| B5 last frame against the card | measured | holds by this fit | four rings: centre 0.7, 0.7, 0.6, 0.7 px; radius 0.6, 0.5, 0.0, 0.0 px (bar 8), by the same stroke-centre fit on film and card. The two largest rings are not exact circles on the plate, so another fit can differ by several px. Stroke at left 10-11 px on both. Colours within 6 levels |
| B5 ring count 1,0,1,1,1 | measured + structural | holds | green ring edges on each cell's last frame: 1, 1, 2, 3, 4 |
| B5 format | measured | holds | 960x960, 24 fps, 1536 frames, 64.0 s, 7,454,624 bytes |
| B6 no silence | measured | holds | quietest 10 ms block -49.1 dBFS; nothing below -60 |
| B6 four splashes, none in cell 2 | measured | holds | 2.5-7 kHz band in 6-frame windows from each entry falls from about -32 to about -58 dB over 2 s (cell 3's from -36 to below -80); cell 2's loudest 12-frame window is -43.9 dB (the wind tone). The reversed splash rises from -68 to -32 dB over 1176-1211 and drops 17 dB in the next 6 frames |
| B6 foraged sound only where clean | measured by the cells | holds, by absence | every candidate was rejected; no foraged sound is audible |
| B6 bed does not restart | measured | partly | one continuous editor bed; the cells' own beds still change under it; level steps 0.1, 2.1, 2.2, 0.7, 3.3 dB at the five cuts |
| A1 five different things | perceptually judged (editor, from sheets) | plausible | untested on r1 |
| A2 nameable man, mast, splash, attendant | perceptually judged | improved, still soft | the climber is now a dark man on a solid mast; in wide the diver is still about 45-150 px |
| A3 ending like the card | perceptually judged | closer | the cut-outs leave over 18 frames; rings thicken as they travel; see side-by-side.jpg |
| A4 size and re-render | measured | **size not met** | about 51 MB before this checkpoint is copied, about 59 MB with it (two checkpoints each hold a film); no wavs. Frames re-composed in a second process: 0 of 1536 hashes differ. `build/rebuild_all.sh` was run in parts, not end to end on a clean checkout |

## The instruction actually run, per cell (S274)

- **as-it-was** (B39, S003, S096). Run by the cell: cut the climber, diver, mast and attendant from 55c605ed by threshold, hand rules and GrabCut; write a trace and draw only from it; turn by substitution through five orientation states; lay every 12th pose as an open outline; handmade splash and sound. Run by the editor for the film: the same trace and layers, with the climb on the solid mast, one print level, one attendant drawing left out.
- **let-go** (S270, S218, B38). Run by the cell: re-render run 1 from cell 1's kit; branch at the push-off; scale only horizontal speed (0.45); sweep and keep the rejected values; decode poses. Run by the editor: the same engine and branch through a new shot list, with the decoder given 86 drawings and holds of 2-6. Not as instructed: 0.45 is outside the plan's range; whole-frame prefix test not met; no drawing steeper than source 476, so the late fall is a rigid shape flatter than its path.
- **other-bodies** (S064, S065, B14). Run by the cell: three boys cut from 652e9a2d; four lines per dive; 81 combinations under a stated threshold; the refused join as a balk, CBBA as the dive; timing from a Viterbi path. Run by the editor: the same engine and timeline, with waiting boys as outlines, 12-frame hand-overs, ring 2 in close. Not as instructed: threshold not swept; the hand-over travel is handmade blocking, not a measured motion.
- **chorus** (B6, S102, S129). Run by the cell: three oscillators at 3:2:1; sixteen outlines from a 165-matte corpus; seeded scatter; reunion on a computed frame; controls kept. Run by the editor: the same score, with 28 mattes re-pointed.
- **world-otherwise** (B17, S231, S233). Run by the cell: three stage templates, five blocks, reversal by one field; five versions registered; three instruments, one shown. Run by the editor: the same blocks, with the last 18 frames replaced by the leaving.
- **editor** (below).

## Editor SCIONs

| SCION | run for real | not run |
|---|---|---|
| B27 Remotion | not Remotion itself: a typed manifest compiled by one Python script; frame-indexed; seed; frames hashed in two separate processes (0 of 1536 differ); cuts on the listed frames; audio decoded back from the export (64.0 s) | no React or browser; no landscape/portrait or second casting; no second machine; two encodes not compared byte for byte |
| B29 GrabCut | by cells 1 and 3 (cv2.grabCut with hand seeds) | the editor cut nothing new; no failure masks exported |
| B30 SAM 2 | not run: no model installed | all of it |
| B31 Alpha Matting | not run as a matting solver. The cells use Gaussian-feathered alpha; the type matte is a threshold on ink density | trimaps, foreground decontamination, its proof scene |
| B54, S183, S215 | `build/provenance.py`: file and folder hashes, used/generated edges, validator (acyclic, no orphan, files exist, every named sprite exists), stated losses per step | events were not collected independently of the builders; a rebuild from the ledger alone was not attempted |
| S273 | the table above, with controls kept by the cells | blind critics naming the rule from the artifact: not run by the editor |
| S274 | the instructions as run, above | no versioned instruction registry |
| S198 | contract written before any trial; both strips re-rendered through one wide camera so that only the push-off differs (`s198/`) | the reader trial: not run by the editor. The r0 review's two blind readers placed the parting from the whole film; that is related evidence, not this trial |

## Cast SCIONs not enacted, or only in part

- **B30 SAM 2**: no model installed.
- **B31 Alpha Matting**: feathered alpha only.
- **B17 South Park**: no speech, so no mouth shapes or phoneme chart; only the shape kit, templates and re-blocking.
- **B27 Remotion**: no React renderer; a Python compiler stands in.
- **B39**: its own proof scene not made; the cell's climb drawings fail its scale test (the film's climb is re-staged).
- **B14 Pose2Pose**: the decoded path timed the dive but did not choose its lines.
- **B38**: in the film the decoder runs with a denser library than the cell proved.
- **S064, S065**: slot combinatorics only; no poem, sources not consulted.
- **S231, S233**: Goodman and the Variantology essays not read; operation names are working labels.
- **S003**: no engine; one tracked archive performance stands in for the authoritative execution.
- **S129**: selection at build time; the viewer of one mp4 gets one realization.
- **S096**: the independent pass over all five strips was done only by cell 1's critic, from frames.
- **S198**: contract and strips only; no readers.
