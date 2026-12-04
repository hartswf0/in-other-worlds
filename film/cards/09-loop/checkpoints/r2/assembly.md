# Card 09, The Loop: assembly (r2: branch A promoted, from checkpoint r1)

**r2 note.** Checkpoint r2 is branch A promoted after independent review (see `branches.md`). This is r1's record with cells 2 and 3 restaged; the rows for 405-599 and 858-959 below, and the cell 2/3 numbers, are superseded by `restage-r2.md` (the branch's own record, copied unchanged; where it says `branch-a/` read the paths given here). S015 in the coda (1272-1319) was measured only; the mapping was not called there. Rerun: `python3 build/stuck_render.py; python3 build/cross_restage.py; python3 build/film.py`. Cell 2 and 3 frames and stems are written to `sources/edit/r2/` (git-ignored), their records to `build/out/`; `cells/` and `state/` are not written. The promoted rerun gave a film.mp4 byte-identical to the branch's (sha256 prefix 287979cca359a35e, measured). `build/branch_measures.json` holds the r2 measurements; `build/film_measures.json`, `build/register.json`, `build/lamp_film.json`, `build/line_film.json` and `ledger.json` were not regenerated and still describe r1.

Editor's record. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was viewed in real time or listened to. Numbers are in `build/film_measures.json`; the cut register is `build/register.json`; provenance, matte log, chain of reference and the not_enacted list are in `ledger.json`.

film.mp4: 960x960, 24 fps, 1440 frames, 60.0 s, H.264 + AAC, 6.7 MB (measured). 26 shots, 25 hard cuts, no dissolves; longest shot 5.0 s.

## What changed from r0

- Cell 2 was rerun by the editor on the present `state/line.json` (the IndexError was an index past the end of a list; clamped). The ring under the needle is now the ring the hand drew, from the same 544 samples.
- The two blows are a matched pair in one locked close framing (452-569). The hand enters raised and does not descend at entry, so two blows are shown, not three. After the hard blow the camera stays put and the needle travels.
- Both returns of the skate are shown in one sheet-fixed framing on the junction (704-749, 858-911). The camera no longer rides the boot there.
- The change of foot is one pair: the second foot is the first boot's cut-out mirrored; both are in frame while one comes down and the other lifts. The hem is gone.
- Cut-out pixels inside a closed loop in cell 3's whole-sheet shots: 0 in 114 frames (measured from layer masks).
- Rights: licence wording per item; the plate is credited as of unknown origin and is no longer shown on the page.
- Not changed: the line data. The crossing, the hanging mended span and the weight of the thin pass are as in r0 (see Unmet).

## Sequence

