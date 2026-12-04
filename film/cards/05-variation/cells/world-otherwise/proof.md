# Proof — cell world-otherwise (card 05, global frames 1176-1415)

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody played this in real time with sound.
Numbers are from `proof.json`, `registry.json`, `constellation.json`, `sound.json`, written by `build/` (`build/run_all.sh` rebuilds everything, about 90 s).
The maker carried style-bible editor, scene template builder, timing director (B17), registry keeper (S231) and instrument builder (S233). Critic and reader are not the maker and were not run here.

## What is on screen

Five blocks, hard cuts, 240 frames. `W-order` (0-127): close on the disc, the jets fall back into it, a grey body comes out of the disc feet first and goes up the arc; wide, he flies back past his outlines, which close up behind him one by one; close on the mast head, his feet reach the mast and he stands. `W-again` (128-239): the same close, he leaves; cut to the close on the disc, he goes in, the jets stand up, ring 4 slips out at global 1380. The three earlier rings never go back in.

## B17 South Park — Repeatable Graphic Grammar

What was done that is this SCION: the style bible was written as data (`style_bible.json`, from `build/grammar.py`): 7 shapes with their draw call and rule, 3 stage templates (wide, close-mast, close-disc), 3 blocking templates (ENTRY, ARC, HEAD), 6 rules. The scene is five `block(version, blocking, direction)` calls. Nothing is cut or drawn in this cell.

| test | result | label |
|---|---|---|
| zero assets absent from cells/as-it-was | 135 sprite files loaded, all under `cells/as-it-was/layers`; 0 missing; 0 draw ids outside the cell-1 trace/kit; the build's only image reads are its own rendered frames — pass | structurally verified |
| same templates re-render with one field changed, nothing redrawn | the three W-order blocks rendered again with `direction=+1`: 128 of 128 layers (everything under rings and disc) hash-identical to the scene's, order exactly reversed — pass | measured |
| frames used by both versions are the same drawing | 82 run-1 frames occur in both W-order and W-again; 82 have one layer hash — pass | measured |
| one filled body | 240 of 240 frames have exactly one body draw — pass | structurally verified |
| scene reversal with exit and re-entry | frame 1176 opens with the body hidden behind the disc; 128 W-order frames, 118 distinct (bar: 60) — pass | measured |
| the body is the legible centre of the shot | close-mast: body 352-387 px, 103-139 px from centre, reads as a man (head, arms, legs) — pass. wide: 134-152 px, 269-354 px from centre, small. close-disc: 351-374 px long but up to 443 px from centre (it enters at the top-left corner), hidden behind the disc in 56 of 142 frames, and drawn as a soft grey diagonal. **Fail as written** for close-disc and wide: there the disc and rings are the centre, not the body | measured (size, place); perceptually judged by the maker from `sheet.jpg` |

Not enacted, and `proof.json` says so: face direction states, mouth shapes, expression atlas, phoneme chart, dialogue animation, the SCION's own proof scene (four figures arguing over a prop), comic timing, an independent comedy critic, the operator page. Not done: the close-disc template was not re-blocked to put the body nearer the centre, because that would have changed cell 1's published camera.

## S231 World Version Foundry

What was done: `registry.json`, typed records {version id, operation, representation, retained relations, omitted features, provenance} for five versions: W-asit (cell 1, by reference), W-order, W-again (on screen here), V-plate, V-grid (off screen). Each record carries the sha256 of the act trace as read at build time and, for the two on-screen versions, the list of trace ids drawn.

| test | result | label |
|---|---|---|
| at least two versions with named operations | 5 (first blocking; ordering; ordering restored + supplementation; deletion of succession; deletion of place) — pass | structurally verified |
| act trace hash equal across versions | one value, `cd7b4471...57dd`, at render and at proof; this cell never writes `cells/as-it-was/trace.json` — pass | measured |
| drawn bodies are the trace | world position recovered from every drawn body's screen pivot is within 0.636 px of its trace entry (240 frames) — pass | measured |
| retained and omitted relations listed | per version, against cell 1's R1-R7 — pass | structurally verified |
| no version claimed as the true one | `claimed_as_true_world: false` in all five; W-asit is registered as the first blocking, not as the world — pass | structurally verified |

