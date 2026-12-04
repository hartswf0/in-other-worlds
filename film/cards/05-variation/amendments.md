# Amendments — card 05

plan.json and stage.py are frozen (director, 2026-12-04). Makers: propose changes below (date, cell, what, why, evidence) and keep working to the bar as written.

## 2026-12-04, cell let-go
- What: let-go was built on its own run-1 revision (stand at feet (188,208), mast tip (170,40), body 2x source, flight 72 frames to the disc centre) because cells/as-it-was/kit.json was not yet published. Proposal: the editor either re-renders let-go from cell 1's kit (build/engine.py constants MAST_TIP, FOOT, KB, T1, stand/flight frame ranges) or accepts the mismatch at the cut 311/312. Evidence: cells/let-go/proof.md.
- What: the bar "first 24 frames equal run 1, mean abs difference under 1.0" cannot hold while the run-1 outlines and ring 1 are on the paper. Measured 2.15 (wide) and 6.78 (close); 0.0 with those two layers off. Proposal: state the test on the body, mast and attendant layers.
- What: sound in let-go is handmade only; the editor's continuous foraged bed should replace this cell's bed.

## 2026-12-04 — cell as-it-was (maker)

1. **Mast head.** Plan: mast head at about (170,95). Built: hold point (176,140), stand point (body centre) (225.7,86.6); the spire runs off the top. Published in `cells/as-it-was/kit.json`. Why: the body centre at the stand sits above and right of where the feet hold the mast.
2. **Mirror.** The source dive goes right-to-left; the flight cut-outs are flipped so the mast is left and the disc right. The climb is not flipped.
3. **Pan undo.** Plan: undo the camera pan to get the flight in world coordinates. Done only for the stand (frames 286-299, mast in view). Over the flight the LK background estimate drifts on cloud (a mast panorama built from it smeared), so the stage path is a handmade ballistic curve from the measured stand point to the disc centre. Formula in kit.json.
4. **Outlines.** Plan: every sixth pose. Built: every 12th source frame (15 outlines), 3 px maximum. Why: at every sixth the outlines overlapped into a solid comb and their interiors no longer read as empty (looked at on a frame sheet).
5. **Splash.** Plan: splash FORAGED from frames 515-700. Not achieved: bright spray on bright ground, both a luma key and a difference matte took the whole band. Built instead: a HANDMADE splash of open green jets (`kit.draw_splash`). Cells 4 and 5 should use that function.
6. **Sound bed.** The 652e9a2d pool track failed the stated cleanliness rule (spectral flatness 0.026, tonal peak ratio 16.4); a handmade air bed is used.
7. **Lit frames.** From source frame 446 the diver is sunlit (light on light). Those cut-outs are printed down by 0.55 so the body does not vanish on the paper.
8. **Late kit.** kit.json was published at about 45 minutes, not 20. Cell let-go had by then cut its own diver; its mast head and path may differ from this kit by some pixels. The editor should check R1 (same mast head) across cells 1 and 2.

## 2026-12-04, cell chorus (maker)
1. **Three rates, not two.** The outlines run at 3:2 as written. The filled body is a third oscillator at 1 (one dive per period). Why: with only two wrapped rates the photographic body would enter the disc two or three times in the cell and the film would owe two more rings.
2. **Where they reunite.** With a 3:2 lock the groups can only meet again where they started in the cycle. The cycle is therefore cut from the let-go pose (source 300) to the pose at the rim (440), and the reunion is at the rim, local 186 = global 1074, 26 frames before the entry. Outlines thin to nothing at each wrap instead of going behind the disc.
3. **"Over 12 s".** Launch to reunion is 160 frames (6.7 s); the rest is the stand (26 frames), entry, splash, ring 3 at 1128 and a wide tail.
4. **The crossing** shown in close is group A passing through the filled body (tau 0.5, global 994), not A crossing B.
5. **A third shot scale**, "field" (×1.45; mast head, arc and whole disc), is used for the chorus because at ×1 the outlines were unreadable. The disc is not moved in the world.
6. **Outlines are opaque paper shapes** with an open edge, laid over each other in index order (as the card's discs), so a later outline hides part of an earlier one.
7. **Sound** is handmade only; the editor's bed should replace this cell's bed.
