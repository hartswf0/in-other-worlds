# Cell drift (film 27.0 to 40.0 s): proof

Maker's record. Labels: **measured** (from rendered frames or decoded samples), **structurally verified** (from the code and state that drew them), **perceptually judged (from frames)**, **unknown**. Nobody has seen this run in real time or listened to it. Numbers are in `proofs.json`; rerun with `build/cut.py, render.py, sound.py, babel.py, world.py, verify.py, ledger.py`.

## What is on screen

| shot | film s | what |
|---|---|---|
| A_eyes | 27.00 - 29.00 | a rectangular print on bare paper: a boy's lowered lids lift (*A Place to Live*, 48 distinct source frames) |
| O1_opening | 29.00 - 33.25 | the wall and the open round place, empty for 12 frames; at 29.5 s a small ochre dot is there, low in the opening; it sinks, swings left and right, and comes up again |
| G_girl | 33.25 - 34.29 | cut-out on bare paper: a girl in a headscarf looking up, her gaze travelling to the left (*Duck and Cover*, 25 source frames) |
| O2_opening | 34.29 - 38.50 | the dot passes through the place it was first seen (35.17 s), swells, and climbs to the upper right, slowing |
| M_man | 38.50 - 40.00 | cut-out on bare paper: a man and the girl beside him look up; he throws his arm up and points up and to the right (36 source frames) |

Sound: room (foraged, low-passed) throughout; from 29.5 s a 220 Hz sine; from 30.5 s a 330 Hz sine joins and the two swell at the dot's own two rates; the 330 Hz tone dies away and 220 Hz is left.

## B6 Whitney Harmonic Motion

**What was done that is this SCION.** `build/path.py` is an oscillator bank with a stated time base and coordinates: x oscillator 0.4 Hz, amplitude 11 card px, phase 0; y oscillator 0.6 Hz (3:2), amplitude 11, phase pi; one envelope `exp(-(t/6)^3)`; a slow hand-set carrier that is not an oscillator. The same two oscillators, 550 times faster and with the same phases, are the two tones (220 and 330 Hz), and at picture rate they set the tones' loudness. The numerical invariant is the 3:2 ratio; the thing left to viewing is whether the dot reads as weightless.

| test | result | label |
|---|---|---|
| two spectral peaks in the dot's tracks in a ratio of 1.5 within 3 percent | x 0.4043 Hz, y 0.6035 Hz, ratio 1.493 (0.5 percent off). Dot centroid tracked in 252 rendered frames (dot-only strip at the CARD station), velocity, Hann window, FFT | measured |
| the track in the clip is that track | centroid against state: at most 0.96 px over the 191 clip frames that show the dot | measured |
| tones a fifth apart | 220.01 and 329.96 Hz in the decoded AAC track, ratio 1.4998 | measured |
| picture and sound in step | the 330 Hz band is loudest at frames 60, 99, 137 after onset; the dot is lowest in its swing at frames 60, 99, 136 | measured |
| no step over 6 screen px | largest 5.33 px at the D = 1000 stations used, 4.20 px at stage.AT_WALL | structurally verified |
| rim clearance at least 2 world px | least 18.5 px in the clip, 16.6 px at CARD over all dot frames | structurally verified |
| starts at seed size, no sooner than 24 frames after the last seed pixel | radius 8.73 card px (equal-area radius of the 9 x 7 px seed patch at 2.2 world px per source px); 165 frames after | structurally verified / measured |
| down to the lower third, back through its start, swell, arrive | lowest y 197.0 (lower third begins at 170.7); passes its start exactly at cell frame 196 (35.17 s); radius 8.73 to 13.9 between 35.17 and 37.77 s; within 0.5 world px from cell frame 294 (39.25 s); at the last frame 0.027 world px from stage.dot_world(), speed 0.03 screen px per frame | structurally verified |
| never at rest before 38 s | at 38.0 s it is 17.8 world px away, moving 1.85 screen px per frame | structurally verified |
| sparse, dense, release | sound: 330 Hz band -54 dBFS in the first second, -34 dBFS from 1 to 6 s, -47.5 dBFS from 8.5 s; 220 Hz steady near -28 dBFS. Picture: 12 empty frames, then two-component motion, then the carrier alone | measured |

**What failed or was not done.**
- By speed the picture does **not** go sparse, dense, release: the dot starts from rest but its mean speed is highest in its first second (3.6 screen px per frame), then 2.9, then 1.0. The progression holds in the sound and in the count of active components, not in speed. A decaying envelope cannot give a rise.
- The carrier is hand-set, not harmonic. Without it the figure cannot dip to the lower third and stay inside the opening (amendment 7).
- The start is not the crossing point (181, 225), which lies on the rim, but (181, 175), 50 px above it (amendment 1).
- The opening is 46 percent of the frame, not three-quarters; the dot is 46 to 74 px across (D_MIN, amendment 2).
- "Beating" is amplitude pulsing at 0.4 and 0.6 Hz. Two pure sines a just fifth apart do not beat acoustically.
- The dot arrives off screen, under the man's shot; in its last visible frame (38.46 s) it is 9 world px short.
- No independent rhythm critic and no blind reader was run by this maker. Whether the dot reads as floating rather than falling, and the faces as looking at it, is **unknown**.

