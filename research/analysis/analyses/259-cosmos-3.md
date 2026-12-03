# S259 — Cosmos 3

**Coordinates:** NVIDIA; 2026 (prior register date).  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/259-cosmos-3.md](../dossiers/259-cosmos-3.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

## NON_OBVIOUS_INSIGHTS

1. Forward and inverse dynamics distinguish prediction from explanation within one learned architecture.
2. Shared perception and policy may couple errors across observation and action.
3. An inferred action can be plausible without identifying the action that occurred.

## TENSIONS_CONTRADICTIONS

1. Predicted video versus actual execution.
2. Inverse action hypothesis versus causal identification.
3. Reported rankings versus untested deployment.

## SO_WHAT

**Core_Implication:** Compare inferred and executed actions on identical observations with hidden-state alternatives.

**Why_It_Matters:** A world model should distinguish plausible explanations from verified causes.

## WHATS_MISSING

**Missing_Question:** How does the model represent multiple actions compatible with one observed change?

**Critical_Assumption:** A shared architecture preserves sufficient causal distinctions for control.

**Next_Inquiry:** Test forward/inverse consistency and compare against instrumented physical or simulated traces.
