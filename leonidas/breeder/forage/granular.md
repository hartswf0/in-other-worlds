# Forage: granular flow, dome bridging, agitation; cellular-automaton lens

Forager, LEONIDAS Gumball Breeder. Date 2026-12-20.

## 0. Honesty ledger (read first)

- **I opened no paper.** Every literature fetch was refused by this session's network proxy (HTTP 403 on CONNECT): `arxiv.org/pdf/1412.5806`, `en.unav.edu/.../2005.PRE71.051303.pdf`, `ar5iv.labs.arxiv.org/html/1412.5806`, `export.arxiv.org/abs/1412.5806`. WebFetch also failed on arxiv.org and en.unav.edu. Because the proxy says not to probe hosts, I tried no other mirrors.
- So every literature claim below is **SNIPPET-LEVEL**: WebSearch result text, not a source I opened. Each one needs checking against the paper before anyone relies on it.
- Every **RUN** number comes from my own runs in this container. The scripts are `forage/tools/silo_clog.py`, `forage/tools/ensemble.py` and `forage/tools/life_flip.py`. Raw results are in `forage/runs/clog.jsonl`. The background job hit its 30-minute limit, so the wall-angle ("cone") batch is partial: 11 of 16 runs.
- No video was watched.

## 1. Literature (snippet-level)

| # | Claim | Where the snippet came from |
|---|---|---|
| L1 | 3D silo with spheres: mean avalanche size diverges at R_c = 4.94 ± 0.03. This held across bead materials, but the critical value depends on grain shape. (I take R to mean outlet/bead size ratio, but have not verified it.) | Zuriguel et al., PRE 71 051303 (2005), arXiv cond-mat/0407761 |
| L2 | Avalanche sizes have an exponential tail, n(s) = p^s(1-p), with a constant per-grain clog probability. | Zuriguel/Garcimartín, "Statistical mechanics of clogging" (unav.edu PDF), via search |
| L3 | Outlets wider than 7–8 grain diameters give "immense" avalanches. | Same search (pubs.rsc.org c5sm01599e and others) |
| L4 | There is **no sharp clogging transition**: every hopper has a nonzero clog probability. Mass discharged between clogs fits exp(C·D³). The power-law fit has a χ² ratio of 0.7–1.9 to the exponential fit. | Thomas & Durian, PRL 114 178001 (2015), arXiv 1410.0933 |
| L5 | No discontinuity in velocity statistics across the nominal D_c. | Thomas & Durian, PRE 94 022901 (2016), arXiv 1604.08081 |
| L6 | Tilting a hopper makes it clog more readily. | Thomas & Durian, PRE 87 052201 (2013) |
| L7 | Vibration does **not** change the probability that an arch forms. It only adds a chance of breaking one. | Mankoc et al., PRE 80 011309 (2009), arXiv 0907.4871, as reported by the review arXiv 1412.5806 |
| L8 | Mankoc et al. vibrated at Γ ≈ 0.22, 110 Hz. | arXiv 0907.4871 |
| L9 | Arch-breaking times have a **power-law tail**. Its exponent depends on outlet size, Γ and load. | Lozano et al., PRE 91 062203 (2015) |
| L10 | Over rms Γ ≈ 2.8–14, mean unclog time ranged from about 2.5×10⁵ down to about 1.6×10³ (units not seen in the snippet). | arXiv 1711.00964 |
| L11 | With 350 Hz piezo vibration, flow persists down to D = 1 grain diameter at finite amplitude. | Janda et al., EPL 87 24002 (2009), arXiv 0907.0114 |
| L12 | Polydisperse samples show the same exponential decay and a negligible change in critical size. Bidisperse mixtures behave like monodisperse ones if segregation is prevented. Shape matters more than size spread. | Review arXiv 1412.5806 |
| L13 | In bidisperse silo flow, the effect of size ratio is non-monotonic. | EPJ Web Conf. PnG2025 04017 |
| L14 | Beverloo law: W = C·ρ_b·√g·(D − k·d)^{5/2}, where C and k are fitted. The pair C ≈ 0.58, k ≈ 1.4 **was not confirmed** by any snippet. | arXiv 2512.03698; unav "the_role_hopper.pdf" |
| L15 | An exit blocks when it is smaller than about 6 particle diameters (course handout). | Purdue ME308 dim_anal_18.pdf |
| L16 | Mass flow requires steep walls, read from a Jenike chart for the actual wall friction. Keep a 3° margin from the limit. Conical hoppers need walls about 10–12° steeper than wedge hoppers. | chemengonline.com "hopper design principles" |
| L17 | In vertical pipes, clog probability falls monotonically as the pipe/particle ratio rises, helped by spontaneous ordering. | López et al., PRE 102 010902 (2020) |
| L18 | DEM practice: perturb initial positions slightly and compare time-averaged statistics, not single trajectories. | arXiv 0911.0048; MFiX forum; Yade Q&A 702743 |

