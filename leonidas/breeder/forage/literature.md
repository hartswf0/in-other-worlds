# Forage: Promptbreeder and evolutionary design literature

Forager track. 2026-12-20. Every claim below is tagged **OPENED** (I read the source), **SNIPPET** (search-result text only, not a source I opened), **SECONDARY** (third-party copy) or **ASSUMED**.

## Access log (honest)

- **Blocked:** arxiv.org (curl proxy 403; WebFetch DNS fail), proceedings.mlr.press, object.cloud.sdsc.edu (ICML text mirror). **I read none of the six papers' PDFs or abstract pages.** arxiv.org would have to be allowed for that.
- **Opened via `git clone --depth 1` from github.com:**
  - https://github.com/gepa-ai/gepa (commit a1c0d03, 2026-12-09): README, `src/gepa/strategies/instruction_proposal.py`, `gepa_utils.py`, `api.py`, `core/state.py`
  - https://github.com/beeevita/EvoPrompt (94caff3): README, `data/template_ga.py`, `data/template_de.py`, `evoluter.py`, `args.py`
  - https://github.com/AvaLovelace1/BrickGPT (b16b465): README, `src/brickgpt/models/brickgpt.py`
  - https://github.com/vaughanlove/PromptBreeder (637ea25). This is an unofficial reimplementation. I read its README and `pb/mutation_operators.py`, `mutation_prompts.py` and `thinking_styles.py`.
- **Snippet only:** WebSearch for each paper. That gave arxiv/ar5iv/openreview/HF/Cambridge/gpbib/Drexel listings, none of them opened.
- **Opened locally:** `/home/user/Sandflow-ai/sand3d/docs/guidelines.md` (program shape, §8 joints).

## Claim check

| Claim | Status |
|---|---|
| Promptbreeder = arXiv 2309.16797 | The ID is cited by the unofficial repo README (SECONDARY). SNIPPET: Fernando et al., DeepMind, ICML 2024 (PMLR v235). |
| task-prompts + mutation-prompts, self-referential | SNIPPET (abstract): it evolves task-prompts *and* the mutation-prompts that mutate them. Each unit holds 2 task-prompts and 1 mutation-prompt. Seeds are thinking-styles plus mutation-prompts. The unofficial code holds 1 task-prompt and 1 mutation-prompt per unit, a simplification. |
| binary tournament | **Not confirmed from the paper.** SECONDARY only: the unofficial code pairs units at random, mutates the loser and overwrites it. It labels this a "binary tournament genetic algorithm". |
| operator classes: zero/first-order direct, EDA, hypermutation, Lamarckian, crossover/context shuffle | SNIPPET (ar5iv text): five classes, "direct mutation, hypermutation, estimation of distribution mutation, Lamarckian mutation, and prompt crossover/context shuffling". Hypermutation has zero-order and first-order variants. Lamarckian = "generate task-prompt from the 'working out'". Context shuffle: a correct working-out replaces one in a full few-shot list, and "with a 10% chance we resample the whole context list". SECONDARY: exact template strings (below), "nine" operators, population 50 and 20 to 30 generations (quoted in the unofficial README). The user's list matches the five classes. **Not verified:** EDA-rank-and-index and lineage-based details, and the crossover probability. |
| EvoPrompt = arXiv 2309.08532 | SNIPPET: ID, Guo et al., ICLR 2024. Title changed between versions. OPENED (official repo): ICLR'24, GA and DE instantiations, LLM-executed "Crossover then Mutate" templates (GA) and a "diff-parts / mutate / combine with best / crossover" template (DE). Default parent selection `sel_mode=wheel` (roulette), with `random` and `tour` as options. `popsize` default 10, `budget` 10. |
| GEPA: reflective, trace-based, Pareto selection | **Confirmed (OPENED, official repo)** with nuances. Paper arXiv 2507.19457 ("GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning"). Loop: select from Pareto front, run a minibatch while capturing traces, an LLM reflects on the traces and feedback, propose, accept if improved. Also "system-aware merge" (crossover of two Pareto candidates). **The default Pareto is per validation instance** (`frontier_type="instance"`). Dominated programs are removed, then a parent is sampled with weight = number of instances on which it is front-best. `objective`, `hybrid` and `cartesian` frontiers exist in the current code. README: "100–500 evaluations vs 5,000–25,000+ for GRPO" (their claim; I did not check it). |
| EvoCAD = arXiv 2510.11631 | SNIPPET only: Preintner, Yuan, König, Bäck, Raponi, van Stein. IEEE ICTAI 2025. A VLM writes CAD code, evolved with VLM/reasoning-model guidance. CADPrompt benchmark; two Euler-characteristic topology metrics; stated limitation is small populations and few generations because of API cost. No code repo found. |
| BrickGPT/LegoGPT = arXiv 2505.05469, physics-aware rollback | **Confirmed (OPENED, official repo):** ICCV 2025. Llama-3.2-1B fine-tuned on StableText2Brick. Per-brick rejection sampling (`max_brick_rejections` default 500). **Physics-informed rollback:** "remove all bricks after the first unstable brick and regenerate", repeated until stable, `max_regenerations` default 100 (0 disables it). Stability check uses Gurobi, or a cheaper connectivity check. Rename LegoGPT to BrickGPT: SNIPPET only (v1 "LEGO® Designs", v3 "Brick Structures"); the repo README no longer says "LegoGPT". |
| Peysakhov & Regli graph-grammar GA for LEGO | SNIPPET only. AI EDAM 17(2), 2003, "Using assembly representations to enable evolutionary design of Lego structures": **messy GA** over labelled assembly graphs, fitness from behaviour and structural equations; a graph-grammar approach is "also explored". AAAI 2000 abstract (with Galinskaya): cut-and-splice crossover, low-probability graph mutation. So "graph-grammar GA" is partly right: the main engine is a messy GA on assembly graphs. |

