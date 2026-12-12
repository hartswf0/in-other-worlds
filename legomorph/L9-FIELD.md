# L9 · Lego Morph field

**Open:** [`L9-field.html`](./L9-field.html). One file. No server, no network.

The studios L1 to L8 each explore one thing. L9 is one field where the same things meet under one small rule set.
It was built in `tractor-dce-gyo/legomorph/solid/`, on the branch `claude/ecstatic-davinci-8p6v5k`. The status page
with all numbers is `tractor-dce-gyo/legomorph/index.html`.

No file of the studios was changed. `workbench.html` does not list L9: its list carries verdicts from the studios'
oracle, and the oracle has not judged L9. By SCION Law 9 the builder does not award the pass. No pass is claimed.

## It opens on the Beacon Island

L9 now opens on the island of `beacon/Beacon-Island.ldr`, in a sea, with one sun and shadows. The island is the same
LDraw text. What is under it is different. In the Beacon a seat is decided by a table of stud places written by hand.
In L9 each of the 305 parts is made solid from its own file, and the three rules below decide everything.

- Read under the rules, the island is the most solid build yet checked: 299 of 302 parts held where the text puts
  them (three trees were over the size limit of that check). The real sets reach 81.0%.
- With all 305 parts solid, three trees would pass through another part where the text puts them. The branches of
  the small pine (2435) pass through the slope beside it and the plate above it. Each tree stands at the nearest
  place that holds it. Then 305 of 305 parts are held, and no two share volume.
- The Beacon's operations are gestures on things here, not buttons. The wedge on the water opens every build in
  layers. Each change puts a stud on the ring, and a tap on a stud puts the field back to that moment. A part taken
  from a held seat to the rim keeps that seat, and a tap sends it home. A tap on the ring brings that side forward.
- While a part is in the hand, every place in the centre where contact would hold it gets a dot, and the card
  counts them: 196 places for a 2 x 2 brick, 209 for a 2 x 4. This is the Post Island's idea, a count of what a
  choice leaves, asked of the contact rules. The count is a floor: only places one stud pitch apart, in one turn,
  reached from above, are asked.
- Under contact the island is 8 builds, not one (203, 32, 22, 18, 11, 10, 7 and 2 parts). The pier and a strip of
  the beach lie beside the main island, and no part that holds bridges the seam.
- The Post Island (`beacon/300/`), read under the same rules, is whole: 300 of 300 parts held, none sharing volume.
  The homestead of the Odyssey Archipelago (`island.html`): 602 of 748 parts held, 36 touch nothing, 14 share volume.
- `L9-field.html?open=pile` opens the earlier pile of loose parts.

## The rules

1. Two things never share volume.
2. Where their skins touch, they rub.
3. A thing that is blocked on four sides is held.

There is no stud table, no port list, no grid, and no material number for plastic. A hold is found on the shape of
the real LDraw file. All 23,511 part files of the library were measured this way. The six piles on the rim are the
families that the measurement gives.

## What you do

- Drag a part from the rim into the centre. It is solid there. The card says what the rules say.
- Lift a part of the island. What it holds up comes with it. The card says "would hold here" before you let go.
- Tap a part to see its measured holds, drawn on the part. A loose part turns on a tap. A held part does not.
- Drag a tool from the tools pile onto a thing, and let go.
- Drag the ring to turn the field. Let it go fast to whip the centre.
- Let an LDraw file go on the field, or paste LDraw text. The build is read under the rules.

| Tool | Studio word | What it does |
|---|---|---|
| hammer | compactor | Packs sand. Drives a part into sand. Shakes off what no part holds. |
| shovel | scoop | Digs sand and puts the same sand down beside the hole. |
| water | `m88:HYDRATE` | Wets sand. Wet sand holds a wall. |
| fire | `m88:KILN_FIRE` | Fires sand into a rigid part. |
| solvent | `m88:SOLVENT_WELD` | Joins the parts of a build into one body. |
| wedge | — | Parts a part from the parts that hold it. |
| lens | tomography, in part | Shows through a part, with its marks. |
| camera | — | Writes the build as LDraw text. |

## How it is joined to the studios

- **The same record.** L9 keeps `<script id="legomorph-agent-substrate">` under `legomorph-substrate/v1`, with
  `lineage: "L9-field"`: the turntable, each piece (part file, family, place, phase), the rim, the tools, the invariants.
- **No menus.** The page has no `select`, `input`, `button`, or `dialog` element. The record counts them.
- **The same matter.** Sand that slumps, packs, and is fired. Water, fire, solvent. The whip of the wheel.

## What is different, and what is not joined

- A studio computes clutch in newtons from stated numbers `[E, σ_y, c, κ, μ]` and a relief of 20 by 8 LDU. L9 states
  none of these. Its measure of a hold is the area of skin that rubs, in LDU².
- L9's sand is a height for each column. It has no arch and no tunnel. The studios' sand has both.
- In L9 wet sand stays wet. In the studios water can be taken back.
- Clay that blends, the press mould, the tomography, and the sound are in the studios only.
- The one file carries 397 part files. The whole library is on the rim when the field is served from
  `tractor-dce-gyo/legomorph/solid/index.html`.

## What was checked, and by whom

By the builder, not by an independent critic:

- Each tool was dragged onto its thing with a real pointer in a browser. 13 steps. No page error.
- The island was played with a real pointer: lift the cap of the light, tap a trail stud to put it back, throw a
  brick onto the island, count its places, open and close the layers, take a flower to the rim and tap it home,
  pack the sand, tap the ring. 8 of 8 steps did what was meant. In a phone-sized window the cap was lifted by touch.
- The sounds were not heard, and no real phone was used.
- Sand volume before and after every press and dig: 144,000 LDU³.
- A brick put back into a fired print is held, with 508 LDU² of skin rubbing.
- The record reports 0 menu elements and 0 pairs of parts that share volume in every run.
- The wheel's fast release was sent as events in the page, because the test browser draws too slowly for a real
  fast move. The press on the ring was a real pointer.
