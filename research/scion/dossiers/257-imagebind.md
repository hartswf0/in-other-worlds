# S257 — ImageBind

## Public

**Coordinates:** Meta AI; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Six modalities are mapped into a shared learned embedding space.

**Source leads (not all inspected):** [https://github.com/facebookresearch/ImageBind](https://github.com/facebookresearch/ImageBind)

**CHECKED — source account (pass 2):** PyTorch implementation binds image, text, audio, depth, thermal and IMU in a joint embedding. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, checkpoints, multimodal retrieval examples and training relations

**CHECKED — source account (pass 2):** Feature extraction example loads text, vision and audio and compares representations across modalities. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate cross-modal retrieval failures and difference between embedding proximity and causal equivalence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Shared embedding is not lossless translation or a complete representation of all modalities; retrieval/generation quality requires separate tests. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU, paired datasets, preprocessing and model license.

**CHECKED — source account (pass 2):** PyTorch; example chooses CUDA if available; Windows audio may need soundfile. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 release, later multimodal model use.

**CHECKED — source account (pass 2):** README blob b18ea4d8af72b4ca0f2e66d89453505fc2698b90; associated 2023 paper. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)
