# S187 — Playwright MCP

**Coordinates:** Microsoft.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/187-playwright-mcp.md](../dossiers/187-playwright-mcp.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://github.com/microsoft/playwright-mcp/blob/main/README.md)

## NON_OBVIOUS_INSIGHTS

1. Accessibility snapshots constitute a semantic world distinct from rendered pixels.
2. Persistent sessions and CLI alternatives make context cost a design variable.
3. Deterministic invocation does not guarantee the model chose the right action.

## TENSIONS_CONTRADICTIONS

1. Structured view versus visual animation.
2. MCP convenience versus token overhead.
3. Tool determinism versus task-level success.

## SO_WHAT

**Core_Implication:** Compare visual, accessibility and programmatic evidence for a single UI behavior.

**Why_It_Matters:** Each observation channel exposes different classes of failure.

## WHATS_MISSING

**Missing_Question:** Which visual state changes are absent from the accessibility tree?

**Critical_Assumption:** Structured observation suffices for the intended interface task.

**Next_Inquiry:** Run matched UI tests with screenshots, snapshots and native state checks.
