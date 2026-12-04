# Card 07, The Palimpsest: assembly, checkpoint r1

Montage editor, repair round 1. Nobody played this film at speed or listened to it. Every statement is from still frames, build frames, numbers or the sound file's measurements. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown.

**File.** `film.mp4`: 56.46 s, 1,355 frames, 960x960, 24 fps, H.264 + AAC mono, 4.9 MB (measured). `poster.jpg` is the last frame.

**What changed since r0.** Cell 2, the joins and the plan-view part of cell 5 were re-made by the editor on one ring and one ring-to-ochre vector (`build/cell2.py`, `build/cell5.py`). Cells 1, 3 and 4 and the first three shots of cell 5 are the cells' build frames, unchanged. The reasons and the proposed rewording of the bar are in `amendments.md` (editor, r1).

## Sequence

Ledger IDs: source clip ids (first 8 hex) and editor steps E1-E9 in `ledger.json`. Film frame numbers.

| Time | Frames | What is on screen | Ledger | SCIONs enacted there |
|---|---|---|---|---|
| 0:00.0-0:10.2 | 0-243 | Cell 1, lift (cell's frames). Woman in profile stands a cup inside the wheel line, works, lifts it; from 180 a ring comes out from under her hand; ring alone from 216. | 163bcd54; lift/ledger | B29 GrabCut, S126, S184 (cell lift); B52 in part |
| 0:10.2-0:11.0 | 244-263 | Push in on the bare ring and wheel line, 20 rendered frames, to the framing of cell 2. | E6 | S215 step 3 |
| 0:11.0-0:20.4 | 264-489 | Cell 2, one locked close framing, ring 0.34 of frame width. 264-287 bare ring. 288-315 the lift tail-first: hand and cup come down onto the ring. 314-339 cup on its ring, 0 line px visible (26 frames). 338-365 the same frames forward: lifted, ring still there. 366-379 ring alone. 380-411 a hand with knuckles showing sets a cup down. 412-459 it stands; 3 to 43 percent of the ring line shows at its right, growing. 460-479 it is taken away (set-down frames tail-first). 480-489 ring alone. | 163bcd54; E6 | S049 (same frames, two directions), B31 (put-back's mattes, re-cut at alpha 0.3). S043 and S198: not re-run for this staging |
| 0:20.4-0:21.3 | 490-509 | Camera move on the bare ring to cell 3's framing, 20 frames; the wheel line leaves the frame. | E6 | S215 step 4 |
| 0:21.3-0:32.3 | 510-773 | Cell 3, cover (cell's frames). Beaker and fingers, the stream, ochre spreading over the ring's upper left; lower-right arc left clear with paper in the crescent. | b3ef2f32 picture; LoC 2002724864; cover/ledger | B50, S021, S183 (cell cover) |
| 0:32.3-0:42.3 | 774-1013 | Cell 4, see-through (cell's frames). Operator 774-821; painted case 822-851; hard cut to its X-ray 852-875; operator 876-893; closed cover 894-929; close, the ring line runs on across the ochre 930-983; whole 984-1013. | 64a0a6c1; see-through/ledger | B54 (cell's rebuild, see limit below), S232, S121, S184 |
| 0:42.3-0:44.2 | 1014-1059 | Tilt to plan: the ring's ellipse opens to a circle while the camera turns 43.6 degrees; the ochre keeps its outline; 10-frame hold. | E7 | S215 step 5; S183 (affine recorded in `state/plan-r1.json`) |
| 0:44.2-0:47.9 | 1060-1148 | Cell 5 (cell's frames 1080-1168): man lifts the lid, on ones; press opening goes dark; lid lands with the hand on it. | b3ef2f32 picture; press/ledger | cell press |
| 0:47.9-0:49.3 | 1149-1183 | Plan view, set frame by frame: the lid comes down on the poured ochre, lies, hand off and on, is lifted. Ring 1 is drawn across the lid in every frame. Under it: an ochre disc and, new, the lid's rim line (ring A). Held 10 frames. | E7 | S215 step 6 |
| 0:49.3-0:53.4 | 1184-1282 | The run: 26 round photographs (press panel v3, its order and pulse, two 18-frame holds, five in a x2 close view of the crescent), rings A and B whole across each. | 26 stills; press/ledger; E7 | B4, S120, S131 as run by cell press (its contract's ring pixels no longer apply: geometry changed) |
| 0:53.4-0:56.5 | 1283-1354 | The mark alone, 72 frames; the ochre stock re-laid every 8. | E7 | - |

Sound, whole film: one bed (optical track of The Unique Contribution, Part II, 1959, clip acefc60e, laid 3.1 times), 16 foraged onsets placed on acts (`state/sound.json`), one fade-out over the last second. Mean -29.8 dBFS, no 10 ms window under -37.7 dBFS before the fade, voiced share 0.5 percent (measured). Not a room; not locked to picture by anything but frame number; not listened to.

## Bar, as the editor measures it

| | Status | Evidence |
|---|---|---|
| B1 | unknown for r1 | No reader has seen r1. No type added; numerals occur inside three archive photographs in the run. |
| B2 | measured parts met; perceptual part unknown | Same framing, ring 0.34 of width, 26 frames with no line px, then part of the line visible with cup 2 (`state/audit-r1.json`). Not a registered miss: see amendment r1 item 2. The cup itself is soft, about 40 source px enlarged 19 times. |
| B3 | plan part measured met; rest not re-measured | From the lid's lift to the end (153 card-view frames) paper fraction is 1.000 inside B outside the disc and inside A outside the disc. The grey-filled older mark is gone. Not measured: x2 close frames; cells 1, 3, 4 (unchanged from r0). |
| B4 | not met as written | Ring 1 is one ellipse throughout; one vector from the pour to the end; nothing deleted. But ring A is card geometry (the lid's rim), ring 1's upper arc is inferred, no line follows a measured miss, and see-through's hash-equal rebuild no longer reproduces (cover's layer was overwritten after it). |
| B5 | partly | Last 72 frames: paper 76.8, ochre 19.0, black 3.5, other 0.7 percent (measured on the decode). A and disc at card positions; B's centre 51 px from the card's, offset 0.27 disc radii against 0.47. Same arrangement, smaller displacement (perceptually judged from `sources/edit/beside-r1.jpg`). |
| B6 | picture as r0 for cells 3-4; sound clause not met | Bed is a print track, not a room. Onsets now also on pour, X-ray cut and the ring's return. No shot loops; segments' distinct frames and longest holds are in `state/audit-r1.json`. |
| A2 | as r0 | Cell 3 still holds one view for 11 s. |
| A3 | size over | Card folder without ignored files is about 56 MB with this checkpoint (r0 checkpoint and cells' r0 clips included). |

## Not done

- **Readers (S273, S198): not run.** Strips `readers/r1-*.jpg` and a re-cut control exist. The only reader records are the r0 review's.
- See-through: the line is still drawn over the ochre.
- Cell 3: no added close view.
- Cells 1, 3, 4 were not re-rendered; cover's and see-through's offsets still differ (21.9 and 38.6 sheet px).
- No new forage for a room bed.
- The halo test (B31) was not re-run on the re-cut cell 2.

## Cast SCIONs not enacted, and why

| SCION | Status |
|---|---|
| B30 SAM 2 | not installed; not claimed |
| B49 Getty & Smithsonian | not run by any cell |
| B51 Academy Mouris Collection | one primitive only (a segment note, cell press); inventory and rights request not enacted |
| B52 Gilliam Ephemera | in part (lift's replacement cut-outs); no Gilliam source consulted |
| B4 Mouris Image Torrent | run by cell press except its reader clause, voice, transcript and alignment |
| S043 Dual Exhibit Verifier | run by cell put-back on its own r1 frames, which are no longer in the film; not re-run |
| S198 | cell 2: r0 refiled INCONCLUSIVE by the cell, r1 NOT RUN, r2 beside-by-wording but inconclusive by its own clause; `state/miss.json` still reads H-hit. Film: control arm has no reader |
| S273 | reader half not run |
| S131 Variable Media Contracts | press's contract was verified on press's frames; the editor changed the plan geometry without a new contract |
