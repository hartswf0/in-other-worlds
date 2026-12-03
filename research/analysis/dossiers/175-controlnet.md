# S175 — ControlNet

## Public

**Coordinates:** Stanford University and collaborators; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Depth, edges, pose and other conditions guide image synthesis.

**Source leads (not all inspected):** [https://github.com/lllyasviel/ControlNet](https://github.com/lllyasviel/ControlNet)

**CHECKED — source account (pass 2):** Official implementation of Adding Conditional Control to Text-to-Image Diffusion Models, arXiv:2302.05543. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Conditioning images, checkpoint, generated samples and control weights

**CHECKED — source account (pass 2):** ControlNet duplicates network blocks into locked and trainable copies; zero-initialized 1×1 convolutions link them. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Measure condition violations and variation under seeds; separate control from guarantee.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Preservation of base model weights is a structural choice, not a guarantee of exact spatial adherence in generated imagery. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Stable Diffusion, GPU, preprocessing and model licenses.

**CHECKED — source account (pass 2):** Fine-tuning rather than training all layers from scratch; claims of small-scale training not benchmarked here. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 paper, checkpoints and community variants.

**CHECKED — source account (pass 2):** README blob 7e240b1821386750d92e5180b130a802d8e956ce. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)
