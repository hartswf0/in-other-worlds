# archive-lab

Operative archaeology for *In Other Worlds*. Cycle 1, 2026-12-09. Language: STE-style controlled English (not certified ASD-STE100).

## Open it
The instrument pages import a JavaScript module. A browser does not load modules from `file://`. Start a static server:

```bash
cd archive-lab && python3 -m http.server 8000
```

Then open `http://localhost:8000/index.html`.

## What works
| Item | Instrument | Tests |
|---|---|---|
| `ARCHIVE-POEX/POEX-PERMUTA-1977` | `reconstruction/index.html` — three-group permutation, two engines, filter | `node reconstruction/tests/run_tests.mjs` |
| `ARCHIVE-NISV/NISV-1927-ONKANTELBARE-REDDINGSBOOT` | `reconstruction/index.html` — self-righting lifeboat, 2D hydrostatics | `node reconstruction/tests/run_tests.mjs` |

`node tools/browser_check.cjs DIR` drives the PERMUTA page and the index in headless Chromium at 390 px and 1280 px.

## What does not
- The 1977 PERMUTA listing was not inspected. po-ex.net refused every request. The swap order in the PERMUTA study is a candidate.
- Missions M03 and M04 have no separate artifact. The secondary archives were not approached.
- See `blocked.json` and `audit.md`.

## Layout
- `index.html` — visual index. `manifest.json` — all 20 records. `task_graph.json`, `run_log.jsonl`, `acquisition_log.jsonl`, `blocked.json`, `audit.md`.
- `ARCHIVE-*/ITEM/` — `evidence.jsonl`, `rights.json`, `theory.md`, `theory.json`, `behavior_spec.json`, `rules.json`, `translation_matrix.json`, `reconstruction/`, `test_results.json`, `experimental_log.jsonl`, `audit.md`, `zettel.json`.
- `ARCHIVE-*/ITEM/originals/` — unchanged archive files. They are **not in git**. Run `tools/reacquire.sh` to fetch them again and compare hashes.
- `ARCHIVE-*/ITEM/extracted/` — frames and contact sheets from films that are free of known copyright restrictions or CC BY-SA.
- `tools/` — `acquire.py`, `nisv_forage.py`, `build_records.py`, `reacquire.sh`, `browser_check.cjs`.

## Rules the lab keeps
- Every claim has a type: OBSERVED, INFERRED, SYNTHESIZED, ENACTED or UNKNOWN.
- A passing test shows the behaviour of a reconstruction. It does not show historical truth.
- No synthetic image stands in for an archive image. No archive file went to an external AI service.
- Attribution for Sound & Vision items: Polygoon-Profilti (producent) / Nederlands Instituut voor Beeld en Geluid (beheerder). Frames from CC BY-SA items keep that licence.

## Cycle 2 (2026-12-09): TEXAL, and the link to the Cineosis Lab

The user supplied two scans: the TEXAL listing (pp. 163–164) and part 1 of *A Literatura Cibernética 1*. The PERMUTA listing is still missing.

- `ARCHIVE-POEX/POEX-TEXAL-1977/` — the rule of the 1976 listing, restated and tested. Open `reconstruction/index.html`.
- `cineosis/` — ten Sound & Vision films cut into 101 shots and labelled with CLIP, in the Cineosis Lab data shape. `cineosis/index.html` lets TEXAL choose shots and exports a Cineosis EDL. Read `cineosis/README.md`.
- Main finding: TEXAL chooses with replacement. The 2014 web edition uses the same family of rule. Sampling is historical. See `ARCHIVE-POEX/POEX-TEXAL-1977/theory.md`.

Run all checks:

```bash
(cd ARCHIVE-POEX/POEX-PERMUTA-1977/reconstruction && node tests/run_tests.mjs)
(cd ARCHIVE-POEX/POEX-TEXAL-1977/reconstruction && node tests/run_tests.mjs)
(cd ARCHIVE-NISV/NISV-1927-ONKANTELBARE-REDDINGSBOOT/reconstruction && node tests/run_tests.mjs)
(cd cineosis && node tests/run_tests.mjs)
python3 tools/build_records.py && python3 tools/build_audit.py
node tools/browser_check.cjs /tmp/shots
```

To make `cineosis/shots.json` again: run `tools/reacquire.sh`, then `python3 tools/cineosis_ingest.py`, then `node tools/clip_shots.mjs <archive-lab> <cineosis-lab>` (needs `@huggingface/transformers` and network access to the model host).

## Cycle 3 (2026-12-09): films page, SCION board, publication

- `films.html` — watch the ten films, with every shot the lab cut.
- `scion/index.html` — 443 SCION instructions of the Atlas snapshot (`scion/atlas.html`), each with a station in the archive work and the material it needs. Data: `scion/dispatch.json`, made by `python3 tools/scion_dispatch.py PATH_TO_BOLAS_REPO`. The assignment is INFERRED and was not checked by a person.
- `cineosis/operator.js` — three SCION clauses run as shot operators: `pairingCut` (ALL:056), `palindromeCut` (OUL:cercle-vicieux), `slotsCut` (IOW:S064). Each is one clause, not the full instruction.
- The user authorized publication on the main branch of this repository.
