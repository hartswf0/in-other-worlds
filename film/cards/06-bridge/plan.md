# Card 06, The Bridge: plan

Director's plan, 2026-12-04. The frozen bar is `plan.json`; the shared stage is `stage.py` with `ref/geometry.json`. This file explains them.

## Thesis

A photographed man stands at the cut edge of what is. Across a gap a draughtsman's hand has a drawn house. The hand gives the house up: its outline unravels into a span laid across the gap, two drawn edges with paper between. The man puts his real shoe on the drawn line. It gives, and he pulls back. The hand hauls the span taut; both lines draw in toward each other at the middle. He steps again, the same step, and this time the line carries him. He crosses on the top line with the paper under it still empty, dips once at the waist when the pull eases, is caught, and steps off. What is left is two discs and a span that only holds while it is under tension from both sides: the card.

The span is never a picture of a bridge. It is a simulated band whose state (slack or taut) decides what the foot does. That is the difference between depicting an affordance and implementing one.

## The defining beat

**The second step (cell D, about 39 to 42 s).** In close-up, a shoe at least a third of the frame wide comes down on the same ink line that dropped away under it fifteen seconds earlier. The line deflects a little and stops. The heel settles. The other foot leaves the bank. Everything before this sets up the doubt; everything after spends it. It is paired with **the first step (cell C, about 27 to 31 s)**, where the same source frames of the same shoe meet the same line slack, the line goes down under it continuously for about a second, and the foot is pulled back onto the bank.

## Aesthetic target, sampled from the card

- Paper `(251, 244, 232)`, green `(25, 61, 52)`, ochre `(188, 139, 42)`, ink `(28, 27, 21)`; sampled by median from `ref/card.png`.
- Flat cut-paper discs; a single ink line about 2 card px wide. No gradients, no drop shadows, no vignette, no grain added.
- **Its own style: a draughtsman's table.** Not the disc-and-cutout tableau of cards 01 and 02. The film is a line film. One side is photographic cut-outs in their own greys (shoes, trouser cuffs, children, a hand), laid on paper like prints on a drawing board; the other side is pencil and ink line made in code. The camera moves between the card's own framing (WIDE) and close work at 6 to 8 times that scale, where a shoe is 300 to 380 px wide and the ink line is a 12 to 16 px stroke.
- Footage is never tinted, posterised or halftoned. Upscaling is Lanczos only; the 320 x 240 sources will be soft at close scale and that softness is left alone.
- Cuts only. No dissolves, no cross-fades, no fades to or from colour.
- Type appears once, in the last shot, where the card carries it, in the card's positions.

## Footage that exists (looked at, not only searched)

Forage runs: `forage.py` regex searches for rope/haul, draft/plan, bridge/cross, architecture; then a one-frame overview of all 405 sound clips (`sources/sheets/all_0..2.jpg`) and ten-frame strips of 16 candidates (`sources/sheets/s1.jpg`, `s2.jpg`, `sp.jpg`). Chosen by looking:

| id | film | clip | what is in it | used as |
|---|---|---|---|---|
| `f97abd9f-8945-512b-adb5-dbf462ac3a40` | Speech: Platform Posture and Appearance (1949) | 10.0 s, 320x240, sound; source 437.6 to 447.7 s | Close-up of a man's two black shoes and trouser cuffs on a pale floor: weight shifts, a heel lifts, a foot steps forward and back | THE FEET: cut out frame by frame; the walker |
| `0f8a091e-f966-5adb-831a-d3ad8f0eea94` | Health: Your Posture (1953) | 54.1 s, 640x480, sound; source 347.3 to 401.3 s | 12 to 18 s boys climbing and standing on a jungle gym; 24 to 32 s a woman reaching up to pin a sheet on a clothesline; 32 to 37 s children walking along a fallen log with arms out | The world that is: an unmodified fragment (log crossing) on the green bank; clothesline as a second real line bearing weight |
| `3a48bbc4-5fc6-51e8-9958-22c51ab9e758` | Fundo in Chile (1949) | 13.2 s, 320x240, silent; source 752.5 to 765.7 s | 2.6 to 8 s two men over plans at a drafting table; 8 to 13 s a hand with a pencil on a drawn house plan and elevations | THE PROPOSAL: the hand; the drawn house traced as key contour |
| `c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b` | Caught Mapping (1940) | 6.1 s, 320x240, sound; source 254.4 to 260.5 s | A large hand with a pen drawing a line on a map, then lifting and moving right | The hand drawing and hauling (its real rightward move is the haul) |
| `3b66fbdb-f179-508d-a579-b66a432876e2` | How Our Country Grew (1950) | 22.9 s | Model housing blocks appearing one by one on a plain ground | Reserve only (proposal imagery), not planned |
| `8a8be5c4-…`, `b9bbcf68-…` | Spider Engineers (1956) | 24.5 s, 12.9 s, 640x480, silent | A spider hanging on its line; a probe touching web threads | Reserve only; not planned (a third actor would blur the two banks) |

