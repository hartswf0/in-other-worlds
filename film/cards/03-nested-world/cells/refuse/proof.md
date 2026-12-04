# Cell refuse (21–33 s) — proof

Maker: one owner carrying B54, S226, S086 (critic and reader run separately). Numbers are in `proof_results.json`, `rebuild_result.json`, `graph.json`, `sound.json`. Nobody here can view in real time or listen: every perceptual statement is from still frames.

## What is on screen (288 frames, 12.0 s, hard cuts only)

| clip frames | shot | run, ticks | station |
|---|---|---|---|
| 0–35 | A1 | A 0–36: open hand over the two discs lying on the paper; reaches right, pinches the ochre disc, carries it over the black one | W0 ×1.0 |
| 36–85 | A2 | A 36–86: lowers it into the hollow, draws back, lets go at tick 52; drop, strike (61), rocking | A_CLOSE ×1.5 |
| 86–129 | B1 | B 0–44: the same first frame; the hand reaches left, pinches the black disc, carries it over the ochre one | W0 |
| 130–165 | B2 | B 44–80: release refused at 52; disc on the rim; wrist bends, hand presses 20 ticks, disc rocks 69 px; grip fails at 72 | PRESS ×1.15 |
| 166–193 | B3 | B 80–108: disc rolls off the rim (86), hits the ground (93), rolls out of frame left; ochre alone, hollow empty | END ×1.3 |
| 194–222 | T1 | mirror (face) into the port ring: fits, drops, strikes | RING ×1.25 |
| 223–251 | T2 | record into the port ring: fits, drops, strikes | RING |
| 252–287 | T3 | mirror onto the teacup: refused; hand goes; mirror teeters on the cup and topples off left | CUP ×1.7 |

## S226 Live Recorded Rendered

**Done as that SCION.** Three stores, three folders: `world/run*.trace.json` (execution: live commands per tick, events, rejections, object states, two hashes per tick; no camera, no pixels), `edit/edl.json` + `framemap.json` (shots, tick ranges, camera stations; no world state), `frames-render/` → `clip.mp4` (pixels only). Run A and run B are two executions of the same world from the same start; the only difference is the live command at tick 8: `nest(black, ochre)` versus `nest(ochre, black)`.

| test | result | label |
|---|---|---|
| state hash (world hash + hand pose) of A and B identical at every tick before the fork (ticks 0–7), different at every tick from 8 on | true; first differing tick 8; no equal hash after | measured |
| world-object hash alone first differs | tick 18 (the grab); between 8 and 18 only the hand differs | measured |
| first rendered frames of A and B | mean absolute difference 0.0 (PNG frames 0 and 86) | measured |
| same two frames decoded from clip.mp4 | MAD 0.089 (H.264 codes them in different GOP positions) | measured — the mp4 pair is not bit-identical; the editor should take the PNGs |
| retained event-world accepts the changed command | stored trace A re-executed to tick 8 reproduces its 8 stored hashes; the other command issued there yields run B hash-for-hash | measured |
| rendered mp4 cannot accept it | clip.mp4 has no command interface and no object state; B's frames 86–193 exist only because the world was re-executed, not because A's frames were edited | structurally verified |
| end states differ | A: ochre `resting` in black.hollow at (477.298, 506.6). B: black `rolling` at x = 233 and leaving, ochre idle, ochre.hollow `resting`; rejection logged: "radius 240.0 is not smaller than the hollow radius 95.5" | measured |
| event order preserved | seq strictly increasing, ticks non-decreasing in all five traces | measured |
| run A is a replay of the put | A releases at the put's release point; for 100 ticks after release its ochre positions equal `cells/put/logs/ticks.json` within 0.0007 px; its final state equals `cells/put/world.json` (black 0, hollow 0, ochre 0.011 px, middle 1.1 px) | measured |
| refusal is a body pressing | bearing 20 ticks (52–71); wrist flexion solved up to 35°; disc rocks x 843–913; slip when hand-spring stretch exceeds 118 px | measured |
| reserved zones, 194 twin frames | paper crescent: 0 bad px in the 34 frames where the ochre is in the hollow; ochre's middle: 19 bad px in total over 194 frames (min zone 27,446 px) | measured — not zero; not located (likely edge antialiasing where the black disc or thumb passes the rim) |

**Failed / not done.** "Replay from world.json" is not a literal re-run of the put's command log: world.json is a rest state, so A starts from a layout I declare (both discs lying on the ground, the larger at the card position) with objects, radii and colours read from world.json, and arrives back at world.json. The fork is at the tick the live command is issued (8), ten ticks before the runtime's grab event (18), not at the grab itself. The edit leaves run A at tick 86 while the disc is still rocking (it rests at tick 146 in the trace). S226's historical inquiry (Nitsche draft/final) is not attempted.

