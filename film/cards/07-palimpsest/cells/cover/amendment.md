# Proposed amendments from cell cover, revision r1 (for the editor to copy to ../../amendments.md)

1. Still open, needs a decision upstream before cells 4 and 5 inherit it: with the measured miss (0.75 source px, H-hit) the cover and ring 1 are the same size in nearly the same place (offset 21.9 sheet px, about 0.09 of the half-width; the card has about 0.47 radii). With lift's ellipse ring the cover now hides 47 percent of the line (the upper-left arc) and leaves a crescent up to 33 sheet px wide at lower right. The cover fills most of ring 1's interior. This cell did not enlarge the miss.
2. Sound: the 1942 clip's track (b3ef2f32) is narration throughout (spectral evidence in build/sound.json and proof.md). Cells lift and put-back use it as their bed. This cell now uses the 1959 optical-track noise of clip acefc60e instead. The film needs one decision about the bed.
3. Ring 1: this cell follows cells/lift/state/strata.json (fitted ellipse). Put-back's older wide mark is not in that register and is not drawn here.
4. Stock is now one cut from the Library's master scan (sources/cover/loc/02577u.tif, 42 MB, git-ignored; build/run.sh needs it). The ochre is still an ink laid in code.
5. Cover context for strata: layers/pool_final_sheet.json (final polygon, sheet px, source frame 166), parent polygon_0166 in build/polygons.json.
6. Fresh-reader test for this cell is not done by the maker.
