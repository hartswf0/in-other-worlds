# S173 — Zero-1-to-3

**Coordinates:** Columbia University and collaborators; 2023.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/173-zero-1-to-3.md](../dossiers/173-zero-1-to-3.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/cvlab-columbia/zero123/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. Novel-view synthesis treats occluded surfaces as a space of proposals.
2. Integration into a separate optimizer makes image-to-3D a composite practice.
3. Compute limits and checkpoints define which candidate views can be explored.

## TENSIONS_CONTRADICTIONS

1. Generated view versus recovered observation.
2. Zero123 output versus downstream reconstruction.
3. Single-image input versus unknown rear geometry.

## SO_WHAT

**Core_Implication:** Generate multiple view hypotheses and compare their downstream geometric consequences.

**Why_It_Matters:** Unseen surface choices matter when a world becomes navigable.

## WHATS_MISSING

**Missing_Question:** How much does shape depend on view-generation seed?

**Critical_Assumption:** Novel views agree sufficiently to support a coherent reconstruction.

**Next_Inquiry:** Compare generated viewpoints, known multiview references and resulting meshes.
