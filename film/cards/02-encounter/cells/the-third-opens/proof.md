# Proof — cell 3, the-third-opens (0:25–0:38, 312 frames)

Maker, 2026-12-04. Numbers are in `proof.json` (written by `build/verify.py`) and `sources/the-third-opens/sound_report.json`. Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here played the clip in real time with sound; every statement about sound is a measurement of samples.

Rebuild: `build/run.sh` (cut, trace, render, control render, sound, verify, ledger).

## Repair r1 (after the first critic's fail; r0 is kept as `clip-r0.mp4`)

What changed: the three trials are enlarged (the action, not the lens); the knocks have wind-up, a 6-frame impact hold and a recoil of the whole figure; the loose third tripod leg is cut away; the 4.5% scale jump at frame 48 is removed and the camera is now seen being lowered; the numbers below are corrected. What was not repaired is listed under each SCION.

## B1 Terry Gilliam — Comic Cutout Metamorphosis

**Done.** `build/scene.py` is a hinged cut-out rig. Frames 0–47: the man straightens through 24 frame-by-frame grabCut mattes (source frames m073 down to m050, two film frames each). At frame 48 he becomes paper pieces cut from source frame m050 by hand-placed polygons: body, head (pivot at the neck), camera, two front tripod legs (pivot at the tripod head), plus an arm cut from m073 (pivot at the shoulder end, attached at the chest; it hangs behind the torso until used). The boy uses four mattes only, b067–b070 (index 13–16), each split at the neck into head and body; the mower is one matte (b058) hinged at his hands. `layers/` now holds exactly these 13 pieces and `pieces.json` records source frame, crop origin, polygons and pivots for each. Not cut and not used: b066 and b071–b076.

Acts (all on the 2-frame grid, logged in `trace.json`):
- 48–52: pieces replace the matte in place; the camera is lowered onto the tripod head in two poses and lands, with its blow, on 52. 54–60 he steps back; footfall 60, overlap BLACK → GREEN.
- 72–96: the boy lifts his head toward him, stops, pulls the mower back; footfall 96, overlap GREEN → PAPER. Hold 96–107.
- 112–133: the man swings the tripod level about its head and thrusts it at the lens like a pole. The legs end at the arc. Hold 118–133. 134–138 he swings it back down: whole.
- 144–165: he leans in and reaches; the arm ends at the arc. Hold 150–165. 166–183: he pulls back and holds the arm up in front of his face, whole.
- 184–203: the boy drives the mower in; its front wheel and reel are gone at the arc. Hold 190–203. 204–208 he pulls it back: whole.
- Knocks: man 210 wind-up, 216 rap, 222 recoil; boy 234, 240, 246; both 254, 264, 270. Freeze from 274; heads turn 276–278; hold to 311.

