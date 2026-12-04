# Cell put — proof (card 03, The Nested World)

Evidence labels: **measured** (a number this build computed), **structurally verified** (follows from the code's construction and was checked by running it), **perceptually judged** (from frames looked at as stills and contact sheets), **unknown**. Nothing here was seen in real time or listened to: sound claims are levels and envelopes, not auditions.
Rebuild: `sh build/build.sh` (needs the archive cache). Numbers below are from `logs/tests.json`, `logs/events.json`, `logs/ticks.json`, `logs/causal_history.json`.

## B32 Forward Kinematics — run
What was done that is this SCION: a typed joint graph for the Wallops hand (`layers/hand_rig.json`: root, wrist, knuckle, finger_tip, thumb_base, thumb_tip, in source px), four cut-out parts, and `build/rig.py`, where every part's matrix is the product of its ancestors' local matrices (root translate/rotate/scale → wrist rotation → thumb or finger rotation). The carried disc is a child of the thumb bone (one fixed local point). Poses are authored as joint angles on twos; nothing is placed in screen space. FK has no solver: the root translation is set so the grip lands on its target.
- Bone lengths over all 216 stage ticks (measured): max variation 0.0 px (bar 0.5). Lengths in stage px: {"forearm": 140.08926, "palm_k": 85.14693, "palm_t": 57.00877, "thumb": 150.632, "fingers": 205.97573}. Joint gaps (parent's and child's copy of the same joint): {"_wrist_gap": 0.0, "_knuckle_gap": 0.0, "_thumb_base_gap": 0.0}.
- Disc anchor vs fingertip (grip) anchor for every tick before the release tick, 82 ticks (measured, two code paths: runtime object position + its own rim anchor, versus rig FK): max 0.0 px. This is close to a tautology in code, so it was also measured from pixels: the ochre disc fitted by colour in 54 rendered frames where it is wholly on screen: centre within 0.05 px of the logged centre, and its rim within 0.044 px of the FK grip point (measured).
- Logged test pose, wrist +10° at the hold pose (measured): forearm moved 0.0 px; knuckle moved 14.84 px, thumb tip 35.5, finger tip 36.93, grip 33.08, disc centre 56.58; each equals the rotation of its rest position about the wrist to 0.0 px.
- Artistic achievement judged only by viewing (perceptually judged, stills): in `logs/silent_run.jpg` the pinch closed on the ochre rim, the spring open and the lifted index finger read as a hand letting go. Not judged in motion.
- Not done / failed: (1) The archive frame never shows a forearm: the "forearm" part is the wrist-ward stub of the hand up to the frame edge, kept off screen. (2) The pose in which thumb tip and finger tip coincide needs a 48° finger curl that the drawing does not survive; the grip pose is authored instead (thumb −8°, fingers +45°), with the finger tip hidden behind the disc. A dark patch of the rotated finger group shows on the palm in the closed pose. (3) The separate independent animator and critic roles of the SCION were not staffed inside this cell (critic and reader are run separately). (4) No long-coat/umbrella proof scene: the proof is the carried disc. (5) No operator page.

## S144 Inhabited Script Objects — run as a local proof
What was done: `build/runtime.py`. Six objects (stage, black, hollow, ochre, middle, hand), each with id, kind, owner, holder, state, and handlers for grab, release, falling, contact, rest; commands (grab, move, release) are permission-checked; the law steps everything not held or fixed at 24 ticks/s; every dispatch is logged with seq, tick, from-state, to-state, owner.
- Event dispatch order for the ochre disc (measured, `logs/events.json`): [[0, 1, 'grab'], [82, 15, 'release'], [82, 16, 'falling'], [91, 17, 'contact'], [176, 18, 'rest']] → release < falling < contact < rest: True.
- Withheld test 1, a non-holder moves a held object: rejected, `{"tick": 0, "actor": "intruder", "command": "move", "object": "ochre", "reason": "only the holder (hand) moves a held object"}`; object moved: False (measured).
- Withheld test 2, a larger radius into the hollow (the black disc's own 240 into 189.6): rejected, `{"tick": 0, "actor": "hand", "command": "release", "object": "big", "reason": "hollow hollow refuses: radius 240.0 is not smaller than the hollow radius 189.6"}`; the big disc stays `held`. Control, same command with the smaller disc inside: accepted (measured).
- Script reset (measured): start hash 885908c920c0b3f8…, after running ed51acb7069ac218…, after reset 885908c920c0b3f8… → restored: True. Replaying the whole scene gives identical state hashes at all 216 ticks: True.
- An unplanned rejection that mattered: in the first render the hand's wrist had turned the disc 1.9 px too far out at the release tick, and the hollow refused the release ("not inside the hollow (centre 56.3 px from its centre, room for 54.4)"). The build stopped. The performance was changed, not the rule (structurally verified: the same check is in the shipped runtime).
- Not done: no persistent social world, no other inhabitants, no pinned LSL/simulator version, no historical wiki comparison, no throughput stress. Ownership here is one hand, one hollow. The middle and the hollow carry a derived state (resting/rocking) and emit only contact events.

## S155 Domestic Story Simulator — run as a local proof
What was done: the household act (put down, let go) writes a persistent consequence: `world.json` (rest state of all objects after tick 216) with `world.sha256`; `build/load_world.py` refuses bytes that differ; `build/export_history.py` exports the causal history and sets it beside what the decoded frames show.
- Byte-identical load (measured): sha256 45d9304dd5f994be2045d896e1a29394a71c8bab0ce963a720624e9fbae2844b; loaded in a second process: True. **Whether cells refuse and turn load it is not verified here** (other makers); this cell proves only that the loader returns these bytes or fails.
- Rest contact error (measured): ochre centre 0.009 px from the card's rest position, tangency gap 0.0 px; middle 0.719 px (bar 1.5). From the last decoded frame of clip.mp4: disc bottom 0.45 px from T. States in world.json: {"black": "fixed", "hollow": "resting", "middle": "rocking", "ochre": "resting", "stage": "fixed"}: the middle is still 0.719 px off and marked rocking (its threshold is 0.5 px).
- Causal history (act, tick, consequence, frames), `logs/causal_history.json`:

| act | tick | consequence (event log) | what the decoded frames show (measured) |
|---|---|---|---|
| hand grabs the ochre disc (off screen) | 0 | ochre: idle -> held, owner hand | not visible (disc off screen until tick 28) |
| hand lowers the disc toward the hollow | [4, 48] | held disc follows the grip; the middle swings and knocks its wall 9 times | disc centre fitted in decoded frames follows the logged centre (max error 0.21 px over 188 frames) |
| hand hesitates: draws the disc back out over the black, returns | [56, 70] | disc displaced 15.9 px from the hold point and back; still held | fitted centre at tick 62 is 15.9 px from tick 54 |
| hand opens (let go) | 82 | release accepted by the hollow (radius 135.2 < 189.6, inside); ochre: held -> falling, owner hollow | fitted centre y per tick from 81: 409 411 415 421 430 442 456 472 491 500 505 |
| (none: the law) | 91 | contact with the hollow wall at impact speed 393 px/s, 25.1 px left of the rest point; falling -> rocking | fitted centre at contact tick: (463.3, 504.8) |
| (none: the law) | [98, 114, 129, 144] | rocking: 4 reversals of direction above 1 px | fitted x offsets at reversals: 29.9 -11.8 4.5 -1.7 |
| hand withdraws upward, open | [96, 126] | none on the disc (not the holder; the runtime would reject a move) | hand pixels in frame fall to 0 by tick 112 |
| (none: the law) | 176 | rest: rocking -> resting, 0.24 px from the rest point; saved as world.json | last decoded frame: fitted centre (477.32, 506.57), card rest (477.3, 506.6) |

- Event truth versus narrative effect:

| what the pictures and sound suggest | what the event log says | agree |
|---|---|---|
| a hand lowers a disc into a ring | true: held object moved only by its holder, ticks 4-48 | yes |
| it lets go and the disc drops | true: release at tick 82, free fall 9 ticks, 91 px | yes |
| it strikes the bottom | not exactly: it strikes the wall 25 px left of the bottom point and slides down it; the bottom is reached later, at speed | no |
| it rocks and rests at the bottom | true: 4 reversals, rest event at tick 176, error 0.24 px | yes |
| the knocks heard while the disc is lowered are the disc touching something | no: they are the hanging middle striking the ochre disc's inner wall (contact events on object middle); the ochre disc touches nothing until tick 91 | no |
| the hand decides where the disc ends up | no: the hand only decides where it is let go; the end point is the law's. A first build let go 1.9 px too far out and the hollow refused the release (logged in proof.md) | no |

- Not done: no comparison of original and re-released configurations, no alternate cinematic presentations of the matched execution (cell refuse and turn are assigned that), one household act only.

## Scene checks
- Source shot: 60 distinct frames of 60 (measured; bar 36). The cup is on the dish by about frame 16; the rest is her hand leaving and her head bending in.
- Fall and rocking: release tick 82, contact 91, rest 176, cut to WIDE at tick 160; 93 distinct frames from release to rest; largest step 18.87 px per tick (continuous, no flip) (measured).
- Size at release (measured): ochre disc diameter 0.479 of frame width; the hand covers 0.104 of the frame's area and about 0.4 of its width. By area the hand is under a third.
- Reserved zones (measured): rendered frames, 2 px edge, 6 levels: 0 bad pixels in 216 frames. Decoded mp4, same test: 31922 bad pixels in total (worst frame 384); with a 3 px edge 11161, 4 px 5495. These are codec ringing and chroma bleed 2–5 px inside the edges, not content; the bar as written is **not met on the mp4**. Amendment proposed.
- Sound (measured, not auditioned): continuous, lowest 250 ms window -37.9 dBFS; all foraged; nothing synthesized. No hand-on-paper slide was made. The bed's own faint handling bumps are not aligned to anything on screen.
- Silent textless frame run: `logs/silent_run.jpg` (20 frames, no type, no sound). Perceptually judged by the maker only: a hand carries an ochre ring down into a black ring, opens, the ring is lower in each following frame, tilts its middle, and ends at the bottom. No stranger has been asked; that is the critic's and reader's job.
- Format (measured): 960x960, 24 fps, H.264 + AAC, 276 frames, 11.5 s, 1265491 bytes.
- No SAM model is installed: mattes are hand-drawn polygons refined by cv2.grabCut, declared in `layers/hand_rig.json`.