| time | film frames | what is on screen (from frames) | ledger IDs | SCIONs enacted there |
|---|---|---|---|---|
| 0:00-0:11 | 0-263 | 1940 hand and pencil draw a ring in four shots (close, wide, close, wide); the point stops short of its first dot, hesitates, drags in; hand leaves; ring alone | cells/round/ledger.json (F-round-c3c494ef picture, F-round-acefc60e sound) | B23 rig runtime (in part), S216 two branches from one checkpoint (in part), S020 score compiler, B29/B31 |
| 0:11-0:12 | 264-310 | the 1958 record, full frame, one measured revolution | cells/stuck/ledger.json (F-stuck-11bb2e14 picture and low-passed sound; F-stuck-e3bb83b5 sound) | S128 clock (in part) |
| 0:12-0:16 | 311-404 | whole ring, the hand-drawn one, turns under a fixed pickup arm, two laps, each darker; the kink comes round and jolts the arm | F-stuck-71e98a2b picture; F-stuck-11bb2e14 and F-stuck-e3bb83b5 sound | S128, S015 adaptive lamp and tone with fixed control |
| 0:16-0:18 | 405-451 | medium: a hand with a hammer slides in from outside the ring, already raised | F-stuck-b3ef2f32, F-stuck-71e98a2b picture; F-stuck-11bb2e14, F-stuck-e3bb83b5 sound | B47 (in part), S015 |
| 0:18-0:23 | 452-569 | one locked close framing. Soft tap at 474: the arm hops and settles back on the ring. The kink comes round again at 503, the paper still darkening. Hard strike at 550: the needle is knocked off the ring and travels up across clean paper while the camera stays; the light returns | same | B47, S015, capture rule (theta_c frozen here), S198 (the claim tested) |
| 0:23-0:25 | 570-599 | whole sheet, still: the ring with one thick stroke leaving it, the arm on its end | F-stuck-71e98a2b picture; F-stuck-e3bb83b5 sound | S128 (cut deliberately off a revolution boundary) |
| 0:25-0:29 | 600-703 | 1922 skate lays the second loop: close, whole sheet, close | cells/cross/ledger.json (F-cross-f1c85218 picture, F-cross-e3bb83b5 sound) | B6 oscillator bank 1:2, B41 sprung nib and cuff link, S266 push score, S020 |
| 0:29-0:31 | 704-749 | FIRST RETURN, sheet-fixed framing on the junction: the boot comes in from the lower right laying its line, reaches the junction, bends onto the old stroke and is carried away along it | same | capture rule (9.5 degrees: capture), B6, S266 |
| 0:31-0:35 | 750-857 | close, whole sheet, close: round the same loop again on the line already there; the lamp falls to 0.62 | same | S015 mapping (cell 3 own run), B6 rectified oscillator |
| 0:35-0:38 | 858-911 | SECOND RETURN, the same sheet-fixed framing: the boot comes in on the old line; the other foot (the same boot, mirrored) comes down turned 29 degrees; the first lifts away; the new blade goes across the old stroke (888) and on to the ring; the lamp comes up | same | S266 exception with switch-off control, capture rule (84.6: cross; 14.3: capture), B41 |
| 0:38-0:40 | 912-959 | whole sheet: the boot lifts and leaves; the figure alone | same |  |
| 0:40-0:45 | 960-1079 | close, static: glass rod presses the line three times; it parts on the third | cells/mend/ledger.json (F-mend-b9bbcf68 picture, F-mend-e3bb83b5 sound) | S111 chain with stability bound (in part), B13 recoil links |
| 0:45-0:53 | 1080-1271 | spider walks the line, drops on a thread across the gap, ink grows along the silk; whole sheet with a thin hanging span | F-mend-8a8be5c4 picture, F-mend-e3bb83b5 sound | S160 engine check, S162 growth rule and unseen damage (in part), S206 no-spider run (negative), B13 |
| 0:53-0:55 | 1272-1319 | coda, close and static: the spider steps away from the line and walks out of frame | F-coda-8a8be5c4 picture, F-coda-e3bb83b5 sound | B29/B31 (re-used mattes), S015 lamp held at 1.0 |
| 0:55-0:57 | 1320-1367 | coda, close travelling: no body; the camera goes back along the line from the mended span to the crossing | ink mask; F-coda-e3bb83b5 sound; tone from score.py | S020 (tone read from the line samples under the camera) |
| 0:57-1:00 | 1368-1439 | whole sheet at card scale: line and paper only, held 72 frames | ink mask; F-coda-e3bb83b5 sound | S215, S273 (final frame measured) |

The plan says the coda opens with a hard cut to the whole sheet. Cell 4 already ends on the whole sheet, so the editor cuts to a close shot for the spider's exit and goes to the whole sheet last (amendments.md).

## Editor's SCIONs

- **B29 / B31**: no new cut-outs. Every body is a cell's GrabCut + alpha matte; the coda re-uses cell 4's spider mattes. Matte log in `ledger.json`.
- **B30 SAM 2**: not run. No SAM model is installed.
- **B54 / S183 / S215**: `ledger.json` (provenance graph from source clip to film.mp4, with stems traced only to the clips whose sound a script opens; derivations; chain of reference with its broken links named).
- **S273**: constraint proofs as numbers, below.
- **S128**: `build/register.json`, 26 shots with scale, screen time, represented time and source. Every registered cut was checked against the picture; weak cuts: none. Cell 2's cuts sit within 0.47 frame of a revolution boundary, except the cut at 570, which is 20 frames after the hard blow by choice. The period itself is unconfirmed (autocorrelation 0.20).
- **S015 (in part)**: the lamp was measured from every frame (`build/lamp_film.json`): correlation 1.0 with state/lamp.json in cell 2; minimum 0.616 in cell 3's captured lap; 1.0 through cell 4 and the coda. The editor did not re-run the mapping function. Cell 4 never called it.
- **S198**: one experiment, `build/film_measures.json` S198. Claim: the second blow frees the needle because it is harder, not because it is second. Rival: a scripted release on the second try. Control: soft, soft from the same state. Result: soft, soft never leaves; hard first leaves at once; four soft blows never leave. Verdict in the model: H_force. Limit: the other orders are not rendered as picture, and one gain was hand-set by cell 2.
- **S274 Swarm System Instruction Foundry: not enacted.** The editor wrote no system instructions for other agents. Only named.

## Constraint proofs (measured unless marked)

