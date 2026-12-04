# Cell TWINS — notes

What is on screen. Paper, the black disc, the ring apart at the right, the man (held) far left. A boy cut from a 1940
film comes in at the lower right as a photograph, climbs to the ring and, crossing its line, turns into a drawn
outline. He sets both hands on the inside of the rim and looks at the disc. He pushes; the ring moves left in steps.
Run A: the rim goes under the black; the boy turns back into a photograph as he enters the disc, reaches the stop,
and drops his arms inside the black. Cut. The same frame. Run B: the same push; the black gives way where the ring
overlaps it; the boy goes into the opening hands first and is not there any more; the disc's edge stays as a line.

What was run: see proof.md. What was not: SAM, alpha matting proper, an independent critic, more than one twin pair.

Things a later stage should know
- The man is a stand-in (one GrabCut frame). Replace `layers/man/man_held.png` with the knock cell's held pose.
- The boy is 217 px tall (1.2x his source size) so that he fits inside the ring; the man is far larger. Intended.
- The boy's cut-outs carry scraps of wall on the arms in several frames (seed guide was generous). Rough, not clean.
- The first GrabCut attempt (rect init only) failed and was replaced; nothing from it is used.
- In B the boy's last footfalls are silent because his support is inside the lens (6 of 13).
- Run B has no stop sound: registration is silent. Run A has the dull stop.
- An attempted cleanup of old matte files (`rm layers/boy/*`) was refused by the shell's safety check and was not
  run; the matte script overwrites the same file names, so no stale file is left.
- `judge-in/` holds the four frames the judge saw, under opaque names.
