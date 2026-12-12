# Post Island · LegoMorph

[Open the brick desk](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#94089) · [Original Beacon Island](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/) · [Street puzzle and inventory](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/routes.html#94089)

**What can this town still do after you move one brick?** A lighthouse can lend its light to a water tower. A pile of loose pieces can take the mail. A painted tile can cut a street.

## Start with your hands

- Pull the lamp from the striped tower onto the highlighted blue tank. The lantern goes with its roof. The old tank cap comes back in two attached pieces. Try the same gesture between the two pictures on the Morphs paper. Tap the counter to undo.
- Tap a brick to work at its joint. Turn it, park it, follow the pieces it supports, change its shape or trade it for another assembly. A new selection of shapes comes from the geometry of the current joint.
- Pull any stack in from the edge. Its mark grows into a label and a working paper. Take a piece, join two loose pieces or leave one at the edge for later. Pull the head of a paper outward to fold it. Tap **Spread** to reach all 100 designs.
- Touch Pip, Tug or Skipper. Hold a courier to get a build you can take apart. Drop your own loose assembly on the envelope to send it. The assembly comes back joined.
- Drag a yellow street to move a district. The preview shows possible sites. Tap a yellow tile first to work on that tile individually. Drag the envelope to a building to address a letter. Try the **Streets** paper to pin sites and count what remains possible.
- Pull the compass, the sun or the history counter inward to unfold them. Drag the water to orbit. Pinch to scale. Double-tap a brick to focus or double-tap the water to clear the desk and fit the island. The parcel opens a bottom-up assembly view.

The starting town has 300 pieces, 32 designs and 78 part-colour combinations. Twelve loose pieces and the three courier models sit outside that count. A trade parks the outgoing pieces. Building, copying and taking a new part from a stack can change the inventory.

## Try three addresses

- [Town 94,089](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#94089) has five stops and a separate loop of four. After the first delivery, drag the Chapel from the paper to the centre. Four districts change and the next courier can reach all nine.
- [Pin the Exchange](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#94089.4). Of the 9,216 layouts left, none serves every stop. The centre must be straight to reach all nine. Release the pin to change that.
- [Orchard by the second stop](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/#94089~42) asks for a time limit on one letter. Change the deadline and watch the number of qualifying towns.

The address records the town, pins, optional full-route rule and any open delivery request. Free edits and the position of papers are saved locally. To carry individual edits to another machine use Files. Open the base URL without an address to resume the locally saved desk.

## What the counter counts

The frame uses 46 pieces. Nine distinct districts use the remaining 254. Each can turn four ways. Every internal street edge has to match its neighbour. Both external gates are fixed. The search checks all 4,096 internal edge masks.

| Constraint | Calculation | Result |
|---|---|---:|
| Assign districts and rotations | 9! × 4⁹ | 95,126,814,720 |
| Match every seam and both gates | 3 plans × 5! × 4! × 2⁴ | 138,240 |
| Reach all nine addresses | 2 plans × 5! × 4! × 2⁴ | 92,160 |

Those figures describe the initial district kit. The courier also walks the current yellow tile grid. For example, recolouring the centre tile of the Beacon district in town 94,089 cuts the first delivery from five stops to two. A street move carries edits above the floor and rejects a missing floor or a conflict at a seam.

## Four SCION experiments

Pull a numbered mark into the centre for a preview. Move back out to cancel, or let go to keep it. Tap the mark to try its other outcomes where available.

| Mark | What it changes |
|---|---|
| S004 · Sketchpad | Exchange a round brick for a plate. Nine pieces follow it down two plate heights. |
| S115 · SEEK | Insert a yellow plate under the roof. Remove it again and watch the roof settle. |
| S143 · Garry’s Mod | Lift one bakery window or the five pieces connected above and including it. |
| S186 · Blender MCP | Move the light or your selected assembly to a matching seat. The displaced pieces stay together. |

These four rules run locally on the current model. The source archive includes the underlying SCION texts.

## Reproduce

The [source](Post-Island-source.zip) includes the unbundled scripts, 371 LDraw files, a 100-design working palette, a searchable 33,820-record index, the tests, styles, fonts and Three.js. Run `python3 pack.py` in the extracted folder to build the page. No remote asset loading is needed to play.

Run `node audit.cjs`, `node inquiry.cjs`, `node routes.cjs` and `node trades.cjs` to check the inventory, layout enumeration, letter deadlines, the live route walker and the guided trades. The optional interaction tests use Python Playwright with Chromium. Set `CHROMIUM` to its executable and run `python3 qa/play.py live-phone`. Other test modes include `phone`, `mine-phone`, `marks-phone`, `extra-desk` and `all-desk`.

[Results](proof.json) include all 138,240 distinct codes. Geometric witnesses cover 171 combinations of pattern, site, district and rotation. The checks model upright contacts, occupied volumes and an ordered placement on a work surface. Foundation plates initially lie separately. Physical clutch, tipping, finger clearance and real-world parts availability remain untested.

### Sources


- [The Guest Rule](https://hartswf0.github.io/in-other-worlds/desk/?island=m88), [Taxonomizer](https://hartswf0.github.io/tractor-dce-gyo/taxonomizer.html) and Fovea Morph inform the scale changes and direct manipulation.
- [In Other Worlds](https://github.com/hartswf0/in-other-worlds/tree/8df2ee6b74b0688433a62095eb1ff9bee271bcb5) provides the SCION materials and Three.js distribution.
- [LDraw source files](https://github.com/hartswf0/tractor-dce-gyo/tree/cb3ce1285ad01ee4c738e433247374c484ab3041/ldraw) retain their authors and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) headers. The page derives meshes and stamps from those files. The title opens the guide and the credits. Three.js and font licenses are included.
- Original fan model. LEGO® is a trademark of the LEGO Group, which has no affiliation with this work.
