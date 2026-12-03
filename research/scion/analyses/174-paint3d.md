# S174 — Paint3D

**Coordinates:** 2023–24.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/174-paint3d.md](../dossiers/174-paint3d.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. Removing baked illumination makes texture a reusable material rather than scene-specific appearance.
2. Missing UV regions expose the difference between observed and synthesized surface information.
3. Fusion and refinement add multiple distinct opportunities for inconsistency.

## TENSIONS_CONTRADICTIONS

1. 2K texture quality versus physical lighting independence.
2. Coarse fusion holes versus refinement.
3. Existing UV layout versus generated visual proposal.

## SO_WHAT

**Core_Implication:** Test a reconstructed texture under several new light rigs and camera angles.

**Why_It_Matters:** A material's reusability depends on behavior beyond its source appearance.

## WHATS_MISSING

**Missing_Question:** Which shading patterns remain embedded after refinement?

**Critical_Assumption:** The refined UV map isolates illumination-independent appearance.

**Next_Inquiry:** Compare native albedo, coarse/refined texture and relit renderings.
