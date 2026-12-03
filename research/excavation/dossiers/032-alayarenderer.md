# S032 — AlayaRenderer

## Public

**Coordinates:** AlayaLab; April 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** RGB video becomes estimated G-buffers, which can condition new RGB video.

**Source leads (not all inspected):** [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

**CHECKED — source account (pass 1):** The repository reports paper release April 3, 2026 and game-editing demo April 4. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

## Operational

**NOT RETRIEVED — operational record targets:** inverse_renderer submodule, game_editing, dataset metadata, model weights, comparison videos

**CHECKED — source account (pass 1):** Inverse model: a fine-tuned Cosmos-Transfer1-DiffusionRenderer predicts albedo, normal, depth, roughness and metallic passes. Forward model: Wan2.1 1.3B conditioned on G-buffers and text. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare inverse estimates against native G-buffers; inspect domain transfer and reference-free VLM judging.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Reported real-scene evaluation is reference-free VLM assessment, not ground-truth material recovery. RGB-derived maps should be distinguished from engine-exported maps. Separate environments are recommended because of version conflicts. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Two source games, 720p/30fps dataset, GPU environments and licenses.

**CHECKED — source account (pass 1):** The authors report over four million 720p/30 fps synchronized frames and about 40 hours of gameplay from Cyberpunk 2077 and Black Myth: Wukong; six channels include RGB. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

## Historical

**NOT RETRIEVED — chronological record targets:** April 3 paper, April 4 online demo, subsequent commits.

**CHECKED — source account (pass 1):** Repository contains `inverse_renderer/` and `game_editing/` with distinct weights and upstream frameworks. Training-data and checkpoint terms require separate inspection. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)
