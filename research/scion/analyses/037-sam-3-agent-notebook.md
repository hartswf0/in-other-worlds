# S037 — SAM 3 Agent notebook

**Coordinates:** Meta Superintelligence Labs; 2025–26.  
**Evidence basis:** Limited source detail; hypotheses require primary-text or apparatus check.  
**Source dossier:** [dossiers/037-sam-3-agent-notebook.md](../dossiers/037-sam-3-agent-notebook.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/facebookresearch/sam3/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. An agent can iterate the terms of segmentation instead of fixing categories first.
2. Delegating boundary decisions creates dependency on both reasoning and segmentation interfaces.
3. Shared-memory tracking changes what counts as continuity across observations.

## TENSIONS_CONTRADICTIONS

1. Complex notebook demonstration versus unretrieved outputs.
2. Prompt interpretation versus mask accuracy.
3. SAM 3 versus SAM 3.1 behavior.

## SO_WHAT

**Core_Implication:** Log the prompt-to-mask sequence and rejected candidate distinctions.

**Why_It_Matters:** A final mask conceals the choices that produced its boundaries.

## WHATS_MISSING

**Missing_Question:** When does the agent revise the concept rather than the selection?

**Critical_Assumption:** Segmentation results adequately constrain subsequent reasoning.

**Next_Inquiry:** Inspect notebook; run paraphrases and ambiguous multi-instance queries.
