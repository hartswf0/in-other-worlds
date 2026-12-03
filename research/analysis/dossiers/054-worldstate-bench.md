# S054 — WorldState-Bench

## Public

**Coordinates:** State World Models; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Twin cases have identical first frames/actions but different hidden values.

**Source leads (not all inspected):** [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**CHECKED — source account (pass 1):** The benchmark has 50 twin pairs across 21 themes; twins share first frame, action and rule, but one hidden value differs. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Operational

**NOT RETRIEVED — operational record targets:** case_A.json, case_B.json, shared input.png, judge questions, metrics.json

**CHECKED — source account (pass 1):** `case_A.json` and `case_B.json` accompany a shared `input.png`. Expected endings and judge questions encode each branch. Qwen3.8-27B produces fixed-choice judgments. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate mismatched or ambiguous generated outcomes and disagreement between judge and human viewing.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** PairStrict is reported as 4% for the raw MiniMax-H3 baseline and 90% for the harness. The judge receives expected endings, not hidden rules; unclear judgments count as failures. This is not direct measurement of internal renderer state. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** 50 pairs, 21 themes, FLUX.2 inputs, Qwen judge and GPU rendering.

## Historical

**NOT RETRIEVED — chronological record targets:** Benchmark generation, audits, published tables and failure files.

**CHECKED — source account (pass 1):** The data generation audit can produce different frames on regeneration; preserve the packaged input set and exact run logs. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)
