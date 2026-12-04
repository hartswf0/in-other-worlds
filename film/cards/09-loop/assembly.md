# Card 09, The Loop: assembly (checkpoint r0)

Editor's record. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was viewed in real time or listened to. Numbers are in `build/film_measures.json`; the cut register is `build/register.json`; provenance, matte log and chain of reference are in `ledger.json`.

film.mp4: 960x960, 24 fps, 1440 frames, 60.0 s, H.264 + AAC, 7.3 MB (measured). 22 shots, 21 hard cuts, no dissolves; longest shot 5.88 s.

## Sequence

| time | film frames | what is on screen (from frames) | cell ledger | SCIONs enacted there |
|---|---|---|---|---|
| 0:00-0:11 | 0-263 | 1940 hand and pencil draw a ring in four shots (close, wide, close, wide); the point stops short of its first dot, hesitates, drags in; hand leaves; ring alone | cells/round/ledger.json (F-round-c3c494ef, F-round-acefc60e) | B23 rig runtime, S216 two branches from one checkpoint, S020 score compiler, B29/B31 |
| 0:11-0:13 | 264-310 | the 1958 record, full frame, one measured revolution | cells/stuck/ledger.json (F-stuck-11bb2e14) | S128 clock |
| 0:13-0:19 | 311-451 | ring turns under a fixed pickup arm, three laps, each darker | F-stuck-71e98a2b, F-stuck-e3bb83b5 | S128, S015 adaptive lamp/tone/ink with fixed control |
| 0:19-0:25 | 452-599 | hammer hand enters, soft tap (needle falls back, dark lap), hard strike, needle runs out on bare paper, light returns | F-stuck-b3ef2f32 | B47 sound-to-action, S015, capture rule (theta_c frozen here) |
| 0:25-0:39 | 600-911 | 1922 skate lays the second loop (close/wide alternating); first return captured at 733 and carried round again while the lamp falls; second boot comes down at 874-884; crossing at 888 | cells/cross/ledger.json (F-cross-f1c85218, F-cross-e3bb83b5) | B6 oscillator bank 1:2, B41 sprung nib and links, S266 push score with the switch-off control, S020 |
| 0:38-0:40 | 912-959 | whole sheet: boot lifts and leaves; the figure alone | same | |
| 0:40-0:45 | 960-1079 | close, static: glass rod presses the line three times; it parts on the third | cells/mend/ledger.json (F-mend-b9bbcf68) | S111 chain with stability bound, B13 recoil links |
| 0:45-0:53 | 1080-1271 | spider walks the line, drops on a thread across the gap, ink grows along the silk; whole sheet with a thin hanging span | F-mend-8a8be5c4, F-mend-e3bb83b5 | S160 engine check, S162 growth rule and unseen damage, S206 no-spider run, B13 |
| 0:53-0:55 | 1272-1319 | coda, close and static: the spider steps away from the line and walks out of frame (27 distinct mattes, 222-434 px wide) | F-coda-8a8be5c4, F-coda-e3bb83b5 | B29/B31 (re-used mattes), S015 lamp held at 1.0 |
| 0:55-0:57 | 1320-1367 | coda, close travelling: no body; the camera goes back along the line from the mended span to the crossing | ink mask; tone from score.py | S020 (tone read from the line samples under the camera) |
| 0:57-1:00 | 1368-1439 | whole sheet at card scale: line and paper only, held 72 frames | ink mask | S215, S273 (final frame measured) |

The plan says the coda opens with a hard cut to the whole sheet. Cell 4 already ends on the whole sheet, so the editor cut to a close shot for the spider's exit and went to the whole sheet last. Recorded in amendments.md.

## Editor's SCIONs

- **B29 / B31**: no new cuts made. Every body is a cell's GrabCut + alpha matte; the coda re-uses cell 4's spider mattes. Matte log in `ledger.json`.
- **B30 SAM 2**: not run. No SAM model is installed.
- **B54 / S183 / S215**: `ledger.json` (provenance graph from source clip to film.mp4, derivations, chain of reference with its two broken links named).
- **S273**: constraint proofs as numbers, below.
- **S128**: `build/register.json`, 22 shots with scale, screen time, represented time and source. Every registered cut was checked against the picture (frame difference at the cut against the frame before); none is weak. Cell 2's cuts sit within 0.47 frame of a revolution boundary of a period that is itself unconfirmed (autocorrelation 0.20).
- **S015**: the lamp was measured from every frame (`build/lamp_film.json`): correlation 1.0 with state/lamp.json in cell 2; falls to 0.62 in cell 3's captured lap; 1.0 through cell 4 and the coda. The editor did not re-run the mapping function. Cell 4 never called it.
- **S198**: one experiment, `build/film_measures.json` S198. Claim tested: the second blow frees the needle because it is harder, not because it is second. Rival: a scripted release on the second try. Control: soft, soft from the same state. Result: soft, soft never leaves (peaks 18.1 and 18.8 px against a 30 px wall); hard first leaves at once; four soft blows never leave. Force decides, in the model. Limit: the other orders are not rendered as picture, and one gain was hand-set by cell 2.
- **S274 Swarm System Instruction Foundry: not enacted.** The editor wrote no system instructions for other agents and compiled none. Only named.