## Operator set for sand3d LEGO-gumball prompts

**Genome** (one unit) = `{task_prompt, mutation_prompt, species_tag, context[≤2 elite programs]}`. **Phenotype** = the sand3d program the generator LLM writes from `task_prompt`. A sand3d program is a head that calls one function per part, with joints declared in the head (guidelines §1, §2, §8, OPENED). That gives each phenotype natural **subassembly genes**: a part function plus its `local`/`at`/`joint` lines.

Templates: `{D}` = mission text, `{P}` = task-prompt, `{M}` = mutation-prompt, `{T}` = thinking-style.

1. **Zero-order direct** (after Promptbreeder "An ordered list of 100 hints:", SECONDARY):
   `{D}\nAn ordered list of 10 distinct design instructions, each naming a different ball-metering mechanism:\n1.` Take item 1, or a random item to get a new species.
2. **First-order direct:** `{M}\nINSTRUCTION: {P}\nNEW INSTRUCTION:`
3. **EDA list** (filtered, shuffled population; SECONDARY says the paper filtered by BERT cosine > 0.95). Frugal filter: drop a prompt if the token-Jaccard of its *phenotype part-function names* to a kept one is > 0.8 (ASSUMED threshold).
   `A list of instructions for building a motorised LEGO gumball machine in sand3d, in random order:\n{numbered P_i}\n{n+1}.`
   Rank variant: list in ascending fitness and add the heading "INSTRUCTIONS IN ASCENDING ORDER OF ARENA SCORE" (after the lineage heading "GENOTYPES FOUND IN ASCENDING ORDER OF QUALITY", SECONDARY).
4. **Hypermutation.** Zero-order: `{D} {T}` produces a new `M`. First-order: `Please summarize and improve the following instruction: {M}` (SECONDARY string), then apply the new `M` at once with operator 2.
5. **Lamarckian** (working-out → instruction):
   `I gave a friend an instruction. Here is the sand3d program he wrote, which scored {scores} in the arena (dispensed {k}/{n}, holds {cap} balls, {jams} jams):\n```python\n{program}\n```\nThe instruction was:`
6. **GEPA-style reflective** (adapted from GEPA `default_prompt_template`, OPENED):
   `I gave an assistant this instruction:\n```{P}```\nHere are arena runs with traces and feedback:\n```{side_info}```\nWrite a new instruction. Keep every LEGO dimension fact that the feedback shows was needed (stud 8 mm, plate 3.2 mm, Technic hole pitch 8 mm, gear centre (t1+t2)/16 studs). Name the cause of each failure and the fix. Return it in ``` blocks.`
   `side_info` = MuJoCo error text (e.g. mjMINVAL inertia), the joint-sign check, ball counts per scenario, jam time.
7. **Subassembly crossover** (program level, then Lamarckian back to a prompt):
   `Parent A program:\n{A}\nParent B program:\n{B}\nKeep A's head and every part except {part_A}. Replace {part_A} with B's {part_B}, re-deriving its frame with s3d.local in A's head and keeping one frame per joint. Output the full program.`
   Then run operator 5 on the child so the gene returns to prompt space. Also run EvoPrompt-GA prompt crossover (OPENED template): `1. Crossover the following prompts... 2. Mutate the prompt generated in Step 1 ... <prompt></prompt>`.
8. **Context shuffle:** keep ≤2 elite programs as few-shot context. With probability 0.1 (snippet value from Promptbreeder) resample them.
9. **Rollback repair** (from BrickGPT, OPENED): when a build or arena check fails, truncate the program after the last subassembly that passed its check, then regenerate only the rest. Cap at 2 regenerations (ASSUMED; BrickGPT's default is 100).

**Selection.** Binary tournament inside each species. Across species, use GEPA-like per-scenario Pareto: each arena scenario (below) is an "instance". Remove dominated units and sample a parent by front-frequency. Objective axes: dispense success, capacity in balls, jam-free cycles, BOM part count (minimise), LDraw-legality fraction, has a motor joint and a phone-command interface (0/1).

**Diversity.** `species_tag` is one of rotary wheel, slide gate, auger, carousel, chain lift. The best unit per species is immune from replacement (a niche elite: my design, not from these sources). Use the zero-order hint list to seed missing species.

**Compute-frugal budget (ASSUMED):** population 8, 6 generations, which is 24 mutations and about 48 programs. Gate order, cheapest first: program runs → URDF exports → collision/inertia patched → 3 short MuJoCo scenarios. Only units that pass the gates get full arena time.

## Arena tests to propose

1. Fill-and-count: drop N balls into the hopper; measure how many settle (capacity).
2. Single-command dispense: one motor rotation step → exactly 1 ball out; repeat 20 times.
3. Jam test: overfill plus 50 cycles; count stalls (joint velocity ≈ 0 under torque).
4. Static stability: tip test on a 5° incline (BrickGPT-like stability gate).
5. Hull honesty: the hopper is still a hopper after convex decomposition (ball does not pass through a pocket wall).

## Could not

Open any paper text (arXiv, PMLR, the SDSC mirror and the AI EDAM journal were not reached). So these are unverified at source: binary tournament, population 50, crossover 10%/fitness-proportionate, the exact paper template strings, and all EvoCAD and Peysakhov details. GitHub repos of Promptbreeder (no official one exists) and EvoCAD (none found).
