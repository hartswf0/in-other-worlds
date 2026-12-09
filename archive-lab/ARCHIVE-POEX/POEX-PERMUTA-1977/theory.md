# Theory — PERMUTA, three groups

Language: STE-style controlled English. This text is not certified ASD-STE100.

## Status
The run did not inspect the 1977 listing. Every statement about the historical program below is INFERRED or UNKNOWN.

## The artifact and its world
The ELC3 edition says Pedro Barbosa made poems in 1976 with the programs «Permuta» and «Texal» (OBSERVED, intro_en.xml line 2).
The brief says Azevedo Machado wrote PERMUTA in FORTRAN and that a subroutine P3 permutes three groups (not verified).

## Three separate parts
1. The generator. It visits arrangements of the groups.
2. The text matrix. It holds the groups. The generator does not read their meaning.
3. The output filter. It accepts or rejects a finished line.
A person can change one part and keep the other two. The tests do this.

## Candidate rule (INFERRED)
Keep three groups in positions 0, 1, 2. Position 1 is the pivot. Exchange the pivot with position 2, then 0, then 2, then 0, then 2. Print after each exchange.
Two alternating exchanges visit all six orders once. A sixth exchange returns to the start (T-STRUCT-1).

## A second documented mechanism (OBSERVED)
The 2014 web edition does not permute. It samples a phrase for each slot, with replacement (Poemario.js lines 384–391).
A permutation uses each group once in each line. Sampling can repeat a group in one line.
So the change of apparatus from 1977 to 2014 possibly changed the rule, not only the language. The 1977 side of that comparison is UNKNOWN.

## What a practitioner must know to modify the engine
- The swap list is the generator. Its length sets the number of rows.
- Positional identity and textual identity differ. Duplicate groups give six rows but fewer unique lines.
- The filter sees text. It cannot tell two equal groups apart (T-DUP-3).

## Testable statements (written before the build)
- P1: Three distinct groups give six unique lines.
- P2: 'Group 1 first' accepts exactly two lines.
- P3: One repeated exchange gives two unique lines.
- P4: A disabled exchange gives one unique line.

## Limits
A passing test shows the behaviour of this reconstruction. It does not confirm the printed order.
