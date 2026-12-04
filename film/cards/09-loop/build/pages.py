#!/usr/bin/env python3
"""Card 09, editor r1: writes assembly.md, index.html and notes.txt from build/film_measures.json, build/register.json and credits.json.
Run after build/film.py, build/measure.py, build/ledgers.py, build/docs.py."""
import os, json, html
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda p: json.load(open(CARD + '/' + p))
m = J('build/film_measures.json'); cr = J('credits.json'); reg = J('build/register.json')['shots']
b5 = m['B5_final_frame']; a2 = m['A2_register']; b4 = m['B4_frames']; snd = m['sound']; cap = m['capture_rule']; s198 = m['S198']; a4 = m['A4_delivery']
mb = os.path.getsize(CARD + '/film.mp4') / 1e6
tc = lambda f: '%d:%02d' % (f // 24 // 60, f // 24 % 60)
rows = [
 (0, 264, '1940 hand and pencil draw a ring in four shots (close, wide, close, wide); the point stops short of its first dot, hesitates, drags in; hand leaves; ring alone', 'cells/round/ledger.json (F-round-c3c494ef picture, F-round-acefc60e sound)', 'B23 rig runtime (in part), S216 two branches from one checkpoint (in part), S020 score compiler, B29/B31'),
 (264, 311, 'the 1958 record, full frame, one measured revolution', 'cells/stuck/ledger.json (F-stuck-11bb2e14 picture and low-passed sound; F-stuck-e3bb83b5 sound)', 'S128 clock (in part)'),
 (311, 405, 'whole ring, the hand-drawn one, turns under a fixed pickup arm, two laps, each darker; the kink comes round and jolts the arm', 'F-stuck-71e98a2b picture; F-stuck-11bb2e14 and F-stuck-e3bb83b5 sound', 'S128, S015 adaptive lamp and tone with fixed control'),
 (405, 452, 'medium: a hand with a hammer slides in from outside the ring, already raised', 'F-stuck-b3ef2f32, F-stuck-71e98a2b picture; F-stuck-11bb2e14, F-stuck-e3bb83b5 sound', 'B47 (in part), S015'),
 (452, 570, 'one locked close framing. Soft tap at 474: the arm hops and settles back on the ring. The kink comes round again at 503, the paper still darkening. Hard strike at 550: the needle is knocked off the ring and travels up across clean paper while the camera stays; the light returns', 'same', 'B47, S015, capture rule (theta_c frozen here), S198 (the claim tested)'),
 (570, 600, 'whole sheet, still: the ring with one thick stroke leaving it, the arm on its end', 'F-stuck-71e98a2b picture; F-stuck-e3bb83b5 sound', 'S128 (cut deliberately off a revolution boundary)'),
 (600, 704, '1922 skate lays the second loop: close, whole sheet, close', 'cells/cross/ledger.json (F-cross-f1c85218 picture, F-cross-e3bb83b5 sound)', 'B6 oscillator bank 1:2, B41 sprung nib and cuff link, S266 push score, S020'),
 (704, 750, 'FIRST RETURN, sheet-fixed framing on the junction: the boot comes in from the lower right laying its line, reaches the junction, bends onto the old stroke and is carried away along it', 'same', 'capture rule (9.5 degrees: capture), B6, S266'),
 (750, 858, 'close, whole sheet, close: round the same loop again on the line already there; the lamp falls to 0.62', 'same', 'S015 mapping (cell 3 own run), B6 rectified oscillator'),
 (858, 912, 'SECOND RETURN, the same sheet-fixed framing: the boot comes in on the old line; the other foot (the same boot, mirrored) comes down turned 29 degrees; the first lifts away; the new blade goes across the old stroke (888) and on to the ring; the lamp comes up', 'same', 'S266 exception with switch-off control, capture rule (84.6: cross; 14.3: capture), B41'),
 (912, 960, 'whole sheet: the boot lifts and leaves; the figure alone', 'same', ''),
 (960, 1080, 'close, static: glass rod presses the line three times; it parts on the third', 'cells/mend/ledger.json (F-mend-b9bbcf68 picture, F-mend-e3bb83b5 sound)', 'S111 chain with stability bound (in part), B13 recoil links'),
 (1080, 1272, 'spider walks the line, drops on a thread across the gap, ink grows along the silk; whole sheet with a thin hanging span', 'F-mend-8a8be5c4 picture, F-mend-e3bb83b5 sound', 'S160 engine check, S162 growth rule and unseen damage (in part), S206 no-spider run (negative), B13'),
 (1272, 1320, 'coda, close and static: the spider steps away from the line and walks out of frame', 'F-coda-8a8be5c4 picture, F-coda-e3bb83b5 sound', 'B29/B31 (re-used mattes), S015 lamp held at 1.0'),
 (1320, 1368, 'coda, close travelling: no body; the camera goes back along the line from the mended span to the crossing', 'ink mask; F-coda-e3bb83b5 sound; tone from score.py', 'S020 (tone read from the line samples under the camera)'),
 (1368, 1440, 'whole sheet at card scale: line and paper only, held 72 frames', 'ink mask; F-coda-e3bb83b5 sound', 'S215, S273 (final frame measured)')]
ev = cap['events']
A = f"""# Card 09, The Loop: assembly (checkpoint r1)

Editor's record. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was viewed in real time or listened to. Numbers are in `build/film_measures.json`; the cut register is `build/register.json`; provenance, matte log, chain of reference and the not_enacted list are in `ledger.json`.

film.mp4: 960x960, 24 fps, 1440 frames, 60.0 s, H.264 + AAC, {mb:.1f} MB (measured). {a2['shots']} shots, {a2['hard_cuts']} hard cuts, no dissolves; longest shot {a2['longest_shot_s']} s.

## What changed from r0

- Cell 2 was rerun by the editor on the present `state/line.json` (the IndexError was an index past the end of a list; clamped). The ring under the needle is now the ring the hand drew, from the same 544 samples.
- The two blows are a matched pair in one locked close framing (452-569). The hand enters raised and does not descend at entry, so two blows are shown, not three. After the hard blow the camera stays put and the needle travels.
- Both returns of the skate are shown in one sheet-fixed framing on the junction (704-749, 858-911). The camera no longer rides the boot there.
- The change of foot is one pair: the second foot is the first boot's cut-out mirrored; both are in frame while one comes down and the other lifts. The hem is gone.
- Cut-out pixels inside a closed loop in cell 3's whole-sheet shots: {m['B3_cross_wide']['max_cutout_px_inside_a_loop']} in {m['B3_cross_wide']['frames_checked']} frames (measured from layer masks).
- Rights: licence wording per item; the plate is credited as of unknown origin and is no longer shown on the page.
- Not changed: the line data. The crossing, the hanging mended span and the weight of the thin pass are as in r0 (see Unmet).

## Sequence

| time | film frames | what is on screen (from frames) | ledger IDs | SCIONs enacted there |
|---|---|---|---|---|
""" + ''.join(f"| {tc(a)}-{tc(b)} | {a}-{b-1} | {w} | {l} | {s} |\n" for a, b, w, l, s in rows) + f"""
The plan says the coda opens with a hard cut to the whole sheet. Cell 4 already ends on the whole sheet, so the editor cuts to a close shot for the spider's exit and goes to the whole sheet last (amendments.md).

## Editor's SCIONs

- **B29 / B31**: no new cut-outs. Every body is a cell's GrabCut + alpha matte; the coda re-uses cell 4's spider mattes. Matte log in `ledger.json`.
- **B30 SAM 2**: not run. No SAM model is installed.
- **B54 / S183 / S215**: `ledger.json` (provenance graph from source clip to film.mp4, with stems traced only to the clips whose sound a script opens; derivations; chain of reference with its broken links named).
- **S273**: constraint proofs as numbers, below.
- **S128**: `build/register.json`, {a2['shots']} shots with scale, screen time, represented time and source. Every registered cut was checked against the picture; weak cuts: {a2['cuts_weak_in_picture'] or 'none'}. Cell 2's cuts sit within 0.47 frame of a revolution boundary, except the cut at 570, which is 20 frames after the hard blow by choice. The period itself is unconfirmed (autocorrelation 0.20).
- **S015 (in part)**: the lamp was measured from every frame (`build/lamp_film.json`): correlation {m['S015_lamp']['corr_with_state_lamp_in_cell_2']} with state/lamp.json in cell 2; minimum {m['S015_lamp']['min_by_cell']['cross']} in cell 3's captured lap; 1.0 through cell 4 and the coda. The editor did not re-run the mapping function. Cell 4 never called it.
- **S198**: one experiment, `build/film_measures.json` S198. Claim: the second blow frees the needle because it is harder, not because it is second. Rival: a scripted release on the second try. Control: soft, soft from the same state. Result: soft, soft never leaves; hard first leaves at once; four soft blows never leave. Verdict in the model: {s198['verdict']}. Limit: the other orders are not rendered as picture, and one gain was hand-set by cell 2.
- **S274 Swarm System Instruction Foundry: not enacted.** The editor wrote no system instructions for other agents. Only named.

## Constraint proofs (measured unless marked)

| bar | result |
|---|---|
| B2 widths | hammer hand matte median {J('cells/stuck/b47.json')['hammer_matte_width_px']['median']:.0f} px of 960 while visible; skate in the junction framing median 428 px (min 231 as it enters or leaves the frame). Failed outcomes: 76 frames between the soft and hard blow; 151 frames on the captured lap. |
| B3 last frames | {m['B3_coda']['frames_of_line_and_paper_only_at_end']} frames of line and paper only (last photographic pixel at frame {m['B3_coda']['last_frame_with_any_photographic_pixel']}). Both loop interiors 100 % paper in the final frame. |
| B3 loops | cell 3 whole-sheet shots: {m['B3_cross_wide']['max_cutout_px_inside_a_loop']} cut-out px inside a closed loop. Cell 2: 0 photographic px over the ring interior (cell check, 289 frames). In the junction framing the ring is not whole in view; for about ten frames at the first return (728-738) the boot does lie over the ring's inside (from frames). |
| B3 crossing | Not a plain X in the last frame. The ring is round where the passes meet it, so the thick and thin passes cross each other beside it and fuse with it. In the junction framing (892-911) the thin pass is seen going across the thick one. |
| B4 frames | {b4['distinct_frames']} distinct frames. Still runs over 3 frames: {b4['still_runs_longer_than_3']}. {b4['frames_equal_to_a_frame_2_to_23_earlier']} frames equal a frame 2-23 earlier. |
| B4 line | {m['line_index']['samples']} ink samples in four files, merged in `build/line_film.json`; {m['line_index']['samples_without_nib_or_frame']} lack a nib id or frame. The ring in every cell is stamped from state/line.json. |
| B4 sound | quietest half second {snd['quietest_half_second_dbfs']} dBFS (at {snd['quietest_at_s']} s); no digital silence. Encode lag {max(abs(v) for v in snd['encode_lag_samples'].values())} samples at three cues. |
| B5 | {b5['ink_components']} ink component, {b5['enclosed_paper_regions']} enclosed paper regions; loop areas {b5['loop_area_ratio']}; width p98/p2 = {b5['stroke_width_px']['max_over_min_p98_p2']}; aspect {b5['aspect']} against 2.03 ({b5['aspect_error_pct']} %); paper off by {b5['paper_err']}, black by {b5['ink_err']}. |
| B5 same ink | holds through all cells: cell 2 now draws the present ring and adds no ink to it. |
| B6 capture rule | theta_c {cap['theta_c_deg']} (frozen); re-derived on the present ring {cap['theta_c_rederived_on_present_ring_deg']}. Six meetings, {cap['contradictions']} contradictions ({', '.join('%.1f %s' % (e['angle_deg'], e['rule']) for e in ev)}). Not decided by the rule: the needle's run-out lies 11.5 degrees off the first pass and is not recaptured because it is outside the groove wall. |
| A1 | centre row ink runs (x, length): {m['A1_weights']['ink_runs_x_len']}. The thin pass is not a hairline. |
| A2 | {a2['hard_cuts']} hard cuts; longest shot {a2['longest_shot_s']} s. |
| A3 | not re-measured by the editor; cell 3 reports 2.000 on matched phase and 2.071 on plain medians (fails 3 %). |
| A4 | {mb:.1f} MB, 60.0 s. Committed folder 48 MB with both checkpoints (du, git-ignored files excluded), under the 50 MB bar. |

## Silent cause runs

Not run past an outside reader in this pass: the editor cannot field one. What was done instead: the two r0 blind readers' reports were taken as the test result for r0 (both decisions failed), the two causes were restaged, and the editor read the new frames (perceptually judged, by the person who restaged them, so weak).

- **Soft blow / hard blow**: the hammer comes down along the arm at 474, the arm tips up and settles on the ring, the ring keeps turning and darkening; at 550 the hammer comes down again and the arm and a new thick stroke run up the frame. The hand is still pale and partly off the right edge; in the hard stroke its blurred frames are thin.
- **Captured / crossed**: reads better than r0. In the fixed framing the boot is seen to come in and turn away along the old stroke the first time; the second time two boots are in frame, one lifts, and a thin line is left across the thick one.
- **Springs back / parts** and **mended elsewhere**: unchanged from r0, where both blind readers read them.

## Handovers

- **264**: pencil lifted, ring closed; cell 2 opens on the record and then on the same ring, stamped from the same file.
- **600**: nib gap {m['handovers'][1]['gap_px']} sheet px, lamp {m['handovers'][1]['lamp'][0]} to {m['handovers'][1]['lamp'][1]}. The cut goes from the whole sheet to a close shot of the skate at the end of the needle's stroke.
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
"""
open(CARD + '/assembly.md', 'w').write(A)
old = open(CARD + '/checkpoints/r0/index.html').read(); head = old[:old.index('<body')]
e = html.escape
crow = ''.join(f"<tr><td>{e(c['title'])}</td><td>{e(c['cell'])}</td><td>{e(c['used_as'])}</td><td>{e(c['license'])}</td><td>{('<a href=' + chr(34) + e(c['source_url']) + chr(34) + '>source</a>') if str(c['source_url']).startswith('http') else e(str(c['source_url']))}</td></tr>" for c in cr['credits'])
H = head + f"""<body>
<nav class="top" aria-label="Site"><a href="../../../index.html">In Other Worlds</a><a href="../../index.html">Film</a><a href="#cells">Cells</a><a href="#credits">Credits</a></nav>
<main class="wrap">
<p class="kick">Card 09 · The Loop · 60 seconds · archive cut-outs and a line made in code</p>
<h1>A world that returns differently</h1>
<p class="lede">One line is laid on one sheet by whatever is touching it: a hand with a pencil, a record needle, a skate, a spider. Each time it gets back to a place it has been, it either falls into its old track or goes across.</p>
<video controls playsinline preload="metadata" poster="poster.jpg" src="film.mp4"></video>
<p style="font-size:14px;color:#6b655c">960 × 960, 24 frames a second, mono sound, no type on screen. <a href="film.mp4">Open the file</a>.</p>
<div class="status"><dl>
<dt>Checkpoint</dt><dd>r1, first repair after review</dd>
<dt>Verdict</dt><dd><b>Not yet reviewed.</b> (Checkpoint r0 was reviewed and did not pass.)</dd>
<dt>Changed</dt><dd>The record section now turns the ring the hand drew. The two hammer blows share one fixed framing. Both returns of the skate share one fixed framing, and the change of foot is one pair of boots.</dd>
<dt>Known gaps</dt><dd>The crossing in the last frame is a knot against a round ring, not the card's X, and the mended span hangs below the figure. The skates are puppeted stills. No outside reader has seen this version. Nobody has listened to it. Rights of the archive items are unknown.</dd>
<dt>Final frame</dt><dd>One stroke, two empty loops, aspect {b5['aspect']} against the card's 2.03, loop areas {b5['loop_area_ratio']} (measured).</dd>
</dl></div>
<h2>The reading in short</h2>
<p>The card's mark is a lying-down eight drawn as one stroke of uneven weight that passes through the same point twice. A return that only repeated would be a ring. This one meets its own earlier pass and crosses it, and the second loop is the first turned the other way. Both loops are empty and stay empty.</p>
<h2 id="cells">The cells and their SCIONs</h2>
<div class="scroll"><table><thead><tr><th>Time</th><th>Cell</th><th>What happens</th><th>SCIONs run</th></tr></thead><tbody>
<tr><td>0:00</td><td>round</td><td>A hand with a pencil draws a ring, stops short of its start, and drags the line in.</td><td>B23 Spine Runtime (in part), S216 (in part), S020</td></tr>
<tr><td>0:11</td><td>stuck</td><td>The ring turns as a record under a needle and each lap is duller. A soft hammer tap makes the needle hop and settle back; a hard one knocks it out across the paper.</td><td>B47 (in part), S015 (in part), S128 (in part)</td></tr>
<tr><td>0:25</td><td>cross</td><td>A skate lays a second loop. Back at the junction it is carried off along its old track; the next time it changes foot and goes across.</td><td>B6, B41, S266, S020 (fails its 3 % bar unmatched; mapping B not run here)</td></tr>
<tr><td>0:40</td><td>mend</td><td>A glass rod presses the line twice and breaks it on the third push. A spider bridges the gap with a thread that grows into a thinner line elsewhere.</td><td>B13, S111 (in part), S160, S162 (in part), S206 (negative finding)</td></tr>
<tr><td>0:53</td><td>coda</td><td>The spider leaves. The camera goes back along the line to the crossing, then the whole figure is held alone.</td><td>S015 (in part: lamp measured, mapping not re-run)</td></tr>
<tr><td>whole film</td><td>editor</td><td>Cut register, provenance, chain of reference, constraint numbers, one experiment on the hammer blows.</td><td>S128 (in part), B54, S183, S215, S273, S198 (in the model only)</td></tr>
</tbody></table></div>
<p style="margin-top:12px">Not run: B30 SAM 2 (no model installed; all cut-outs are GrabCut with alpha mattes) and S274. The full list is in <a href="assembly.md">assembly.md</a>; numbers are in <a href="build/film_measures.json">film_measures.json</a>; sources and derivations in <a href="ledger.json">ledger.json</a>.</p>
<h2 id="credits">Credits</h2>
<p>All footage and bed sound came from a cache of movingimagearchive.com clips. The cache holds no rights statement for any single film, so the rights of each are unknown here; what an earlier rights check found on archive.org is quoted in each row. The last row is the project's own plate, whose origin is not recorded; it is not in the film.</p>
<div class="scroll"><table><thead><tr><th>Item</th><th>Cell</th><th>Used as</th><th>Rights</th><th>Link</th></tr></thead><tbody>{crow}</tbody></table></div>
<p style="margin-top:12px"><b>Handmade in code:</b> {e('; '.join(cr['handmade']))}.</p>
<p><b>Not used:</b> {e('; '.join(cr['not_used']))}.</p>
</main>
</body>
</html>
"""
open(CARD + '/index.html', 'w').write(H)
N = ("Foraged, all from a cache of movingimagearchive.com clips (rights of each unknown here): hand and pencil from Caught Mapping (1940); record picture and low-passed record sound from Have I Told You Lately That I Love You? (1958); hammer hand from Command Performance (1942); pickup arm from Back of the Mike (1938); skate from Winter in Den Haag (1922); glass rod and spider from Spider Engineers (1956); sound beds from The Unique Contribution Part II (1959) and Going Steady? (1951). "
     "Handmade in code: paper, line, rigs, springs, tones, knocks. Cut with GrabCut; no SAM model. Missing: any listening, a blind reading of this version, a plain X at the crossing.")
open(CARD + '/notes.txt', 'w').write(N + '\n'); print('notes words', len(N.split()))
