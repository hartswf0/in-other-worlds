# S071 — GameNGen

## Public

**Coordinates:** Google Research and collaborators; August 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Gameplay traces train an action-conditioned neural simulation of Doom.

**Source leads (not all inspected):** [https://gamengen.github.io/](https://gamengen.github.io/)

**CHECKED — source account (pass 2):** Project page credits Dani Valevski, Yaniv Leviathan, Moab Arar and Shlomi Fruchter. [https://gamengen.github.io/](https://gamengen.github.io/)

## Operational

**NOT RETRIEVED — operational record targets:** Training sequences, action labels, generated frames, evaluation trajectories

**CHECKED — source account (pass 2):** RL agent collects action-observation trajectories; Stable Diffusion v1.4 learns next frames conditioned on past observations/actions, with Gaussian context corruption and decoder fine-tuning. [https://gamengen.github.io/](https://gamengen.github.io/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Test object persistence, state drift and divergence from native engine on identical actions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Authors report PSNR 29.4 and near-chance human discrimination of short clips; they explicitly identify autoregressive drift and HUD artifacts. Short-clip ratings do not establish long-run rule equivalence. [https://gamengen.github.io/](https://gamengen.github.io/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Training compute, Doom assets, accelerator inference and display latency.

**CHECKED — source account (pass 2):** Reported >20 FPS on one TPU; data collected by trained RL agent rather than large-scale human play. [https://gamengen.github.io/](https://gamengen.github.io/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 paper, demonstrations, related neural simulations.

**CHECKED — source account (pass 2):** Retain training collection and generator as distinct phases of 2024 research. [https://gamengen.github.io/](https://gamengen.github.io/)
