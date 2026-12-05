# Cell held-ring (card 10, 23-39 s): proof, repair r1

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was watched in real time or heard.
Every number below is copied by `build/write_proof.py` from `build/proofs.json`, `build/metrics.json`, `build/soundlog.json`.
Rebuild: `sh build/build.sh` (cut the hauler, package, render, sound, proofs, encode, sheet). r0 is kept as `clip-r0.mp4`; its scripts are in `build/r0/`.

## What changed since the failed review, and what did not
1. Roundness is now independent of position: each frame a circle is least-squares fitted to the band and the measure is (max r - min r) / fitted r. rms/r and the fitted centre are logged beside it. B2, S195 and S269 were re-run on it.
2. The release now deforms the ring. This needed a change of physics, not of constants: a closed springy band whose rest shape is a circle is round whether or not anyone holds it, so in r0 letting go could only swing it. The band's natural angles and lengths are now solved (least squares, residual 4.2e-14) so that the card circle is its equilibrium only under four design holds: hauler 1.0 outward along his arm, child 0.85 outward, marker and policeman carrying the balance. With no holds it relaxes to an oval of 55% radial range (measured once by relaxing it). This departs from the plan's "rest shape the card circle" (amendments.md).
3. The band is integrated implicitly (Gauss-Newton each frame on stretch and signed bending springs); r0's shape matching and speed limit are gone. Grips are constraints: the child's is hard, the other three nodes are the hands of bodies with their own stance spring and friction.
4. The hauler is a different film: the climber in "ANTARTICA, 1939 - 1941", who hauls himself up a slope by one gloved hand. The pistol range is no longer used in this cell.
5. HALT and MARK now move: their hands are displaced by the band and the policeman's peg leans by how far the band's pull on him departs from his braced hold (reaction log).
6. Close-shot grip rule: the palm grips only when the child's matte is within 1.8 source px of the hold point (r0: 6) and, coming back, the palm is within 0.2 card px of the line.
7. Wide framing is 288 card px across (r0: 361); holders are x3.4 the disc radii (r0: x2.8); the line is drawn as a spline through the nodes.
8. Not fixed: the silent reader was not run (I have no means of putting the clip before a fresh reader from inside this cell); the child matte still has its straight scissor edge through the back and a block of door round the head (only stray strips were removed, 2991 px); the child is still small in the wide shots; licences were checked against archive.org metadata only.

## What is on screen (perceptually judged from sheet.jpg and full-size frames)
A 0-54 close: the climber, bent over, comes to the line, takes it at frame 30 and the line comes with his fist. B 54-144 wide: the line is open and visibly not true; the marker hand lays the last ten segments and joins it at 112; the four take up their holds and it comes round. C 144-186 close: he comes up and back on the line, face and gloved fist large. D 186-216 wide: ring slightly egg-shaped. E 216-270 close on the child: palm on the line, palm comes off at frame 245, the line leaves the hand and goes out of frame up and right. F 270-318 wide: the ring is a pear, the marker hand has been dragged along it, the climber has gone further back and tilted, the policeman has given a little and leans. G 318-354 close: the child steps to where the line now is, palm on at frame 330, walks it home. H 354-384 wide: round. Hard cuts only, no type, no discs, centre bare.

## Scene bar
- B2 (measured, band log). Line joined and four grips on from frame 112; under 2% from frame 133 (max 1.939% up to the heave at 150). During the heave, four still holding: mean 5.08%, max 5.42%: ABOVE the bar's 2% for "while four grips hold"; the egg is what the plan asks for there, but read strictly this clause FAILS during the heave. Palm off at frame 245 (read from the child's matte): over 12% for 84 consecutive frames, peak 17.74%; 10% to 90% of the change takes frames 247 to 259 (13 frames). The fitted centre also moves 12.77 card px; that is reported separately and is not in the shape figure. rms/r goes 1.8% to 4.88%. Palm back at frame 330: under 2% from frame 367, final 0.789%.
- B2 close-shot clause (measured): E is 54 frames (2.25 s), child up to 478 px tall of 960: passes for the release. G is 36 frames (1.5 s): the return is carried in close shot for less than 2 s: FAILS for the return. A 54 frames, C 42 frames, climber up to 611 px.
- B3 (measured, all 384 frames): region inside the band's inner edge shrunk 6 px: mean difference from paper 0.0, largest single-pixel difference 0, cut-out pixels 0; smallest region 93235 px.
- Silent reader: NOT RUN. Maker's own reading of the unnumbered strips (sources/held-ring/strip_release.jpg, strip_return.jpg), which is not blind and does not count: a small child takes its hand off a line; the line moves away from the hand; in the next shot the ring is no longer round, the hand at the left has been pulled along it and the man at the top right has shifted and tilted; the policeman's change is small and I would not expect a stranger to report it.

