# S185 — Model Context Protocol

**Coordinates:** Anthropic; November 2024.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/185-model-context-protocol.md](../dossiers/185-model-context-protocol.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://modelcontextprotocol.io/specification/2025-11-25)

## NON_OBVIOUS_INSIGHTS

1. Negotiated capabilities define a model's possible actions before it uses them.
2. Resources, prompts and tools represent distinct operative roles for language.
3. Standardization can make heterogeneous instruments accessible without making outputs semantically comparable.

## TENSIONS_CONTRADICTIONS

1. Capability negotiation versus actual invocation.
2. Tool access versus permission correctness.
3. Protocol conformance versus task-level understanding.

## SO_WHAT

**Core_Implication:** Log capability, invocation, return and verified effect as separate events.

**Why_It_Matters:** Prevents claimed access from substituting for demonstrated operation.

## WHATS_MISSING

**Missing_Question:** Which tools were advertised but never available to execute?

**Critical_Assumption:** Protocol compatibility implies trustworthy tool use.

**Next_Inquiry:** Test a permission-limited tool server and inspect invocation/error traces.
