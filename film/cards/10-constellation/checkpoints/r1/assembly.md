# Card 10, The Constellation: assembly (repair r1)

film.mp4: 58.00 s, 1392 frames, 960x960, 24 fps, H.264 + AAC, 4.37 MB (measured, build/checks.json A4). Built by `python3 build/film.py`, then `build/ledger.py`, `build/checks.py`, `build/rebuild_shot.py`. Nothing here was watched in real time or listened to; every reading of the picture is from extracted frames (perceptually judged), every number from the logs or the decoded file (measured).

r1 is one staged film, not the four cell clips end to end. Every shot is rendered by build/film.py from cell C's cut-out sets (cells/held-ring/layers: climber, fist, child, policeman) and one band simulation (build/band.py on build/stage_c.py, a copy of cell C's stage.py) that runs without a break from 11 s to 52 s, so what one holder does arrives in the others' hands in every later shot. Cuts are hard; shot C4 is one continuous camera move. No arrow, box, grid, label or type until the last shot.

## Sequence

| Time (s) | Film frames | Shot(s) | Ledger IDs | What is on screen | SCIONs enacted there |
|---|---|---|---|---|---|
| 0.00-2.50 | 0-59 | A1 close | SHOT-A1-climber, CUT-haul-0176..0190, 0191..0194, 0205..0207 | the climber comes to his own short piece of line and takes it; his clip sound | B29 (cut-outs), B54/S183 (every layer traced), frame-by-frame exposure (cell C brief, B20 method) |
| 2.50-4.75 | 60-113 | A2 close | SHOT-A2-policeman, CUT-halt-0004..0022 | the policeman raises his palm onto his own piece; his clip sound | same |
| 4.75-6.75 | 114-161 | A3 close | SHOT-A3-fist, CUT-mark-* | the fist on its piece; marker sound | same |
| 6.75-8.75 | 162-209 | A4 close | SHOT-A4-child, CUT-child-0052..0060 | the child's palm on his piece; Let Yourself Go sound | same |
| 8.75-11.00 | 210-263 | A5 wide | SHOT-A5-apart | the four, at four sizes, each with its own piece, apart; four handmade plucks, each piece its own pitch | S120 in part (one arrangement of the same cut-outs at the card's places) |
| 11.00-23.00 | 264-551 | B1 wide, B2 close, B3 wide, B4 medium, B5 wide | SHOT-B1..B5, BAND | one open line already held by policeman and child; the climber takes hold (12.7-14 s) and hauls the slack; the fist carries the free end round and joins it (15.5-19 s); the ring rounds | S195 (four operators on one state), S269 in part (one schedule of the band) |
| 23.00-28.75 | 552-689 | C1 wide, C2 close, C3 wide | SHOT-C1..C3, BAND | held round; the climber heaves (24-26 s); cut wide: ring egg-shaped toward him, the others drawn along; it rounds again | S195 |
| 28.75-39.00 | 690-935 | C4, one shot: close > medium > close > wide | SHOT-C4-let-go-and-return, BAND, CUT-child-0002..0060 | close on the child (2.6 s); his palm comes off (release 30.71 s, read from his matte); the camera pulls out with no cut while the ring springs out of round over 17 frames and the fist, policeman and climber are carried (21.9 / 11.7 / 5.3 px at card framing within 12 frames; climber 8 card px and tilted after 1 s); push in as he turns back; palm on the line (34.75 s), held close over 2 s; pull out while it rounds | the decisive cause of B2; S198 preregistered test target |
| 39.00-52.00 | 936-1247 | D1 close/wide, D2, D3, D4 | SHOT-D1..D4w, BAND | four views of consequence: policeman leans in, cut wide, the others pushed out; fist lets go, cut wide, ring sags toward it; climber lets go and sinks back, cut wide, ring springs open toward him and the small ones are carried; child pulls, cut wide, the climber is moved; last wide round at the card framing | S195 (each operator in turn), B6 target |
| 52.00-58.00 | 1248-1391 | K card | SHOT-K-card, SRC-plate | hard cut: ring and four flat discs from ref/geometry.json, the card's own type lifted from the plate crop at its positions, held | S273 (B5 measured) |

Sound, one track (ledger SOUND): each world's own clip sound at its act (19 spans, listed in build/film_log.json; no span of one source overlaps another); from 11 s the band as a string (each stretch between two holding hands sounds a pitch inversely proportional to its length; a stretch is silent when one end lets go); a noise strike at every grip change; a low rub that follows how far out of round the ring is; a handmade paper tone under everything; for K the card's four arcs as four pitches. What the clip tracks contain is unknown (not listened to).

## Bars, measured half (build/checks.json)
- B2: merely holding, max 1.97% (PASS); after the release over 12% for 96 consecutive frames, peak 20.5% (PASS); change 10%-90% over 17 frames, all inside shot C4 with no cut (PASS); back under 2% after the return (PASS); child at least a third of frame height for over 2 s around the release and around the return (PASS); another holder moved 15 px or more at the card framing within 12 frames of the release (fist 21.9 px; PASS). The heave reaches 6% while four grip: counted as an act, not as holding (amendments.md, repair r1 item 4).
- B3: worst mean difference from paper 2.13 per channel in the shrunk enclosed region over every decoded wide frame with the ring closed; 0 cut-out pixels inside (ring matte). PASS.
- B4: 182 ledger nodes, no broken parent link, no orphan; every cut-out exposed resolves to its source clip. Four sources untinted together in every wide shot. Each holder is exposed frame by frame from 19 to 59 drawings; no dissolve (cut boundaries in build/checks.json "cuts"). Rebuild of shot C4 from the ledger: 201 of 246 frames hash-equal; 45 differ because the policeman's lean is computed from the band reaction, which is stored at float32 (listed in build/rebuild_check.json).
- B5: end card disc colours within 7 per channel of ref/card.png; last wide ring centre within 0.34 card px and radius equal (79.2); the four hands within 7 px of the card's disc centres; heights 266 / 122 / 68 / 66 px in the card's order, only the climber above a third of the ring's diameter (140 px). The fist and the child are nearly equal in height (68 vs 66 px): weakest point of this clause.
- A1: no stretch below -50 dBFS; no source span used twice. A2: longest fixed framing under 8 s; 47% close. A4: 58.0 s, 4.37 MB; committed (not git-ignored) part of the folder 36 MB before the r1 checkpoint copy.
- B1, B6: unknown. No fresh reader has seen r1.
- A3: the six circular orders are counted and simulated in cell C/D (cells/four-views/variant.json, alt_selection.mp4, kept); r1 renders no alternative of its own.

## Departures from plan.json (S274: the briefs are the instruction set)
1. W1 is a climber, not firemen on a hose (no hauling footage found). The pistol-range men are dropped.
2. Cells A, B and D are re-enacted by the editor in reduced form. Not enacted in r1: A's torrent of 28-40 images and its three arrangements (B4 Mouris, S120, S121, S046 as built by cell A); B's replayable trail and two traversals (S118, S095; the fist no longer draws); D's view selection by rule and the B53 unaltered frame (S248, S233, S012). Their cell folders and clips remain as made.
3. Band: rest shape is not the card circle (cell C); KH softened; the palm slides off over 16 frames.
4. The child's cut-out keeps one straight matte edge where the door was.

## SCIONs given to the editor (instructions read in their operative sections, not every line)
- B54 Provenance Graph, S183 Derivation Ledger: run. build/ledger.py writes ledger.json (sources hashed, every exposed cut-out a node, shots with per-frame transforms in build/frames.json, band log, sound spans); script fails on a broken link. Rebuild test run (build/rebuild_shot.py), result as above, differing frames not hidden.
- S215 Chain of Reference: run as chain.json, with what each step preserves, adds and discards.
- S273 Constraint Proof Studio: measured half run (build/checks.py, build/checks.json). No control comparison against a second film was run.
- S198 Discriminating Experiment Engine: prepared, not run. Preregistered: shown 28.75-39 s silent, a reader passes B1 only by saying unprompted that when the child let go the others were moved. The editor has no way to start a fresh reader.
- S274: only the departures list above; no instruction was compiled or tested.
- B29 GrabCut: every cut-out (cells C and B). B30 SAM 2: not installed, not used. B31 Alpha Matting: not run; every matte is binary.
