# Cell turn — proof (r1, repair)

Numbers are in `proof_results.json` (written by `build/tests.py`). Labels: **measured** (computed from pixels or samples), **structurally verified** (follows from code or data), **perceptually judged (from frames)**, **unknown**. Nobody here has seen the clip run at speed or listened to it. r0 is kept as `clip-r0.mp4`.

## What changed since r0

| critic's failure | what was done | result |
|---|---|---|
| inner disc left the wall after each one-tick dead stop | every start and stop is now a ramp (run-up 4 ticks gentle, 14 hard; brake 6 ticks). `law.py` untouched (byte-identical to cell put's) | **measured** on all 228 decoded paper frames: max abs(d − L) = 0.71 px (limit 1.5), mean 0.03; in the log 0.67 px for both variants |
| crank connected to nothing | pulley at the crank's axis, a chain with travelling links to the black disc's rim, a rigid 85 px crank bar. Pulley radius = chain ratio × disc radius, so the drawn chain neither slips nor stretches | **structurally verified**; **perceptually judged (from frames)**: reads as hand, crank, chain, wheel |
| arm not legible, changing length, cut by a straight line | footage keeps the FIST only (96 px about the fist centre, shadow pixels removed). The forearm is one handmade sleeve shape filled with the woman's blouse from the same clip, aimed at a shoulder off frame; it runs off the left edge on every WIDE frame and covers the frame-edge cut | **perceptually judged (from frames)**: stable arm in a sleeve. The fist itself is still a pale, ragged 100 px shape; fingers are not readable |
| reserved audit failed on the delivered clip | crf 12; audit run on decoded frames | **measured**: 0 of 228 frames have a pixel over 24 levels from paper in the zone at a 3 px edge (worst 12 levels, tick 158). Stated edge: 3 px on the mp4, 1 px on the renders (worst 4 levels; the innermost paper differs from paper by 3) |
| S179 disc centres differed by 1.0 px | consumer 2 now places from plane depth by a pinhole argument and never reads the stored ratio; 4x supersampling, half-pixel convention fixed | **measured**: circle centres agree to 0.26 px. Centroids of chain/pulley and of fist/sleeve differ by up to 4.1 px (median 2.2): **not within 0.5 px**, see S179 |
| hand over black not shown | the fist and cuff pass in front of the pulley, bar and chain on every turn | **measured**: 75 of 75 sampled WIDE ticks. The hand never overlaps the black DISC: see B44 and amendment |
| periodic 130–186 Hz glide looped three times | `build/voicing.py` measures it: pitched bursts at 1.3–2.4 s and 4.6 s, f0 gliding 187→151 Hz, periodicity up to 0.82. That is what a voice looks like; **unknown** whether it is. Paper-section loops now use only 0.234–1.034 s (max periodicity 0.56) and 3.38–3.78 s (0.32) | **measured**. The opening source shot still carries its own sync track including the bursts |
| once-round backwards, small, at the start | the hard start is now a 14-tick run-up (the disc swings back 138°, not over). The round happens forward after the brake, in CLOSE (cut at tick 150, brake at 152), with the ochre disc 460 px wide, 48 % of the frame | **measured** (winding −2.41 rad min before the stop, 6.99 max after, 6.25 at the end) |
| ground read as a ruler | notches replaced by 42 seeded torn-paper scraps at irregular spacing | **perceptually judged (from frames)** |
| ending | the chain ratio is derived so the hard run turns the black disc exactly twice: the last frame is the card's arrangement | **measured**: theta_end/2π = 2.0000 |
| rights | archive.org search attempted | still **unverified**; see ledger |
| stranger test | not run by me | see end |

## S179 Composable Scene State

**What was done that is this SCION.** Five authored layers in `scene_layers/` (base geometry; hand time samples from the footage; physics time samples from the gentle execution; variant set `crank2` {gentle, hard}; camera), prim paths under `/World` and `/Camera`, strength order base < hand < physics < variant < camera, the rule in `compose.py`'s docstring (strongest layer holding an opinion at that tick wins; a sample beats a default within a layer). `compose.py` resolves every prim attribute per tick, flattens the one inheritance (`/World/Crank` follows `/World/Black`), and writes `scene.json`. Two consumers render it: `render.py` (cv2) and `consumer_pil.py` (PIL).

**Tests and results.**
- Transforms of all drawn prims, 16 ticks, 304 values: max difference 0.0006 px (limit 0.5). **measured**. The two consumers use different derivations (stored ratio vs. similar triangles from depth) but the same projective model, so this shows the file is sufficient and unambiguous, not that two independent physical models agree.
- Rasterised circle centres (ochre and hollow, least-squares circles fitted to pixels of each render, radii free): max 0.26 px over 32 comparisons. **measured**.
- Rasterised centroids of black parts above the ground and of fist+sleeve: up to 4.1 px, median 2.2. **measured; fails 0.5 px.** Cause not isolated: candidates are PIL's line caps and widths on the chain, and area-weighted centroids of a long sleeve that leaves the frame. The prims' transforms agree; their rasters do not agree to half a pixel.
- Conflict test: `/World/Black/Hollow/Ochre.translate` at tick 140 has opinions in base (default), physics (gentle sample) and variant (hard sample). Declared order: variant wins, value [2467.765, 363.248]. With physics and variant swapped: physics wins, [1863.051, 483.884]. At tick 100 the variant holds no sample and physics wins under either order. **measured**, logged in `proof_results.json`.
- Not in the file, and stated in `scene.json.relations_not_in_this_file`: the law, rolling and the chain ratio, the rigid crank and sleeve aim, the crank phase, the event log, the camera follow rule, the reserved rule, sound. Consumer 2 cannot extend the scene by one tick. Scene description is not the behavioural engine. **structurally verified**.

**Not done.** No OpenUSD library; the composition rule is local and simpler than USD's (no references, no sublayer offsets). The variant set has two variants and one is selected at compose time; the gentle composition is written to `world/scene_gentle.json` but not rendered into the film.

## B44 Multiplane Parallax

**What was done.** Planes with declared depths; parallax ratio = 1/depth: ground 1.0, black (disc, chain, pulley, bar) 1.0, ochre 1.0, hand (fist, sleeve) 0.995, foreground reels 0.625. The WIDE camera follows the roll (lagging by up to 60 px), 3016 px of travel; one hard cut to CLOSE. No fog, haze, blur, shadow or scale-by-depth: the card has none, so depth is carried by parallax and occlusion only.

**Tests and results.**
- Camera slid 50 px at one tick, each plane rendered alone, shift found by profile correlation: ground 50.00, black 50.00, ochre 50.00, hand 50.17 (expected 50.25), foreground 80.00 (expected 80.00). All within 1 px. **measured**.
- Black and ochre are co-planar by decision: any other ratio would open or close the reserved crescent by camera travel instead of by the law.
- Hand over black: on 75 of 75 sampled WIDE ticks the hand plane overlaps black-plane pixels (pulley, bar, chain), up to 1348 px per frame; of 26269 overlap pixels, 10 show black in the film (antialiased edges). **measured**.
- Ochre over the black plane: 0 non-ochre pixels inside the ochre ring on 38 sampled ticks. **measured**.

**What failed or was not done.** The bar says "hand over black over ochre". The hand never overlaps the black disc itself: the hollow rotates through every sector of the disc during the roll, so a hand on the disc would enter the reserved zone (minimum distance of any hand pixel from the black centre: 259.9 px against a radius of 240, **measured**). The occlusion shown is hand over the black machine parts. Amendment filed. The hand plane's 0.5 % extra travel is too small to see (about 15 px over the roll); visible parallax is carried by the foreground reels only. Two distinct depths that read is thin for a multiplane.

## S226 Live Recorded Rendered

**What was done.** One execution (`world.py`): an event log (hold, crank, stop, live_command, stop), per-tick state records and hashes. The world at tick 118 is retained (`world/retained_world_tick118.json`). The hard variant is a live command applied to that retained world. WIDE and CLOSE are two camera tracks over the same samples; `edits.film` and `edits.alt` cut them differently.

**Tests and results.**
- Gentle and hard share 119/119 state hashes up to the command tick; first difference at tick 119. **measured**.
- Replaying from the retained world with either command reproduces the recorded hashes exactly (gentle: true, hard: true). **measured**.
- WIDE and CLOSE at the same tick (19 ticks, film edit against the alternate edit), circle centres measured from pixels and reprojected: max disagreement 0.25 world px; against the log 0.54 px. **measured**.
- Otherwise: after the command, the gentle world's winding stays within [−1.33, 0.62] rad; the hard world's reaches 6.99 and settles at 6.25 (once round). **measured**.

**Not done.** The gentle second pass is computed and composed but not shown; only the hard pass is in the clip. Nothing is live at playback: the clip is a recording of the execution.

## Invariant and reserved zones

- abs(c_ochre − c_hollow) = 54.4 px: max deviation 0.71 px on 228 decoded frames (tick 57), both circles fitted from decoded pixels with free radii. **measured**. Passes on every frame, two-sided.
- The paper middle is NOT always on the ochre's wall: in the hard pass it floats up to 38 px inside its limit (it never crosses it). The bar names only the ochre–hollow pair; this is stated so nobody assumes more. **measured (log)**.
- Reserved audit while moving: decoded clip, 3 px edge, 24-level tolerance: 0 failing frames, worst 12 levels. Renders, 1 px edge: worst 4 levels. Pixels on the paper–ochre mixing line (the ochre disc's own antialiased edge and its sub-pixel horn tips) are not counted as fill. **measured**.

## Format

960×960, 24 fps, H.264 yuv420p + AAC, 288 frames, 12.0 s, 3.7 MB. Opening shot 60 distinct source frames; 36 distinct fist cut-outs on paper. **measured**.

## Silent textless frame run

`sources/turn/reader/run_every4.jpg`, `stop_gentle_fullrate.jpg`, `stop_hard_fullrate.jpg` (paper section only, no type). The stranger test was **not run**: this cell has no fresh reader, and the reader is run separately. My own reading, which is not blind and counts for little: a hand in a sleeve cranks a small wheel chained to the big ring; the ring rolls right; the ochre disc inside swings up the side and back; after the fast crank stops it goes over the top once and comes to rest at the bottom. **perceptually judged (from frames)**.

## Known weaknesses

- During the hard run-up the ochre disc already swings back to 138° in WIDE. A reader may take that as the round.
- In CLOSE the hand is out of frame; the stop is seen only as the chain links and ground scraps halting and the hollow ceasing to turn.
- The fist is pale and its fingers do not read; the hand is carried by the sleeve and the crank.
- The last 0.5 s is nearly still (the middle is still drifting 12 px).
- Sound: nobody has listened. The opening 2.5 s keeps the clip's track with probable speech at 1.3–2.4 s. The 0.8 s crank loop repeats four times in the gentle pass and may sound looped.
- Rights of the source are unverified beyond the cache's listing.
- Segmentation is cv2.grabCut plus thresholds; no SAM, no matting model.
