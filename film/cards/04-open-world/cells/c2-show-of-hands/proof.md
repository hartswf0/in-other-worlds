# c2-show-of-hands: proof

Maker's own tests. The critic and blind reader are run separately; nothing here is their verdict. Nobody played this in real time with sound: frame evidence is "perceptually judged (from frames)", sound evidence is "measured" levels only. All numbers are written by `build/prove.py` into `records/proofs.json`.

Rerun: `python3 build/capture.py && python3 build/build.py && python3 build/prove.py` (needs the decoded frames in `sources/c2-show-of-hands/raw/`: `ffmpeg -i <clip> -start_number 0 raw/f%04d.png`, and `hall.wav` 48 kHz mono).

## B22 Character Animator, Live Performance Capture

What was done that is this SCION. Its primitives are landmarks, gesture controls, triggers, a recorded performance and a puppet. Here: the "landmarks" are a head line and five head positions calibrated on source frames f122-f260 (`capture.py`); the gesture control is the set of heads with a silhouette blob above the head line, per source frame (`records/capture.json`, the original capture); the trigger is a written performance gate, tally >= 3 held for 12 consecutive film frames (`gate.py`); the puppet is the wall: two hand-made cuts whose length is driven frame by frame by the tally, and which hold when the tally drops (`records/run.json`, the edited take). SCION section 6 ("replace continuous response with performance gates") is the design: before the gate the wall ignores the arms entirely.

| test | result | label |
|---|---|---|
| False triggers on arms-down (source f261-f421, 161 frames held out from calibration, same matte pipeline as arms-up) | count is 0 on 160 frames, 1 on one frame; gate never fires | measured |
| Flicker: 23 single-frame spikes of 5 injected into that stream | gate does not fire; an 11-frame burst does not fire; a 12-frame burst does (the gate is live) | measured |
| Holds preserved | every film frame is one unblended source frame, none repeated; after the trigger the tally drops below 3 on film frames 255-257 and the cut advances 0 px there; the cut never retracts | measured |
| Retime: whole take 10% slower and 10% faster, hold kept at 0.5 s of source time (13 / 11 frames) | trigger lands on source frame 502 in both, same as the original (error 0 frames) | measured |
| Acting (the part judged only by looking) | in `sheet.jpg` and `records/silent_run_f176-223.jpg` the row has ragged raised arms and hats and the two pale slits lengthen from the top across twelve sampled frames | perceptually judged (from frames) |

Failed or not done. First capture version failed: with a median head line, 142 of 300 arms-down frames showed a false count (heads swaying above the line). Repaired by calibrating the line on separate frames as the highest reach per column. No webcam, microphone, live actor, lip sync, visemes or eye gaze: not enacted. The SCION's own proof scene (live take against a post-corrected take of one argument) was not made. No independent acting critic has seen this yet. The retime result depends on defining the hold in source time; with a fixed 12-frame hold the trigger would move, and that is said in the record.

## S005 Collective Cinema Switchboard

What was done. `records/switchboard.json` holds the SCION's state units: segment id (`c2.C-count`), choice window (film frames 175-263, source f488-f598), voter pseudonyms (H00-H04), ballots per film frame for both branches, rule (threshold 3 of 5, hold 12, a tie stays shut because the threshold is a strict majority), transitions (OPEN to `c3-slide`, SHUT to `c2.SHUT-wall-holds`), and a snapshot (wall, door, knock times, code hashes). Both branches are rendered by the same `render()` from that snapshot: `clip.mp4` (OPEN, 264 frames) and `records/shut.mp4` (SHUT, 240 frames: the arms-down take f122-f421 runs on, the same knocks land, the gate never fires, cut length 0 px throughout).

| test | result | label |
|---|---|---|
| Each head counted once | every ballot is a set of distinct ids drawn from the five voters | structurally verified |
| Transition resolves in both branches | OPEN goes to `c3-slide`, a cell in plan.json (not yet built by its maker when this was run); SHUT goes to `records/shut.mp4`, which exists | structurally verified |
| Protocol replays without the footage | `build/replay.py` reads only `switchboard.json`, prints the branch graph and recomputes trigger frame 186 for OPEN and none for SHUT; both equal the render's | structurally verified |
| Both branch renders exist | 960x960, 264 and 240 frames | measured |

Failed or not done. The voters are five silhouette peaks in the cropped part of the row, not five identified people; a raised arm is given to the nearest peak, so an arm from a hidden back-row person is credited to someone else. "Counted once" is true of the ids, not proven of the persons: unknown. With five voters a tie cannot occur, so the tie rule is written and unit-true (threshold floor(n/2)+1) but never exercised by this footage. No live audience voted; the Kinoautomat branch map and tally rules were not recovered; the SCION's open question (which branches converge whatever the vote) has no answer here: one choice point, two branches, no convergence.

## S202 Incremental Participatory Design

What was done. `records/decision.json` writes one decision in the SCION's units: proposal P1 (the man's knocks, a proposal only), site condition (wall shut, silence test), stakeholder authorisation (rule, decision frame, who was in favour), dissent (ids, where they are in the frame), decision D1, built outcome (cut length per film frame), and the control.

| test | result | label |
|---|---|---|
| Silence is not consent | film frames 0-128: six knocks land, arms stay down, tally max 1, cut 0 px on all 129 frames | measured |
| Traceable from proposal to built outcome | knocks at 0.5-6.1 s; decision at film frame 186 (source f502), in favour H00, H01, H04; cut runs from 0 to 830 px, monotonic, largest step 17 px per frame; panel free at frame 249; panel 340 px wide (35% of the frame) | measured |
| Correlation of the built outcome with the tally | cut length against cumulative valid tally r = 0.9986; per-frame advance against valid tally r = 0.92; per-frame advance against raw tally over all frames r = 0.85 | measured |
| Dissent recorded and visible | at the decision frame H02 and H03 have no raised arm; their columns hold matte pixels at screen x 625 and 702, inside the frame; nothing is removed from the composite | measured |

Failed or not done. The 0.9986 is close to true by construction (the cut is the scaled running sum of the tally, clipped at the bottom of the wall); the honest independent figures are 0.92 and 0.85, below the 0.95 bar if the bar is read per frame. The dissenters are in frame but are black backs among black backs: a stranger cannot pick them out as dissenters (perceptually judged from frames). Nobody in the scene can modify the proposal, only pass or refuse it: the door width and place are the author's. The people filmed in 1937 authorised nothing; the vote is this film's reading of their gesture. No historical records of the Oregon process were consulted.

## Backbone

B29/B30/B31: cv2 thresholding, connected components and cv2.grabCut (close shot, contour band only). No SAM 2 model is installed and none was used. Alpha edges are a 1.3-1.5 px Gaussian feather on the upscaled matte, not a matting solver. B54/S183: `ledger.json`.

## Perceptual claim, and what the frames do not support

From `sheet.jpg`: a low row of dark backs under a large green flat; a cut to lit people throwing up arms, hats and notebooks; back to the row with arms up while two pale lines come down the green. Weak points seen in frames: in the wide shots the raised arms are short ragged stumps with pale flecks (lit hands, and some pixels of their screen at matte edges), about 60-120 px tall, so "arms" may read as "agitation"; the wall's flex at the stand-in knocks is slight and was not confirmed readable in a still; the row occupies only the lower third of the frame and its heads are about 70 px wide.
