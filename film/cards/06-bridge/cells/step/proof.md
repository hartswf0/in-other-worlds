# Cell C, the step (22 to 35 s): proof, repair r1

Numbers are in `proof.json` (written by `build/proof.py`, then `build/proof_r1.py` adds the key `r1`), traces in `traces/` and `bench/`. Nobody watched this in real time with sound: frames were looked at as stills and sheets, and the sound was checked only as numbers. `clip-r0.mp4` is the first version, which a critic failed. The r0 text is kept below where it still holds; every figure that changed is restated in the r1 section, and where the two disagree r1 is the film.

## Repair r1: what the critic asked, what was done, what was measured

1. **Rigid-sole collider: built.** `band.Sole` is a rigid body (free in height and in pitch about the toe; the leg holds x). Its underside is the convex hull of the median lower contour of the 26 right-shoe prints (`build/sole.py` -> `layers/sole_profile.json`), let down by half the ink width. No top node may be above it (penalty contact with damping); the load is applied to the shoe at the ankle and reaches the cord only through the sole, so it is spread over the real footprint, and the shoe's pitch is solved by the moment balance (12.1 degrees toe-down at release). The r0 spread load is kept untouched for the bench (I1).
   - **Gap, measured on rendered frames** (per screen column of the shoe: paper pixels between its underside and the first ink below; bar: under 6 px on at least 70 percent of the columns in every bear, sink and release frame). Sink and release: 45 of 46 frames meet it, worst frame 69 percent. Bear: 8 early bear frames (118 to 123, 128, 129, load under a fifth) are at 62 to 69 percent, because the cord has not yet wrapped the heel and the toe spring; the last release frame (178) is at 69 percent. Bear+sink+release together: **52 of 61 frames meet the bar; the bar as written (every frame) is missed.** Median gap in the worst frame 1 px; 90th percentile at worst 20 px. Touch frames (7) are at 44 to 55 percent, as they should be: the shoe is only arriving. **measured**
   - The columns that stay open are the toe spring, the back of the heel, and a hole in cell A's matte under the instep (15 source px wide), which the cord bridges straight. I did not fill the hole: that would be redrawing the shoe.
   - r0's "about 3 world px" was wrong; the critic's 5.5 world px (117 screen px) is the right figure for r0. In r1 the deepest point of the line is under the sole and against it.
2. **Planted foot.** While the toe is locked the left shoe is now ONE print (source frame 123) turned about its own toe tip. Rendered toe tip (rightmost and lowest opaque pixel) over the 120 flat locked frames of the close shot: range [0, 0] px (bar 1.5). **measured.** Cost: the trailing shoe no longer changes print while it stands; its motion is the heel lift only.
3. **Honest failure threshold.** Both, as far as they go. (a) Stated plainly here and in the ledger: EA0 250 and the 12.5 px abort were set by hand in r0, after the first predictions, so that the step fails. (b) New predictions for the collider (`predictions_r1.json`, 2026-12-04T19:37:39Z) were written before a line of the collider existed, with the band parameters frozen; no band parameter was changed afterwards. Against them: abort fires at ramp frame 44 of 60 (predicted: before 60) **held**; pitch at release 12.1 degrees (predicted +2 to +16) **held**; H2 releases at 160, H3 at 165, H2 left 3.1 px low (predicted earlier or within 5 frames, more than 1 px) **held**; H3 back within 0.5 px of SLACK from frame 216, 37 frames after the release ends (predicted inside 60) **held**; contact at least 70 percent in every frame **missed in 8 early bear frames and the last release frame**; tension 1: bears full weight, no abort **held**, ankle sink 3.18 px (predicted 1.0 to 2.5) **wrong**: the rigid shoe is loaded at the ankle and tips heel-down, so the ankle goes deeper than the line under mid-sole (1.87 px). Trace saved: `traces/take_H3_tension1.json`.
   - Not clean: the first collider run blew up (the shoe bounced 9 px off the cord, then diverged at frame 174). I halved the contact stiffness, added contact damping and placed the shoe one frame before touching. Those are collider constants, not band parameters, but they were changed after a run, and that first run was not saved (console only).
