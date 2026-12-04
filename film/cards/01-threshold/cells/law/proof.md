# Proof — cell law (card 01, 0:40–0:54). Full results: proof.json, build/tests_output.txt (22 tests, all pass)

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody viewed this at speed with sound.

## S084 Force Display Lab
- Done: one simulation (build/sim.py), one constant law per region (disc down, lens none, ring = disc law turned by theta, field down). The law is never drawn; it is seen in what the diver does after the boy turns the ring, and in the boy, who is turned by the same matrix.
- Parabola: disc-side simulated positions vs closed form for 13 launch speeds: max error 0.000000 px (measured). The integrator is exact for constant acceleration, so this checks the code, not physics.
- Law angle: acceleration recovered from simulated positions by second differences in the ring vs in the disc: 0.0, 90.0, 220.0 degrees against logged turns 0, 90, 220; error 0.0 (measured). Logged turn = ring steps x 10.
- Control: control/controllable_theta0|90.jpg differ (6 of 13 sampled frames, sha256); control/visualization_only_theta0|90.jpg (body moved by hand along a three-point drawn path) are identical (measured). Both kept.
- Not done: no force feedback, no participant; the "someone who acts" is a scheduled cut-out, not a live controller. Builder and judge share one simulator (the SCION's stated blind spot); the closed form is the only independent reference.

## S239 Rule Invention Lab
- Done: fixed-rule branch A (ring keeps the disc's law; diver goes through, falls on down, out of the ring's bottom, photograph again, off the bottom) then alternative-rule branch B (ring turned 90 degrees by the boy; same dive, same frames; in the ring he falls sideways and leaves at the right). Both in clip.mp4 in that order.
- Identical start: launch state equal; pose list equal over 78 frames; the 24 disc-side frames are pixel-identical left of x=400 (max abs diff 0) (measured).
- Rule change is an on-screen act: all 22 changes of theta fall on frames where trace.json records the boy's walking pose; A ends before the first, B starts after (structurally verified).
- Bar: plan.json not touched (sha a8c33ac0…, mtime earlier than this cell's first file) (structurally verified).
- Not done: section 14 of the source not read; no independent critic inside the cell.

## S217 Emergent Possibility Lab
- prior_option_space.json (8 classes) written 08:39:58Z, hash recorded; sweep started 08:40:14Z and carries the same hash (measured). Classes P5, P7, P8 were foreseen while writing the simulation and are listed for that reason.
- Sweep: 72 angles x 13 speeds = 936 runs, every one classified: P1 338, P2 233, P3 214, P6 72, P4 36, P7 6, P8 1, OUTSIDE 36 (structurally verified).
- Outside: 36 runs match no class. Recorded in discovery.json as a proposal, "the return crossing": a body that is in the ring having come in from the field is carried by a ring law pointing toward the lens back through the lens into the disc. Preconditions listed there.
- Transfer test, second body (car, Formations 1936), launch not on the sweep grid (right edge, theta 220): sequence P R L D P — pass. Filmed, frames 280–333.
- Limits: the car's launch was picked by search after the sweep, so the test shows transfer to another body and entry, not that it is generic. One run (theta 195, speed 200) did not leave in 12 s and was not followed up. Whether this is a "creation of possibility" or an option the maker failed to list is unknown; the write-up claims only the second. The Bergson essay was not recovered.
- The diver himself does not perform the unlisted outcome in the film (at the launch used it takes 7.7 s); only the car does.

## B5 Norstein multiplane
- Scene graph: disc z 0, body z 0.5, lens paper z 1, ring z 2; screen shift = c x z; c stepped 0-6-0 during each fall, 0 otherwise.
- Parallax on rendered frames (frame 51 vs 0, c = 6): disc 0.0 px, lens-opening centroid 5.97 px, ring 12.0 px against 0 / 6 / 12 (measured). The lens plane carries nothing, so its shift is read from the opening's centroid.
- Order: lens open in all 336 frames; its area moves between 58,827 and 63,438 px as the planes slide (measured).
- Lost and found: diver wholly undrawn for 4 frames in A (42–45) and in B (188–191), car 6 frames (307–312); reappearance displaced by velocity x time within 0.0 / 0.0 / 1.4 px (measured from trace and drawn-pixel counts). The partial eating by the lens edge lasts about 14 frames; the wholly-absent stretch is only just the 4 required.
- Registration: last frame ring edge offset 0.000 px (measured).
- Depth sound: air level 0.40 disc, 0.65 field, 1.0 ring, 0 in the lens; wav RMS in lens frames 0.0 (measured).
- Reads as an event: judged from sheet.jpg and frame strips, yes for the car and for B; crowded in A, where the diver's line passes through the boy's (perceptually judged).
- Not done: no diffusion, fog or focus (would be a filter); no separate critic; no operator page.

## Stage contract (decoded mp4)
- Lens interior (eroded) within 16 of paper in every frame: 0 failures. Ring interior darker than 128: max 5.1 % (measured).
- 39 distinct diver mattes drawn (measured). No SAM: GrabCut only.
