# The lifeboat that will not stay capsized — a mechanism study

A contemporary reconstruction of a mechanism, not the 1927 boat. Source: Polygoon newsreel
"Demonstratie onkantelbare reddingsboot" (1927), frames in `../extracted/`.

## Open

The page imports `./engine.js` as an ES module, so it needs a static server:

    cd archive-lab
    python3 -m http.server 8000
    # http://localhost:8000/ARCHIVE-NISV/NISV-1927-ONKANTELBARE-REDDINGSBOOT/reconstruction/

## Controls

| Control | What it changes in the engine |
|---|---|
| Pull winch (hold) | Applies `winchTorque` for as long as it is held (pointer, or Space/Enter). |
| Release | Winch torque to zero. |
| Watertight superstructure | Removes/restores the buoyant polygon above deck (mechanism ablation). |
| Centre-of-gravity height | `cgHeight`, G above the keel (deck is at 0.45 beams). |
| Damping | Linear roll damping coefficient `c` in `−c·ω`. |
| Winch torque | Magnitude of the winch torque. Below displacement × max GZ it cannot pull the boat over. |
| Section / GZ curve | Which of the two views is drawn large. Does not touch the engine (see T-OBS-1). |
| ← → under the film frame | Steps through the 8 extracted frames. Not linked to the model. |
| Reset | Default configuration, upright, time 0, empty log. |
| Export run (JSON) | Engine version, configuration, winch/parameter events by step index, sampled angle/ω/GZ/time, final state and state hash. No randomness anywhere. |

With `prefers-reduced-motion`, the canvases redraw about four times a second instead of every frame; the engine runs the same steps.

## Tests

    node reconstruction/tests/run_tests.mjs     # from the item directory

Writes `../test_results.json` (item directory). Exit code 0 only if every test passes.
Predictions are literals in the test file, written above the code that runs the engine.

## What is synthetic

Everything numerical. The film gives no dimensions, masses, hull lines or designer's statement.

- SYNTHESIZED: hull and superstructure polygons (beam = 1), displacement 0.15, `cgHeight` 0.14,
  gyration radius 0.32, damping 0.03, winch torque 0.045, and the time scale. Model time is not film time.
- INFERRED: that self-righting comes from a low centre of gravity plus a buoyant watertight
  superstructure. Standard naval-architecture explanation; not documented by this film.
- OBSERVED (film/catalogue): winched over in a harbour (about 0:50–1:55), then rights itself
  (fast recovery about 120.5–123.5 s), rocks and settles (124–127 s); a man is locked inside beforehand.

Model limits: one transverse section (no length, no trim), roll only with quasi-static heave,
linear damping, no added mass, no waves, no flooding, no shifting weights. Damping and winch
torque defaults were picked so the motion looks plausible on screen, not fitted to the film.
