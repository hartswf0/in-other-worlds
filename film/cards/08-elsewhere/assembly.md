# Card 08, The Elsewhere: assembly (repair r1)

Made by `build/hand.py` and `build/film.py`. 56.0 s, 1344 frames, 960 x 960, 24 fps, H.264 + AAC, 4.7 MB (measured). Every shot change is a cut. Type first appears at frame 1248 = 52.00 s (measured on the decoded file). Nothing was watched at speed or heard; picture judgments are from still frames. No fresh reader was run by the editor.

This is no longer the four cells joined as delivered. The room is the cell's render with one passage re-rendered; the reach is re-made by the editor; the drift's stage frames and the whole approach are re-rendered by the editor with the cells' own code.

Ledger IDs are the first eight characters of the archive clip id (`credits.json`, `ledger.json`); H = handmade.

| time (s) | frames | what is on screen | ledger | SCIONs enacted there |
|---|---|---|---|---|
| 0.00-1.46 | 0-34 | WIDE: shut wall, shelf against the cover, boy comes along the wall | 46874a7c; H stage, rail | B114, S061, S203 |
| 1.46-3.00 | 35-71 | MEDIUM: he pushes; the cover moves 5 px, knocks on the shelf, returns | 46874a7c; H engine | B41, S203 (R1: conflict with M1) |
| 3.00-9.58 | 72-229 | WIDE: four pushes carry the shelf one slot each; he steps back to the cover in six poses (frames 212-229, editor) | 46874a7c; H | B114, B41, S203 |
| 9.58-11.33 | 230-271 | CLOSE: the same source frames; the cover goes, a paper crescent opens | 46874a7c; H | B41 |
| 11.33-13.38 | 272-320 | WIDE: cover runs to the park, overshoots once, rests at 1.5 | 46874a7c; H | B41, B114 |
| 13.38-16.88 | 321-404 | lower half of the opening; the toddler, 367-415 px high, raises his arm up the wall, puts his palm on it, looks round frowning. His highest point stays 67.7 world px below the rim (measured) | cd47717f; H stage | S208 (the body's reach against the opening, measured), S038 (absence count per frame) |
| 16.88-19.38 | 405-464 | CLOSE: a bare arm comes in from the right over paper with a handful of earth in its open palm; arm and hand 296-324 px high | 67cff112; H | B29, B31 (editor cut), S208 |
| 19.38-24.79 | 465-594 | the hand goes into the opening from the right at mid-height and is not drawn past the rim (up to 104.5 world px inside); it comes out turned over, fingers hanging, nothing in it, waits, leaves the frame; the opening is bare for 0.75 s | 67cff112; H | S038, S208, S039 (refusal only: nothing behind the wall is completed) |
| 24.79-26.00 | 595-623 | the bare opening, further back | H stage | S038 |
| 26.00-28.00 | 624-671 | print: a boy's lids lift | 3f308fbb | (cut-in) |
| 28.00-33.25 | 672-797 | opening empty for 36 frames, then one ochre dot, whole on one frame; it sinks and swings | H stage, path | B6, S119, S252 |
| 33.25-34.29 | 798-822 | girl looks up, gaze going right (mirrored) | 6389c954 | B29 cut-out (cell) |
| 34.29-38.50 | 823-923 | dot passes its first place and climbs to the upper right, one radius throughout | H | B6, S119 |
| 38.50-40.00 | 924-959 | man and girl look up; he points up and right | 6389c954 | B29 cut-out (cell) |
| 40.00-52.00 | 960-1247 | one move from the back of the room to the card framing, past the backs of a woman (gone by 42.7 s) and a row of people (gone by 45.8 s); the parked cover leaves last (51.2 s) | 3d19d212; H scene, camera | S124, S125, S010, B44 as plane scaling only (the cell files it under B5) |
| 52.00-56.00 | 1248-1343 | the same frame with the card's type; nothing else | H stage; type: plate V057 (credited) | editor |

Sound, one track (measured, not heard):

| time (s) | foraged, all cut above 350 Hz | handmade |
|---|---|---|
| 0-13.4 | acefc60e clip s 0-13.4 | cell room: room noise, rumble, scrape, knock, four clicks, soft stop |
| 13.4-26.0 | 233bd201 clip s 1.5-14.2 | room noise continued (to the end); two palm slaps at 13.96 and 15.83 s |
| 26.0-40.0 | 233bd201 clip s 40-53, opened at 28.0 s for clip s 28.6-29.65 | 220 Hz from 29.5 s, 330 Hz joins and dies |
| 40-52 | 233bd201 clip s 16.5-28.5, stepping down as the woman, the row and the cover leave | 220 Hz let go over 1.2 s; sine rising 110 to 220 Hz |
| 52-56 | acefc60e clip s 14-18, falling to nothing | 220 Hz held 2 s, then down to nothing at the last frame |

No foraged stretch is used twice. The r0 seed ticks and paper rustles are gone with their pictures.

## What changed from r0, against the review

- The hinge is re-made: a nameable thing (a handful of earth) in an open palm, shown close, goes into the opening through its side at mid-height and the hand returns without it, leaving inside the shot. The pan, the print insert and the 4 px seed are gone.
- Toddler: 38-43 percent of frame height (was under 20), rim in frame above him, source frames 26-130 (arm up the wall before the turn).
- Approach: no paper sheets, no boy standee; full colour from the first frame. Veil conditions no longer apply.
- Drift: the dot has one radius (15.568 world px) in every frame; 36 empty frames are held before it appears; the girl is mirrored to look the way the dot goes.
- Room: the boy's return is six stepped poses in 18 frames instead of three jumps in 9.
- Sound: foraged tone below 350 Hz and handmade room noise run under the whole film.
- Credits: the plate is credited; licence strings say what is and is not known; used spans are given.

## Not repaired

- The boy's hands are mid-disc, not at the cover's edge, and the medium shot was not re-framed.
- The returning hand is palm-down with fingers curled, not an open palm: the source has no empty open palm. The turn-over is the filmed turn run backwards.
- The couple at 38.5 s still look up and to the left before he points.
- Three shots exceed 5 s besides the approach: shelf pushes 6.58 s, hand 5.42 s, first dot shot 5.25 s (A2 fails).
- The folder outside .gitignore is over 50 MB with two checkpoints (A3 clause fails; no wav is outside sources/).
- From 45.8 s to 52 s the approach shows only the wall, the cover and the dot.

## Handoffs checked (bar.json, `handoffs`)

- Room to reach: shutter 1.5, opening empty (0 non-paper px). The rail and parked cover are not drawn again until the approach.
- Reach to drift: there is no seed and no crossing point any more. Earth goes in at the right side of the opening; the dot is first seen low in the middle, 124 frames after the last frame with any arm in it. No fate is chosen and nothing links them on screen. `cells/reach/handoff.json` describes the r0 seed and is superseded for the film.
- Drift to approach: dot 0.027 world px from its place, same radius on both sides.
- Approach to ending: the approach's last frame equals the bare card frame (0 grey levels).

## Editor's backbone SCIONs

- B29 GrabCut: run by the cells and by the editor on 37 frames of the arm (`build/hand.py`). B31: 1 px feather on the alpha only; no matting solve. B30 SAM 2: not run, no model installed.
- B54, S183: `ledger.json`, `credits.json`. S215: `chain.json`. S273: `build/bar.py`, `bar.json`, `bar.md`. S274: `briefs.json` (briefs as issued).
- S198: two control pairs in `controls/` (r0 renders) and `s198.json`. The blind comparison was not run.

## Cast SCIONs not enacted, or enacted only in part, and why

- B30 SAM 2: no model installed.
- B5 Yuri Norstein: not enacted in r1. Its tracing-paper sheets were removed from the approach; what remains is plane scaling.
- B44 Multiplane Parallax: in r1 only as planes scaled by depth in the approach; the reach's tilted plane and pan are gone.
- B31: no closed-form matting solve.
- S039: only its refusal clause (nothing unseen is completed). The cell's candidate set concerned the r0 seed.
- S252: the cell's identity record concerns the r0 seed and the dot; the film now shows earth, and no new record was written. The dot-arrives-whole rule still holds.
- S119: Borges's text space is not built; 18 addresses of the opening are (cell drift).
- S124, S125, S010: run by cell approach on its r0 scene; the camera program is reused unchanged, the map and measurements were not re-run on the r1 frames.
- S203, S061: the historical projects are not reconstructed (cell room runs their rules).
- S208, S038: the cell's probe and bench describe the r0 hand; in r1 the editor measured reach height, depth of entry and the absence count per frame (`editor/reach_log.json`) but did not re-run the vision-only judgment or the detector bench.
- S198: built, not run on readers.
