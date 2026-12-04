# Cell turn (33-45 s) — proof

Maker of cell turn. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here has seen the clip in real time or with sound. Numbers below are copied by `build/write_proof.py` from `proof_results.json`, which `build/tests.py` writes. Rebuild: `build/build.sh`.

## What is in the clip

12.0 s, 960x960, 24 fps, 288 frames, H.264 + AAC (2754873 bytes) — measured (ffprobe).

- 0-2.5 s: clip 77a0080e full frame, square crop, 60 distinct source frames, its own sound in sync.
- Hard cut. Paper, WIDE (card scale): a cut-out forearm and fist on a black crank beside the black disc; a ground line with notches; half reels along the bottom on a nearer plane.
- Paper ticks 8-68: the arm cranks at the footage's own speed; the black disc turns and rolls; the ochre disc is carried back up the wall (to 57 degrees), trails, and when the crank stops dead at tick 68 swings forward past the bottom (to 48 degrees), returns and settles. Its paper middle hangs inside it by the same law and lags it.
- Tick 118: live command, crank at 2.5x. The ochre disc goes once round the hollow (-1.001 turns, final) — backwards, at the start of the hard crank, in WIDE with the arm in frame.
- Tick 138: the one cut, to CLOSE (1.7x, rendered at full resolution, camera locked to the disc). Tick 146: the crank stops dead; overshoot, return, settle. Ends 0.51 px from rest, moving 0.107 px/tick.
- Sound: the clip's crank track, never retimed, cut to the same source frames the hand shows; the clip's later sound low as room tone in the stops; synthesized rolling rattle, notch ticks and swing scrape (HANDMADE). Quietest 100 ms window -41.0 dBFS: no digital silence — measured.

## S179 Composable Scene State

**What was done that is this SCION.** The scene is authored as five layers in `scene_layers/` (weakest to strongest): `0_base` (prim paths, types, radii, colours, planes, rest transforms, a default camera), `1_hand` (time samples from the footage: cut-out, hub, grip per tick), `2_physics` (time samples of Black, Hollow, Ochre, Middle from the gentle execution, all ticks), `3_variant` (variant set `crank2` = {gentle, hard}, selection hard: opinions only after the command tick), `4_camera` (WIDE and CLOSE sampled on every tick). Typed records: prim path, layer opinion, time sample, reference (asset path), variant, transform. `build/compose.py` resolves them by one written rule — for each (prim, attribute, tick) the strongest layer with an opinion at that tick wins — and writes the flattened `scene.json`, which is the only thing the renderers read.

