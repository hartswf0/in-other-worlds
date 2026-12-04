# Plan — card 01, The Threshold

Read `reading.md` first. The frozen bar is `plan.json`. Geometry and colours: `ref/geometry.json`.

## Thesis

Two shapes lying apart do not show which is in front. Push one into the other and the overlap has to be decided.
The film performs that decision both ways with real bodies cut from old films: once nothing opens, once a place opens
that belongs to neither side and is kept empty. A man knocks at the wrong edge the whole time. Things could be
otherwise, and for some of the people in the picture they are.

## The defining beat

**The cut back (about 0:19).** A boy from a 1940 film, drawn only in outline because he stands inside the outlined
circle, leans on its rim and pushes it into the black disc. The rim goes under the black and is lost. He has pushed
as far as he can and nothing has happened. Hard cut: the exact first frame again. He pushes again, the same push. This
time the black gives way and a lens of bare paper opens between the two shapes. All sound drops out for half a second.
On the far side of the disc the man is still knocking.

If this beat does not land from frames alone, nothing else rescues the film.

## The stage (shared by every cell; do not vary it)

- 960×960, paper `(251,243,234)`. Black disc fixed at centre `(407.6, 404.1)`, radius `228.9`. **The disc never moves,
  scales or opens in any frame of the film.**
- Ring: 4 px black line, radius `216.7`. Apart position centre `(900, 397.1)`; registered position `(621.3, 397.1)`.
- The lens exists only as `disc ∩ ring_interior` when the world state says `ring_in_front = true`. It is drawn by
  nobody; it is what is left when the disc is held out there. The disc's lost edge is redrawn as a 4 px line on the
  lens's right side, as on the card.