4. **Cuff.** Replaced by two trouser prints with their creases and turn-up, one per leg: source frames 130 (leading leg) and 131 (trailing leg; the polygon cells A and D use, so the cloth matches at the cuts). The hem sits at the ankle joint, clear of the vamp. Grey standard deviation inside the prints 38 and 24 levels (the r0 cuff was near flat). **measured.** Limits: both prints are the same trouser leg one frame apart (only frames 130 and 131 hold cloth alone inside that polygon; a cut of the other leg from frame 190 failed and is not used); each print is laid twice up the shin so the leg runs out of frame, and the join shows as a faint line with the second turn-up just visible; the prints are rigid.
5. **Tail.** The settled hold is gone. After the foot is home (frame 211) the walker tries again with the toe only (reach 212, touch 232, a tenth of the weight, the line gives 2.5 px, release 249, back 255). The cut to WIDE moved from 236 to 262 and falls in that withdrawal; in WIDE the right foot comes home, the trailing foot steps 15 world px back from the edge (268 to 290) and the hand comes down 13 world px to the ochre end (266 to 296). Mean frame difference in WIDE: median 0.21, minimum 0.02; frames under 0.05 in the whole clip: 30 (r0: 74), of which 24 are in the first 60 frames, where each standing print is held two frames. **measured.** At WIDE scale the shoes are about 48 px and the hand about 60 px: the event is there but small. **perceptually judged from frames**
6. **Hand ledger.** One clip (c3c494ef, Caught Mapping, 1940), prints 134 to 182, with the clip's sha256 copied from cell B's ledger and per-print hashes for the first and last. See ledger.json.
7. **S001 snapshot.** One world state is saved (`traces/snapshot.json`, sha256 7e1de6080f2b0a27...) and restored into each world before frame 0 of each take (`build/render.py`). Frame-0 top lines identical across the three takes: True. The step's commanded curve is identical in all three; the toe test's curve is identical but starts when the foot is home again (207, 207, 212), so `S001.same_input_trace` in proof.json reads false for the whole trace and `r1.S001_snapshot` gives the two parts separately. H1 now reaches its limit 14 px below the line (r0: 30) and hangs there twice. All three takes are saved in full.
8. **Band tone.** Now to the plan: the pitch falls as the line sags, a semitone per world px under the foot (81 Hz at rest, 34 Hz at the bottom). This is an invented mapping and is the opposite of the simulation's pull, which rises; the creak still follows the rate of change of the pull. **I could not listen to the mix.** Checked as numbers only: lowest half-second level -25.0 dBFS, no silent stretch. The foraged shoe sound is still not in sync with the prints.

### r1 figures for the film take (these replace the r0 B33 and S001 figures below)

- Contact states: reach 60, touch 111, bear 118, sink 133, release 165, recoil 179, set 205, home 211; toe test: reach 212, touch 232, bear 239, release 249, recoil 255, set 273, home 279. Each changes the load on the band (0; 5 percent; ramp; ramp; ramp down; 0).
- Line: displacement 0.0 before first contact at frame 111; down 13.5 world px by frame 165 (2.2 s); largest single-frame change 1.36 px = 10 percent of the total (bar 15), in the release; within 0.5 px of SLACK from frame 216, then the toe test, then within 0.5 px from frame 279 to the end (final -0.08). Bottom line moves 0.0 px; lines never closer than 33.6 px. Ankle sink 13.6 px (bar 12). **measured**
- Knee on the intended side in all 312 frames, both legs. Reach residual 0.0 throughout, still weak evidence, and weaker than r0: the hip now drops 15.1 of its 16 px limit. **measured**
- Trailing heel: 14 degrees at first contact, 40.5 at frame 165. **measured**
- Shoe: 381 px along the sole; horizontal extent never under 331 px in the close shot (bar 320 now met as a bounding box). **measured**
- Reserved absence: nothing is placed between the lines. Frozen-mask figures as in r0 (ink on the steep line and the disc overlap; worst 2.1 percent excluding discs). The lower line is never touched.
- Reads with sound off: on the sheet the shoe goes out, comes down onto the line, the line goes down under it and wraps the sole, the back heel lifts, the shoe is pulled back, the line swings up; then the toe prods it once and withdraws. **perceptually judged from frames** by the maker only.

### What r1 leaves weak