## Constraint proofs (measured unless marked)

| bar | result |
|---|---|
| B3 last frames | 120 frames of line and paper only (last photographic pixel at frame 1319). Both loop interiors 100 % paper in the final frame. |
| B3 crossing | Not a plain X. From frames it is a knot where the ring, the run-out and two skate passes meet; the passes do cross without a gap. |
| B4 frames | 1309 distinct frames. Still runs: 23 frames (241-263), 35 frames (925-959), 72 frames (final hold). 6 frames equal a frame 2-23 earlier. |
| B4 line | 1179 ink samples in four files, merged in `build/line_film.json`; none lacks a nib id or frame. state/line.json itself holds only cell 1. A crude restamp of the samples overlaps the final mask at IoU 0.66; every mask pixel lies within 12 px of a stamped sample. |
| B4 sound | quietest half second -35.2 dBFS (at 22.4 s); no digital silence. Encode lag 0 samples at three cues. |
| B5 | one ink component, two enclosed paper regions, no free ends; loop areas 0.826; width p98/p2 = 6.5; aspect 1.865 against 2.03 (-8.1 %; 1.92 without the hanging span); paper off by 1, black by 2. |
| B5 same ink | holds for cells 1, 3, 4 and the coda. Fails for cell 2 (see below). |
| B6 capture rule | six meetings, theta_c 17.75, no contradiction (12.1 capture, 10.9 capture, 46.0 cross, 9.5 capture, 84.6 cross, 14.3 capture). |
| A1 | far left 10 px, far right 17 px, passes at the junction 19 and 26 px on the centre row. The thin pass is not a hairline. |
| A2 | 21 hard cuts; longest shot 5.88 s. |
| A3 | not re-measured by the editor; cell 3 reports 2.000 on matched phase and 2.071 on plain medians. |
| A4 | 7.3 MB, 60.0 s. Committed folder about 55 MB with the checkpoint (du, ignored files excluded), over the 50 MB bar (r0 clips are now git-ignored). |

## Silent cause runs

No independent reader was available to the editor, and no cell could be sent back in this pass. The editor did not build the cells and read each cause from textless frame sheets (`sources/edit/cause_*.jpg`, the cells' `sheet.jpg`), but had read the makers' reports first, so this is not blind. Perceptually judged, weak.

- **Soft blow / hard blow**: partly reads. The second wind-up is visibly higher and the light and line change after it. The hammer is small and pale against the darkened paper, and the soft blow reads as a touch more than a failed blow.
- **Captured / crossed**: the capture reads (the boot swings and follows the old line). The crossing is crowded: two boots and a cuff overlap the junction for about ten frames, and what is left afterwards is a knot more than an X.
- **Springs back / parts**: reads. Same framing, three presses, the third breaks.
- **Mended elsewhere**: reads. The span that comes back is thin and hangs below the old path.

## Handovers

- **264**: stale. Cell 2 was rendered from the ring as it stood before cell 1's last repair. The ring in frames 311-599 is smaller and more knotted than the ring in 0-263 and 600-1439. A rerun of cell 2 against the present line stops with an IndexError at render.py line 53; the editor did not repair another cell's build.
- **600**: nib gap 13.7 sheet px, lamp 0.99 to 0.99. The run-out root sits 46 px from the present ring line.
- **960**: mask continuity IoU 0.997 (cell 4's own check); lamp 1.0.
- **1272**: the coda spider starts at the handover body point but 200 px clear of the line, with the matte sequence restarted; it does not step off the line in view.

## Cast SCIONs not enacted, or only in part

- B30 SAM 2: not installed.
- S274: not enacted (above).
- B47: no phonemes or visemes; audio events and gesture accents only.
- B23: no Spine engine, skinning or atlas; a JSON skeleton with a Python runtime.
- S128: no wall-clock alignment; the clock is one record's revolution, weakly measured.
- S015: no live performer; the editor measured the lamp but did not re-run the mapping; cell 4 did not call it.
- S162: no trained rule; two of seven damage cases fail.
- S206: probe only; finding is negative (externally maintained).
- S111: no physical homeostat; simulated recovery is about 24 times faster than the real thread.
- S216: source text not retrieved; cell 1 relaxed its own criterion after measuring.
- S020: mapping B kept only in cell 1; plain-median pitch ratio 2.071 fails 3 %.
