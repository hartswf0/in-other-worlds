# S163 — Neural GPU and Neural Programmer

**Coordinates:** 2010s research projects.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/163-neural-gpu-and-neural-programmer.md](../dossiers/163-neural-gpu-and-neural-programmer.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://arxiv.org/abs/1511.04834); [2](https://arxiv.org/abs/1511.08228)

## NON_OBVIOUS_INSIGHTS

1. Differentiable selection turns an operation repertoire into an inductive constraint.
2. Weak result supervision permits multiple hidden computational strategies.
3. Length generalization in binary tasks does not establish rule validity for arbitrary inputs.

## TENSIONS_CONTRADICTIONS

1. Learned behavior versus formal proof.
2. Predesigned operations versus general algorithm invention.
3. Reported longer-input success versus unbounded correctness.

## SO_WHAT

**Core_Implication:** Test adversarial inputs and inspect learned operation sequences.

**Why_It_Matters:** Separates reliable rule execution from distribution-specific approximation.

## WHATS_MISSING

**Missing_Question:** Which incorrect algorithms fit the training supervision?

**Critical_Assumption:** Generalization outside the sampled lengths indicates algorithm recovery.

**Next_Inquiry:** Compare intermediate traces, exhaustive small cases and held-out lengths.
