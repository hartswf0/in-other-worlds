# S071 — GameNGen

**Coordinates:** Google Research and collaborators; August 2024.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/071-gamengen.md](../dossiers/071-gamengen.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://gamengen.github.io/)

## NON_OBVIOUS_INSIGHTS

1. Training trajectories encode the exploratory habits of the collecting agent.
2. Short-clip perceptual equivalence can conceal longer-term causal divergence.
3. Context corruption is a mechanism for tolerating representation drift, not evidence of stable state.

## TENSIONS_CONTRADICTIONS

1. 29.4 PSNR and short-clip ratings versus long-run rules.
2. Responsive frames versus persistent hidden state.
3. RL-generated dataset versus human play distribution.

## SO_WHAT

**Core_Implication:** Test identical interventions after long detours and unseen action sequences.

**Why_It_Matters:** A world model must be evaluated beyond realistic local continuations.

## WHATS_MISSING

**Missing_Question:** Which rule violations become irreversible over longer play?

**Critical_Assumption:** The training policy covers important counterfactual situations.

**Next_Inquiry:** Compare explicit Doom state and generated behavior across held-out trajectories.
