# S165 — DreamerV3

**Coordinates:** Danijar Hafner and collaborators; 2023.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/165-dreamerv3.md](../dossiers/165-dreamerv3.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/danijar/dreamerv3/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. Training on imagined trajectories makes model error part of policy selection pressure.
2. Fixed hyperparameters shift design choices upstream into architecture and data representation.
3. Reimplementation introduces a new experimental artifact even with shared paper claims.

## TENSIONS_CONTRADICTIONS

1. 2023 original versus current reimplementation.
2. Broad success versus per-domain evidence gaps.
3. Imagined reward versus actual observed outcome.

## SO_WHAT

**Core_Implication:** Compare predicted and actual returns under out-of-distribution interventions.

**Why_It_Matters:** A competent policy can exploit systematic errors in its training world.

## WHATS_MISSING

**Missing_Question:** Which domains depend on unreported tuning or representation choices?

**Critical_Assumption:** Learned latent dynamics retain task-relevant distinctions.

**Next_Inquiry:** Pin code and settings; compare imagined and executed trajectories.
