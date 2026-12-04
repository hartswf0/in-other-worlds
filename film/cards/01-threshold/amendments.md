# Amendments

plan.json is frozen. Makers propose changes here (who, what, why, evidence) and keep working to the bar as written.

## twins (maker) — the pusher necessarily enters the overlap
- What: plan.md says of run A "he pushes to the end; the overlap is black; he lets his arms drop". Pushing the ring leftward from inside means standing at its leading (left) rim, which is the part that enters the disc. Under the stage contract (photograph inside the disc, contour inside the ring, nothing inside the lens) the boy therefore ends run A as a photograph inside the black disc, and in run B he is wholly inside the lens from run frame 93 and is not shown: his arms drop unseen.
- Why it matters: the overlap at the end of A is black except for the boy's cut-out (lens-region mean luminance 33.6, bar < 45, met). The last hold of B has no figure in it except the man.
- Evidence: cells/twins/trace.json (boy_in_lens_frac per frame), cells/twins/sheet.jpg.
- Proposal: accept this as the contract's consequence (kept as built), or let the editor decide whether A's ending should hold the boy out of the disc. Nothing in plan.json was changed.
- Also: the cell delivers both the file names in plan.md (scene.mp4, trace.json, proof.json, ledger.json, notes.md) and those in the maker brief (clip.mp4, proof.md, layers/, sheet.jpg, build/).

## cell call (maker) — proposals; the cell is delivered to the bar as written except where stated
- **Child is mirrored left-right.** In the source the child's hand reaches to screen left; the lens edge is to the right of anything standing in the disc. Evidence: sources/call/child-sheet.jpg. Declared in cells/call/ledger.json.
- **Women are 115 px tall with feet at y=360**, above the child's head, so that a whole body can be inside the lens at once; the child is x1.25 with its hand on the lens edge between y≈385 and y≈509. The child drifts up to ~30 px along the edge as the hand slides down (contact kept).
- **The knocker is in frame** (read from cells/twins/layers/man, unmoved), for continuity with cells 1–2 and the coda; the cell's shot list does not name him. `--no-man` renders without.
- **A 2 px margin of pavement is left round each woman** (scissor cut): without it the dark dress cannot be told from the black disc.
- Deliverable name: both clip.mp4 and scene.mp4 are written (identical).

## cell call (maker) — repair r1, supersedes the two lines above on size and on the knocker
- Women are now 184 px tall with feet at y=385; child x1.15, hand on the lens edge near y≈424. The dark woman stops 90 px short of the edge (her own stop distance) and steps back 25 px when the other goes.
- The knocker is not in clip.mp4 (`--man` restores him). If the film needs him across cells, the editor composites him.
- Spare take cells/call/otherwise-profile2.mp4 (4.0 s, both women cross) is offered; not in the 14 s scene.

## montage editor — r0
- **One man through the film.** The stand-in still in cell twins is removed and the knock cell's puppet is posed through twins, call, law and the coda by build/film.py (all poses through World.move, contact by World.knock). He knocks once in each run of the push on an identical schedule. Cells call and law were delivered without a man; he is added, standing. Evidence: film_trace.json, proofs.json (B2, B2-Reiniger, B45). The cells' own files are untouched.
- **Geometry against the plate.** ref/geometry.json fits the outer arcs of the two circles and the film matches it within 1 px. Along card row 148 the plate's lens runs from stage x 445 to 614; the film's lens runs from 407 to 633. The drawn lens on the plate is narrower than the overlap of the fitted circles. Proposal for the director: decide whether the stage ring should be re-fitted (smaller radius or shifted) for later revisions; not changed here because every cell is built on the frozen values. Evidence: proofs.json B5-card, side-by-side.jpg.
- **A1 fails in one window** (light woman in the lens while the first whistle still sounds). Proposal: start her crossing after the whistle ends, or shorten the whistle to 2.3 s, in a cell call revision.
- **Lens interior for B3** is taken inside the kept disc-edge line (the line is 4 px wide and lies inside the disc radius); with that definition 0 of 1005 frames fail.

## montage editor — repair r1 (after the film review of r0)
- **The push is re-staged by the editor** (build/push.py; cell twins' files untouched, its boy mattes re-used). The boy is 310 px tall, a photograph on paper, OUTSIDE the ring at its lower trailing flank; the ring is moved only by a collider on his matte; at registration his next three plants are refused (foot slip) and his arms drop in view. He never enters ring, lens or disc (0 matte pixels, measured), so run A ends with nothing changed and run B differs only by the lens. This accepts the twins maker's option "hold the boy out of the disc". The walk-in and the photograph-to-contour change at the ring line are no longer in this scene (that rule is still shown in call and law).
- **The ring stands 10 px from the disc at the start (cx 866), not at 900**, in the knock and at the start of each run, so that the boy comes into frame sooner. For the first 0.8 s of each run the ring is shoved by a boy who is still off screen to the right: the ring is partly off frame and anyone at its trailing flank must be too. Weakness, stated.
- **The knock is re-rendered by the editor from the knock cell's exposure sheet**, every exposure at the wide station (the enlarged close station is gone, and with it two hard cuts), with two computed recoil exposures after each contact. The man no longer knocks during the push or moves during call; he stands until the coda.
- **Silence in the lens.** The mix is cut to silence while a body is in the lens in call and law; this cuts the first whistle off as the woman goes in.
- **NOT done, proposed for the director:** re-fit of the stage ring to the plate (note added to ref/geometry.json, stage values unchanged: all four cells simulate against the frozen ring); the dark woman brought to the lens edge (needs cell call's runtime re-run); the law boy shown as the striped boy with a mark on the ring line (needs cell law re-rendered). The reviewer's "diver patch re-entering at the left edge" was looked for in cell law's pre-encode frames and not found; in the frames the diver leaves by the right or bottom edge only (from frames), so nothing was removed.
- **End-card type** is now recorded as foraged from the project plate V057 with unknown author, licence and origin (credits.json, ledger.json); it was wrongly filed as handmade in r0.

## promotion editor — r2 (branch B promoted over r1)
- Branch B's three proposals are taken up with the promotion, because the promoted film depends on them: the ring mark as a handmade element of cell law only; the film leaving cell law at cell frame 238 (the second ring turn and the car are not in the film; S217's transfer body is in the cell's clip only); the dark woman's declared rule "follows to the edge, halts, steps back" in cell call.
- cells/call and cells/law in the card folder are now the branch copies (scripts, traces, proofs, clips; layers untouched). Their r1 state is kept in superseded/r1/cells/; the r1 pre-encode frames are in sources/superseded-r1/ (git-ignored).
- Still open, unchanged: the origin of plate V057 (end-card type); the stage ring re-fit; cells/call/ledger.json and cells/law/ledger.json do not describe the follow rule or the mark (recorded in the film ledger only).
