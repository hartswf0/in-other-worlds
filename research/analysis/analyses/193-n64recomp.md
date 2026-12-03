# S193 — N64Recomp

**Coordinates:** N64Recomp project.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/193-n64recomp.md](../dossiers/193-n64recomp.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. Symbol metadata makes function discovery a prerequisite to literal translation.
2. Faithful instruction mapping does not eliminate the need to reconstruct hardware services.
3. Reusable recompiled functions separate computational behavior from full-game identity.

## TENSIONS_CONTRADICTIONS

1. Literal C translation versus external runtime.
2. Function output versus complete executable.
3. Portability claim versus unverified equivalence.

## SO_WHAT

**Core_Implication:** Verify instruction-level behavior before evaluating full-game presentation.

**Why_It_Matters:** Separates translation failures from runtime reconstruction failures.

## WHATS_MISSING

**Missing_Question:** Which dynamic jumps or hardware interactions need supplementary metadata?

**Critical_Assumption:** The symbol list sufficiently partitions the executable.

**Next_Inquiry:** Compare original and translated traces on controlled inputs.
