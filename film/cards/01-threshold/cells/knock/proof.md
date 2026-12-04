# Cell KNOCK — proof

Numbers are from `proof.json` (written by `build/03_proof.py`; 24 tests, all pass) and `trace.json`.
Labels: measured / structurally verified / perceptually judged (from frames) / unknown.

## B2 Reiniger — articulated shadow theatre
**What was done that is this SCION:** a hinged cut-out with pinned joints (neck, shoulder, elbow), joint-angle limits
(torso ±8°, neck ±28°, shoulder −25..185°, elbow −155..5°), replacement profiles (fist / flat hand), a contact plane (the
disc rim, found by collision) and an exposure sheet of 144 exposures at 12 poses/s (`trace.json: exposure_sheet`).

| test | result | label |
|---|---|---|
| joint gap, every exposure | 0.0 px max | measured (from the rig matrices) |
| no limb detaches: union matte is one connected component | 1 in all 144 exposures | measured |
| support point fixed | (30.0, 960.0) in all exposures | measured |
| limits respected | 0 violations | measured |
| fist vs flat hand distinguishable | fist: elongation 1.36, solidity 0.83; flat: elongation 2.65, solidity 0.78 | measured |
| longest run of consecutive distinct poses | 25 (exposures 8–33: head lifts, arm drops back, rises, winds up, strikes) | measured |
| action reads with colour removed | `silhouette_strip.jpg`: the raised block of the fist under the disc, then the long arm with thumb and fingers apart, then the hat tipped to the rim read as three different attitudes. | perceptually judged |

**Failed or weak:** in pure silhouette the fist at contact fuses with the black disc, because touching is the point; the
fist is told from the disc only by its outline below the rim. The folded arm in knock 1 reads as a block more than as an
arm. The fist piece is a stub (the source arm is foreshortened). The upper arm is a polygon cut, not a GrabCut.

## S237 Virtual World Boundary Atlas
**What was done:** the stage runtime is the world (`threshold-stage/knock-1`). Typed records
{world/version, boundary hypothesis, action, collision point, camera, recorded outcome} in `trace.json: atlas`.

| encounter | action | collision point | camera | outcome |
|---|---|---|---|---|
| ENC-1 | fist at rim 118°, driven 82 px | (354,628) | wide | enforced, stopped |
| ENC-2 | fist at rim 97°, driven 87 px | (390,634) | close | enforced, stopped |
| ENC-3 | flat hand at rim 64°, driven 57 px | (453,629) | wide | enforced, stopped |
| ENC-4 | head leaned to the edge (neck clamped at 15°, torso at 0.9°) | (199,499) | wide | enforced, stopped |
| ENC-5 | flat hand swept across the ring line, 13 steps, off-screen (`probe_sheet.jpg`) | none | wide, test render | depicted: not refused |

| test | result | label |
|---|---|---|
| fist/forearm matte ∩ disc mask, all 144 exposures, stage raster and camera raster | 0 px | measured |
| whole body matte ∩ disc mask | 0 px | measured |
| decoded mp4, brightest pixel inside the disc (eroded 4 px), 288 frames | luma 28 | measured |
| failed traversals preserved | 4 of 4 enforced encounters carry the blocked step and its would-be overlap | structurally verified |
| depicted boundary: px on both sides of the ring line | all 13 steps; e.g. step 6: 39183 outside, 425 on the line, 2904 inside | measured |
| fixed control: same world with the disc not enforced | the same knock returns `passed`, 7749 px of the forearm inside the disc | measured |

**Open question the SCION keeps open** (geometry, mechanics, camera or animation labour?): here the limit is mechanics
(a collider on a mask). The ring's "limit" is drawing only. **Not done:** no native game, no comparison with filmed analysis,
no independent oracle; the judge is the builder's own script.

## S224 Mechanic Contract Forge
**What was done:** `knock(actor, boundary, point)` and `enter(actor, region)` are methods of `World` with actor,
precondition, argument, state delta and failure result in their docstrings and in every call record; they were executed
for the film and again in a test run (`test_run.txt`).

| test | result | label |
|---|---|---|
| `enter(man, disc)` | `refused` | measured |
| world-state hash before/after the refusal | identical (70b1fbb6…) | measured |
| knock changes actor state, not the disc | state hash changes; disc mask sha256 unchanged (e6dfead7…) | measured |
| negative path of knock (rim point at 0°) | `out_of_reach`, no state change | measured |
| positive paths on forks | `enter(man, ring)` → `entered`; unenforced-disc control → `passed`, `entered` | measured |
| film run | 3 × `stopped_at_edge`, then `refused` | structurally verified |
| disc mask, first vs last rendered frame | bit-identical (164258 px; 0 differing RGB pixels in the disc) | measured |
| disc mask, first vs last decoded frame | IoU 0.99996 | measured |

**Not done:** "which agents may invoke, inspect or modify the method" is answered only trivially (one actor; region
check). No alternate implementations beyond the unenforced control. `enter` is a guard: the bodily attempt is the knocks
and the lean, which the collider stops.

## Sound and format
h264 960×960 24 fps, 288 frames, AAC, 12.000 s, 448,708 bytes (measured). Two hard cuts at frames 94 and 134 (measured).
Decoded audio: bed −49.6 dBFS; knock 1 −22.6, knock 2 −18.4, slap −23.6 dBFS in the 80 ms after contact; listening hold
−49.4 dBFS (measured). How it sounds: unknown.
