# Card 08, The Elsewhere: assembly (checkpoint r0)

Made by `build/film.py` from the four cells' raw frames and sound. 56.0 s, 1344 frames, 960 x 960, 24 fps, H.264 + AAC, 5.8 MB (measured). Every shot change is a cut. Nothing was watched at speed or heard; picture judgments are from still frames.

Ledger IDs are the first eight characters of the archive clip id in `ledger.json`; H = handmade entry.

| time (s) | frames | what is on screen | ledger | SCIONs enacted there |
|---|---|---|---|---|
| 0.00-1.46 | 0-34 | WIDE: shut wall, shelf against the cover, boy comes along the wall | 46874a7c; H stage, rail | B114, S061, S203 |
| 1.46-3.00 | 35-71 | MEDIUM: he pushes; the cover moves 5 px, knocks on the shelf, returns | 46874a7c; H engine | B41, S203 (request R1: conflict with M1) |
| 3.00-9.21 | 72-220 | WIDE: four pushes carry the shelf one slot each; he comes back | 46874a7c; H | B114, B41, S203 |
| 9.21-10.96 | 221-262 | CLOSE: the same source frames; the cover goes, a paper crescent opens | 46874a7c; H | B41 |
| 10.96-13.00 | 263-311 | WIDE: cover runs to the park, overshoots once, rests at 1.5 | 46874a7c; H | B41, B114 |
| 13.00-17.21 | 312-412 | wall and whole opening; toddler below reaches, palm on wall, looks round | cd47717f; H stage | S208, B44, S039 |
| 17.21-18.54 | 413-444 | print: hand lifts out of the tin pan | 4f70731f | S208 |
| 18.54-25.00 | 445-599 | hand with seed rises past the pan, is cut at the rim, comes back as a loose fist | 4f70731f; H tilted plane | B44, S038, S039, S208 |
| 25.00-27.00 | 600-647 | bare opening | H stage | S038 |
| 27.00-29.00 | 648-695 | print: a boy's lids lift | 3f308fbb | (cut-in) |
| 29.00-33.25 | 696-797 | opening empty 12 frames, then one ochre dot; it sinks and swings | H stage, path | B6, S119, S252 |
| 33.25-34.29 | 798-822 | girl looks up | 6389c954 | B29 cut-out |
| 34.29-38.50 | 823-923 | dot passes its first place, swells, climbs upper right | H | B6, S119 |
| 38.50-40.00 | 924-959 | man and girl look up; he points up and right | 6389c954 | B29 cut-out |
| 40.00-52.00 | 960-1247 | one move from the back of the room to the card framing, past the watchers and three paper sheets | 3d19d212, 46874a7c; H scene, camera | S124, S125, S010, B5, B44 |
| 52.00-56.00 | 1248-1343 | the same frame with the card's type; nothing else | H stage; type from ref/card.png | editor |

Sound, one track (measured, not heard):

| time (s) | foraged | handmade |
|---|---|---|
| 0-13.3 | acefc60e, unfiltered track noise (added by the editor) | room tone, rumble, scrape, knock, four clicks, soft stop (cell room) |
| 13-27 | 233bd201 clip s 1.5-15.5 below 350 Hz | two palm slaps, seed ticks |
| 27-40 | 233bd201 clip s 40-53 below 350 Hz | 220 Hz from 29.5 s, 330 Hz joins and dies |
| 40-52 | 233bd201 clip s 16.5-28.5 below 350 Hz, stepping down, gone at 49.25 | drift's 220 Hz let go over 1.2 s (editor); sine rising 110 to 220 Hz; three rustles |
| 52-56 | none | 220 Hz held 2 s, then down to nothing at the last frame (editor) |

## Handoffs checked (bar.json, `handoffs`)

- Room to reach: shutter 1.5, opening empty (0 non-paper px). The rail and parked cover are not drawn by reach or drift.
- Reach to drift: the seed crossed the rim at (222.75, 213.85); reach last modelled it at (177.7, 174.7), never drawn. The dot is first seen at (181, 175), 3.3 world px away, 165 frames after the last seed pixel. No fate is chosen.
- Drift to approach: dot 0.027 world px from its place, 0.03 screen px per frame. The approach holds it exactly.
- Approach to ending: the approach's last frame equals the bare card frame (0 grey levels).

## Editor's backbone SCIONs

- B29 GrabCut, B31 Alpha Matting: run by the cells (feathered edges only, no matting solve). The editor cut nothing new.
- B30 SAM 2: not run. No model is installed.
- B54, S183: `ledger.json`, `credits.json`. S215: `chain.json`. S273: `build/bar.py`, `bar.json`, `bar.md`. S274: `briefs.json` (briefs as issued).
- S198: two control pairs in `controls/` and `s198.json`. The blind comparison was not run.

## Cast SCIONs not enacted, and why

- B30 SAM 2: no model installed.
- B5 Yuri Norstein: named in the cast; only its layered tracing-paper depth is used in the approach. No hand-textured cut-out animation in his manner was made.
- B31: no closed-form matting solve.
- S039: no mesh or unseen-view completion; candidates are written as numbers and none is drawn.
- S252: the historical identity question is not attempted; its rule is run on seed and dot.
- S119: Borges's text space is not built; 18 addresses of the opening are.
- S124, S125: no reconstruction of the historical films.
- S203, S061: the historical projects are not reconstructed.
- S198: built, not run on readers.

## Not done in this assembly

- No re-cut or re-staging of cell shots: the cells are joined as delivered. Two shots are over 5 s (shelf pushes 6.2 s, hand 6.5 s).
- The two failed cells (room, reach) are in as repaired once; their critics' open points stand.
