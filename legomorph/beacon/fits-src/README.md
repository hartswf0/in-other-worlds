# Beacon Island · lit places

`../fits.html` is a variant of the owner's page `../index.html` (Beacon Island · LegoMorph Desk).
The piece in the hand lights every stud where it fits and is pulled to the nearest place.
Everything else is the owner's page, unchanged.

## What is different

- At pickup the page finds every seat once. A seat is a full pose that the owner's rule (`fitHere`) accepts, anchored on an open stud.
- The studs of the seats are lit: pale dots with an amber halo, sharp near the hand, faint far from it.
- The aim point is the piece. On touch the piece rides 46 px above the finger.
- The ghost stands on the seat nearest to the aim point, within max(44 px, 2.4 studs). Release sets what the ghost shows.
- A second finger, the R key or the wheel turns the held piece a quarter turn. If it fits nowhere as it is, it takes the first turn that fits.
- Open water takes the piece only where the aim point has no part of the model under it and no seat is in reach.
- A piece no longer lands behind the model. A seat is offered only where it would show.
- The scene and the shadow map are drawn again only when the ghost changes.
- Dragging to the rim parks the piece, as before.

## Files

- `gesture.js`, `scene.js`, `shell.html`: the three changed source files, complete.
- `changes.diff`: unified diff against the owner's source.
- `results.json`: measured results, 2026-12-12, on a cloud container with software GL. Not a phone.

## Build

1. Unzip `../LegoMorph-Island-Source.zip`. It gives a folder `tide/`.
2. Copy `gesture.js`, `scene.js` and `shell.html` from here into `tide/src/`. Or run `patch -p1 < changes.diff` beside `tide/`.
3. Run `python3 tide/pack.py`. It needs only the standard library.
4. The page is `tide/pub/LegoMorph-Island.html`. It is byte-identical to `../fits.html`.

Without step 2 the same command gives the owner's `../index.html`, byte for byte.

## Check hook

Open `fits.html?check`. Then `window.LegoMorphHand(true)` returns the seats, the lit studs, the ghost and the aim point while a piece is held. Without `?check` the hook does not exist.
