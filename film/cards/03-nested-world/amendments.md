# Amendments — card 03

plan.json is frozen (director, 2026-12-04). Makers: propose changes below (date, cell, what, why, evidence) and keep working to the bar as written.

## 2026-12-04 — cell house (maker) — deviations from the bar as written, for the director to accept or refuse

1. **Establishing shot** uses the third shot of clip 5c34a4f6 (frames 694–754, woman from behind) and lasts 2.0 s, not the first shot for 2.5 s. Why: the hands and keypad are about 80 px there against about 30 px in the first shot, and the close cut-outs come from the same shot. Evidence: `cells/house/sheet.jpg` row 1.
2. **Not a thumb.** No thumb press is resolvable in the clip; the act used is the upper hand's fingers flat on the keys, then lifting (frames 744–778). The descent is that lift reversed. Evidence: `cells/house/proof.md`, weaknesses 2.
3. **Six of eight rooms on screen** (tour steps 3–8), then paper at step 9. Steps 1–2 are computed and cut but fall before the shot. Why: 24 frames per room in 7.5 s. Showing all eight needs 9.5 s of close shot.
4. **Key click is handmade** (synthesised); no click could be isolated from the clip by measurement.
5. **She does not look at the remote** after the sixth press; the hand lifts and hovers.

## 2026-12-04 — cell put — B3 audit tolerance on the encoded film
What: audit the reserved zones on the decoded mp4 with a 6 px edge band (or audit the pre-encode frames at 2 px and the decoded frames at 6 px), instead of 2 px on the decoded frames.
Why: in cell put the pre-encode frames have 0 non-paper pixels in the crescent and the middle at 2 px tolerance (216 frames), but the same frames decoded from H.264 4:2:0 at crf 15 show ringing and chroma bleed of 7-25 levels reaching 2-5 px (occasionally 9 px on fast frames) inside the zones.
Evidence (measured): cells/put/logs/tests.json, keys frames.reserved_zone_bad_px_total_rendered = 0 and mp4.reserved_zone_bad_px_total_decoded, mp4.bad_px_total_with_3px_edge, mp4.bad_px_total_with_4px_edge. No content is in the zones; the bar as written is still not met on the mp4.

## 2026-12-04 — cell put — the law's contact is one-sided
What: read "hangs from its host's centre at distance R_host - r" as an inequality (distance <= R_host - r): slack when nearer, a damped pendulum when on the wall.
Why: with an equality a disc let go near the top of the hollow would run round the wall instead of dropping; the task asks for drop, strike, rock, rest. Implemented in cells/put/build/law.py; cells refuse and turn can import it. world.json is at cells/put/world.json (sha256 in world.sha256, loader build/load_world.py).

## 2026-12-04 — cell refuse (maker) — deviations from the bar as written

1. **Twin start state.** world.json is a rest state, so the twin starts from both discs lying on the ground (black at card position, ochre to its right) with an open hand above; objects and radii are read from world.json. Run A ends at world.json (ochre within 0.011 px) and matches the put's logged trajectory after release within 0.0007 px. Evidence: `cells/refuse/proof_results.json` → replay_vs_put.
2. **Fork tick.** The live command changes at tick 8 (`nest(host, guest)`); the runtime's grab event follows at tick 18. Hashes are identical before 8.
3. **Refusal geometry.** The refused disc bears on top of the smaller disc's outer rim and rolls off it; the hand springs open when its stretch passes a limit. The rule is `rim_step` in `cells/refuse/build/nest.py`, an addition to cell put's law.py, not a change to it.
4. **Trials.** Shown: mirror into port ring (fits), record into port ring (fits), mirror onto teacup (refused). The cup is used as a host only. First two trials are 29 frames (1.21 s).
5. **mp4 first frames.** Rendered PNG first frames of A and B differ by 0; after H.264 they differ by 0.089. The editor should assemble from `frames-render/` or accept the codec difference.