- The contact bar is missed in 8 early bear frames, the last release frame, and in most of the toe test (by design only the toe touches there).
- The trailing trouser print lies almost flat at the deepest moment (the heel lift reaches 40 degrees and the IK shin with it); it reads as a leg thrown far back.
- A pale fringe one or two pixels wide shows along the trouser prints' straight edges.
- The hand in WIDE is laid as in cell B's r0 (unturned, with the two straight cut edges); cell B has since turned its print 58 degrees. The editor will see a mismatch unless one of us changes.
- The H1 and H2 unshown takes were rendered before the one-left-print change; their traces are current, their pictures use the cycling left prints.
- `clip.mp4` and `scene.mp4` are the same file twice (1.0 MB each), kept because other cells do the same.

---

# r0 text (kept; superseded where r1 gives a figure)

## band.py

Two chains of 48 point masses, tension-only elastic segments, gravity, damping, a vertical foot load spread over 18 world px of the top chain. One parameter, tension, sets segment stiffness, natural length and the pull of an undrawn web toward the other edge. Natural lengths are found by inverse statics so that `stage.SLACK` is the gravity equilibrium at tension 0 and `stage.TOP/BOT` the equilibrium at tension 1.

- Tension 0 rests in SLACK: drift 0.0000 px over 240 unloaded frames. Tension 1 against CARD: RMS 0.0000 px (bar 2.5). **measured**
- Under the same full foot load at x = 171: 14.73 px at tension 0, 1.66 px at tension 1 (ratio 0.11; the film bar asks for at most one third). Waist gap at tension 1 under load: 9.4 px. **measured**
- Interface as contracted: `Band(tension).step(load_x, load_force) -> top, bot`; also `set_tension`, `snapshot`, `restore`, `y_at`, `pull`, `min_gap`. Intermediate tensions are relaxed on construction (about 1.5 s each).
- All rules are invented. The web forces are per-edge dead loads fitted to the card; they are not equal and opposite between the edges, so this is not a consistent membrane model.

## S260 Executable World Hypothesis (run)

- **Done.** Three programs with one interface: H1 picture (no collider, no state), H2 slack cord (same chain, but cord pays out for good whenever the pull exceeds 1.25 times its resting pull), H3 band (band.py).
- **Test and result.** At rest all three return polylines within 0.0 px of SLACK (bar 0.5). **measured.** Under intervention I1 (load at x = 171, ramp 40 frames, hold 80, release 12, free 100): H1 line displacement 0.0 px and the foot ends 30 px below the line; H2 33.8 px at the end of the hold and still falling 0.26 px per frame (4.4 px over the last 20 hold frames), 14.8 px left after release; H3 at tension 0 14.7 px with 0.09 px change over the last 20 hold frames, back to 0.01 px after release; H3 at tension 1 1.66 px. **measured.** Rivals are kept as code, traces and rendered takes.
- **Not done.** No observation span from footage constrains any hypothesis: the footage has no line in it. The "phenomenon" is a drawing at rest, so this is a bench on a synthetic phenomenon. One intervention only; no withheld second intervention; builder and tester are the same agent.

## S212 Representation Intervention Bench (run, with a recorded failure of procedure)

- **Done.** `predictions.json` was written at 18:59:22Z by `build/predict.py` (which refuses to overwrite) before any program had been executed; `proof.json` records model, phenomenon, intervention, predicted effect, actual trace and discrepancy for four models.
- **Discrepancies.** H1: none. H2: as predicted (over 30 px and falling). H3 tension 0: predicted about 14; the first run with the parameters as they stood at prediction time (EA0 800) gave 9.80. I then fixed a sign error in the calibration (the very first execution did not rest in SLACK at all), lowered EA0 to 250 so that the scene's 12 px sink is reachable, and later widened the foot load from 8 to 18 px. The figure now, 14.7, agrees with the prediction only because the parameter was tuned afterwards. H3 tension 1: predicted about 3.4, actual 1.87 then, 1.66 now: the hand formula was wrong by a factor of about two.
- **Honest limit.** The timestamp proves order for the first run only. The band.py hash at prediction time and now are both in `proof.json` and differ. The round-one figures (9.80, 1.87) come from the console output of that run, not from a saved trace.

## S001 Counterfactual Game Forge (run in reduced form)

