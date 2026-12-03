# S003 — AnyGameRenderer

## Public

**Coordinates:** AlayaLab; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Plain proxy recordings and textual captions condition synthesized gameplay appearances.

**Source leads (not all inspected):** [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

**CHECKED — source account (pass 1):** The project claims entity-consistent, frame-aligned generative rendering from primitive gameplay video and textual conditioning. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

## Operational

**NOT RETRIEVED — operational record targets:** Caption skill, make_caption.py, infer.py, primitive.mp4, generated MP4, benchmark cases

**CHECKED — source account (pass 1):** `make_caption.py` converts a scene specification into a caption; a JSONL job points to the proxy MP4 and caption; `infer.py` generates the output, including audio. The documented clip format uses 24 fps and 1344×768 output. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate entity omissions, invented entities, timing failures, seed sensitivity and compute requirements.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The reported 59-case, 753-entity evaluation improves temporal match from 50.9% to 62.9% and positional match from 57.1% to 61.9%, yet hallucination remains 46.0%. Longer clips can exceed the training length. No independent replay or human playtest was conducted here. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CUDA hardware, MiniMax-H3 weights, LoRA, training data and licensing.

**CHECKED — source account (pass 1):** The README lists an 80 GB GPU, 128 GB CPU RAM, 123 GB base weights plus 2.4 GB LoRA, and approximately 17 minutes for 124 frames on H100-class hardware. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

## Historical

**NOT RETRIEVED — chronological record targets:** Paper, release commits, zero-shot baseline and training example provenance.

**CHECKED — source account (pass 1):** The citation identifies arXiv:2610.31466; the repository documents a fixed MiniMax-H3-related dependency and a caption skill. Preserve the checkpoint and caption with each future test. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)
