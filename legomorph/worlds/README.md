# LegoMorph world index

[Browse the collection](https://hartswf0.github.io/in-other-worlds/legomorph/worlds/) · [Grid](https://hartswf0.github.io/in-other-worlds/legomorph/worlds/?view=grid) · [Harbour](https://hartswf0.github.io/in-other-worlds/legomorph/worlds/harbour.html)

The list in `index.html` is the catalogue. It includes 25 distinct pages plus the build pad, the town and 12 Odyssey settings in The Landing. The index uses real links so each world runs full screen at its own address. The browser’s Back button restores the view, filter and selection. Use the arrow keys to browse, Enter to open a world and / to search. Saved bookmarks stay in the current browser.

## Adding a world

1. Put a transparent preview in `views/` with the same name as the new entry’s ID, with a `.webp` extension.
2. Add a list item to `#names` in `index.html`. Give it a unique data-id, the family, a short hint and search terms. Keep the link relative to this directory.
3. Update the ordinal numbers and the counts by the category links. Refresh the asset version strings when changing the JavaScript or CSS.
4. Copy the index to `../workbench.html` with `<base href="./worlds/">` in the head. The old two-pane workbench lives at [workbench-classic.html](../workbench-classic.html). [Material Studio](../) keeps the original directory root.

## Models and artwork

Harbour, Up Back, Breakwater and Typewriter are separate editions. They load a shared snapshot of their original Three.js, data and icon scripts in `kit/` and use separate local save keys. Beacon Post remains at [typewriter/](../typewriter/). The original in-world credits and licenses are retained in the pages and their scripts.

The previews use the LegoMorph orthographic renderer, including the archived Beacon and Landing models, the Odyssey scene pack, the seaplane and the typewriter. The material studies use illustrations made with parts from the same collection. The water texture comes from Harbour. Navigation and Instrument Serif follow [Make Photo](https://hartswf0.github.io/make-photo/). See [OFL.txt](OFL.txt) for the font license.