**Tests and results.**
- Overlap changes on the footfalls: trace 60 and 96, footfall acts 60 and 96, fill measured from pre-encode frames changes at 60 and 96 (measured, exact).
- Vanish boundary is the arc: a piece crosses in 68 frames (tripod from 112, arm from 146, mower from 188); visible pixels touching the held-out part lie at most 1.97 px from the other disc's circle (measured; bar 2 px). Only the tripod, the arm and the mower ever cross; body and head never do.
- Size of the cut during each hold (measured on layer masks): tripod legs 46% across (1,473 px held out, 1,728 visible; 3,208 when whole), 16 frames; arm 44% across (1,672 / 2,124; 3,808 whole), 16 frames; mower 43% across (3,912 / 5,206; 9,198 whole), 14 frames. Pose is constant through each hold. In r0 the largest cuts were 1,454, 301 and 2,362 px.
- On 240 px tiles of the encoded clip, cut tile against whole tile: 1,599 tile pixels differ for the tripod, 2,118 for the arm, 4,752 for the mower, while the lens on the cut tile deviates from paper by at most 8/255 (measured).
- Whole again: held-out pixels 0 at frames 140, 176, 210 (measured).
- Knocks (measured from pre-encode frames, pixels changing by more than 24/255 against the previous frame): 216: 40,757; 240: 61,064; 264: 98,600. Idle frames (170 of them after 96): 0. Median of all other pose changes after 108: 20,070. At 216 the change is on the ochre half (38,275 against 2,482), at 240 on the green half (60,325 against 739), at 264 on both. Wind-up to impact: tripod 40 px and 22 degrees, his body 22 px and 17 degrees, the boy and mower 63 px. Impact holds 6 frames each. Recoil: man 26 px and 17 degrees back, boy 59 px back.
- Frame 48: 1,409 pixels change on the man's half against frame 47 (r0 changed size by 4.5%; now scale 1.0). The camera's lowering changes 1,868 px at 50 and 3,433 at 52 (measured). Every piece is one connected component (measured, `piece_connected_components`).
- Hold 96–107: 0 pose changes. Figure or object pixels inside O∩G: 0 in 312 frames (measured on layer masks). Lens: see S230.
- Heights: man 309–360 px, boy 343–370 px. Mean luminance: man 32 on ochre 150; boy 161 on green 60.
- Continuity with cell 2's last frame: 59 pixels differ by more than 8/255 (measured).
- Reads at 240 px (`sheet.jpg`, 30 tiles, frames listed in `sources/the-third-opens/sheet_frames.json`; perceptually judged from the sheet, by the builder): the black, green and paper states and the two steps back read. The level tripod ending at the arc reads (row 2 tile 6, row 3 tile 1). The mower with its front gone reads (row 4 tile 1). The three knocks can be told apart: the man lunges alone, the boy alone, then both. The arm reads as "he leans into the edge and something short points at it"; that it is an arm cut at the elbow is clear at full size, not at 240 px. The raised arm reads as a raised arm at full size and as a small bump before his face at 240 px. The head turns at 276 are small on the sheet.
- Funny or tender (perceptually judged from frames, by the builder, weak): the tripod used as a pole that simply stops is the clearest gag; the scene is deadpan.

**Failed or not done.**
- The arm trial is the weakest of the three at sheet size (above). The arm piece is a straight cut with no elbow joint.
- The man without his camera is 309–316 px tall, under the 320 px bar. r0 hid this with a 4.5% enlargement; the critic asked for that to go, so the shortfall now stands (measured).
- In the wind-up and recoil poses (frames 210–215, 222–225, 254–263, 270–273) the man's back is clipped by the left edge of his own disc (from frames).
- The pieces still replace the matte at 48: 1,409 px change. The remaining change is the arm piece and resampling, not a move.
- The mower fails the 60/255 contrast rule on its own (73 against 60), as in cell 2.
- The straightening is the source's bend played backwards. Using the tripod as a pole is something the source never shows (declared in the ledger).
- "His action sound stops": his last sound before the trials is the footfall at 60; his stem measures −43.8 dBFS over frames 66–95 (the footfall's tail), not −60.
- No independent gag critic, no three alternate final beats, no operator page. Not done in r1 either.
- B30 SAM 2 not enacted (no model installed); grabCut and polygon cuts only. B31 only as cell 2's key-ramp alpha.

## S229 Operative Intermedia Studio

**Done.** Typed relation: picture → sound. `measure_lens()` counts, in each finished frame, the paper-coloured pixels that are enclosed (not connected to the frame border). That number over its full value is the gain of the third sound, written into `trace.json` per frame. Sound → picture is the other half only in a weak sense: the lens holds no picture, and what occupies it is the product of the two beds. `third = (bed_O·bed_G / C + blow_M·blow_B / C2) · area ratio`, with C and C2 fixed on the film route.

**Tests and results (measured).**
- Lens area measured from the frames: 0 px in frames 0–95, 42,876 px in every frame from 96 (the geometric lens is 44,257 px; the measure erodes one pixel).
- Third sound over the PAPER frames: −24.2 dBFS as it sits in the film mix (the stem written with the mix scaling; this is the film-render level). Before the mix scaling it is −17.3 dBFS. Controls, measured before scaling, which only flatters them by 6.9 dB: Ochre bed muted: −240. Green bed muted: −240. Picture's lens forced shut (`picture_nolens.mp4`, overlap kept green): −240. Before frame 96 in the film: −240. (−240 is the floor of the measure, i.e. digital zero.) Bars: above −30, under −60.
- Burst: the product of the two blows is zero when the man raps alone (216) and when the boy bumps alone (240), and −38.5 dBFS over frames 264–271 when both land on frame 264; the third stem on frame 264 measures −14.7 dBFS against −19.1 over the 8 frames before.
- Lens interior pixels that are not paper from frame 96, pre-encode: 0.

**Failed or not done.** The area never varies after it opens (the discs do not move and the plan keeps the overlap paper to the end), so the gain is a switch in this cell; that it is proportional is shown only by the forced-shut control. The critic's optional repair (let the gain vary once) was not done: nothing may enter the lens, so the only way to vary its area is to move a disc or re-fill the overlap, and both contradict the frozen bar.. The summed mix peaks at 2.14 before scaling, so the whole mix is scaled by 0.453 (−6.9 dB) to fit; r0's proof wrongly said about 2 dB and gave the unscaled −17.3 as the film level. The burst figures in this section (−14.7, −19.1, −38.5) are before that scaling; subtract 6.9 dB for the level in the film. One builder, one code path, no independent perceptual verdict: whether the third sound is perceived as belonging to the empty lens is unknown.

## S230 Hybrid Media Energy Lab

**Done.** Same brief, same trace, four routes: crossed (film); isolated green (ochre muted); isolated ochre (green muted); lens shut. Beds chosen by measurement: the inhabitants' own tracks were tried first (whole-clip RMS, as in `sound_report.json`: THE PHOTOGRAPHER −29.9 dBFS, Health: Your Posture −19.2 dBFS and narration; r0's proof gave −32.9 / −22.2, which matched no file) and rejected; the pair is cell 2's, Broadway Limited 51ce11f9 and Mirror of America 497f7a8c, continued in loop phase.