**Round trip through a second consumer.** `build/consumer_pil.py` (PIL) was written separately from `build/render.py` (cv2) and reads only `scene.json`.
- Screen transforms of every prim at 23 sampled ticks, 299 comparisons: max difference 0.0 px (limit 0.5) — structurally verified. Both consumers implement the same stated projection formula, so this checks that neither misreads the file; it cannot catch an error in the formula itself (correlated blind spot, stated).
- Disc centres measured in the two renders (bounding-box centre of black and of ochre pixels): max difference 1.0 px (limit 0.5) — measured. **FAIL** on the measured part: the two rasterisers (cv2 antialiased circle at 2x, PIL ellipse at 2x) put disc edges up to a pixel apart although they are given identical transforms. The transform agreement passes; the pixel agreement to 0.5 px does not.
- Relations the second consumer does not and cannot interpret: the law (damped one-sided pendulum, build/law.py): time samples are its results, a consumer cannot re-derive or extend them; rolling without slipping (x = R * theta) and the gear between crank turns and disc angle; the crank phase measured from the footage; the event log and live command (world/*.trace.json); the camera follow rule (cam += 0.25*(target-cam), leash 60 px, figure framed 180 px right of card position); only its samples are here; the reserved-zone rule (nothing may be drawn in Hollow minus Ochre, or in Middle): flagged reserved=true, not enforced by a consumer; sound. Scene description is not the behavioural engine: delete `world.py` and `law.py` and both consumers still draw every tick, but neither can produce tick 229 or the other variant.

**Conflict test.** `/World/Black/Hollow/Ochre` translate at tick 170 has three opinions: base (rest), physics [1712.733, 468.967], variant(hard) [2181.648, 469.972]. Declared order → winner `variant`, value [2181.648, 469.972] = the hard trace. Control with variant and physics swapped → winner `physics`, value [1712.733, 468.967] = the gentle trace. At tick 100 the variant has no opinion and `physics` wins. **PASS** — measured.

**Not done.** No OpenUSD library: this is a local proof of layer/variant/time-sample semantics in JSON, not USD interchange. My rule resolves per tick; USD resolves a layer's time samples as a whole. The 100x stress (many agents authoring layers) was not attempted. One maker wrote both consumers.

## B44 Multiplane Parallax

**What was done.** Declared planes in `scene.json`: ground 1.0, black 1.0, ochre 1.0, hand 1.02, foreground reels 1.6; projection `screen = C + zoom*((w - A) - ratio*(cam - A))`. The WIDE camera follows the roll (cam += 0.25*(target - cam), 60 px leash); one cut to CLOSE. No fog, no focus curve, no blur: the card is flat paper and a blur would be a filter faking a look, so those primitives of B44 are not run. Depth audio is not run either.

**Parallax.** Each plane rendered alone (render pass), displacement between two ticks measured by column-profile correlation (ground, foreground, hand) or bounding box (black), against camera displacement times ratio (plus the prim's own world motion): max error per plane ground 0.72 px, fg 0.46 px, black 0.36 px, hand 0.24 px; overall 0.72 px (limit 1.0). **PASS** — measured. Ochre has no separate measurement: it shares ratio 1.0 with black by declaration (a different ratio would open and close the reserved crescent by camera travel, not by the law); its position is checked by the S226 reprojection instead.

**Occlusion.** Ochre pixels outside the hollow over all 228 paper frames: 0 (ochre never covers black). Hand over black: in the film they never overlap (the hollow sweeps the whole disc as it turns, so a hand on the disc would enter the reserved crescent), so the order is shown on a control frame with the hand forced onto the disc: 109 interior hand pixels over black, 0 show black. **PASS** — measured. This is weaker than the bar's "constant in the film": there is nothing in the film for it to be constant over.

**Weak.** Only two really different depths (1.0 and 1.6); the hand's 1.02 is a slide of a few pixels. No far plane (it would show through the hollow). The foreground reels are one still cut-out repeated. B44's own proof scene (a figure revealed behind a sign) is not made. No independent spatial critic ran inside this cell.

## S226 Live Recorded Rendered (second role)

**What was done.** Three things kept apart: the execution (`build/world.py`: events, ticks, a retained world), the recording (`world/run_hard.trace.json`, `world/run_gentle.trace.json`, a state hash per tick), and the film (`clip.mp4`). Camera edits are a separate list (`scene.json` → `edits.film`, `edits.alt`) over the same log.
- Gentle and hard runs: state hashes identical through tick 118, first different at 119 (command tick 118). Resuming from `world/retained_world_tick118.json` with the hard command reproduces the full hard run: True; with the gentle command, the gentle run: True — measured. The mp4 cannot take the command; only the retained world can.
- One execution, two camera edits: at 6 ticks the frame was rendered from WIDE and from CLOSE, the ochre disc's pixel centroid found in each and unprojected through that camera: max disagreement 0.568 world px (limit 1.0). **PASS** — measured.

**Not done.** The alternate edit is rendered only at those test ticks, not as a second film. Nitsche's draft/final collation is not attempted. "Live" here means a command applied to a retained state by a script, not a performer at a keyboard.

## Invariant and reserved zones

- |c_ochre - c_hollow| against L = 54.4 px on 228 ticks: within 1.5 px on 223; **equality FAILS on ticks [69, 70, 71, 147, 148]** (minimum 33.64 px): after each dead stop the inner disc leaves the wall for two or three ticks and falls back onto it. The one-sided form (never farther than L; cell put's amendment) holds on every tick: max 54.401 px; middle in ochre max 39.701 of 39.7 px. **Equality FAIL; one-sided PASS** — structurally verified from the event log (the frames are tied to the log by the S226 reprojection, not re-measured per frame).
- The crescent never closes: ochre is always strictly smaller than the hollow; touching at most at one point — structurally verified.
- Reserved zones on the 228 rendered frames, 6 levels, 2 px edge: crescent 0 bad px, middle 0. With the figure not drawn (every 6th tick, 0 px edge), what lies under the zones: 0 and 0 non-paper px, so the hollow's paper hides nothing. **PASS** — measured.
- Same audit on frames decoded from clip.mp4: 2 px edge **FAILS** (crescent 42701, middle 14515 px over 228 frames); 6 px edge still not zero (crescent 573, middle 354; worst frame [155, 47]). This is H.264 ringing and 4:2:0 chroma at moving disc edges, as cell put found; nothing is drawn there, but the bar as written is not met on the encoded clip — measured.

## Silent textless frame run

`sources/turn/chk/run_gentle.jpg`, `run_hard.jpg` and `sheet.jpg`, looked at by the maker only: **no stranger was asked, so the bar's reader test is not run in this cell** (unknown). Perceptually judged from frames, by the maker: a fist on a crank turns beside the big black ring; the ring's thick side goes round; the ochre ring inside is thrown back, swings and comes to the bottom. On the faster cranking the ochre ring is seen at the top of the hollow and comes down the other side. Doubts I hold: that the big ring is *rolling along the ground* is carried only by small notches and half reels sliding past, because the camera travels with it; the link between crank and ring is by timing alone (the crank does not touch the ring); and the once-round takes about 16 frames in WIDE with the ochre disc at 270 px (28% of the frame, under the one-third rule).

## What failed or was not done

1. Over the top after the stop, as the plan describes, could not be had under the shared law: with world-frame damping of 3/s the rolling disc drags the inner one to a trailing angle whose tangential speed at a dead stop stays under what a loop needs (limit about 500 px/s against about 585 needed; scan of gear 0.11-0.20, rate 2-3, ramp 12-36 ticks, stop tick 150-170 gave no forward loop). The loop comes at the hard start instead (amendment 3).
2. Invariant as equality: 5 ticks fail (above).
2b. S179 round trip: transforms agree exactly, but disc centres measured in the two renders differ by up to 1.0 px (limit 0.5).
3. Reserved-zone audit on decoded frames fails at 2 px and is not zero at 6 px.
4. The arm cut-out is rough: 320x240 source enlarged 3.4x, GrabCut loses the dim underside on about ten frames so the forearm changes length from pose to pose; it carries a declared tone curve (gamma 2.6). Only 35 distinct cut-outs are used, looping two crank turns (36 source frames).
5. Crank phase is read from three peaks of the grip bearing, linear in between; the black crank and pivot are handmade because the real crank is dark on dark.
6. Hard pass sound: crank density doubled by overlay, not matched to 2.5x; nobody has listened to any of it. What the clip's track contains besides the crank (speech, music) is unknown.
7. The last 1.5 s in CLOSE is nearly still (settled). 220 of 228 paper frames are distinct.
8. WIDE is framed 180 px right of card position; ochre co-planar with black; hard pass on ones (amendments 1, 5, 6).
9. SAM 2 not run (no model installed): GrabCut/cv2 only.