## 2. My runs

### 2a. MuJoCo silo clog ensemble (RUN)

Setup:
- Spheres: d = 16 mm (ASSUMED gumball size), N = 200, density 1100 kg/m³ (ASSUMED), μ = 0.5 (ASSUMED).
- Contacts: MuJoCo soft contact, solref 0.004, timestep 0.5 ms.
- Silo: 5d square, flat bottom, 16-gon orifice of inscribed diameter D.
- Procedure: the gate opens at t = 1 s. Each seed adds ±5% r lattice jitter.
- Clog definition: no exit for 1 s while a sphere sits over the hole.
- Stalls after 170 or more exits are counted as end-of-drain dead-zone residue, not clogs.

| D/d | genuine clogs / 12 seeds | avalanche sizes before the clog |
|---|---|---|
| 1.8 | 12 | 1–6 (median 2) |
| 2.2 | 11 | 3–46 (median 6) |
| 2.6 | 6 | 11–47 |
| 3.0 | 0 | — (183–190 exited) |
| 3.4 | 0 | — |
| 3.8 | 0 | — |

**Finding: the arena is optimistic.** It shows no clogs within 200 spheres at D/d ≥ 3, whereas the literature puts the 3D critical ratio near 4.9 (L1) or says no hole is ever fully safe (L4). Soft MuJoCo contacts plus a small N make arches weak. **Do not take the arena's clog threshold as the design threshold.**

### 2b. Determinism and ε-twin test (RUN, D/d = 3.0, 6 seeds)

- **Exact repeats were bit-identical in 6 of 6 seeds.** The same held in the vibration batch: the no-vibration prefix of seeds 200 and 203 gave identical avalanches across reruns.
- **Nudging one sphere by 1 nm (or 1 µm) changed the exit-time sequence within the first 4–10 exits**, about 0.07–0.13 s after the gate opened.
- **The clog/no-clog verdict flipped in 4 of 6 seeds** (seeds 100, 102, 103, 104).
- **Final exit counts moved by up to 36 spheres** (seed 105: 189 vs 153).

This is the Game of Life lesson made literal: the rules are deterministic, but a sub-atomic change rewrites the outcome. **One passing run is one sample.**

### 2c. Agitation (RUN, D/d = 2.6, vertical sinusoidal shake of the silo at 30 Hz after a clog)

Only seeds 200 and 203 clogged. All 6 of their vibration runs unclogged.

| Γ | seed 200 unclog time | seed 203 unclog time |
|---|---|---|
| 0.5 | 0.37 s | 0.28 s |
| 1.5 | 0.31 s | 0.14 s |
| 3.0 | 0.28 s | 0.12 s |

The direction matches L9/L10: stronger shaking unclogs faster. Even so, unclogging at Γ = 0.5 again shows that the arena's arches are fragile. The other 4 seeds kept flowing until the 6 s limit, so vibration was never triggered for them.

### 2d. Wall angle (RUN, partial, D/d = 3.0)

- **30° cone:** 6 of 6 seeds drained to a residue of 6–7 of 200, or about 3.5%.
- **Flat bottom:** seeds 300, 301 and 303 left 10–14 stranded (186–190 exited).
- This is a small sample and only an indication: flat bottoms strand about 5–7% of the load in corner dead zones.

### 2e. Game of Life one-cell flip (RUN)

- **Setup:** 200 random soups on a 64×64 torus at density 0.35, run for 500 generations.
- **Divergence:** after one cell is flipped, 198 of 200 runs diverge.
- **Size of the change:** the median fraction of differing cells is 9.7% (p90 13.6%, max 17.4%). The median relative difference in final population is 37%.

## 3. Design rules

1. **Do not meter at the hopper outlet.** Make the hopper throat **D ≥ 5d** (L1), and aim for **6–8d** (L3, L15). Dispense one ball at a time with a rotating pocket wheel or slot under that throat. The wheel's motion also breaks arches. For a d = 16 mm ball (ASSUMED), 6d = 96 mm, which is 12 studs.
2. **Assume no outlet size is clog-proof** (L4). Budget for clogs. If the per-dispense clog probability is p, the chance of no clog in K dispenses is (1−p)^K. Holding 95% over 200 dispenses needs p ≤ 2.6×10⁻⁴ (arithmetic).
3. **An agitator is an unclogger, not a preventer** (L7). Put its motion at the arch, meaning at the outlet or the pocket wheel, not on the hopper top. Because unclog times have a power-law tail (L9), firmware must use a **timeout plus an escalating action**: jog the wheel backwards, then step up the shake amplitude.
4. **Steep, smooth hopper walls.** Use a cone half-angle from vertical well inside the mass-flow region, with a margin of 3° or more (L16). LEGO slopes come in 33°, 45°, 65° and 75° from horizontal (ASSUMED; check `parts.csv`). Prefer 65–75° slopes, which are 25–15° from vertical. Flat floors strand about 5% of the load (RUN 2d).
5. **Single-file chutes:** keep the inner width **below 2d** so two balls cannot sit side by side. Keep it **at or below about 1.3d** so that the diagonal pair wedge, at φ = asin((w−d)/d) ≈ 17°, stays steep (geometric reasoning; the threshold is ASSUMED and must be tested in the arena). Do not tilt the chute away from the fall line (L6).
6. **Size variance:** a modest spread does not shift the critical size (L12). Design to the **largest** ball, plus tolerance. Mixed big/small gumballs can behave non-monotonically (L13), so test the actual mix.
7. **Flow rate** scales as (D − k·d)^{5/2} (L14). The value of k is unverified; ~1.4 is ASSUMED.