Failed or not done: Goodman's chapter one was not retrieved, so "ordering", "deletion", "supplementation", "composition" are working labels and not a verified reading. No immutable snapshot store, no concurrency protocol, no independent oracle. Limit of the claim: "byte-identical trace" is true of the file and of every body drawn, but neither on-screen version shows the whole trace: W-order omits run-1 frames 100-150 and the climb, W-again omits 94-190 (hard cuts). The open question (remake or redescription?) is not answered; the one thing here that a film run backwards would not do is that the rings stay out.

## S233 Variant Constellation Workshop

What was done: three instruments built on the same 20 phases of the trace, each a file: `strip_plate.jpg` (all phases on one plate, per-pixel minimum), `strip_grid.jpg` (20 cells, one pivot), `reverse_projection.mp4` + `strip_reverse.jpg` (= `strip.jpg`, 12 frames of the scene in screen order). `constellation.json` holds site dossiers, instruments with hashes, four experiments and the comparison.

| test | result | label |
|---|---|---|
| three strips exist and differ | hashes differ; mean absolute difference between pairs 26.4, 36.6, 36.9 levels — pass | measured |
| the order experiment | fed the trace in descending order, the plate is the same picture (hash equal, difference 0.0); the grid changes (18.0); the projection changes (49.1) | measured |
| one relation each shows that the others cannot | plate: the whole path at once and speed as spacing (gap between phases grows 23.5 to 39.5 px), but not which way time ran. grid: the turn alone, pose against pose on one pivot (axis angle 127 through 176/5 to 50 degrees), but not where he is. reverse projection: succession: 34 frames with jets standing while the body is still in the disc, but never two phases side by side — pass | measured / structurally verified |
| lineage | fixed-plate chronophotography, serial photographs in a grid, a strip run backwards: all three marked **constructed analogy**; none documented; no source consulted — pass | structurally verified |
| a reader of the silent strip says he is going back up to where he started | maker, reading `strip.jpg` left to right: yes. **Independent reader not run.** A still strip read right to left gives the forward dive; only the moving version fixes direction | perceptually judged (maker only); otherwise unknown |

The scene uses reverse projection for W-order, over the film's standing arrangement (a plate with every phase but one emptied to an edge), because it is the only one of the three that reversal changes and the only one that keeps one filled body. The plate and the grid break the one-filled rule and stay off screen.
Failed or not done: Variantology 1 was not read; no essay-level index; no independent critic of the comparison. Whether a per-pixel minimum is a fair stand-in for a multiply exposed plate was not tested.

## Stage, format, sound

- Disc: 0 levels from ochre on rendered frames (every 4th); 19 levels on frames decoded from `clip.mp4` (codec ringing at the rim): the 6-level bar holds on rendered frames and **not** on this clip's encode. Ring interiors: 0 pixels off the ring-paper-to-green line. (measured)
- h264 960x960 24 fps 240 frames + aac; 829,572 bytes. 154 distinct frames of 240 (W-again reuses frames of W-order by design); three shot scales; 3 rings at 1379, 4 at 1380. No type, no black shape, no red. (measured / structurally verified)
- Sound: cell 1's wind, splash and ring tone resynthesised sample for sample (max difference from cell 1's wav 0.000046, correlation 1.0); for a reversed block the same samples are flipped (difference from the flipped stem 0.0). Levels dBFS: reversed splash swelling -33.1 then -18.7, reversed wind -26.3, stand -46.4, forward wind -24.8, splash -18.6, ring -21.8. Longest stretch under -60 dBFS 0.0 s. Three foraged beds measured and rejected by cell 1's rule (68ae3c9e flatness 0.145, b8637147 0.023, 965fd226 0.014), so no foraged sound is in this cell. (measured; not listened to)
