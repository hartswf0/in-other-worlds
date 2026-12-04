# Cell c5-second-gap: proof (repair r1)

Maker's record, 4 December 2026. A critic failed the first version (kept as `clip-r0.mp4`). This is the re-render. Nobody here can play the clip in real time with sound: everything below is measured from files or judged from still frames, and labelled. No blind reader has reported on this version; I have no means of running one from inside this cell.

Clip: `clip.mp4`, 960x960, 24 fps, H.264 + AAC, 326 frames (13.58 s; the slot is 10 s, see amendments). Rebuild from `build/`: `python3 extract.py && python3 track.py && python3 matte.py && python3 walker.py && python3 render.py && python3 prove.py && python3 score.py && python3 text.py && python3 finish.py`. Numbers: `records/proofs.json`; per-frame log: `records/run_film.json`.

Shots (cell frames). A 0-102, inside: the boy's second push. A2 103-154: the same opening, closer, nobody. B 155-215, plan: the right gap already open, the left piece leaves. C 216-301, tight plan at the right gap: the man from above walks in through it and out of frame. D 302-325: the ring, two gaps, nobody.

## What the critic found and what was done

| failure in r0 | r1 | result | evidence |
|---|---|---|---|
| Right piece jerked backward and re-entered; rendered from a stream c3 later rewrote; proof blamed frame-edge clipping | Push1 is no longer on screen here. c3's stream is pinned as `streams/push1_pinned.json` (sha256 3e2530...db02, equal to c3's file now). The r0 explanation was wrong: the jerks came from the older stream's interpolated frames, not from clipping. The older file was overwritten, so that cause is inferred, not measured | records-only replay of the pinned push1: 54 frames with any part visible, r = 0.99998, no backward step in pixels | measured; cause of r0 fault inferred |
| Correlation covered 20 frames | Left piece on push2, edge read from the rendered pixels on every frame in which any of it is visible | 48 of 61 plan frames (it is off frame for the last 13), r = 0.99998 (absolute), fitted 1.6000 against 1.6, worst residual 0.7 px, no inward step, no re-entry | measured |
| Plan started from a whole ring | Starts with the right gap open and its piece gone | 0 non-paper pixels in the right gap on all 61 plan frames | measured |
| Hand rested on plain green | A paper leaf whose cut edge is at the tracked leading pole (`lead_src_px`), which is what his hand holds in the footage | hand to leaf edge within 6 px on 69 of 79 frames from f174; median 0; worst 15 px (f183-184, f231-238). NOT MET on 10 frames | measured |
| Room slabs rode with the boy | Flatness rule removed. Two new traced keys (f160, f167); three stated rules about this boy; arm traced by hand on f185-193 and fist on f212-219, where the carried matte had lost them | judged from `sources/c5-second-gap/mattesheet.jpg` (every third frame): no wall or room slab; dark scraps remain by his shoes on about f204-213 and f231-234; the traced fist on f212-219 is a blocky patch | perceptually judged (from frames) |
| Opening never seen empty at wall level | 52-frame hold, same wall, closer, nobody | 0 non-paper pixels in the opening (619,597 px) on all 52 frames; 2.17 s | measured |
| Walker blurred, sideways, head detached, too fast, loop jumps, on the green | New cut-outs with his cast shadow; larger (1.9x, 502 px long); slid at his measured speed; head from his hair outline (f0-16) or registered on his collar (f17-23); ring enlarged so the gap is wider than he is | man on green: 0 px on all 86 frames; shadow on green: 49 px at most; speed ratio 1.000. Loop seam NOT hidden: mean absolute difference 23 to 0 is 17.3 against a median step of 5.1 (largest ordinary step 21.6, at frame 16) | measured |
| Level dropped when sync ended | Street bed raised where the sync is absent | per-second RMS of the mix 0.108 to 0.154 over 14 s (r0: 0.10 falling to 0.04) | measured; not listened to |
| Hold with boy in frame 1.7 s | Unchanged: the source cuts at f253 and he is not retimed | 1.7 s at least half open with him in frame, then 2.2 s empty | measured |
| Perceptual bar untested | Still untested | no blind reader ran | unknown |

## B40 Physical Tabletop Capture

What is this SCION here: a tracked event stream with a time base (`streams/push2.json`: per source frame, trailing edge and leading pole of the real panel, sub-pixel, unsmoothed), stable ids for the puppeted pieces (`left`, `right` in `build/ring.py`; panel and leaf in `render.py`), mattes, and replay of the stream on a different set with a new skin and no performer in shot. The performer is the boy in 1940; the paper he moves is the real wall. One stream frame per film frame, no easing.