- **How a body is shown depends on where it is** (computed per pixel from the body's matte, every frame):
  - on the paper field or inside the black disc: the photographic cut-out, original greys, no toning;
  - inside the ring's interior (outside the lens): only its contour, a drawn black line of the ring's weight, taken
    from the matte outline of that frame;
  - inside the lens: nothing.
- Sound follows the same rule: a body inside the lens makes no sound; when the lens opens the whole track is silent
  for 12 frames.
- Locked camera. A cell may use at most one closer camera station, rendered at full resolution (not an enlargement).
- No type before the end card. No dissolves anywhere: every transition is a cut.

## Footage the plan rests on (foraged and looked at; sheets in `sources/sheets/`)

| id | film | what is in it | used for | sound |
|---|---|---|---|---|
| 9199c819 | Door to Heaven, The (1941), 640×480, 21.4 s | a man in hat and dark coat, back to us, hammers with fist and flat hand on a white door that stays shut; turns his head | cell 1 and coda: the knocker | none |
| 46874a7c | Let Yourself Go (1940), 320×240, 10.9 s | a boy in a striped shirt, back to us, full figure, slides tall wall panels sideways with both hands; plain walls behind | cell 2 and cell 4: the pusher | yes |
| cd47717f | [Amateur films: Ivan Besse collection: Britton, South Dakota 1938–39] (Part I), 5.1 s | a small child puts a hand flat on a black door, then turns and looks at the camera, hand still on the door | cell 3: the one who stays | none |
| 03ee79a6 | Brooklyn Goes to San Francisco (1947), 8.4 s | two women, one in a dark dress and one in a light dress, walk away from us side by side on a sunlit pavement and drift apart | cell 3: the two who are called | none |
| a11ba534 | Valley Town (1940), 3.7 s | a steam whistle on a factory roof | cell 3: the call (sound only) | yes |
| 55c605ed | Century of Progress Exposition: Wings of a Century (1933), 29.7 s | a man climbs a tall ladder and dives; body dark against open sky | cell 4: the falling body | silent track |
| bb5ffe06 | The Electric House (1922), 7.2 s | a panelled door shutting | reserve | none |
| 6eb03e7f | Formations (1936), 13.8 s | model cars at a crossroads from above | reserve (second body for the transfer test in cell 4) | yes |

Archive pages and source times are in `plan.json` under `footage`. Queries were hints; these were chosen by looking.
Makers may substitute a shot only by looking at a contact sheet and recording why in `amendments.md`.

## Timed shot list (64 s)

Every picture element is FORAGED (cut from the shots above) or HANDMADE (drawn in code: disc, ring, contour lines,
paper). Every sound is FORAGED (archive optical track) or HANDMADE (synthesised from noise and resonators in code).

### 0:00–0:12 · Cell 1 · KNOCK — the disc that stayed shut
- **Seen.** Paper. The black disc. Far right, the ring, apart from it. A large man (FORAGED, hinged cut-out built
  from 9199c819: hat-and-head, torso, upper arm, forearm-and-fist) rises from the bottom-left of the frame, back to
  us, partly out of frame, as big as the disc. He looks at the black edge. He raises his fist. Three knocks on the
  rim, each at a different place along it; the third with the flat of the hand. The fist stops dead at the edge every
  time. He leans his head to it. Nothing. His arm comes down. He holds. One cut to a close station on fist and rim for
  the second knock.
- **Heard.** HANDMADE: three dead knocks (short noise burst through a low damped resonator; no ring, no room),
  cloth movement. FORAGED: very low optical-track hiss from 46874a7c as the bed.
- **What must be true.** The fist never enters the disc. The disc does not change.

### 0:12–0:26 · Cell 2 · TWINS — the same push, twice
- **Seen.** The boy (FORAGED, 46874a7c, frame-by-frame mattes) walks in at the right edge as a photographic cut-out,
  steps across the ring's line and from that step on is only a contour. He puts both hands on the inside of the rim
  and pushes; the ring moves left in steps, eight per second, with his weight. **Run A:** the rim reaches the disc and
  goes under it; he pushes to the end; the overlap is black; he lets his arms drop. **Hard cut to the first frame of
  the push, identical.** **Run B:** the same push; where the rim meets the disc the black is held out and the lens
  opens as paper; the disc's lost edge stays as a line. The man, far left, is in both runs, unmoved.
- **Heard.** HANDMADE: a paper scrape with each step of the ring, footfalls. Run A ends on a dull stop. Run B: at the
  first frame of overlap everything cuts to silence for 12 frames.
- **What must be true.** The two runs start from the same pixels and the same pose list. Only `ring_in_front` differs.

### 0:26–0:40 · Cell 3 · CALL — who crosses
- **Seen.** The mark as on the card. Inside the disc, low down by the lens's left edge, the child (FORAGED, cd47717f),
  clipped by the disc as by a window. Inside the disc, further in, the two women (FORAGED, 03ee79a6) seen from behind.
  The whistle. The child puts a hand flat on the edge of the lens. The women walk toward the lens together. At the
  edge the one in the dark dress slows and stops; the one in the light dress goes on into the lens and is gone. A
  beat with nothing. She comes out on the ring side as a contour only. The whistle again, the same sound. The contour
  woman turns and walks on; the dark-dressed woman does not move; the child turns its head and looks straight at us,
  hand still on the edge.
- **Heard.** FORAGED: the steam whistle from a11ba534, twice, the same samples. HANDMADE: footsteps; hers stop while
  she is in the lens and come back thinner on the far side.
- **What must be true.** Who goes and who stays is decided by a runtime with declared guards and utilities, and the
  frames are rendered from its trace. A joint crossing that lacks one participant does not happen.

### 0:40–0:54 · Cell 4 · LAW — falling otherwise
- **Seen.** A rough-cut scrap of 1933 sky with the diver in it (FORAGED, 55c605ed, cut frame by frame) dives from
  high in the disc, falls, reaches the lens and is gone, comes out in the ring as a contour and keeps falling the
  same way, down through the ring's bottom line, becoming photograph again as it leaves, and out of frame. The boy
  (contour, inside the ring) sets his hands on the rim and walks it round: the ring turns. A turned circle looks the
  same. The diver dives again, the same frames. This time, on the ring side, he falls another way. During the falls
  the camera drifts a few pixels; the disc, the ring and the lens lie at different depths and the lens changes shape
  slightly as the planes slide.
- **Heard.** HANDMADE: air on the fall (filtered noise scaled by speed), nothing in the lens, the same air on the far
  side placed by depth. Scrape as the ring turns.
- **What must be true.** One simulation, one law per region, the ring's law turned by the angle the boy turned it.
  The outcome classes were written down before the sweep.

### 0:54–1:04 · Coda (montage editor)
- **Seen.** Cut. The mark exactly as on the card, the lens empty, the ring side empty. The man, bottom-left, as he
  was. He raises his fist and knocks once more at the same place. It stops at the edge. He holds. Cut: the man is
  gone; the mark alone; the card's own type, taken from the plate, below it. Hold four seconds.
- **Heard.** One dead knock. Then nothing.

## Aesthetic target, sampled from the card

- Paper `(251,243,234)`; black `(28,28,26)`; the lens on the plate reads `(249,240,226)`.
- Two shapes, one line weight, a great deal of paper. Flat. No shadows, no grain added, no vignette, no glow.
- The only texture is the archive film itself inside the cut-outs, in its own greys, at its own resolution enlarged
  without sharpening.
- Cut edges may be slightly rough, like scissors. The sky scrap round the diver is deliberately a scrap.
- Stepped movement (8 poses a second for objects, 12 for figures) held on 24 fps. Holds are part of the acting.
- Type only in the last four seconds and only the card's own.
- Ochre, green and red are not used: this card does not carry them.

## The swarm of swarms

Four cells and a montage editor. Each cell is a different operation on the same stage:

1. **KNOCK** probes a boundary and is refused (collision and contract).
2. **TWINS** forks one state on a hidden value (compositing order).
3. **CALL** lets agents with different stakes answer the same signal (choice and refusal).
4. **LAW** changes a rule and looks for an outcome nobody listed (dynamics and discovery).

Assignments, proofs, what is not enacted, the bar and the reader questions are in `plan.json`.

Each cell works in `cells/<name>/` and delivers `scene.mp4` (960×960, 24 fps, with sound), `trace.json` (the executed
state the frames were rendered from), `proof.json` (its tests, with evidence labels), `ledger.json` (every source
shot, matte method, transforms) and `notes.md` (what was run, what was not, in plain words).
