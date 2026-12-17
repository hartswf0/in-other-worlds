# Operative Island — genuine LDraw

The single source of truth for the visible construction is `operative-island.mpd`. 12 named model sections, 1,111 Type 1 references, 1,100 rendered physical part instances, 48 geometry/material pools. The original 305-part Beacon is retained. Additional objects are assembled from actual DATs, not visually similar procedural primitives.

## Provenance

- [Original Beacon source archive](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/LegoMorph-Island-Source.zip), original DAT parser and geometry engine, part catalog, and original island model.
- [LDraw library already hosted in tractor-dce-gyo](https://github.com/hartswf0/tractor-dce-gyo/tree/main/ldraw), including train track 53401.dat and wheel bogie 2878c01.dat. Additional recursive files verified against Git blob hashes.
- `genuine-pack.js` is a gzip/base64 data bundle containing 253 original LDraw DAT/primitive texts, unmodified source headers, part descriptions and port definitions, and origin records. `genuine-credits.json` publishes individual authors, licenses and hashes. Original LDraw authors retain credit. LDraw files are distributed under their original headers (predominantly [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).
- [Original source film P002](https://hartswf0.github.io/cineosis-lab/lab/clips/1b7b7e74-43c1-5b79-99b5-f444fbaf6b58.mp4).

## Operation

The viewport contains only the WebGL canvas, not a document frame or a menu. Pick actual part instances. Drag empty space to pan; pinch or scroll to zoom; double tap empty sea to return to overview. The gold assembly fits four seats via catalog contact coordinates; drop onto a seat, or tap an empty seat, then tap the key to dispatch its installed operation. Film pixels are 336 real 3024 plates with the native decoded video changing their Type 1 direct color. The railway moves one actual nested subassembly by modifying its Type 1 translation; the field changes part colors. The four film control plates can be dragged to a vacant 2x2 seat and retain their respective play, stop, or seek behaviors; drag back to their original studs. Tap the blue/white assembly to export the live MPD with current colors and transforms.

## Boundaries

This is a physical-semantics probe, not a general browser/compiler. The scene uses the original Beacon's DAT recursion and CAD part geometry; color handling is simplified for multi-color subparts and special finishes. Tested key contacts and film control contacts are real catalog stud/anti-stud matching; no claim of exhaustive collision or clutch-force verification for the full construction. Film is a single excerpt at 24x14 part resolution, not a planar display or a complete cinema translation; the field is a reduced data experiment rather than the original full Unsettled Atlas. Operative behavior is JavaScript bound to stable MPD role annotations (regular LDraw viewers display the geometry, not those behaviors). No universal HTML/CSS/JS parser is claimed.
