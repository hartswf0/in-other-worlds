# S183 — W3C PROV

**Coordinates:** W3C; 2013.  
**Evidence basis:** Source-checked preliminary dossier; no independent execution.  
**Source dossier:** [dossiers/183-w3c-prov.md](../dossiers/183-w3c-prov.md)  
**Interpretation:** Analyst inferences and proposed tests; not additional recovered evidence.
**Dossier sources:** [1](https://www.w3.org/TR/prov-dm/)

## NON_OBVIOUS_INSIGHTS

1. Provenance graphs can preserve alternative construction histories rather than one origin story.
2. Responsibility and derivation are distinct relations that need separate records.
3. A false assertion remains false even if its provenance is perfectly encoded.

## TENSIONS_CONTRADICTIONS

1. Recorded provenance versus truthful provenance.
2. Same-thing relations versus version differences.
3. Specification conformance versus completeness of capture.

## SO_WHAT

**Core_Implication:** Attach provenance to verified operations rather than generated narrative alone.

**Why_It_Matters:** Claims become auditable only when their evidence survives.

## WHATS_MISSING

**Missing_Question:** Which transformations are not logged by existing tools?

**Critical_Assumption:** A declared derivation reliably reflects an executed operation.

**Next_Inquiry:** Compare actual tool traces and artifact hashes with their PROV representation.
