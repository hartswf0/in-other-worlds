# IN OTHER WORLDS

**A workshop of potential media.** A world is a word with time in it.

Videos make games. Games make videos. Worlds make worlds.

We make worlds to discover what we could not imagine.

## Enter

- [Worldtext](index.html): the landing page, in six chapters after the six mark families (Fiction / Fact, Alternity, Verse / Version, Carry Across, In Play / Situation, World / Worlding)
- [Presentation](presentation/index.html): the twenty plates ordered into four acts, each slide taken up by a different SCION (twenty briefs; twelve built as toys, eight not executed)
- [Visual field atlas](field-atlas/index.html) presents 100 source images in a twelve-part visual essay. Its [searchable index](field-atlas/index.html#index) and [catalogue data](field-atlas/catalogue.json) connect nine materials with six operative families. Each record includes a source transcription, visual reading, design use and original fingerprint.
- [Plate atlas](atlas/index.html): twenty images in `assets/plates/`, each read under the SCION 000 instruction, with encounters, changes and gaps

- [Continuum](continuum/index.html): all 100 field-atlas images as one unframed page, in five worlds (Paper, Night, Screen, Proxy, Bench). Each image has five colours sampled in CIELAB, a rating out of nine (clear, operative, reusable) and one job in the design language. Worlds, jobs and ratings are one reader’s and live in `research/visual/field-ratings.txt`; `tools/visual.py` builds the page. The earlier plate genome and its verifier receipt are kept at the foot
- [What it amounts to](language/amounts.html): the summary. One question, six chains from an image through a shape, a mark, a definition and an instrument to a running toy, and a ledger of what is observed, measured, proposed and run
- [Film](film/index.html): “It rains. The roof leaks.” Six marks, one from each family, joined into one small world with eight endings. A hand-written toy drawn with `language/lego.js`
- [Periodic table](language/table.html): thirteen shapes, eight operators and the 48 defined marks, each with a plain definition and a done-when test (`research/visual/mark-definitions.txt`), its blind reading, and the nearest SCIONs by shared words (computed in `tools/table.py`)
- [Mark language](language/index.html): four pages. 79 marks cut from the sheets and traced as two-layer vector outlines (`tools/marks.py`, `design/marks/*.svg`); thirteen shapes and eight operators tagged across every mark and image (`research/visual/primitives.txt`); a blind reading by two model readers scored against the 48 Volume 02 glosses (`research/visual/blind/`, `tools/bench.py`, `research/visual/mark-bench.json`); and `language/lego.js`, a dependency-free library that draws shapes, operators, marks and rows in any world
- [Visual-language field manual](design/language/index.html) · 100 standalone source studies, 413 two-layer vector cuts, individual masked readings, eleven operation contracts, a reader trial and a composer. [Read the design document](design/language/design.html) or [start the continuum at the roof](continuum/index.html#V025).
- `tools/visual_language.py` rebuilds the manual with Python, Pillow, NumPy and Node. The full site build includes this step. To regenerate source-cut boundaries after editing the crop specifications, run `python tools/language_marks.py` with SciPy and contourpy installed, then rebuild. The authored studies, masked readings and continuum order are in `research/visual/language/`.
- [Design language](design/index.html): draft 1. `design/worlds.css` holds tokens for the five worlds and four components; `design/marks/` holds the 48 Volume 02 marks and five emblems cut out as two-layer masks by `tools/marks.py`; eight recurring diagrams are drawn in code by `tools/design.py` and change colour with the world
- [Field guide](guide/index.html): all 274 SCIONs at a glance. One plain line each, one of the six mark families, one of twelve operations, and an icon drawn by rule from those two. Lines and sorting live in `research/scion/so-what.txt` (written in one pass from the register; not checked against the full instructions); `tools/guide.py` draws the icons and the page
- [Crate Digger](library/crate.html) · [Excavations](library/excavations.html) · [Analyses](library/analyses.html) · [SCION library](library/scion.html)
- [SCION 000](theory/SCION_000.html) · [Argument](theory/argument.html) · [Manifesto](theory/manifesto.html) (Markdown sources alongside)
- Experiments 002–004, hand-written deterministic toys built from deck slides 07, 13 and 05 (not model results): [the rain has stopped](experiments/rain.html) · [the crossed-out branch](experiments/crossed-out-branch.html) · [the crossing rule](experiments/crossing-rule.html)
- Experiments 005–013, nine more deck briefs built the same way (shared `experiments/lab.css` and `lab.js`): [six histories](experiments/forking-histories.html) · [open the line](experiments/open-the-line.html) · [cloud and blocks](experiments/cloud-and-blocks.html) · [two arrows](experiments/two-arrows.html) · [eight deeds](experiments/eight-deeds.html) · [six forces](experiments/six-forces.html) · [the land decides](experiments/land-decides.html) · [four ways to say it](experiments/speech-acts.html) · [three versions](experiments/three-versions.html)
- [Experiment 001: operative equivalence](experiments/operative-equivalence.html) · [Contaminant conference deck](works/contaminant-presentation.html)
- [Theory notebook](theory/notebook.html) · everything opens in the browser as a page; the original PDFs, ZIPs and PPTX stay in `readers/`, `archives/` and `works/` but nothing on the site requires downloading them

## Collection

Original ZIPs are in `archives/`. `research/` contains the unpacked final excavation, analysis and SCION repositories. `library/` contains the self-contained readers, including earlier excavation versions, with a small marked mobile layer added (see below); `research/*/index.html` and the ZIPs in `archives/` remain byte-identical originals. `readers/` contains the original PDFs. `works/` contains the Contaminant conference materials. `manifest.json` records file sizes and SHA-256 hashes.

273 preliminary source-checked sites; S252 remains unresolved. The analyses are interpretations; 274 SCIONs and SCION 000 are proposed architectures, not completed experimental swarms. No blanket license is assigned to third-party materials. Check individual rights and evidence before reuse.

## Mobile

Every page is built for phones first: 16px form controls (no zoom-on-focus), 44px touch targets, a home link on every reader, a bottom dock (Previous · Sites · Next) in the excavation and analysis readers, full-screen record dialogs, swipe navigation in the conference deck, and an installable home-screen icon (`site.webmanifest`).

The readers in `library/`, `experiments/` and `works/` carry this as an injected block between `<!--IOW-MOBILE:start-->` and `<!--IOW-MOBILE:end-->`; removing those blocks recovers the original bytes. `python3 tools/build.py` (standard library only, idempotent) regenerates `index.html` and `atlas/index.html` from `tools/worldtext.py`, re-renders `theory/*.html` from the Markdown, re-applies the layer and regenerates `manifest.json`.

## Publish

Static HTML, no build step. In GitHub Settings → Pages choose Deploy from a branch, `main`, `/ (root)`. The expected site URL is `https://hartswf0.github.io/in-other-worlds/` after GitHub finishes deployment.
