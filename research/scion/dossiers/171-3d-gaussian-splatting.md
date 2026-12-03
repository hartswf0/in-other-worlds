# S171 — 3D Gaussian Splatting

## Public

**Coordinates:** SIGGRAPH; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Photographic observations become spatial Gaussian primitives.

**Source leads (not all inspected):** [https://github.com/graphdeco-inria/gaussian-splatting](https://github.com/graphdeco-inria/gaussian-splatting)

**CHECKED — source account (pass 2):** Official implementation credits Kerbl, Kopanas, Leimkühler and Drettakis. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Scene data, optimization, splat parameters, novel-view renders and evaluation

**CHECKED — source account (pass 2):** Sparse points from camera calibration initialize 3D Gaussians; optimization includes anisotropic covariance and density control; visibility-aware splatting produces novel views. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare photometric fidelity with geometry/physical usefulness; locate floaters and occlusion gaps.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The paper's reported 1080p ≥30 FPS rendering concerns view synthesis, not collision, articulation or game physics. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU, COLMAP, rasterizer, camera paths and memory.

**CHECKED — source account (pass 2):** Training references and pretrained models are supplied per README; measured performance on other devices unverified. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 paper, repository and subsequent implementations.

**CHECKED — source account (pass 2):** README blob eb2cf6c09d61425e22bf492f36e0922db9d8311a; associated 2023 paper. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)
