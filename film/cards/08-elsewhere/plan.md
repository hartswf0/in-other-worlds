# Card 08, The Elsewhere: plan

Director, 2026-12-04. Read `reading.md` first. The bar, cells and assignments are frozen in `plan.json`, with `stage.py` and `ref/geometry.json`. Propose changes in `amendments.md`.

## Thesis

A room has a green wall at its far end, and in the wall a round place that is shut and in use. People clear it and slide the cover off. What is behind is the one part of this film where nothing was recorded, and the film keeps it that way: a child cannot reach it, a grown hand that goes in is cut off at the wall and comes back empty, and the only thing ever seen in there is a handmade ochre dot that does not fall as things in the room fall. Everyone turns to look. The camera goes up the room as far as the wall, the recorded world drops out of the frame behind it, and it stops, because past the wall there is no footage to stand on. What is left is the card: a wall, an open place, one possible thing.

The opening is not a picture of emptiness. It is a rule the renderer enforces (`stage.py`, the law of the elsewhere), and the people and the camera run into it.

## The defining beat

Cell B, about 20 to 25 s. In close-up a hand takes one seed out of a pan. Cut to the wall: the hand carries the seed to the round opening and goes in. The fingers and the seed are cut off at the wall as they pass it, a little more each frame, for at least a second. The hand comes back out whole and open, with nothing in it. The opening is paper.

Just before it, a small child has reached up at the same wall and fallen short.

## The stage (frozen, `stage.py`)

A multiplane stage in elevation. World x, y are card pixels on the wall plane; d is distance in front of the wall. d > 0 is the room, d = 0 the wall, d < 0 the elsewhere. The camera always looks square at the wall; `scale = F / (D - d)`. `stage.CARD` (D = 1000) is the card's own framing and reproduces `ref/card.png` to a mean difference of 4.0 per channel. The floor line is world y = 310 at every depth. The round shutter slides left along the wall: `shutter = 0` shut, `1.0` clear, `1.5` parked outside the card framing. The dot lives on a plane 120 px behind the wall. No camera comes nearer the wall than `D_MIN = 1000`.

`stage.absence_report(frame, cam, shutter, dot)` counts pixels in the uncovered opening that are not paper and not the dot. It must return 0 for every frame of the film from the first uncovering to the end. That means no standee may overlap the uncovered opening on screen from any station: stand them to the sides and below.

## Timed shot list (56 s, 24 fps, cuts only)