## S119 Combinatorial Library Navigator

**What was done that is this SCION.** `build/babel.py` gives the opening a finite address book: a grid of pitch 27.8 card px (the card dot's diameter) anchored on the card dot. **Boundary rule:** a grid point is an address if and only if the whole disc of radius 13.9 about it lies strictly inside the ellipse. That gives **18 addresses**, numbered in reading order; the card's address is **5**. Typed records (address, cell, position, lower third) are in `s119_babel.json`. Borges's text space is not built.

| test | result | label |
|---|---|---|
| mapping is one-to-one, no collisions | 18 of 18 round-trip (address to position to address); all positions distinct; least distance between addresses 27.8 (discs do not overlap); every address is reached from positions sampled every half pixel | measured |
| three traversals on the same bounded sample (252 frames, same start, raster and random at the harmonic path's mean speed, visit radius 12 px) | see table | measured |
| harmonic path passes within 12 px of at least two other addresses, one in the lower third | four: 8 (9.5 px), 12 (6.6), 13 (9.8), 15 (0.4); address 15 is in the lower third | measured |

| traversal | addresses visited | revisits | path length px | first frame within 12 px of the card's address | at the card's address |
|---|---|---|---|---|---|
| raster (reading order) | 6 | 1 | 233.1 | never in 252 frames | never |
| seeded random (seed 8) | 7 | 2 | 233.1 | never in 252 frames | never |
| harmonic (used in the film) | 5 | 3 | 234.8 | frame 210 after onset | frame 234 |

Plainly: the book lists every place a dot of the card's size could be, and listing them tells nothing about where the seed is. The harmonic path reaches the card's address because it was aimed there, not because the book was searched; raster and random reach more addresses and learn as little.

**Not done.** Only 252-frame samples; no claim about longer runs. The film shows no grid and no address (they would be drawn lines in the reserved opening).

## S252 Unresolved Interactive Fiction Site

**What was done that is this SCION.** The historical question (the identity of "AIDreams") is not attempted and nothing is attributed to it. Its rule (do not merge identities without evidence; quarantine the unresolved; build only labelled generic probes) is run on the film's own question.

- `s252_identity.json`: two entities (seed, FORAGED; dot, HANDMADE), four candidate identities, three items of evidence for "same" with film frames, **six contradictions** (colour, shape and size, timing, motion law, place and depth, material), confidence not assigned, **status: unresolved**.
- Consequence enforced in the frames: last seed pixel at film frame 543, first dot pixel at film frame 708, a gap of **165 frames**; 0 of cell reach's 336 rendered frames contain an ochre dot pixel; this cell loads no pixel of the seed's source film; the frame before the dot has 0 ochre pixels and the first dot frame has 1686 (a full disc is 1694) at exact ochre (deviation at most 1 per channel). No frame holds both, and none blends one toward the other. **measured**
- `build/world.py`, transcript in `s252_transcript.txt`: header "GENERIC PROBE ... NOT attributed to any historical project". States reached in order: shut, blocked, clear, empty, dot. "push shutter" is refused while the shelf is in place; "reach in" is refused while shut; on a fresh world "reach in", "let go", "withdraw", "wait" and "push shutter" are all refused; "enter" is refused in every state; "is the dot the seed" answers UNRESOLVED. **measured (run)**

**Not done.** No archive search for dated witnesses, since the question here is internal to the film. The text world is not on screen.

## Stage and material

- `stage.absence_report`: not_paper_px = 0 in all 203 stage frames; 0 dots before the onset, exactly 1 in every frame after. **measured.** Before a ring of Lanczos ringing outside the dot was reset to paper the count was up to 3 px (amendment 6).
- Cameras: two fixed stations at D = 1000. The parked shutter is out of frame. The cut-ins show no wall.
- Cut-outs: cv2.grabCut, frame by frame. Girl: hand-set polygon on the first frame, then seeded from the previous matte, with hand-set background boxes. Man: a hand-set 28-point skyline at seven key frames, interpolated, GrabCut deciding the band. **No SAM model is installed; B30 was not run. B31 is a feathered matte, not a matting solve.**
- Distinct frames: 48, 91 (of 102: the first 12 are the empty opening), 25, 101, 36. No frame is held or repeated in a cut-in. Every change of shot is a cut. **measured**
- Sound: 13.0 s, no 100 ms window below -43 dBFS, energy above 500 Hz 0.003 percent, room window 40.0 to 53.0 s of the clip (cell reach used 1.5 to 15.5 s). **measured**

## Weak points, judged from frames

- The man's matte is rough: his hair is nibbled in some frames and pieces of fence cling beside the girl's scarf and by the pointing hand. The figures are soft (1.7 times enlargement).
- The girl's close-up is one second and she looks up for only its first quarter before her gaze goes left.
- The pointing arm is up for the last 0.4 s only.
- Two fixed views of a small dot for 8.5 s; the motion is the whole event.
