# LegoMorph · The Landing

[Play](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/) · [Build pad](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/?build=1) · [Sirens](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/?world=sirens) · [Ithaca](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/?world=palace-of-odysseus) · [300-piece town](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/?town=1) · [Train the predictor](training/README.md)

## Play

Drag the water to orbit. Pinch or scroll to zoom. The corner marks fit the scene. Tap the lighthouse lamp on the Landing for night.

- **People** opens 32 minifigures plus a cow and a fish. Swipe the strip, use the arrows or pull a miniature into the scene. Tap someone and use Dress to cycle through hats, faces, shirts and legs.
- **Vehicles** opens 12 assemblies. Tap to swap the main vehicle on the Landing, or drag one to add it separately. Drag a person onto a vehicle or use Ride. Select a destination with Drive, Fly, Row or Walk. Tap the name to move in close. These are play poses with simplified paths, seating and scale.
- **Bricks** opens Next brick. Tap an exposed stud, compare candidates and press Place. Tap a different surface to move the target. Turn, Paint and Browse let you override the model. In open water, starter plates can form a raft. The first placement starts a history.
- **Worlds** opens 15 working spaces. The Landing, Build pad and Post Island are editable. Twelve Odyssey scenes load from the original MPDs as fixed scenery. Add pieces on compatible surfaces or add people and vehicles. Each place saves separately in the current browser. A link opens a place. Personal edits are local.
- **Desk** unfolds the full field. On the Landing and Post Island, pull S004, S115, S143 or S186 inward. Hold its picture to try the operation, tap to keep it. Post Island also has the original routes, couriers, 300-piece inventory and morphs. Use Play to fold the tools back up.

## Scope

The desktop and mobile pages share the same LDraw geometry. The animated people and vehicles are separate from the structural graph. The MPD export includes the movable cast at display scale. LDR includes the scenery and placed bricks. For a working save, use JSON in the same world. Physical stability, clutch strength, accessibility, exact collisions against irregular parts and motion paths are unverified. A contact count is a digital grid check.

The 12 Odyssey scenes contain 28,558 type-1 placements in total. The Palace contains 4,869. Instancing reuses shapes. The software renderer caches the stage depth buffer. The stage has its own saved additions. Imported scenes can contain overlaps and decorative placements that an upright stud solver cannot reproduce. A small depth bias separates coplanar tiles.

The [training report](training.json) records what the model actually predicts. It ranks designs within the small build catalog. The larger taxonomy index in Find is for lookup. Repetition is a strong baseline. Try a run of bricks, a corner, then a change in material and watch how the three guesses change. If two matching bricks form the start of a row, the tool tests an extension before returning to a stacked suggestion.

## Source and credits

The runtime is plain HTML, CSS and JavaScript. Serve this directory with a static HTTP server. The [source package](Post-Island-source.zip) contains split source, the derived LDraw data, the packed model and the build script. Run `python3 pack.py` to recreate the three runtime files. The previous [desk](desk.html), its [source](desk-source.zip) and the [route puzzle](routes.html) are retained. The earlier proof.json describes the 300-piece town. See [landing-checks.json](landing-checks.json) for the new checks.

- [Tractor DCE GYO](https://github.com/hartswf0/tractor-dce-gyo/tree/cb3ce1285ad01ee4c738e433247374c484ab3041) supplies the [LDraw kits](https://github.com/hartswf0/tractor-dce-gyo/tree/cb3ce1285ad01ee4c738e433247374c484ab3041/kits), [Film Butter donors](https://github.com/hartswf0/tractor-dce-gyo/tree/cb3ce1285ad01ee4c738e433247374c484ab3041/film-readymades/donors), minifigure library, taxonomy and [Odyssey set cards](https://github.com/hartswf0/tractor-dce-gyo/tree/cb3ce1285ad01ee4c738e433247374c484ab3041/odyssey/cards). The Odyssey sets credit word to world and the forage product scripts. [Browse the original sets](https://hartswf0.github.io/tractor-dce-gyo/odyssey/kits/).
- Town car by James Jessiman. Scooter adapted from 10243 by Willy Tschager. Farm tractor, mower and cow from 7637 by Marc Giraudet. Runabout and hauler from 4838, digger from 4915 and helicopter from 4918 by Ken Drew. Radar vehicle from 889 by Willy Tschager, lunar buggy from 1621 by Damien Roux, floatplane from 5935 by Stan Isachenko. Rowboat and fish use LDraw parts 2551 and 64648. The cast combines 24 new outfits and eight colour studies derived from Tractor’s curated figures. Parts are reused, recoloured, articulated and repositioned for play. The runtime flattens submodels and keeps face geometry and part attribution.
- This software uses the [LDraw Parts Library](https://www.ldraw.org/) and models from the [Official Model Repository](https://omr.ldraw.org/). See [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and the individual author and licence lines retained in the data. LEGO® is a trademark of the LEGO Group, which does not sponsor, authorize or endorse this work. Three.js and font licences are embedded.