| time | cell | what is seen | what is heard | material |
|---|---|---|---|---|
| 0.0 - 2.5 | A room | Medium-wide at the wall. Paper. The green square, whole: the round shutter is shut, its seam an ink line. Against the wall to the left stands a tall module (bookshelf, cut from *Let Yourself Go*); in front, furniture chosen by the score (wicker chairs, sofa). A boy seen from behind walks to the wall. | Room sound from the *Let Yourself Go* clip if it carries no speech; otherwise a foraged room ambience. Footsteps. | Wall, shutter, rail HANDMADE (stage). Boy, shelf, furniture FORAGED, cut out frame by frame. |
| 2.5 - 5.0 | A | Medium on the boy (at least 500 px tall). He sets his hands and pushes left. The shutter moves a few pixels, meets the shelf, bounces back and settles. He stops. | Handmade low rumble that starts after his hands move, a knock at the contact, decay. | Shutter motion HANDMADE: spring and damper driven by his tracked hand. |
| 5.0 - 8.0 | A | Wide. He goes to the shelf and pushes it left along the wall in stepped moves, about 8 poses a second, out of the shutter's path; the furniture is slid aside the same way. Rigid slides and snaps, no easing. | Stepped scrapes, one per pose. | Module moves HANDMADE transforms on FORAGED cut-outs. |
| 8.0 - 13.0 | A | Close on his hands and the shutter's edge (edge and hands fill at least a third of the frame). The same push. Now the shutter rolls: a crescent of bare paper opens along the rim and widens continuously with his hands. Cut wide: the shutter coasts to its park, overshoots, settles. The opening is whole. He lets his arms drop and stands still for a full second. | Rumble rising with speed, a soft stop, then the room, quieter than before. | As above. |
| 13.0 - 17.5 | B reach | Medium, slow lateral glide of the camera (near things slide more than the wall). A toddler stands under the wall, reaches up as high as he can, palm flat on the paper below the green; his fingertips stop well short of the rim. He turns round and looks straight at us, frowning. | Room. A small palm slap, handmade. | Toddler FORAGED (Ivan Besse amateur film, 1938), cut out frame by frame. |
| 17.5 - 20.5 | B | Close. A grown hand, the one colour photograph in the film, reaches into a pan of pale seeds and takes one. Hand and pan fill at least a third of the frame. | Seeds rattling in tin: from the clip if clean of music, else handmade. | Hand and pan FORAGED (*Victory Gardens*), cut out frame by frame, own colours. |
| 20.5 - 25.0 | B | Medium at the wall, glide continues. The hand carries the seed up to the opening and reaches through. Past the wall plane it is not drawn: fingers and seed are cut off at the wall, the cut advancing as the hand goes in. Hold. The hand withdraws, fingers reappearing, open and empty. | Room only. Nothing sounds when the seed is let go. | Hand FORAGED. The clip at the wall is the law in `stage.py`, not a wipe. |
| 25.0 - 27.0 | B | Wide. The opening: paper. Nothing. | Room, thinner. | Stage. |
| 27.0 - 29.0 | C drift | Close print, full frame on paper: a boy's eyes, lids lowered; they lift. | Room. | FORAGED (*A Place to Live*, 1948), laid as a rectangular print. |
| 29.0 - 33.0 | C | The opening, three-quarters of the frame. At the place where the seed crossed, at least a second after the hand left, a small ochre dot is there. It does not drop. It moves on a slow curve made of two motions in a 3:2 relation: down toward the bottom of the opening, where a fallen thing would lie, and away again. | Two handmade sine tones a fifth apart (3:2), entering one after the other, beating as the dot's two motions go in and out of step. Room under them. | Dot HANDMADE. |
| 33.0 - 35.0 | C | Close cut-out on paper: a girl in a headscarf lifts her face and looks up (face at least a third of the frame). | Tones continue. | FORAGED (*Duck and Cover*, 1951, 1440 x 1080 source). |
| 35.0 - 38.0 | C | The opening. The dot passes back through the place it started, swells to its full size, and climbs to the upper right, slowing. | Tones draw together. | HANDMADE. |
| 38.0 - 40.0 | C | Cut-out on paper: a man beside the girl throws his arm up and points, up and to the right. | Tones settle to one. | FORAGED (*Duck and Cover*). |
| 40.0 - 52.0 | D approach | CUT to the far end of the room (`WIDE_ROOM`). The wall is small and far, the dot hanging in it. Between us and it, to the sides of a clear aisle, people stand with their backs to us, looking: the boy, a row of men in hats and coats. Sheets of tracing paper hang across the room at three depths, so the wall is pale. One unbroken move forward for twelve seconds, straight down the aisle. Each paper sheet we pass leaves the wall greener; the people slide down and outward and leave the frame one after another; the parked shutter leaves last. The move stops at the card's framing and cannot go on. | The room sound thins as each group of people leaves the frame and is gone when the last has left. One handmade sine rises slowly through the whole move (the *Wavelength* device) and arrives on the settled tone. | Watchers FORAGED back views (boy from *Let Yourself Go*; crowd from *Winter in Den Haag*, 1922). Sheets, wall, dot HANDMADE. Camera path is a program. |
| 52.0 - 56.0 | editor | CUT: the same frame with the card's type in the card's positions. Hold four seconds. | The tone rings and ends with the last frame. | Stage; type from the plate crop (`stage.card_type`). |

## What to look for in the archive (looked at, on contact sheets in `frames-director/`)

Text search of the cache finds almost nothing literal (queries describe moods), so these were chosen by looking at frames.

