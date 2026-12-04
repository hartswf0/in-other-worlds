# Cell refuse (21–33 s) — proof, version r1 (repair of clip-r0.mp4)

Maker: one owner carrying B54, S226, S086 (critic and reader run separately). Numbers are in `proof_results.json`, `world/fork_result.json`, `world/trials_result.json`, `world/instrument_hash_twin.json`, `rebuild_result.json`, `graph.json`, `sound.json`. Nobody here can view in real time or listen: every perceptual statement is from still frames (`sheet.jpg`, `frames-check/strip_*.jpg`).

## What is on screen (288 frames, 12.0 s, hard cuts only, no type)

| clip frames | shot | run, ticks | station |
|---|---|---|---|
| 0–35 | A1 | A 0–36: open hand over the two discs lying on the paper; reaches right, pinches the ochre disc, carries it over the black one | W0 ×1.0 |
| 36–67 | A2 | A 36–68: lowers it into the hollow, draws back, lets go at tick 52; drop, strike (61), rocking | A_CLOSE ×1.5 |
| 68–111 | B1 | B 0–44: the same first frame; the hand reaches left, pinches the black disc, carries it over the ochre one | W0 |
| 112–137 | B2 | B 44–70: release refused at 52; disc on the ochre's rim; hand presses (wrist bends), lifts the disc clear and rams it back down (knock at 68) | PRESS ×1.2 |
| 138–191 | B3 | B 70–124: lifts and rams again off-centre (82), grip fails (88), disc leaves the rim (91), hits the ground (100), rolls out of frame left; emptied hand drops, stays, goes; ochre alone, hollow empty | WIDE ×0.9 |
| 192–220 | T1 | mirror (face) into the port ring: fits, drops, strikes (64) | RING ×1.05 |
| 221–249 | T2 | record onto the port ring: refused; lies across it like a lid, is lifted and rammed twice (68, 82), slips off left (88–90) | LID ×0.85 |
| 250–287 | T3 | mirror onto the teacup: refused; pressed, lifted and rammed twice, then shoved down beside the cup (89), still in the hand | CUP ×1.9 |

What changed since r0: the fork is now an actual command issued into a restored world; the press is a lift-and-ram (the whole disc rises up to 81 px off the rim and comes down three times) instead of a held pose; the slip, leave_rim and ground all happen inside shot B3 with pressing before them in the same shot; the record is recut from a larger frame; T3 runs through the departure; instrument hash is checked across processes; sound is in the graph; the 19 pixels are located.

## S226 Live Recorded Rendered

**Done as that SCION.** Three stores: `world/run*.trace.json` (execution: live commands per tick, events, rejections, object states, two hashes per tick, and retained snapshots of the event-world after ticks 7 and 30; no camera, no pixels), `edit/edl.json` + `framemap.json` (shots, tick ranges, stations; no world state), `frames-render/` → `clip.mp4` (pixels only). `nest.run(things, queue, resume=snapshot)` is the event-world: a queue of live commands, and nothing about host or guest exists in it until the command `['nest', host, guest]` is taken from the queue at its tick.

What `build/build.py` does, in separate processes: `twin` executes run A and stores its trace. `fork` reads that stored file back, restores the world after tick 7 from the snapshot inside it (objects with velocities, counters, logs, hand session), checks its hash against the stored tick-7 hash, and issues the changed command `nest(ochre, black)` at tick 8 into that world. The continuation (ticks 8–125) appended to A's stored ticks 0–7 **is** run B (`runB.trace.json`, field `forked_from` with run A's file sha256).

