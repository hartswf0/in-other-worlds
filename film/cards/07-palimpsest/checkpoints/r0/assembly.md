# Card 07, The Palimpsest: assembly, checkpoint r0

Montage editor, 2026-12-04. Evidence labels: **measured** / **structurally verified** / **perceptually judged** (from frames) / **unknown**. Nobody played this in real time with sound; nothing here was seen at speed or listened to.

**Status in one line: assembled to format, but every cell failed its critic, no reader test was run, and the editor's own audit finds bars B2 and B4 not met.** This is a first checkpoint to review, not a finished film.

## The file

| | | evidence |
|---|---|---|
| `film.mp4` | 960x960, 24 fps, 1392 frames, 58.0 s, H.264 + AAC mono, 4,895,296 bytes | measured |
| transitions | hard cuts only; every film frame is a pixel copy of one cell build frame (`state/edl.json`, per-frame hashes) | structurally verified |
| type on screen | none | perceptually judged (contact strips) |
| sound | one bed, ten placed onsets, one 1 s fade-out; no stretch under -50 dBFS before the fade; voiced share of the mix 0.45 percent | measured (`state/sound.json`) |
| rebuild | `python3 build/film.py` (needs `sources/`), `python3 build/sound.py`, `python3 build/audit.py`, `python3 build/film.py --control` | |

## Sequence