## B20 Toon Boom Harmony
Did: `package/scene.json` is the node graph (camera peg; one peg per holder anchored at its grip node; a drawing-substitution node per holder with library, flip, scale; a ring-matte node wired to every drawing; a composite node with the z order; exposure sheet of 384 frames at 24 fps; per-frame peg values; dependency hashes). `render.py render` reads only the package and `layers/`.
- Broken dependencies: none (structurally verified: file hashes, parent and matte references).
- Substitution drawings to grip anchors, distance from the grip node to the nearest opaque pixel at 960, worst frame while gripping (measured): haul close 0.65 px (frame 144, 0 frames over 4); haul wide 0.68 px (frame 306, 0 frames over 4); halt wide 0.61 px (frame 296, 0 frames over 4); mark wide 0.89 px (frame 109, 0 frames over 4); child wide 0.1 px (frame 383, 0 frames over 4); child close 2.84 px (frame 330, 0 frames over 4). All within 4 px, close shots included.
- Ring matte: holders exist only outside the band. Largest number of a holder's pixels it removes in any frame (measured): {'haul': 350, 'halt': 129, 'mark': 1592, 'child': 418}. The climber loses up to that many where his bent body crosses the line in the close shots; the child loses at most 418 px.
- Re-render from the package in a fresh process: frame hash 010223efd47c both times, identical = True (measured).
- The hauler's drawings while gripping are restricted to the 17 in which the gloved fist is inside the matte (`GOOD` in render.py); in the other cut-outs of that clip the cut lost the glove.
- Not done: deformers; the instruction's three-actor expression and lighting proof scene; an independent critic of the graph.

## B26 PixiJS Archive Stage
Did: enacted in Python on the CPU, not in PixiJS, no GPU. Per frame a scene graph of containers with 3x3 local matrices, world matrix by parent chain (camera, peg, drawing), textures, one alpha mask, z order.
- z-order contract band < halt < mark < haul < child asserted in all 384 frames; pivot contract worst error 5.1e-13 px (measured).
- Frame time 101.88 ms mean, 163.37 ms max; peak resident memory 161.7 MB (measured on a machine with load average about 10 from other jobs).
- Masks crisp at 960: sprite alpha thresholded to 0/1 after the warp, ring matte binary (structurally verified). The child at 7x is soft, being bicubic from a 320x240 source (perceptually judged).
- Not done: atlas, render textures, filters, culling, interaction, mobile timing.

## S195 Society of Operators
Did: four different operators on one shared state. HAUL: stance spring, steady pull, heave on top, heavy friction. MARK: lays ten segments, joins, then a soft spring plus its design hold. PRESS: hard constraint while the palm is up (read from footage). HALT: stiff stance spring braced at its design hold. Each operator's term is on its own node only (structurally verified by reading `stage.run`: `springs`, `forces`, `fixed` are keyed by the operator's own node; `press_cb` is passed its own node position and nothing else). Matched ablations on the default schedule (release 245, return 330), shape in % (measured); windows: held 120-148, heave 190-240, released 290-330, end 374-384:

| case | held | heave | released | end | joined | largest change vs all four (points) |
|---|---|---|---|---|---|---|
| all four | 2.4 | 5.05 | 17.65 | 1.02 | yes |  |
| without HAUL | 43.36 | 47.67 | 53.79 | 47.38 | yes | 46.36 |
| without MARK | 26.8 | 22.32 | 21.16 | 19.63 | no | 24.4 |
| without PRESS | 24.06 | 17.8 | 17.53 | 20.18 | yes | 21.66 |
| without HALT | 9.5 | 5.49 | 30.17 | 7.57 | yes | 12.52 |
| HAUL alone | 32.08 | 28.22 | 36.66 | 49.21 | no |  |
| MARK alone | 51.81 | 54.52 | 54.72 | 54.74 | yes |  |
| PRESS alone | 51.8 | 53.11 | 55.38 | 54.72 | no |  |
| HALT alone | 56.27 | 57.04 | 57.53 | 57.74 | no |  |