## 2026-12-04 — cell turn (maker) — deviations from the bar as written
1. **WIDE is card scale, not card position.** The figure is framed 180 px right of the card position so the cranking arm (which enters from the left and must stay wholly outside the black disc) is in frame. Evidence: cells/turn/sheet.jpg rows 2-4.
2. **The hand never overlaps the black disc.** As the black disc turns, its hollow sweeps the whole disc, so a hand resting on the disc would enter the reserved crescent. The hand works a handmade black crank beside the rim. "Hand over black" is therefore proved on a control frame only (proof_results.json B44_occlusion).
3. **Over the top happens at the start of the hard crank, backwards, not after the stop.** Under the shared law (cells/put/build/law.py, world-frame damping 3/s) the steady trailing angle while rolling leaves too little tangential speed at a dead stop for a forward loop at any crank rate tried (scan in proof.md). The hard start does send the inner disc once round. It is shown in WIDE with the hand in frame; the single cut to CLOSE comes after it (tick 138), for the stop, overshoot and settling.
4. **Invariant as equality fails on 5 ticks of 228** (69-71, 147-148: the inner disc leaves the wall for a moment after each dead stop). The one-sided form (distance <= R_hollow - r_ochre, cell put's amendment) holds on every tick.
5. **Hard pass hand on ones** (gentle on twos): at 2.5x on twos the crank would be sampled under three times a turn.
6. **Ochre shares the black plane's parallax ratio (1.0).** Any other ratio would open and close the reserved crescent by camera travel rather than by the law. Planes that do differ: ground/figure 1.0, hand 1.02, foreground reels 1.6. No far plane: anything far would show through the hollow.

## 2026-12-04 — cell look-in (maker) — deviations from the bar as written

1. **Rings completed by collage.** The source frame crops the port rings top and bottom, so each annulus is one measured sector mirror-repeated round the centre (8, 12, 20 folds). Evidence: `cells/look-in/build/span_index.json`, `layers/ring_R*.png`.
2. **Through the mirror by a hard cut of the glass's content.** The camera reaches the glass (face), then the content of the same aperture is cut to the box camera and the rim passes the frame edge in shot C. The box camera is a cut disc of footage 744 px across, not full frame: at the scale where the cap equals the middle (r 95.5) the 320x240 source does not cover the frame.
3. **Anamorphic 0.8 %** on the box-camera footage so the measured cap fits the middle circle. The cap is grey-white, so the cut matches place and size but not tone.
4. **Truck is not in the paper world.** The truck wheel is seen only in the full-frame source shot (0.75 s); in the move the ring openings hold paper.
5. **Sound content not assessed for speech.** Truck and camera-room stems are the clips' own tracks; narration or music in them is unknown. Stems can be rebuilt separately from `build/sound.py`.
6. **Reserved-zone audit on the mp4** fails at 2 px tolerance through codec ringing (261 and 371 px over 10 frames); 0 on the rendered frames. Same proposal as cell put (6 px band).
7. **Clip includes 10 frames of the rest figure after the cut** (frames 230–239) so the match can be audited; the editor can trim them.

## Cell turn (r1) — proposed amendments

1. **B44 occlusion wording.** The bar says "occlusion order hand over black over ochre is constant". The hand cannot overlap the black disc: the hollow rotates through every sector, so a hand on the disc would enter the reserved zone. Proposed: "the hand passes in front of the black machine parts (pulley, crank bar, chain) on every turn and never enters the disc; ochre is drawn over the black plane". Measured as such in `cells/turn/proof_results.json`.
2. **Reserved audit edge on the mp4.** Passes at a 3 px edge and 24-level tolerance on the decoded clip (worst 12 levels); 1 px on the renders. Proposed: state 3 px as the edge for delivered encodings.
3. **S179 raster tolerance.** Prim transforms agree to 0.001 px and circle centres to 0.26 px; centroids of chain and sleeve rasters differ by up to 4.1 px between cv2 and PIL. Proposed: the 0.5 px bar applies to transforms and circle centres.
4. **Source sound.** The clip's track has probable speech at 1.3–2.4 s (measured, not identified). The opening shot keeps it in sync. The editor may prefer to end the source shot's own sound at 1.05 s.
5. **Chain, pulley and sleeve** are handmade additions not named in the task; they are what makes the cause visible. The crank count now drives the disc through a stated chain ratio (0.207), two full disc turns in all, so the scene ends on the card.
