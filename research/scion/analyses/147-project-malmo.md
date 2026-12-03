# S147 — Project Malmo

**Coordinates:** Microsoft Research; 2016.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/147-project-malmo.md](../dossiers/147-project-malmo.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/microsoft/malmo/blob/master/README.md)

## NON_OBVIOUS_INSIGHTS

1. A research wrapper transforms a commercial game into a controlled experimental environment.
2. Interface changes alter which aspects of the world an agent can observe.
3. One-client connectivity simplifies deployment at the cost of some configuration access.

## TENSIONS_CONTRADICTIONS

1. Old examples versus incompatible API.
2. Gym-like convenience versus reduced video options.
3. Native route versus direct Java connection.

## SO_WHAT

**Core_Implication:** Version agent observations and actions independently from Minecraft state.

**Why_It_Matters:** Results may reflect wrapper affordances rather than agent ability.

## WHATS_MISSING

**Missing_Question:** Which experiments are no longer expressible in MalmoEnv?

**Critical_Assumption:** Equivalent missions expose equivalent opportunities across APIs.

**Next_Inquiry:** Compare original mission XML, API outputs and replay behavior.
