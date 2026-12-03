# S191 — SWE-bench

**Coordinates:** Princeton University; 2023–24.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/191-swe-bench.md](../dossiers/191-swe-bench.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/SWE-bench/SWE-bench/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. A benchmark defines what counts as a successful software intervention through selected tests.
2. Human filtering changes the distribution of problems rather than only their number.
3. Multimodal tasks can require visible correctness not covered by ordinary issue tests.

## TENSIONS_CONTRADICTIONS

1. 500 Verified versus 480 Multimodal v2 tasks.
2. Passing tests versus full functional adequacy.
3. Container reproducibility versus external evaluation dependencies.

## SO_WHAT

**Core_Implication:** Use held-out behavioral and visual checks beyond the benchmark's acceptance test.

**Why_It_Matters:** A passing patch need not implement the intended experience.

## WHATS_MISSING

**Missing_Question:** Which untested regressions remain after accepted solutions?

**Critical_Assumption:** The supplied tests faithfully specify the software goal.

**Next_Inquiry:** Compare patch traces, independent regressions and UI/runtime evaluations.
