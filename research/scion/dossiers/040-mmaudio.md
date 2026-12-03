# S040 — MMAudio

## Public

**Coordinates:** UIUC and Sony AI; CVPR 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Video or text conditions synchronized audio synthesis.

**Source leads (not all inspected):** [https://github.com/hkchengrex/MMAudio](https://github.com/hkchengrex/MMAudio)

**CHECKED — source account (pass 1):** The repository credits six authors, UIUC and Sony organizations, and labels the paper CVPR 2025. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** demo.py, model weights, synchronization module, FLAC/MP4 pairs

**CHECKED — source account (pass 1):** `demo.py` accepts a video and/or text and writes FLAC and MP4 outputs. The documented default is eight seconds; a synchronization module aligns output with video. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Inspect unintelligible speech, unwanted music, unseen concepts and variation across hardware.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Known limitations include speech-like unintelligibility, occasional background music and unfamiliar sound categories. The authors note environment-dependent result variations. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU memory, audio training datasets, noncommercial model license.

**CHECKED — source account (pass 1):** The README reports roughly 6 GB inference GPU memory in 16-bit mode. Code is MIT; checkpoints CC-BY-NC 4.0. Audio dataset terms vary. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Training/evaluation scripts, corrected TSVs and CVPR paper.

**CHECKED — source account (pass 1):** A March 9, 2025 changelog reports corrected TSV data. Keep model checksum, source video and actual output together. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)