Ledger IDs are entity or activity IDs in `ledger.json` (cell prefix = that cell's ledger). SCIONs are those the cell records as run in its `proof.md`; the editor did not re-run them.

| time | film frames | seen (perceptually judged from frames) | sound | ledger | SCIONs enacted there |
|---|---|---|---|---|---|
| 0:00.0-0:03.3 | 0-79 | Medium. A woman in profile stands a cup inside a black outline (the wheel's contour) on bare paper, lets go, bends | bed; jar onset at frame 24 | 163bcd54; lift/derivation/0-5 | B29 (GrabCut per frame), B52 in part (replacement cut-outs on twos; no Gilliam source consulted), S126, S184 |
| 0:03.3-0:05.8 | 80-139 | Close on the cup foot, then wider with brush and bent head | bed | same | same |
| 0:05.8-0:07.0 | 140-167 | Medium. She straightens; her hand comes for the cup | bed | same | same |
| 0:07.0-0:11.0 | 168-263 | Close. The hand takes the cup up and out; a small black oval comes out from under it and stands alone for 48 frames | jar onset at 183 | same; `C3_ring1` | S184 (strata opened) |
| 0:11.0-0:14.5 | 264-347 | Close. The lift run tail-first: the cup comes down on the oval and hides it (no ring line for 56 frames) | jar onset at 288 | 163bcd54; put-back/derivation | S049 (frame bijection, measured), B31 |
| 0:14.5-0:17.6 | 348-421 | Same framing, forward: she lifts the cup away | jar onset at 406 | same | S049, S043 |
| 0:17.6-0:20.3 | 422-485 | Wide: her arm over the bare wheel, an older pale mark with a line round it. Close on the mark. Her hand brings a second cup down onto it | jar onset at 472 | same; `C3c_older_mark` | S043 (two rows, no combined score) |
| 0:20.3-0:24.0 | 486-575 | Closer: the foot standing inside a line ring twice its width | bed | same | S198 (H-hit / inconclusive; no miss) |
| 0:24.0-0:35.0 | 576-839 | Five shots. A beaker and fingertips come in, a stream falls, an ochre patch spreads inside a large oval line, reaches it at upper left and goes over it; the beaker returns and leaves; half the line is hidden, half stands clear with a strip of paper | bed only | b3ef2f32 (picture); loc 2002724864; cover/derivation_steps | B50 (LoC stock), S021, S183 |
| 0:35.0-0:39.2 | 840-941 | A man at a desk apparatus; a painted mummy case; hard cut to its X-ray in the same outline | bed only | 64a0a6c1; see-through/derivation | S232 (one dated shot), S121 |
| 0:39.2-0:45.0 | 942-1079 | The man looks right. The ochre patch, closed; close on its left end as a black line runs on across it from both uncovered ends; back out: the oval whole across the ochre | bed only | cover-pool; lift-strata; `C8_ring1_through_cover` | B54 (240/240 frames rebuilt hash-equal from the ledger), S184 (query) |
| 0:45.0-0:48.7 | 1080-1168 | A man in braces takes a round lid and swings it up; the press opening darkens; the lid lands with a hand on its handle | onset at 1158 | b3ef2f32 (picture); press/derivation | S131 (contract-r1) |
| 0:48.7-0:50.9 | 1169-1220 | Plan view. Lid lifted: an ochre disc exactly inside a ring. Lid down again, shoved; lifted: the disc now off the ring, a crescent of paper | onsets at 1200, 1206 | press/handmade; `C13`, `C14` | S131 |
| 0:50.9-0:55.0 | 1221-1319 | 26 photographs and the ochre print, 2-3 frames each, two 18-frame holds, the same ring across every one | onsets at 1236, 1279 | 26 still entities; press/derivation | B4 (pulse and holds), S120 (three panel versions kept) |
| 0:55.0-0:58.0 | 1320-1391 | The mark alone, 72 frames: large line ring, ochre disc, same-size ring crossing both | bed, fading over the last second | `C15_disc` | |

## The bar, as the editor finds it

| bar | finding | evidence |
|---|---|---|
| B1 enacted, not captioned | No type anywhere. Whether a stranger reads "a mark left by a cup is still there under everything after" is **untested**. The editor's own reading: the trace changes shape and size at each cell boundary (small oval, small polygon, large oval, circle), which works against reading it as one mark. | no-type: perceptually judged; reading: unknown |
| B2 could go otherwise | **Not met.** The cup lands on its ring both times (0.75 source px apart, under the 1.75 px noise). No crescent after the forward set-down. The second landing differs only by an older, wider mark drawn round it. | measured (cell put-back) |
| B3 reserved absences | Last 72 frames: 77.2 percent paper, zero greenish, reddish or neutral-grey pixels, every non-paper pixel on the paper-black-ochre axis. Whole-film paper share inside the rings was **not recomputed** on the assembly; the cells' own figures stand (lift 0 non-paper px; cover crescent 1.000; see-through 1.000 build, 0.9998 mp4; press crescent 100 percent). Put-back's older mark has its own greys inside its line, which is a photograph inside a line. | measured (last 72); rest as measured by cells |
| B4 every trace real | **Not met.** `state/strata.json` lists four failures: ring 1 redrawn in cell 2; the older mark dropped after cell 2; the ring's offset from the ochre differs between cells 3-4 (21.9 / 38.6 px) and cell 5 (118.3 px, exploratory vector, not preregistered); ring A and the disc at the end are card geometry. Ring 1's far arc is inferred. The see-through shot does rebuild from its ledger. | structurally verified |
| B5 beside the card | Same three parts, same colours, lines whole across the ochre, paper in the crescent. **The displaced ring points down-left; on the card it points right and slightly down** (centre 20.5 percent of frame off, by the cell's measure). Looked at beside `ref/card.png` (`sources/edit/beside.jpg`). | perceptually judged; offset measured by cell press |
| B6 at stake to the end | Untested on a reader. No shot returns to earlier frames except: 774-839 (2 frames), 1169-1220 (3 frames; the cell says the same 15 lid frames serve both lifts), 1320-1391 (the static mark, paper re-laid every 8 frames). Sound has no digital silence. The bed is track hiss, **not room sound**. | measured |
| A1 different grammars | bench cut-outs; reversal and replay; pour; apparatus and reveal; press and rapid run | perceptually judged |
| A2 faces, hands, scale | Longest stretch without a change of framing 4.12 s (the run, 1221-1319). Face readable in cells 1, 4, 5; cell 2 has hand and arm only; cell 3 fingertips only. Hands at 13-21x enlargement are soft grey shapes. | measured (shot lengths); perceptually judged |
| A3 format | 58.0 s, 4.9 MB, 960x960, 24 fps. Committed folder: see the size line in the editor's report (critic frames and sources are git-ignored). | measured |
| A4 SCION entries | Only put-back delivered a `proof.json`; the other four cells record their SCIONs in `proof.md` with numbers and labels. Editor: `operators.md`. | structurally verified |

Checks from the brief: decisive object at least a third of the frame in each key shot was **not re-measured**; the cells report cup foot one third (lift, put-back shot c), ring filling the close shots (cover), case 529 x 949 px (see-through), disc radius 241 px (press). Lift's own ring in its last shot is 226 px wide, under a third.

## Sound

- **Bed:** The Unique Contribution, Part II (1959), clip acefc60e, whole clip, laid 3.2 times with 0.5 s crossfades, one gain (-31 dBFS RMS). It repeats every 18.4 s. It is a print's optical-track hiss and hum, not a room.
- **Not the planned bed:** Command Performance (1942) audio is voiced in 51 percent of 10 ms frames: narration. Dropped everywhere. See `amendments.md`.
- **Onsets:** two from All My Babies (1953) (a jar handled on a tray) on the five cup acts; five from Men, Steel and Earthquakes (1960) on the lid acts and holds. All are placed by frame number; none is the sound of the thing on screen. Cells 3 and 4 have the bed only.
- No synthesis, no text-to-speech, no reversed sound. Content beyond these measurements: unknown.

## Reader tests and control (S273, S198)

Not run. `readers/` holds silent, textless strips of the film and of the control cut (all black lines removed after cell 1), the protocol and the empty record table. The prediction for the control is frozen in `state/predictions-film.json` (sha in `.sha256`); outcome filed as not run.

## Cast SCIONs not enacted, and why

| SCION | status |
|---|---|
| B49 Getty & Smithsonian | not enacted: hosts did not answer; nothing taken from them |
| B30 SAM 2 | not enacted: no model installed |
| B50 Library of Congress | enacted in cell 3 only (one item, rights statement recorded) |
| B51 Academy Mouris Collection | one primitive only (a segment note from the Registry listing); inventory and rights request not enacted |
| B52 Gilliam Ephemera | in part: replacement cut-outs and holds; no Gilliam source consulted; shoulder not pinned |
| B4 Mouris Image Torrent | run in cell 5 except its reader clause |
| S049 Reversible Cinema Apparatus | enacted as tail-first transport with a measured frame bijection; no claim about the historical apparatus |
| S232 Deep Time Apparatus Lab | one dated shot and one reconstruction; the case chapter was not read |
| S131 Variable Media Contracts | run in cells 3 and 5 (frozen contracts); **not** applied across cells, which is where the ring's geometry drifts |
| S273 (editor) | control built, readers not run |
| S198 (editor) | filed; film-level test not run |
| B29, B31 (editor) | audited, not run by the editor |

## Known weaknesses, plainly

1. The defining beat does not happen: there is no miss.
2. The ring is four different drawings across five cells; the last one sits where an unregistered vector puts it, pointing the other way from the card.
3. A third line (the older mark) appears for 6.4 s in cell 2 and is never seen again.
4. Long stretches of cells 3-5 are flat ochre and code-drawn line on paper with no hand in frame.
5. The edit is a concatenation of the five cells at their delivered lengths. The editor re-cut nothing inside a cell, because every cut-out is baked into the cells' frames and the faults above are in the geometry, not the order.
6. The bed is hiss, and it repeats. Onsets are borrowed.
7. Put-back and cover do not name their layer files in their ledgers (B54 audit).
8. No reader, no real-time viewing, no listening.