| test | result | evidence |
|---|---|---|
| Camera static during capture | largest shift 0.50 source px | measured |
| Sync | film frame minus stream index is 0 on all 103 wall frames; constant on all 61 plan frames; best lag of opening width against stream is 0 frames | structurally verified, and measured |
| Wall: opening width = stream x constant | r = 0.99999, slope 0.996, worst residual 1.5 px | measured |
| Plan: displacement = stream x constant, r 0.99 or more | on screen (left, push2): r 0.99998 over all 48 visible frames. Records only (right, pinned push1): r 0.99998 over 54 frames | measured |
| No wrong-id swaps | in the two-stream replay `left` stays left of centre and `right` right of centre on every frame; on screen only `left` moves and `right` has 0 px | measured |
| Contact survives replay | wall: 69 of 79 frames within 6 px (above). The trailing edge still travels at his back (median 0.3 px from his body) | measured |
| No hand or body pixels in the plan | 0 pixels off the paper-green line on 85 plan and end frames | measured |
| Both streams replayed on screen in this cell | NOT DONE. Push1 is replayed on the plan ring in c3 and, here, only in the records | structurally verified |
| Live capture hardware, preview latency, independent critic of r1 | none here | unknown |

## S017 Event Score Repertoire

`build/score.py` writes `records/score_registry.json`: six wordless score cards and seven realisations with source, frame ranges, material choices and stated gaps; duplicate ids refused; competing realisations kept apart. Nothing of it is on screen.

| test | result | evidence |
|---|---|---|
| Every score has a realisation with source, frames, gaps | true; counts 1, 1, 1, 1, 2, 1 | structurally verified |
| "open for no one" twice | R5a (wall level; boy in frame, then the empty hold) and R5b (plan; nobody): same clip, same stream; they differ in level, performer, set, skin, frame ranges, material choices, gaps | structurally verified |
| Unwitnessed realisations quarantined | R4 (cell 4) marked unknown | structurally verified |

Not done: R1 to R3 are attributed from other cells' records, not re-measured, and were not re-read after those cells' repairs. No copy of Water Yam was collated; only the form is borrowed.

## S243 Work to Productive Text

`build/text.py` writes `records/productive_text.json`: the mark as work W1 (hash of `ref/card.png`, untouched), fragments, reader actions (remove, cross, leave alone), relations, derivatives, and two traversals in separate branches: T1 taken, T2 (in by the right gap and back out by the same) kept, not rendered, with what it would need.

| test | result | evidence |
|---|---|---|
| Man's matte in the gap rectangle for 8 or more frames, then none | 59 frames (cell frames 221-279), then 0 on the next 22; 0 cut-out pixels in the last frame of the shot | measured |
| Through the gap, not over the wall | 0 of his pixels on green | measured |
| Cut-out 280 px or longer | 502 px | measured |
| Untaken traversal recorded, not rendered | T2 present; no frame log refers to it | structurally verified |

Not done: the essay was not read; "work" and "Text" mean only what the record defines.

## The second opening stays empty

| span | result | evidence |
|---|---|---|
| Wall shot with the boy (cell frames 21-102) | away from him 0 non-paper pixels; he himself stands in front of it (up to 52,784 px; 9.8% on the last frame). The frozen sentence is NOT MET here if he is counted | measured |
| Empty hold (103-154) | 0 | measured |
| Plan (155-215) | the left piece is in its gap until cell frame 186; clear from 187; 0 after | measured |
| Tight shot | the left gap is out of frame | structurally verified |
| End (302-325) | 0; 24 identical frames | measured |

## Perceptual bar

From `sheet.jpg` and enlarged frames only: a boy with his back to us reaches to a line on a green wall, walks left holding it, and bare paper opens behind him to a thin green strip; nobody appears. Cut: the same opening, closer, empty. Cut: a green ring from above with one gap already there on the right; a block slides out of the left side and off. Cut: close on two green wall ends; a small man in a grey suit with a red bag and a black shadow beside him moves head first between them and off. Cut: the ring with two gaps. Whether a stranger says the second opening was made for nobody, and that the man is seen from above and walking, is unknown. My own doubt: turned a quarter turn he can still look like a figure lying on its side; the shadow helps in stills but I cannot judge it in motion.

## What failed or is weak

- No blind reader, no listening. Both are owed.
- The cut from the boy to the empty hold keeps nearly the same framing (1.45x closer): it may read as the boy vanishing rather than as a new shot.
- The hold is 52 identical frames and the last 13 plan frames show nothing moving.
- The wall carries several faint vertical lines (panel cuts, leaf edges). A viewer may not know which one he is holding.
- Walker: 24 frames repeated 3.6 times with a visible seam; frame 16 carries a scrap of step edge at the shoulder; heads on f17-23 are small grey-brown discs; source is 640x480 enlarged 1.9x and soft.
- Boy: 320x240 enlarged 3.2x; feet are blocky; traced fist patch on f212-219.
- Not mirrored while c3 mirrors the same boy. The second panel would overhang the first opening in a wide inside view (out of frame here).
- Sound: boy's sync at 0.8 speed; street is 3.2 s repeated with cross-fades and ridden up to 3.5x where the sync is quiet, which also raises its noise; inside the wall shot the ride swings between 1x and 3.5x from one half second to the next (curve in records/audio_film.json), so the street may be heard to pump there instead of rising steadily with the opening.
- Length 13.6 s against a 10 s slot.
- Rights for both clips are as listed by the archive only.
