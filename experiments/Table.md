# Common Table

[Play](https://hartswf0.github.io/in-other-worlds/experiments/studs.html) · [See all thirteen](https://hartswf0.github.io/in-other-worlds/experiments/studs.html#all) · [Previous single-world version](https://hartswf0.github.io/in-other-worlds/experiments/studs-single.html)

Drag the wood to pan. Pinch or use a wheel to zoom. Tap the wood to go wide. A lift near the edge carries your hand across the table. Reload to put every piece home.

## At the workbench

Open [Common-Table.mpd](Common-Table.mpd) in an LDraw reader. Compare it with [Bridge-in-Rain.mpd](Bridge-in-Rain.mpd). The thirteen independent bases sit on a common plane. The table surface belongs to the lighting and display. Both files use the same [2,257 physical elements](Table-Parts.csv) in 317 part and color combinations. Counts cover the initial construction. Colored changes during play indicate conditions in the simulation. They do not consume extra bricks.

Lift the timber deck and the low ford vertically. The same 3035 plate locates both. In Rain the deck sits 48 LDU lower and 20 LDU farther forward relative to the scene origin. Four corner studs hold it. The taller path sits a plate above the stone path. The cloud foot has a compatible seat upstream in either world.

Each black strip is a 3795 plate held by two diagonally opposed studs. Lift at both ends. Each of the six columns can record two actions together. The navy 3020 at the right front corner accepts a visiting tool. Turn the drain a quarter turn. The letter, beacon and arch sit along the front row.

## How the table works

The single HTML file contains readable JavaScript, the initial MPD and compressed triangle buffers expanded from the official LDraw library. No network calls are needed after loading. The same part instances supply the picture, the grab tests and the portable groups. The player expects these names and origins. Independent MPD edits do not rewrite the bundled game.

The two crossings trade places. Weather can move independently. Each visitor remembers an action. Visitors swap between the twelve sets with a visitor seat. All thirteen take memory strips and the six visiting tools. Installing a second visiting tool returns the previous one home. Each strip carries its own recording, and the receiving world evaluates it under its own rules. The local experiment agent searches six-beat alternatives. Actions and recordings last until reload.

## Digital checks

The source model has 156 named sections and 222 step boundaries. The inventory counts type 1 placements down to the DAT boundary. LDraw library part headers include updates through 2026-11. Contributor names and licenses accompany the embedded geometry.

Checks included recursive expansion, equal inventories before and after exchange, stud contact graphs, non-mating mesh intersections and sampled vertical lifts or door swings. River and Rain were tested separately with each crossing and with and without the storm. The 72 visiting tool placements were checked against surrounding geometry. The contact model treats known mating surfaces separately. Travel between boards is animated and does not run a rigid-body solver. Check clutch, hinge friction, finger access and support of lifted modules on a physical build.
