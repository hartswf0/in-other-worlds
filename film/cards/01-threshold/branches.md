# Branches from checkpoint r1 — card 01, The Threshold

r1 failed review: its readers read the push, but read the knock as an open hand held out (asking), and read the car as arriving at the man. Two branches were built from r1, each testing one explanation, and reviewed independently of their makers.

## Hypothesis A (branch-a/)
The knock failed because the performance was thrown away in the making: the man was a hinged puppet from three stills.
Repair: rebuild the man like the boy, from 67 frame-by-frame cut-outs of his own hammering (source frames 306-372), no puppet. Everything else left as r1.
What its own maker recorded (branch-a/branch.md): 64.0 s, 3.06 MB. He is cut by the left frame edge; most of the hammering is 20-60 px short of the rim, with contact only in the last 8 source frames; the pale fist matte is a ragged grey patch; the car still ends beside his hat; the woman's stop and the ring turn were not rebuilt; proofs.py was not ported or run, so ledger, proofs, matte audit and the advisory bars were not regenerated for the branch.

## Hypothesis B (branch-b/)
The pictures were read correctly; the staging and the edit told another story (longest hold was an open palm, the knocks had no rhythm, a car arrived at the man, the coda stopped on a cocked arm in silence).
Repair: puppet, mattes and cut pieces kept. Knock re-choreographed as three sets of three raps at one rim point (118 degrees) with listening holds; the open-palm hold deleted; the car dropped (film leaves cell law at its frame 238); the coda completed with sound to the cut; the dark woman follows to the lens edge, halts when the other is gone, steps back; a bar on the ring line turns with the ring. Push byte-for-byte r1.
What its own maker recorded (branch-b/branch.md): 60.92 s, 2.80 MB; all measured bars pass (lens 0 of 990 frames, push 0 / 0.04 / 26 / 242, hard cuts, 16 of 16 and 22 of 22 cell tests); costs: S217's car is no longer in the film, the first whistle is still cut off, the fist is still a dark block on a dark sleeve.

## Verdicts
- Branch A: did not win. The review stage gave the promotion editor no written verdict for A, and none is stored in this folder (only the reviewers' working frames in frames-reader-a-1, frames-reader-a-2, frames-critic-branch-a). Its wording and scores are therefore not reproduced here.
- Branch B: beat checkpoint r1 in independent review (as stated to the promotion editor by the review stage). The written verdict is likewise not stored in this folder (working frames: frames-reader-b-1, frames-reader-b-2, frames-critic-branch-b).

## Why B won
The deciding fact is the review result above; the reviewers' own reasons are not on disk, so what follows is the promotion editor's reading of the two branch records, not the reviewers' words.
- B addressed every r1 misreading it named (open palm, rhythm, car, unfinished coda, the woman's stop, the ring turn); A addressed the knock only and left the car, the woman and the ring turn as in r1.
- A's own notes list defects in the one thing it changed: the man is cut by the frame edge, most blows land short of the rim, and the fist matte is ragged.
- B kept the whole proof chain: proofs.py was run and every measured bar passes. A did not run proofs.py.
- What B did not settle: B's maker wrote that if a blind reader still failed on the knock, hypothesis B would be refuted for the knock and A's repair (re-cutting the piece) would be needed. Whether the reviewers read the knock as intended is not recorded here.

## Promotion (r2)
- Copied from branch-b/ into the card folder: build/, film.mp4, credits.json, notes.txt, assembly.md, index.html, and, because the render reads them, cells/call, cells/law (not their layers) and the branch pre-encode frames in sources/call, sources/law. Paths in the scripts and documents were changed from branch-b/ to the card folder; no picture or sound code was changed.
- Re-render: `python3 build/film.py` from the card folder gives film.mp4 byte-identical to branch-b/film.mp4 (md5 4d7a5a150f7f627334194af110364d82, 2,800,614 bytes, 1462 frames, 60.92 s; film_trace.json equal). `python3 build/proofs.py` re-run: 23 entries, same results as the branch.
- poster.jpg was rewritten by build/film.py (film frame 548, in the push). The push is unchanged from r1, so the poster is byte-identical to r1's.
- r1's working state that is not in checkpoints/r1 is kept in superseded/r1/ (film_trace, ledger, proofs, matte audit, side-by-side, cells/call, cells/law) and sources/superseded-r1/ (pre-encode frames; git-ignored). checkpoints/r0 and r1 are untouched. branch-a/ and branch-b/ are kept.
- Still open for the user: where plate V057 (the end-card type) came from.
