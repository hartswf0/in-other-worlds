# S053 — State World Models

## Public

**Coordinates:** Tsinghua University and GigaAI; October 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Explicit rules settle outcomes before a video renderer manifests them.

**Source leads (not all inspected):** [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**CHECKED — source account (pass 1):** The October 2026 project describes a stateful harness executing explicit game rules before rendering with frozen MiniMax-H3. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Operational

**NOT RETRIEVED — operational record targets:** agentic_game runtime, JSON skins, renderer, tests and results

**CHECKED — source account (pass 1):** `agentic_game/` contains 20 JSON game skins and runtime/evaluation services. Rule execution and CPU tests are separable from video generation. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare rule-only, supplied-ending and harness conditions; examine judge dependence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The README reports 32% versus 92% PairFollow using the same model weights. Rendering/judging may change across GPU/software environments; authors report a repeated run on their configuration, not all platforms. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CPU rule execution, 4–8 A800 GPUs for rendering, model and data licenses.

**CHECKED — source account (pass 1):** Documented real rendering uses four or eight 80 GB A800 GPUs; CPU wiring tests use a fake renderer and heuristic judge. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Historical

**NOT RETRIEVED — chronological record targets:** October release, WorldState-Bench, baseline evaluations.

**CHECKED — source account (pass 1):** October release includes code and benchmark; model weights have separate licenses and downloads. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)