- **Done.** One scripted player (`play.command`: the commanded toe trace, plus a fixed weight schedule and one abort rule: release if the line has gone down more than 12.5 px before full weight is on, after 3 frames' reaction) plays H1, H2 and H3 from the same snapshot (snapshot hash and input-trace hash identical across takes, checked in `proof.json`). All three takes are saved in full: `traces/take_H1.json`, `take_H2.json`, `take_H3.json`, with sheets in `takes/` and rendered frames in `sources/step/`.
- **Result (measured).** H1: no contact; the foot goes down to the reach limit, hangs 14 frames, returns; line displacement 0. H2: touch at 105, release at 152, line left 2.0 px low for good. H3 (the film): touch 105, bear 112, sink 127, release 157, recoil 171, home 203; line down 13.2 px, back within 0.5 px from frame 207. The same player on H3 at tension 1 reaches full weight and holds (1.66 px).
- **Rules.** All three are invented. Nothing about support or weight is recovered from the footage; only silhouettes are.
- **Not done.** No interactive player; no browser build. In the H1 take the drawn foot follows the command 15 px beyond what the leg can reach (the residual is logged, the picture was not clamped).

## B33 IK Contact and Reach (run)

- **Done.** Hip (off-frame), knee, ankle per leg; analytic two-bone solve with the pole toward the walking side; world-space target on the simulated line (the sole rests on the upper edge of the ink); ankle joint limit of 22 degrees forward lean, which is what lifts the trailing heel; trailing toe locked; contact states reach, touch, bear, sink, release, recoil, each with its own load on the band (0; 5 percent; ramp; ramp; ramp down; 0).
- **Results.**
  - Planted foot: toe pivot drift 0.0 px over 196 locked frames (**structurally verified**: it is the pivot of the transform). On the rendered alpha, the toe tip moves 2 px over the 119 flat locked frames, from the change of source print (**measured**; bar 1.5 px is met by the pivot, not by the rendered tip).
  - Knee: same side in all 312 frames for both legs; at least 5.0 px ahead of the hip-ankle midpoint. **measured**
  - Reach residual: 0.0 px at contact and throughout. This is weak evidence: the hip rule lowers the hip so the target is always reachable, so the residual cannot be other than zero unless the hip limit (16 px) is hit, and it is not (hip drops 10.8 px).
  - Line: displacement 0.0 before first contact at frame 105; goes down from frame 107 to 157 (2.1 s) to 13.2 world px; largest single-frame change 1.47 px, 11.1 percent of the total (bar 15), and that frame is in the release. Bottom line moves 0.0 px. Lines never closer than 34 px. **measured**
  - Trailing heel: 12 degrees at first contact rising to 33.75 degrees at frame 157. **measured**
  - Recoil on screen 1.9 s (bar 1.5). **measured**
  - Shoe: 381 px along the sole in the close shot; its horizontal extent is 392 px at rest and falls to **315 px** at the steepest pitch. Read as bounding-box width, the 320 px bar is missed by 5 px for a few frames.
  - Reads with sound off: from the sheet and single frames, the shoe goes out, comes down, the line goes down with it, the shoe goes back. **perceptually judged from frames** by the maker only; no independent reader.
- **Reserved absence.** Nothing is ever placed between the lines. With the frozen mask, 74 frames exceed 0.5 percent once disc pixels are excluded (worst 1.6 percent). I looked at where the flagged pixels are: in the close shot they are the ink of the top line where it runs steep (the mask is inset 1.2 px vertically, which is less than the ink's vertical extent on a slope), plus the chord edge. In the wide shot the raw figure is 7.6 percent because the mask polygon reaches into the ochre disc, as cell A also found. Amendment proposed.

## What failed or is weak (r0 list; see "What r1 leaves weak" above for the current one)

- The shoe rests on the line at the toe; under the middle of the sole the line bellies about 3 world px lower, so there is a visible sliver of paper between sole and line at the deepest point. A rigid-sole collider (projecting the nodes under the sole onto the sole) would close it. Not built.
- The cuff is one flat grey trapezoid from one source frame, used for both legs, and does not deform (cell D is assigned MLS for cloth).
- The trailing shoe is black on dark green and hard to see; its heel lift is mostly read from the cuff tilting.
- Only 9 distinct left-shoe prints and 26 right-shoe prints are used (flat-standing frames only), each held two frames.
- Frames 207 to 236 (1.2 s) in the close shot have little motion: the line has settled and the feet stand.
- Sound: the band tone rises in pitch under load (69 to 124 Hz) because the pull in the simulation rises; the plan says it should drop. The shoes clip's sound is not in sync with the prints. Lowest half-second level -25 dBFS. Not listened to.
- Cell A's close shot shows no cuffs and no leading-foot step-up; the editor will see a jump in costume at the cut.