| test | result | label |
|---|---|---|
| restored world hash equals run A's stored hash at tick 7 | True (6e1d455a2e3ed224…) | measured |
| changed command issued into the restored world at tick 8 runs on to a different end | B: refused, black `rolling` at x = -49 (out of frame), ochre idle, ochre.hollow resting; rejection "radius 240.0 is not smaller than the hollow radius 95.5". A: ochre `resting` in black.hollow | measured |
| original command issued into the same restored world reproduces run A hash-for-hash (ticks 8–199) | True | measured |
| control: a from-scratch execution with the changed command equals the fork, hashes and events | True, True | measured |
| the same changed command offered to A's retained world at tick 30 (after the grab) | not taken: the world is already bound; the run continues as A (True) — the command is live only before it has been obeyed | measured |
| state hash of A and B identical at ticks 0–7, different at every tick from 8 | True; first differing tick 8; any equal after: False (B's first 8 ticks are A's stored ticks, so this half is true by construction; the from-scratch control above is the independent check) | measured |
| world-object hash alone first differs | tick 18 (the grab); between 8 and 18 only the hand differs | measured |
| first rendered frames of A and B (PNG frames 0 and 68) | mean absolute difference 0.0 | measured |
| same two frames decoded from clip.mp4 | MAD 0.090 (different GOP positions); the editor should take the PNGs | measured |
| rendered mp4 cannot accept the command | clip.mp4 holds no objects, queue or state; B's frames exist only because the stored world was restored and run on | structurally verified |
| event order preserved | seq strictly increasing, ticks non-decreasing in all five traces | measured |
| run A is a replay of the put | for 100 ticks after release its ochre positions equal `cells/put/logs/ticks.json` within 0.0007 px; final state equals `cells/put/world.json` (black 0, hollow 0, ochre 0.011, middle 1.1 px) | measured |
| refusal is a body pressing | bearing 36 ticks (52–87); wrist flexion solved up to 36°; three rim contacts (53, 68, 82); grip fails when the hand-spring stretch exceeds 118 px | measured |
| reserved zones, 192 twin frames | paper crescent: 0 bad px in 16 frames. Ochre's middle: 19 off-colour px, all in one frame: clip frame 29 (shot A1, tick 29), around x 505–510, y 450–452, 2–3 px inside the zone edge, greys | measured. Cause (structurally inferred, not removed): while the ochre is carried by its rim its hanging middle swings up to the rim under the pinching thumb; the thumb's antialiased tip overlaps the zone edge for one frame |

**Failed / not done.** The fork is at the tick the live command is issued (8), ten ticks before the runtime's grab event (18), not at the grab itself: by the grab the hand has already reached for one disc, so the first frame could not be identical. "Replay from world.json" is not a re-run of the put's command log: world.json is a rest state, so A starts from a layout I declare (both discs lying on the ground) with objects, radii and colours read from world.json, and arrives back at world.json. The edit leaves run A at tick 68 while the disc is still rocking. The world accepts exactly one kind of live command. S226's historical inquiry (Nitsche draft/final) is not attempted.

## S086 Personal Metamedium

**Done as that SCION.** `build/nest.py` is one callable, `nest(host, guest)` (= `run` with that command at tick 8), packaging cell put's hand rig, hand mattes, runtime and law (imported, not copied or edited) plus the second sentence of the law (a refused body bears on the rim: `rim_step`). It takes two things described only by radii measured from mattes and returns a trace.

| test | result | label |
|---|---|---|
| instrument hash (nest.py, put's law.py, rig.py, runtime.py, hand_rig.json) written to `world/instrument_hash_twin.json` by the fork process at the end of the twin (end of stage fork (twin complete), pid 16349); read and compared by the trials process (pid 16356) before any trial; compared again by the frames process | unchanged: True, True (nest.py 803f6201debcab68…); the trials stage aborts if it differs | measured |
| radii from mattes (stage px = source px × 480 / source frame height, one rule) | cup 55.3 (mouth 50.0), mirror 124.2, record 250.3, ring 299.7 (opening 223.7) | measured (cup mouth is a declared ellipse read from the frame, not a matte hole) |
| trials on screen | mirror→ring fits; record→ring refused ("radius 250.3 is not smaller than the hollow radius 223.7"); mirror→cup refused ("124.2 … 50.0") | measured |
| duration and size | 29, 29, 38 frames (1.21, 1.21, 1.58 s); ring 629 px, record 426 px wide (ring 509), mirror 472 px of 960 | measured |
| outcome table for all 30 ordered pairs of the six things | `world/trials_result.json` → `outcome_table`, produced by calling the instrument (7 fit, 23 refused) | measured |
| control: same cut-outs composited at hand-set positions, no instrument (`frames-control/`, not in the film) | control puts the record "inside" the ring and the mirror "inside" the cup; both physically impossible by the measured radii. For T1 control and instrument agree on membership but the control has no drop, strike or rest | structurally verified |

**Failed / not done.** The instrument was not frozen before every held-out look. In r0 I added `r_rim` after one held-out render. In this repair I edited nest.py three more times after looking at held-out strips: contact now uses the guest's measured half-height (`r_ground`) so a flat thing lies on a rim instead of hovering; the hand grips at the matte edge (`r_grip`) instead of at the enclosing circle; and a placement bug that followed from that (the mirror was set 2 px off the ring's wall and wrongly refused) was fixed. For the paper discs all three are identities (r0 twin traces reproduced hash-for-hash before the press was redesigned). After the last edit the twin, fork, trials and frames were rebuilt in order with the cross-process hash check passing, so the committed film is one file end to end; but "used unmodified on things it was not built with" is true only of the final build, not of the development history. The record's refusal was not planned: recut from a larger frame its measured radius came out above the ring's opening and I kept what the instrument said; I still chose which three pairs to show. T3 does not end with the mirror free: the hand's grip never fails there (stretch stays under 118 px), so the mirror is shoved off the cup and ends beside it in the hand. T2 ends as the record slides off; its landing (tick 105) is not in the shot. The cup is a small soft grey shape (54 px wide at source, 210 px on screen) seen clear only during the lifts; a stranger may say "cup" from the handle or may not. The record is an oblique dark ellipse with a highlight and a spindle; its right edge is cut where the tone-arm housing covered it. The ring is cropped flat top and bottom by its film frame. T1 puts a photographed face inside a ring's opening: this is a held-out object, not the mark, but it sits near the "picture in the middle" warning and the editor may prefer T2/T3. Objects translate only; nothing rotates as it rolls. No live editing by a user is shown: only the reusable instrument.

