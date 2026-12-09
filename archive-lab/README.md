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