Looked at and rejected: `cfdc3fa9` ("tug of war" is a football scrimmage), `a1ae303e` (pistol drill, not hauling), `4e52feb5` (2.3 s landscape, no men visible), `652e9a2d` (boys diving into a pond: a leap, not a crossing).

Credit form for each: title and year; author "via movingimagearchive.com"; license "Rights as listed by movingimagearchive.com (largely public domain); not independently verified"; source_url the clip page from `index.json`; start, end; used_as.

## Timed shot list (58 s, 1392 frames at 24 fps)

World units are card px (`stage.py`). WIDE is the card's own framing.

### Cell A, the bank: 0.0 to 11.0 s

| t | seen | heard | material |
|---|---|---|---|
| 0.0 to 3.0 | MID on the green disc, full screen height. On it, as a rectangular print laid on the green paper, the unmodified log-crossing fragment plays: children walking a fallen log, arms out. | That clip's own sound | FORAGED (Health: Your Posture, 32 to 37 s), unaltered apart from scale |
| 3.0 to 6.5 | CUT to CLOSE at the flat of the bank. The shoes (cut-outs) walk right along the bank floor to the cut edge and stop with the toes at the corner. | Shoes clip sound; footfalls on contact frames | FORAGED cut-outs (Platform Posture), HANDMADE disc and floor |
| 6.5 to 9.5 | The leading foot reaches out past the edge over bare paper, hangs, finds nothing, and comes back. Weight goes back onto the heel. | Shoes clip sound continues | FORAGED cut-outs placed by a contact layer; nothing drawn in the gap |
| 9.5 to 11.0 | CUT to WIDE: the green disc with its flat, the feet tiny at the edge; far right the ochre disc; nothing between. | Room tone from the clip | HANDMADE stage, FORAGED feet |

### Cell B, the proposal: 11.0 to 22.0 s

| t | seen | heard | material |
|---|---|---|---|
| 11.0 to 14.0 | CUT to CLOSE on the ochre bank. The draughtsman's hand with pencil (cut-out, at least a third of the frame) rests beside a small house drawn in pencil line: the elevation traced from the plan in the footage. | Caught Mapping clip sound; pencil on paper (synthesised from stroke speed) | FORAGED hand cut-outs (Fundo in Chile / Caught Mapping); HANDMADE drawn house (contour traced from a foraged frame) |
| 14.0 to 19.5 | The pencil touches the house and its outline comes undone: roof, walls and door open out, frame by frame, into one long closed outline that pays out leftward across the paper. The house stays recognisable for the first third, then is a long narrow outline: two edges. | Pencil sound follows line speed | HANDMADE drawn metamorphosis, 132 drawn frames |
| 19.5 to 22.0 | CUT to WIDE. The outline's far end arrives at the two corners of the green flat and lies slack, bellied down, between the banks: `SLACK_TOP`, `SLACK_BOT`. Where the house was there is ochre paper. | Low handmade band tone begins (slack: low pitch) | HANDMADE |

### Cell C, the step: 22.0 to 35.0 s