## 4. Arena tests (CA lens turned into protocol)

- **T1 Seed ensemble:** run 30 or more seeds per genome, jittering initial positions by 5% of r, the fill order, and the ball diameter ±3%. Report the clog rate with a Wilson CI. Note that 0/30 clogs still only bounds p < 10% at 95% (rule of three). Score the **upper bound**, not the mean.
- **T2 ε-twin:** rerun each seed with one ball nudged by 1 nm. A genome whose verdict flips between twins sits in the sensitive band (as in 2b), so it gets a penalty, not a pass.
- **T3 Determinism gate:** the exact rerun must be bit-identical. Otherwise arena noise is mixing with sensitivity (as in 2b).
- **T4 Sensitivity map:** grid over D/d (1.5–8), wall angle, μ (0.3–0.8), fill height and size spread. Each cell holds a clog probability. The genome must sit in a cell whose neighbours are also green, so it has a robustness margin.
- **T5 Forced-clog unclog ladder:** start from a jammed state. Step Γ (or wheel jog) through 0.5, 1.5 and 3. Record the full distribution of unclog times and the fraction still clogged at a timeout. Expect heavy tails (L9).
- **T6 Endurance:** run 200 single dispenses per seed. Pass only if the probability of no unrecovered clog is 95% or more over the ensemble.
- **T7 Drain-out residue:** count the balls stranded at empty. Target ≤ 1 (dead-zone test).
- **T8 Calibration flag:** because the arena underclogs (2a), multiply the arena's clog-free D/d by about 1.6 or more (4.94/3.0) before trusting it. Better still, recalibrate the contacts (stiffer solref, condim 4/6 rolling friction) until a flat silo clogs near D/d ≈ 5.

## 5. What I could not see or do

- I could not open any paper, so all literature numbers are unverified snippets.
- I did not find the Jenike chart's numeric boundaries.
- I did not verify Beverloo's k and C.
- I found no numeric single-file jamming threshold for spheres.
- I ran no size-variance batch, and the cone batch was cut short by the time limit.
- The arena results use MuJoCo primitives, not sand3d meshes.

## Sources (searched, NOT opened)

https://arxiv.org/abs/cond-mat/0407761 · https://arxiv.org/pdf/1412.5806 · https://www.unav.edu/documents/14434042/23511993/2020_EncComplexity_Zuriguel_Garcimart%C3%ADn_StatisticalMechanicsOfClogging.pdf · https://pubs.rsc.org/en/content/articlehtml/2016/sm/c5sm01599e · https://arxiv.org/pdf/1410.0933 · https://link.aps.org/doi/10.1103/PhysRevLett.114.178001 · https://web3.arxiv.org/abs/1604.08081 · https://link.aps.org/accepted/10.1103/PhysRevE.87.052201 · https://arxiv.org/pdf/0907.4871 · https://doi.org/10.1103/PhysRevE.80.011309 · https://en.unav.edu/documents/14434042/14571109/2015_PhysRevE_91_062203.pdf/5d9e90c0-1746-64d7-3f6c-c92e78e4dfc7 · https://ar5iv.labs.arxiv.org/html/1711.00964 · https://arxiv.org/pdf/0907.0114 · https://www.epj-conferences.org/articles/epjconf/pdf/2025/25/epjconf_PnG2025_04017.pdf · https://arxiv.org/html/2512.03698v1 · https://engineering.purdue.edu/~wassgren/teaching/ME30800/Examples/dim_anal_18.pdf · https://www.chemengonline.com/hopper-design-principles · https://www.unav.edu/documents/14434042/23511993/2020_PRE102_010902.pdf · https://arxiv.org/pdf/0911.0048 · https://mfix.netl.doe.gov/forum/t/reproducibility-of-simulation-results/5333 · https://wolframscience.com/nks/p250/ · https://conwaylife.com/wiki/Conway's_Game_of_Life

Attempted and blocked (403): arxiv.org, ar5iv.labs.arxiv.org, export.arxiv.org, en.unav.edu.