| bar | result |
|---|---|
| B2 widths | hammer hand matte median 486 px of 960 while visible; skate in the junction framing median 428 px (min 231 as it enters or leaves the frame). Failed outcomes: 76 frames between the soft and hard blow; 151 frames on the captured lap. |
| B3 last frames | 120 frames of line and paper only (last photographic pixel at frame 1319). Both loop interiors 100 % paper in the final frame. |
| B3 loops | cell 3 whole-sheet shots: 0 cut-out px inside a closed loop. Cell 2: 0 photographic px over the ring interior (cell check, 289 frames). In the junction framing the ring is not whole in view; for about ten frames at the first return (728-738) the boot does lie over the ring's inside (from frames). |
| B3 crossing | Not a plain X in the last frame. The ring is round where the passes meet it, so the thick and thin passes cross each other beside it and fuse with it. In the junction framing (892-911) the thin pass is seen going across the thick one. |
| B4 frames | 1308 distinct frames. Still runs over 3 frames: [[241, 23], [925, 35], [1368, 72]]. 6 frames equal a frame 2-23 earlier. |
| B4 line | 1179 ink samples in four files, merged in `build/line_film.json`; 0 lack a nib id or frame. The ring in every cell is stamped from state/line.json. |
| B4 sound | quietest half second -35.2 dBFS (at 22.4 s); no digital silence. Encode lag 0 samples at three cues. |
| B5 | 1 ink component, 2 enclosed paper regions; loop areas 0.826; width p98/p2 = 6.46; aspect 1.865 against 2.03 (-8.1 %); paper off by 1, black by 2. |
| B5 same ink | holds through all cells: cell 2 now draws the present ring and adds no ink to it. |
| B6 capture rule | theta_c 17.75 (frozen); re-derived on the present ring 17.37. Six meetings, 0 contradictions (12.1 capture, 10.9 capture, 46.0 cross, 9.5 capture, 84.6 cross, 14.2 capture). Not decided by the rule: the needle's run-out lies 11.5 degrees off the first pass and is not recaptured because it is outside the groove wall. |
| A1 | centre row ink runs (x, length): [[151, 10], [453, 19], [485, 26], [797, 17]]. The thin pass is not a hairline. |
| A2 | 25 hard cuts; longest shot 5.0 s. |
| A3 | not re-measured by the editor; cell 3 reports 2.000 on matched phase and 2.071 on plain medians (fails 3 %). |
| A4 | 6.7 MB, 60.0 s. Committed folder 48 MB with both checkpoints (du, git-ignored files excluded), under the 50 MB bar. |

## Silent cause runs

Not run past an outside reader in this pass: the editor cannot field one. What was done instead: the two r0 blind readers' reports were taken as the test result for r0 (both decisions failed), the two causes were restaged, and the editor read the new frames (perceptually judged, by the person who restaged them, so weak).

- **Soft blow / hard blow**: the hammer comes down along the arm at 474, the arm tips up and settles on the ring, the ring keeps turning and darkening; at 550 the hammer comes down again and the arm and a new thick stroke run up the frame. The hand is still pale and partly off the right edge; in the hard stroke its blurred frames are thin.
- **Captured / crossed**: reads better than r0. In the fixed framing the boot is seen to come in and turn away along the old stroke the first time; the second time two boots are in frame, one lifts, and a thin line is left across the thick one.
- **Springs back / parts** and **mended elsewhere**: unchanged from r0, where both blind readers read them.

## Handovers

- **264**: pencil lifted, ring closed; cell 2 opens on the record and then on the same ring, stamped from the same file.
- **600**: nib gap 13.7 sheet px, lamp 0.9917 to 0.9917. The cut goes from the whole sheet to a close shot of the skate at the end of the needle's stroke.
- **960**: mask continuity IoU 0.997 (cell 4's check, made against the same cross mask, whose hash is unchanged); lamp 1.0.
- **1272**: the coda spider starts at the handover body point, 200 px clear of the line; it does not step off the line in view.

## Unmet, declared

- The crossing in the final figure is a knot against a round ring, not the card's X; the mended span still hangs below the right loop; the thin pass is not a hairline. Changing these means relaying cells 1 and 3 and rerunning cell 4.
- No blind reading of r1. No listening.
- Every act of the skates is puppetry of standing boots; the second foot is a mirrored copy of the first.
- Cell 4 was not re-rendered; cell proofs for cells 2 and 3 describe their earlier picture.
- Rights of every archive item are unknown at the cache; Winter in Den Haag (1922) has no record found anywhere reachable.

## Cast SCIONs not enacted, or only in part

- B30 SAM 2: not installed.
- S274: not enacted.
- B47: no phonemes or visemes; audio events and gesture accents only.
- B23: no Spine engine, skinning or atlas; a JSON skeleton with a Python runtime.
- S128: no wall-clock alignment; the clock is one record's revolution, weakly measured.
- S015: no live performer; the editor measured the lamp but did not re-run the mapping; cell 4 did not call it.
- S162: no trained rule; two of seven damage cases fail.
- S206: probe only; finding is negative (externally maintained).
- S111: no physical homeostat; simulated recovery is about 24 times faster than the real thread.
- S216: source text not retrieved; cell 1 relaxed its own criterion after measuring.
- S020: mapping B kept only in cell 1; plain-median pitch ratio 2.071 fails 3 %.
