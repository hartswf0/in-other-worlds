# S038 — SA-Co/VEval

**Coordinates:** Meta; 2025–26.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/038-sa-co-veval.md](../dossiers/038-sa-co-veval.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/facebookresearch/sam3/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. Negative queries make absence an operational result rather than a missing label.
2. Unique IDs make tracking a stronger commitment than framewise detection.
3. Human disagreement could set limits on the apparent accuracy ceiling.

## TENSIONS_CONTRADICTIONS

1. 54.0 versus 69.9 cgF1.
2. Aggregate metrics versus individual ambiguity.
3. Gold/Silver/VEval releases versus a single performance claim.

## SO_WHAT

**Core_Implication:** Evaluate by concept ambiguity and identity persistence, not only aggregate score.

**Why_It_Matters:** A stable ID matters for downstream executable reconstruction.

## WHATS_MISSING

**Missing_Question:** Which concepts are systematically disagreed upon?

**Critical_Assumption:** Human labels define a single reliable object boundary.

**Next_Inquiry:** Inspect annotation disagreements and test ID switches on target scenes.
