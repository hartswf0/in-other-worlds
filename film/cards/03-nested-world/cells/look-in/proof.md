# Cell look-in — proof

Clip: `clip.mp4`, 960x960, 24 fps, 240 frames (10.0 s), H.264 + AAC, 2.35 MB (measured, `logs/ffprobe.json`).
Rebuild: `sh build/run_all.sh`. Numbers below are from `logs/proof_results.json` unless another file is named.
Nobody viewed this in real time or listened to it. Picture judgements are from frames and contact sheets; sound claims are measurements.

Shots (film frames): A 0–17 source port full frame; B 18–137 the move through three ring planes to the mirror; C 138–229 the box camera in the disc behind the glass, the hand caps the lens; D 230–239 the rest figure after the hard cut.

## B5 — Yuri Norstein, multiplane (run in part; departure declared)

What was done that is this SCION
- Glass planes with z distances (`build/config.py`, `PL`): R1 z 10, R2 z 12, R3 z 14 (port rings), M z 24 (paper sheet with the mirror hole and rim), F z 24.6 (the reflection, behind the glass), FC z 36.9 (the box camera, far in the reflection). Pinhole camera, f = 960 px, principal point at the centre of the card's middle (477.3, 546.3).
- Cut-out silhouettes: each ring is an annulus cut from Singing Wheels frame 270; the mirror rim is an annulus from Going Steady? frame 60.
- Occlusion and reveal: at the start the mirror lies behind R3's bottom band. The camera dollies in (accelerates, cruises, brakes on the mirror); R3's band sweeps down off the mirror.
- Focus schedule as a record, not an effect: `logs/plane_log.json` names per frame the plane nearest paper scale (1 source px to 1 screen px): R3 for 20 frames, the mirror sheet for 55, the face for 46, the box camera for 91. No blur is applied anywhere.
- Depth audio (`build/sound.py`, `logs/sound.json`): truck stem gain = rings still in frame / 3 (rings leave at film frames 52, 61, 73); room stem rises with the glass radius once the mirror clears the ring; the camera-room stem cuts in with shot C.

Tests and results
- Scale invariant: on 64 plane/frame samples the scale measured from the rendered ownership map equals f/(z − cz), recomputed in the test, with worst error 0.358 % (bar 1 %). **Measured: pass.**
- Occlusion: over 16.3 M covered pixels on 53 sampled frames, the plane on top is always the nearest covering plane; 0 violations. **Measured: pass.**
- Reveal: the face is first partly seen at film frame 31, wholly seen at 66 (measured). It is on screen for 107 distinct source frames; the glass is at least a third of the frame wide for 46 frames. **Perceptually judged from frames: the face does come out from behind a ring, but small** — about 60–90 px across while the ring is still in frame. It reads as a reveal on the contact sheet; whether a viewer finds it at speed is **unknown**.

Not done / departures
- No diffusion, fog fields, glow or soft focus: the card's flat paper forbids them and a blur would be a filter. Declared departure, as in plan.json `not_enacted`.
- No independent critic inside this cell (critic and reader run separately).
- The proof scene of the SCION's own text (figure, light, fog, nearer hand) was not attempted.

## S117 — Transclusion State Graph (run as a local proof)

What was done
- `build/span_index.json`: 3 documents (archive mp4 by sha256), 7 spans (doc, in/out frame, crop, permission), 7 transclusion edges (host aperture or plane ← span, film-frame range). The renderer reads pixels only from the archive files at build time (`Renderer.resolve`); it verifies the hash first. No span is stored as a picture file. `layers/` holds exports for the editor and is not read by the build.

Tests and results
- In-point change (S_face 40 → 49, rebuilt on 7 frames): frames in shot B change only inside the mirror glass (4,560 / 133,092 / 254,092 px changed, 0 outside the aperture); frames in shots A, C, D change by 0 px. **Measured: pass.**
- Revocation (S_face permission → revoked): the build logs a refusal per frame, draws nothing in the glass (0 non-paper px in the aperture on frames 100 and 130), keeps the rim, and shot C is unchanged. **Measured: pass.** Frames in `sources/look-in/tests/`.
- Resolvability: every edge's document hash matches and its first and last address resolve (7 of 7). **Structurally verified.**