## S086 Personal Metamedium

**Done as that SCION.** `build/nest.py` is one callable, `nest(host, guest)`, that packages cell put's hand rig, hand mattes, runtime and law (imported, not copied or edited) and adds the second sentence of the law (a refused body bears on the rim: `rim_step`). It takes two things described only by measured radii and returns a trace. It was built on the two paper discs and then called, unchanged, on four things it had not seen.

| test | result | label |
|---|---|---|
| instrument files (nest.py, put's law.py, rig.py, runtime.py, hand_rig.json) hashed before the twin, after the twin, after the trials, after the table | identical four times | measured |
| radii from mattes (stage px = source px × 480 / source frame height, one rule for all) | cup 55.3 (mouth 50.0), mirror 124.2, record 72.0, ring 299.7 (opening 223.7) | measured (cup mouth is a declared ellipse read from the frame, not a matte hole) |
| trials on screen | mirror→ring fits; record→ring fits; mirror→cup refused ("radius 124.2 is not smaller than the hollow radius 50.0") | measured |
| duration and size | 29, 29, 36 frames (1.21, 1.21, 1.50 s); largest object 749, 749, 422 px of 960; guest 311, 180, 422 px | measured |
| outcome table for all 30 ordered pairs of the six things | in `proof_results.json` → `outcome_table`, produced by calling the instrument | measured |
| control: same cut-outs composited at hand-set positions, no instrument (`frames-control/`, not in the film) | control puts the mirror "inside" the cup; flagged physically impossible (124.2 ≥ 50.0). For T1/T2 control and instrument agree on membership but the control has no drop, strike or rest | structurally verified |

**Failed / not done.** I chose which three of the possible pairs to show, after seeing the table, so that two fit and one is refused; the outcomes are the instrument's, the selection is mine. I added an optional `r_rim` field (height of the matte above its centre) after the first render because the mirror hovered over the cup; the final twin and trials were all rebuilt with that one file. In T3 the edit starts at the slip: the pressing hand is on screen for about 8 frames only, and the mirror teeters and topples rather than rolling far. The record cut-out is an oblique dark lozenge about 180 px wide that a stranger may not name; the cup is small, grey and soft. The ring is cropped flat top and bottom by its film frame. Objects translate only; nothing rotates as it rolls. No Smalltalk-style live editing by a user is shown: the "personal" part of the metamedium is not enacted, only the reusable instrument.

## B54 Provenance Graph

**Done as that SCION.** `graph.json`: 38 nodes, 60 edges, from archive clip (file sha256, page, interval) → decoded frame (sha) → matte (sha, crop, seed-mask sha, operation signature) → cut-out (sha, measured radii) → instrument (hash of its files) → execution trace (sha, call, outcome) → rendered shot (sha of every frame, station, ticks). Hand cut-outs enter as nodes pointing at cell put's files and the Wallops frame hash.

| test | result | label |
|---|---|---|
| nodes lacking a source hash or a rights status | 0; dangling edges 0 | measured |
| shot T3 redrawn by `build/rebuild.py` from graph records alone (own compositor; file hashes checked; no import of nest.py/build.py) | 36/36 frame hashes equal the rendered frames; MAD 0 | measured |
| the same against frames decoded from clip.mp4 | max MAD 0.80, mean 0.76 levels (< 1) | measured |

**Failed / not done.** Rights are the archive's listing, not independently verified, for every foraged node. The graph's placement records for the rebuild are stored for T3 only. Matte audit (halo on paper and on black) is left to the editor's B29/B31 pass. Segmentation is cv2.grabCut with declared geometric seeds; no SAM model is installed and none was used. The mirror's seed ellipse is tight enough that GrabCut mostly confirms it.

## Silent textless cause test (from frames only)

Perceptually judged from `sheet.jpg` and key frames: second time, the hand sets the big black ring on top of the small ochre one, stays on it while the ring shifts side to side, lets go, and the ring rolls down and away to the left, leaving the small one with its hole empty. Not tested on a stranger. Risks: the wrist bend is modest on screen; the black ring's own hollow swings a lot while carried, which may distract.

## Sound

Continuous (minimum 100 ms RMS 0.034, measured). Foraged: knock from How Man Made Day (clip 764af7c9, 1.07 s) at every strike, quieter repeats when the rocking disc passes bottom, the same knock at half and 0.4 speed for the rim contact and the ground hit; room tone = the quietest 2 s of the same track, tiled. Handmade: low rumble with gain from the body's speed during press and roll. What the tone window actually contains is unknown (not listened to); the 2 s tile may be audible as a loop.