| t | seen | heard | material |
|---|---|---|---|
| 22.0 to 25.0 | CLOSE at the green corner. The slack top line leaves the bank at the feet. The leading shoe lifts and reaches for it. | Shoes clip sound | FORAGED feet; HANDMADE line |
| 25.0 to 30.5 | The shoe comes down on the line. The line goes down under it, continuously, the sag spreading along the span; the trailing heel lifts as weight transfers; the shoe sinks at least 12 world px. The bottom line is not touched. | Band tone drops in pitch with the sag (pitch from the simulation's tension); a creak | Band is the simulation; feet by IK onto the simulated line |
| 30.5 to 33.0 | The foot is pulled back; weight returns to the bank foot; the line swings up and settles slack. | Footfall on the bank | as above |
| 33.0 to 35.0 | CUT to WIDE: both banks, slack span, feet back on the green edge, the hand at the ochre end. | Band tone, low | as above |

### Cell D, the haul and the crossing: 35.0 to 49.0 s

| t | seen | heard | material |
|---|---|---|---|
| 35.0 to 39.0 | CLOSE on the ochre end. The hand closes on the span's end and hauls it in, hand over paper, to the right; slack runs out of the lines. CUT to MID: both lines rise, straighten, then draw in toward each other at the middle until they hold the card's curve. They do not touch. | Band tone rises in pitch as tension rises | FORAGED hand cut-outs deformed with handles; HANDMADE band |
| 39.0 to 42.0 | CUT to CLOSE at the green corner: **the same step**, same source frames. The shoe comes down; the line gives a little and stops. The heel settles. The other foot leaves the bank. | Footfall; the tone barely moves | FORAGED feet, band simulation |
| 42.0 to 46.5 | MID then CLOSE: he walks the top line down toward the waist, one foot before the other. At the waist the pull eases: the line dips under him by several px, the lines nearly close. CUT to the hand: it hauls. CUT back: the line comes up. The paper under the line is empty throughout. | Tone sags and recovers | as above |
| 46.5 to 49.0 | He walks up the far half and steps off onto the ochre bank. The hand lets go; the span keeps its shape. | Footfall on ochre side | as above |

### Editor's ending: 49.0 to 58.0 s

| t | seen | heard | material |
|---|---|---|---|
| 49.0 to 52.0 | WIDE, the card's framing: green disc with flat, span in the card's curve, ochre disc, the feet on the ochre side, the hand. | Band tone, steady | cells' elements |
| 52.0 to 54.0 | The feet walk off the ochre disc to the right and out of frame; the hand is drawn off the same way, in frame-by-frame moves. Nothing fades. | Two footfalls, then tone only | FORAGED cut-outs |
| 54.0 to 58.0 | CUT: the card's type in the card's positions. Two discs, two lines, paper. Hold 4 s. | Tone rings out and ends with the last frame | HANDMADE stage; type from the plate crop or set by hand in the card's positions |

## The swarm of swarms

Four cells, four different operations, then a montage editor.

1. **A, bank: capture to interaction.** Recover a floor and an edge from footage and make them act on a cut-out. (B53, S073, S215)
2. **B, proposal: drawn metamorphosis.** One drawn figure becomes another through an inspectable family of in-betweens. (B7, S022, S062)
3. **C, step: rival executable hypotheses told apart by one intervention.** Three programs for one line; one foot. (B33, S260, S212, S001)
4. **D, haul: a plan meets a situation; three ways to make a shape, one of which bears.** (B9, B35, S240, S234)
5. **Editor: assembly, ledger, constraint proof.** (B29, B31, B54, S183, S215, S273, S274, S198; B30 not available)

Each cell's proof, the bar, the reader questions and the intended reading are in `plan.json`.

## Shared contract

- Import `stage.py`. Do not redraw the discs or re-measure the card.
- The span has three named states: none; SLACK (`SLACK_TOP`, `SLACK_BOT`); CARD (`TOP`, `BOT`). B ends on SLACK. C starts and ends on SLACK. D starts on SLACK and ends on CARD.
- The band simulation is owned by cell C (`cells/step/band.py`) and reused by D. So that D is not blocked, D may start from its own copy and reconcile; the interface is `Band(tension).step(load_x, load_force) -> top, bot polylines in world px`, with SLACK at tension 0 and CARD at tension 1.
- The feet are one cut-out set, owned by cell A (`cells/bank/feet/`: RGBA frames plus per-frame sole contact points and ankle points in source px). C and D reuse it. So that C and D are not blocked, each may cut its own working subset from the same clip with the same method and switch to A's set when it lands.
- Shoe length on stage is `SHOE_LEN` = 18 world px; the bank floor is `FLOOR_Y`.
- Each cell delivers `cells/<name>/scene.mp4` (960x960, 24 fps, with its sound as AAC), `build.py`, `ledger.json` (every element: source, timecode, transform chain, licence), `proof.json` (its measured proof), and a silent, textless frame run `frames-proof/` for the cause test.
- Committed size per cell under 10 MB. Raw frames and wavs stay in ignored folders.
