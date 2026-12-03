# S170 — Neural Radiance Fields

**Coordinates:** ECCV; 2020.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/170-neural-radiance-fields.md](../dossiers/170-neural-radiance-fields.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://arxiv.org/abs/2003.08934)

## NON_OBVIOUS_INSIGHTS

1. View direction makes appearance a relational field rather than an object texture alone.
2. Optimization from posed images inherits their viewpoint coverage as an epistemic boundary.
3. Continuous scene representation does not require semantic partitioning into objects.

## TENSIONS_CONTRADICTIONS

1. Novel views versus discrete object identity.
2. Image fit versus physical correctness.
3. Continuous field versus explicit editable mechanisms.

## SO_WHAT

**Core_Implication:** Evaluate uncertainty outside observed camera coverage.

**Why_It_Matters:** Perceptual reconstruction can remain underdetermined where no camera observed.

## WHATS_MISSING

**Missing_Question:** Which scene properties cannot be isolated or manipulated?

**Critical_Assumption:** View-synthesis accuracy establishes spatial structure sufficient for reuse.

**Next_Inquiry:** Compare held-out views, extracted geometry and object-level interventions.
