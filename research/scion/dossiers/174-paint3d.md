# S174 — Paint3D

## Public

**Coordinates:** 2023–24.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A mesh's UV layout supports generation of lighting-independent texture candidates.

**Source leads (not all inspected):** [https://github.com/OpenTexture/Paint3D](https://github.com/OpenTexture/Paint3D)

**CHECKED — source account (pass 2):** Project aims at 2K lighting-independent UV texture maps conditioned by text or image. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Mesh, UV atlas, coarse texture, refinement outputs and renders

**CHECKED — source account (pass 2):** Depth-aware diffusion generates view images; multi-view fusion builds coarse texture; separate UV Inpainting and UVHD models refine missing and illuminated regions. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate seam artifacts, baked illumination and coverage gaps; test relighting.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Authors explicitly identify holes and baked illumination in initial textures. Final lighting independence must be tested under new lights. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU diffusion models, UV conventions, texture resolution and mesh access.

**CHECKED — source account (pass 2):** Works on untextured meshes with UV layouts; weights, training budget and benchmark reproduction not inspected. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Paper, release and comparisons.

**CHECKED — source account (pass 2):** README references MVPaint release 2024-11-05 and MeshXL update 2024-09-26; blob b7937c682c1a17f4cec1d70eb8b4bd8000557c3e. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)
