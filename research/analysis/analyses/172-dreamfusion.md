# S172 — DreamFusion

**Coordinates:** Google Research; 2022.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/172-dreamfusion.md](../dossiers/172-dreamfusion.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://arxiv.org/abs/2209.14988)

## NON_OBVIOUS_INSIGHTS

1. A 2D image prior can act as an instrument for constructing an unobserved 3D hypothesis.
2. Repeated viewpoint optimization mediates between learned appearance and explicit spatial consistency.
3. Avoiding a 3D training corpus shifts dependence toward the image prior rather than removing learned bias.

## TENSIONS_CONTRADICTIONS

1. Text-conditioned form versus physical structure.
2. Relighting claim versus untested materials.
3. Original model versus later open reimplementations.

## SO_WHAT

**Core_Implication:** Test geometry and relighting under held-out conditions rather than judging prompt similarity alone.

**Why_It_Matters:** A plausible multiview object may still lack reliable spatial capacities.

## WHATS_MISSING

**Missing_Question:** Which parts of the shape are artifacts of the image prior?

**Critical_Assumption:** Image-prior supervision produces a coherent usable 3D object.

**Next_Inquiry:** Compare multiview renderings, extracted meshes and geometry tests across seeds.
