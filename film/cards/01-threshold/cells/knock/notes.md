# Cell KNOCK — notes (0:00–0:12, 288 frames)

Rebuild: `python3 build/01_cut.py && python3 build/02_film.py && python3 build/03_proof.py` (about a minute).
`scene.mp4` and `clip.mp4` are the same file. `test_run.txt` is the printed contract test.

## What was run
- **Cut** (B29): five pieces from three frames of *Door to Heaven* (1941). `cv2.grabCut` from hand polygons, with hand
  corrections written per piece in `layers/rig.json` (torso left edge and the pale flat hand are polygon cuts; the upper arm is
  a polygon cut because it is a hinge end cut through the coat). No SAM.
- **Rig** (B2): torso pinned to the frame bottom at (30,960); neck, shoulder, elbow pins; limits; two forearm profiles (fist,
  flat hand) swapped at exposure 70.
- **World** (S237/S224): `build/world.py`. The disc is an enforced collider tested on the matte pixels at both camera
  rasters; the ring is a drawn line and is not enforced. `knock()` drives the hand in 1 px steps from a wind-up point toward a
  point 60 px inside the disc and keeps the last free pose; the first blocked step is stored as the failed traversal. The lean
  advances neck then torso in small steps until the hat brim is stopped. `enter(man, disc)` is called during the listening
  hold and is refused. Every exposure's pose then passes `World.move()`; 0 poses were rejected in the final run.
- **Frames** are rendered from that sheet. Wide station, and one close station (exposures 47–66, frames 94–133) for knock 2.
- **Sound** is made from the same trace: knock times are the contact exposures (frames 66, 104, 164).

## Changes from the brief (also for amendments.md, which I did not edit: it is outside my folder)
- Puppet scale 2.2 and support x = 30: the man is cut by the left and bottom frame edges; only the right half of his back is
  in frame. Any further right and his hat is inside the disc.
- The three knocks are on the lower rim (118°, 97°, 64° from the disc centre, 90° = straight down), where his arm reaches.
- He does not "rise" into frame: the proof demands a fixed support point, so he is there from frame 0 and the first act is
  the head lifting.
- At the end the open hand hangs below the frame edge; the arm is nearly out of sight in the last hold.

## Not done / not enacted
- No backlit silhouette film; the silhouette read is a strip (`silhouette_strip.jpg`) made from the mattes.
- No independent critic, no operator page (run later by the workflow).
- S237: no commercial game probed, no filmed analysis compared; S224: one alternate implementation only (disc unenforced).
- Nobody played the file in real time with sound; sound claims are measurements of the decoded track.