| use | clip id | film | clip seconds | what is there |
|---|---|---|---|---|
| the boy who opens the place | 46874a7c | *Let Yourself Go* (1940) | 0.0 - 8.2 | A boy seen from behind slides wall panels of a modular room three times: hands flat on the panel, weight into it, the panel travelling. 320 x 240. Clip audio marked "sound": check for narration before use. |
| modules | 46874a7c | same | 8.7 - 10.5 | Sofa, cushions, bookshelves; a woman handling cushions. |
| modules (reserve) | 46cd8d58 | *Amateur Film Children Playing Near Hudson* | 0 - 7 | Two wicker chairs on a lawn, seen from behind. |
| the child who cannot reach | cd47717f | Ivan Besse collection, Britton, South Dakota (1938) | 0.5 - 5.0 | A toddler reaches up a dark door, palm flat, then turns to the camera. Silent. |
| the hand and the seed | 4f70731f | *Victory Gardens* | 0.0 - 9.4 | A hand takes pale seeds one at a time from a tin pan and sets them in a furrow. Colour. Audio is music: do not use it. |
| eyes | 3f308fbb | *A Place to Live* (1948) | 0.6 - 4.7 | A boy's face, full frame; lowered lids lift. Audio is music: do not use it. |
| looking up, pointing | 6389c954 | *Duck and Cover* (1951) | 4.2 - 5.6 and 8.5 - 9.9 | A girl in a headscarf looks up; a man beside her points up and to the right. 1440 x 1080, no audio. |
| watchers from behind | 3d19d212 | *Winter in Den Haag / IJs in Den Haag* (1922) | 0 - 2.9 | A row of men in hats and coats, backs to camera, watching. About 70 frames: play once through or hold, never loop under 24 distinct frames. |
| watcher walking away (reserve; 1971, rights weaker, avoid unless needed) | 7bc4f94d | *FIVE ARTISTS* (1971) | 0 - 9 | A woman seen from behind walks away across a plaza. |
| room ambience (reserve) | 233bd201, b15862e9 | *Under Western Stars*; *Allegheny Portage Railroad* (1993) | 53 s; 44 s | Long "sound" clips with the lowest speech-band energy in the cache. Inspect spectrograms for speech before use. |

Credit every shot as `{title, author: "via movingimagearchive.com", license: "Rights as listed by movingimagearchive.com (largely public domain); not independently verified", source_url, start, end, used_as}`; *Duck and Cover* is a US federal civil defense film and may be credited as public domain.

No SAM model is installed. All cut-outs are cv2.grabCut with hand-set rectangles and scribbles, refined frame by frame, with alpha matting at the edge; say so in each cell's ledger.

## The aesthetic target

Sampled from `ref/card.png`: paper (250, 242, 231), green (30, 78, 67), ochre (194, 144, 47), ink (21, 19, 12).

A long plain room drawn on paper with almost nothing: a flat green slab at the far end, an ink line for a rail, and photographic cut-outs standing in it like figures in an architect's model. Hard edges, no cast shadows, no gradients, no grain, no tint; photographs keep their own greys (and the hand its own colour). The handmade parts move like a model being worked: rigid slides, stepped poses, snaps, holds. The people move as they were filmed. Depth is real multiplane depth: planes at stated distances, scaled by `stage.scale`, with paper sheets between that are passed, not faded. The only thing in the film that moves smoothly and without weight is the dot.

This is not the disc-and-cutout tableau of cards 01 and 02. The mark is not on screen until people make it, the film is seen along a room rather than across a table, and its one long shot is a move in depth.

Type appears once, in the last four seconds, where the card carries it.

## Sound

Continuous. Foraged room sound first; handmade (synthesised in code, ledgered) for the shutter, the tones and the rise. No speech, no music from the clips, no stretch of a second or more used twice, no silence over half a second. Nobody here can hear it: sound claims are measured (spectrogram, autocorrelation) and labelled so.

## Cells

Four cells and the editor. See `plan.json` for each cell's SCIONs, task and proof.

- **A room** (0 - 13 s): clear the place and slide it open. Niu Lai 114, Secondary Dynamics 41, S203 Fun Palace, S061 House of Dust.
- **B reach** (13 - 27 s): two bodies try the opening. Multiplane Parallax 44, S208 Affordance Probe, S038 Negative Instance Bench, S039 Occluded Object Foundry.
- **C drift** (27 - 40 s): the dot, and the faces that follow it. Whitney 6, S119 Library of Babel, S252 Unresolved Interactive Fiction.
- **D approach** (40 - 52 s): one move up the room to the wall. Norstein 5, S125 Duration and Attention, S124 Nonhuman Camera, S010 Movie Map.
- **Editor** (assembly, 52 - 56 s ending, sound continuity): backbone only.

Handoffs: A ends with `shutter = 1.5`, boy standing clear of the opening. B starts from that state and ends with the opening empty; B writes `cells/reach/handoff.json` (the wall-plane point where the seed crossed, the frame it crossed, and S039's three candidate fates). C starts from that point and ends with the dot at `stage.dot_world()` within 0.5 world px, speed under 0.5 screen px per frame, and writes its residual motion to `cells/drift/handoff.json`. D starts from that state. Each cell runs a silent, textless frame run past a fresh reader before handing over.
