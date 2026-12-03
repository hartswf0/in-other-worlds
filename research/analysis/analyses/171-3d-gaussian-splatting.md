# S171 — 3D Gaussian Splatting

**Coordinates:** SIGGRAPH; 2023.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/171-3d-gaussian-splatting.md](../dossiers/171-3d-gaussian-splatting.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. Gaussian primitives provide editable parameters without necessarily constituting semantic objects.
2. Visibility-aware efficiency changes which scenes can be rendered interactively.
3. Optimization density may concentrate representational detail according to observed images rather than physical boundaries.

## TENSIONS_CONTRADICTIONS

1. 30 FPS novel views versus physics readiness.
2. Sparse initialization versus optimized field density.
3. Image fidelity versus semantic editability.

## SO_WHAT

**Core_Implication:** Test selective object extraction and recomposition independently from FPS.

**Why_It_Matters:** A renderable field is not automatically an operable scene.

## WHATS_MISSING

**Missing_Question:** Which learned splats belong to a persistent object rather than view effects?

**Critical_Assumption:** High-quality geometry appearance supports reliable object-level manipulation.

**Next_Inquiry:** Compare segmented splats, mesh conversion and held-out interaction tests.
