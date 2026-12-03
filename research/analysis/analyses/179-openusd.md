# S179 — OpenUSD

**Coordinates:** Pixar; open-sourced 2016.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/179-openusd.md](../dossiers/179-openusd.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md)

## NON_OBVIOUS_INSIGHTS

1. A common scene description coordinates heterogeneous production practices without forcing identical renderers.
2. Time sampling distinguishes a spatial structure from its recorded evolution.
3. Embedded runtimes expand where a scene can be interpreted, not necessarily how it behaves.

## TENSIONS_CONTRADICTIONS

1. Scene interoperability versus simulation equivalence.
2. Current dev documentation versus 2016 historical release.
3. Shared data versus implementation-specific semantics.

## SO_WHAT

**Core_Implication:** Define the subset of scene relationships that must survive interchange.

**Why_It_Matters:** Portability is a claim about preserved operations, not merely readable files.

## WHATS_MISSING

**Missing_Question:** Which authored relations are interpreted differently by consumers?

**Critical_Assumption:** A common scene schema ensures equivalent realization.

**Next_Inquiry:** Round-trip a scene across two tools and compare transforms, animation and missing behavior.