**Tests and results (measured).**
- The crossed third has distinct peaks (41 peak-pair matches listed in `proof.json`) among its 24 strongest that sit within 3 Hz of a sum or difference of one top-ten ochre peak and one top-ten green peak and are more than 6 Hz from every top-ten peak of either bed. Strongest: 376.5 Hz (161.1 + 216.8), 424.8 Hz (161.1 + 263.7), 102.5 Hz (263.7 − 161.1), 399.9 Hz (161.1 + 240.2). Full lists in `proof.json`.
- At 424.8 Hz the third is at −0.6 dB of its own maximum; the ochre bed there is at −25.8 dB and the green bed at −26.9 dB of theirs. At 376.5 Hz: −0.1 against −15.6 and −26.6.
- Negative cases kept: the two isolated routes and the shut-lens route give no third sound at all (wavs and picture under `sources/the-third-opens/`).
- Lens equals paper from opening: pre-encode deviation 0; encoded clip at most 9/255 in the interior 4 px inside the arcs, frames 96–311 (bar 12).

**Failed or not done.** With ten peaks a side there are 200 predicted sums and differences, so some matches within 3 Hz would occur by chance; the level comparison at 424.8 Hz is the stronger evidence, and the 102.5 Hz difference tone is weak evidence (the ochre bed is only 5.6 dB down there). The question the SCION keeps open (which capacity is disclosed by the crossing) is answered only as far as: a sound whose strongest partials neither bed has, and which neither bed can make alone. Whether it survives transfer to other beds was not tested.

## Sound, continuity, format
- Mix −23.2 dBFS RMS; quietest half second −26.7 dBFS; no silence (measured). Beds: both about −20 in BLACK; ochre −31.7 in GREEN; both −26 under PAPER (a 6 dB duck under the third: this cell's choice, not in the plan's sound rule).
- 960×960, 24 fps, H.264 + AAC, 13.0 s, 312 frames, 0.92 MB. Committed cell files about 3.6 MB (two clips, scene.mp4, layers 0.8 MB); `frames-critic/` is git-ignored; no wavs.
- Mattes of the man, boy and mower are read from `../who-is-in-front/layers` and not copied.