## B54 Provenance Graph

**Done as that SCION.** `graph.json`: 45 nodes, 82 edges: archive clip (file sha256, page, interval) → decoded frame → matte (sha, crop, seed-mask sha, operation signature) → cut-out (sha, measured radii) → instrument (hash of its files) → execution trace (sha, call, outcome; run B carries `forked_from` and an edge from trace A) → rendered shot (sha of every frame, station, ticks) → clip.mp4. New in r1: sound clip 764af7c9 (file sha256, interval, rights), its decoded track, the knock and tone excerpts (sample hashes, intervals, operation signatures), the handmade rumble, the mix (wav sha256, cue list) and clip.mp4.

| test | result | label |
|---|---|---|
| nodes lacking a source hash or a rights status | 0; dangling edges 0 | measured |
| shot T3 redrawn by `build/rebuild.py` from graph records alone (own compositor; file hashes checked; no import of nest.py/build.py) | 38/38 frame hashes equal: True; MAD 0 | measured |
| the same against frames decoded from clip.mp4 | max MAD 0.83, mean 0.79 levels (< 1) | measured |

**Failed / not done.** Rights are the archive's listing, not independently verified, for every foraged node. Placement records for the rebuild are stored for T3 only. The mix node is hashed but the wav itself is git-ignored (rebuilt by finish.py); the sound is not rebuilt from the graph. Segmentation is cv2.grabCut with declared geometric seeds; no SAM model is installed and none was used. The mirror's and record's seed ellipses are tight enough that GrabCut mostly confirms them. Matte halo audit is left to the editor.

## Silent textless cause test (from frames only)

Perceptually judged by me from `frames-check/strip_B2_B3.jpg` (every second frame, no sound, no text): the second time the hand sets the big black ring on top of the small ochre one; a gap opens between them and closes, twice (the ring is lifted and brought down); then the ring tips off to the left with the hand still on it, drops beside the ochre one and rolls out; the hand hangs open where the ring was and withdraws; the small one stays with its hole empty. Not tested on a stranger. Risks: the black ring's own hanging hollow slops about inside it during the ramming (it is the law, undamped, and still competes for the eye); in B2 the forearm leaves the top of the frame during the lifts; the wrist bend itself is still small on screen — what reads is the lift and the knock, not the flexion.

## Sound

Continuous (minimum 100 ms RMS 0.034, measured). Foraged: knock from clip 764af7c9 (1.07 s) at every strike and every ram onto a rim, quieter repeats when a rocking disc passes bottom, the same knock at half and 0.4 speed for first rim contact and ground hit; room tone = the quietest 2 s of the same track, tiled. Handmade: low rumble with gain from the body's speed during press and roll. 18 cues, each at the frame of a logged event (`sound.json`). What the tone window contains is unknown (not listened to); the 2 s tile may be audible as a loop.