Removing any one operator changes the shape by more than 12 points in at least one window (smallest: 12.52 points). Honest reading: the margin for HALT is thin; the "held" window starts while the ring is still settling after the join (all four: 2.4%); and because the natural shape was solved for these four holds, every removal was bound to matter: this table tests the construction, it is not a discovery. Hands moved between frames 240 and 300 in the all-four run (card px): {'HAUL': 7.99, 'MARK': 19.18, 'PRESS': 23.12, 'HALT': 6.86}.
- Not done: single / specialised / redundant team comparison, cost measures, an independent verifier (test and code have one author).

## S269 Combinatorial Film World
Did (measured, `proofs.json` -> S269.runs, one record per run): hold/release configurations 2^4 = 16; circular orders of four holders (HAUL fixed at W1) 3! = 6; space 16 x 6 = 96; simulated 96. The natural shape is re-solved for each order. A released operator lets go at frame 245 and stays off. Outcome by shape over frames 290-330 (ROUND under 2%, EGG 2-12%, SPRUNG over 12%, OPEN if never joined): {'EGG': 16, 'SPRUNG': 80}. By order: {'HAUL-MARK-PRESS-HALT': {'EGG': 2, 'SPRUNG': 14}, 'HAUL-MARK-HALT-PRESS': {'EGG': 2, 'SPRUNG': 14}, 'HAUL-PRESS-MARK-HALT': {'EGG': 4, 'SPRUNG': 12}, 'HAUL-PRESS-HALT-MARK': {'EGG': 4, 'SPRUNG': 12}, 'HAUL-HALT-MARK-PRESS': {'EGG': 2, 'SPRUNG': 14}, 'HAUL-HALT-PRESS-MARK': {'EGG': 2, 'SPRUNG': 14}}.
- Nothing is ROUND: in these runs the heave is still on, so even with all four holding the ring is an egg.
- Rendered subset, named separately: order HAUL-MARK-PRESS-HALT, all four holding, with PRESS releasing and RETURNING on the schedule read from the child footage (this clip). The 96 runs use release-without-return, so the rendered film is not one of them; its nearest counted run is o0h02 (PRESS released).
- Not done: search or selection score, belief records, held-out cuts; no alternative order is rendered in this cell.

## What failed or is weak (recorded, not hidden)
1. No silent reader. The scene bar's reader clause is not met.
2. The hauler is a climber gripping rock, not a man on a rope; the cast shadow under his arm is inside the matte in several drawings; his 17 gripping drawings are shown on twos, threes and fours, not on ones; in F his travel is about 8 card px and reads less as "thrown" than the marker hand's 19.
3. He is one man where the plan has a group, and he is not the W1 of cells A, B and D.
4. The policeman's reaction is about 7 card px and a lean; small.
5. B2 strictly: 5% during the four-held heave; G under 2 s.
6. The child's letting go is source frames in reversed order; the step toward the line (318-326) and the hauler's approach (6-30) are authored peg moves, not footage.
7. The open line in B is a strange loop: it is the band's natural shape held at three points; the last ten nodes are steered to meet the start (authored).
8. Node angles 50, 170, 220, 320 degrees (card: 49, 170, 221, 320). Close shots 2.3x (climber) and 7x (child) the r0 card scale, not 6-8x for both.
9. Sound: three clip stretches (haul 6.0-7.2 s, mark 2.0-2.9 s, halt 2.2-3.1 s), none repeated; what they contain (speech or not) is unknown. Lowest half-second level -28.0 dBFS, peak 0.724 (measured). Pitches follow the straight distance between neighbouring hands; when the palm is off, two stretches are replaced by one lower one.
10. Cell D was built on r0's stage and does not match this physics or timebase.
11. Re-render identity was tested from the package (frames from package + layers: identical hash). Whether `build/cut_haul.py` reproduces byte-identical cut-outs on a fresh run (cv2.grabCut) was not tested: unknown. The child, halt and mark layers are kept as cut in r0 (plus cut_fix.py) and are not re-cut by build.sh.
12. Licences: the four sources were looked up in archive.org search metadata on 2026-12-05 (item ids and marks are in ledger.json). That is a metadata check (structurally verified), not a rights clearance; Duck and Cover's item lists no licence URL and the Besse Part I item itself was not opened.