Not done
- Version history of an index (branching editions, anchor repair) is not built; one index, edited in memory by the test.
- Permission is a field honoured by this renderer only. The underlying rights are as listed by the archive and not independently verified.
- The SCION's historical inquiry (Transquoter) was not attempted.

## S122 — Cinema of Its Own Apparatus (run as a local proof)

What was done
- The apparatus is the picture: lens port, hand mirror, box camera, lens cap.
- `shot_record.json`: per shot — depicted apparatus, source interval (span, hash, source frames, seconds in the clip and in the film), edits, render hashes. Production apparatus (renderer, virtual camera, encoder, versions) is a separate block. Archive camera operators: unknown, recorded as unknown.
- One cut shows its construction: once the rings have left, the mirror stands alone as a cut-out on bare paper for 61 frames (bar 12) before the move goes through it; in shot C the rim passes the frame edge (last seen at frame 147) and the box-camera picture is left as a plain cut disc on paper. The ring cut-outs also show their collage seams.

Test and result
- Trace of the capped-lens shot: film frame 215 was rebuilt in the test from the record alone (source frame 308, anisotropic scale, disc crop) and compared with the rendered frame: mean absolute difference 0.0 inside the disc, 0 non-paper pixels outside it. **Measured: pass.**

Not done
- "Judge full playback": not possible here. No documented print was inspected.

## The cut and the reserved middle

- Cap against the card's middle on the last frame before the cut: cap centroid (477.4, 547.9) against (477.3, 546.3); equivalent radius 98.4 against 95.5 (the bright mask includes bezel highlights); overlap IoU 0.90. **Measured.** The cap is seen slightly obliquely, so it is not a perfect circle, and it is grey-white (about 209) where the paper is (251, 243, 234): the cut is a match of place and size, with a visible step in tone.
- The footage is scaled x 3.609, y 3.639 so the measured cap fits the middle (0.8 % anamorphic; recorded in the shot record).
- Reserved zones after the cut, 10 frames, 6 levels, 2 px edge: rendered PNGs 0 bad px in the middle and 0 in the crescent. **Measured: pass.** Decoded mp4: 261 px (middle) and 371 px (crescent) over the 10 frames, all codec ringing at disc edges. **Measured: the bar as written is not met on the mp4**; same finding and same proposed 6 px band as cell put's amendment.

## Silent textless cause test

Frame run: `sheet.jpg` (every 6th frame, no type, no sound). **Perceptually judged from frames by the maker only**: truck wheel through a round port; nested rings on paper opening outward; a small face in a round mirror comes up from behind the lowest ring and grows to fill the frame; a wooden box with a dark lens; a hand comes in from the right with a pale disc and presses it on the lens; the lens is a white disc; the card figure with its white middle. No stranger has been asked: **unknown** until the blind reader runs.

## What failed or is weak

1. The reveal happens small (see B5).
2. Shot C is a disc of footage 744 px across; the lens is 191 px (20 % of the frame), the hand about 40 %. The box is not shown whole, so "camera" rests on the lens and wood grain.
3. Sound: all three stems are foraged clip tracks, continuous (quietest 250 ms window −38.5 dB). Whether the truck and camera-room tracks carry narration or music is **unknown**; only the room stem was restricted to measured low-level stretches. No distinct "cap going on" sound was isolated.
4. The rings are completed by mirror-repeating one sector each, because the source frame crops them; R1 and R2 are thin.
5. No GrabCut was used: all apertures are round and cut analytically. The mirror is slightly elliptical and cut as a circle.
6. The pendulum law is not run in this cell: nothing hangs or swings here; the motion is a camera move plus real footage. No hand is authored; the only hand is the archive hand.
7. A paper gap opens between the passing rim and the box-camera disc for about 8 frames at the start of shot C.
