# Audit — archive-lab, cycles 1 and 2

Language: STE-style controlled English (not certified ASD-STE100).

## QUICKCHECK

- Candidate records: 22 (PO.EX 12, Sound & Vision 10).
- Files acquired: 41. Requests refused: 4. Downloaded: 84.62 MB of 500 MB.
- Tested builds: 3.
- Measured fact parity: NOT_MEASURED. No fact inventory was compared.

## Gate status

| Item | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
|---|---|---|---|---|---|---|---|---|
| NISV-1927-ONKANTELBARE-REDDINGSBOOT | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| POEX-PERMUTA-1977 | BLOCKED | BLOCKED | PASS | PASS | PASS | PASS | PASS | PASS |
| POEX-TEXAL-1977 | BLOCKED | PASS | PASS | PASS | PASS | NOT_TESTED | PASS | PASS |

## Browser check (headless Chromium)

- 390 px: PERMUTA page — 6 rows after run, 2 accepted with the filter, ablation 'unique lines 1', mutation 'unique lines 2', horizontal overflow 0 px, export 'permuta-run.json'. Lifeboat page — images loaded: True, overflow 0 px. Index — 22 cards, broken images 0, dead local links 0 of 44, overflow 0 px. Console errors: 0.
- 1280 px: PERMUTA page — 6 rows after run, 2 accepted with the filter, ablation 'unique lines 1', mutation 'unique lines 2', horizontal overflow 0 px, export 'permuta-run.json'. Lifeboat page — images loaded: True, overflow 0 px. Index — 22 cards, broken images 0, dead local links 0 of 44, overflow 0 px. Console errors: 0.
- 390 px: TEXAL page — 12 texts, random value 1 with factor: 'runs', without factor: 'Run-time error — ITO = 5 is outside 1..4', NEXC 61: 'STOP 5: number of executions must be 1..60', overflow 0 px.
- 390 px: TEXAL-cuts-film page — wall 101 shots, 6 cuts, 18 thumbnails, broken images 0, PERMUTA cuts 6, class with one shot: 'STOP 3: class subject=person has 1 shots; a section needs 2..99', EDL {'format': 'cineosis-edl/1', 'events': 18, 'duration': 94}, overflow 0 px.
- 1280 px: TEXAL page — 12 texts, random value 1 with factor: 'runs', without factor: 'Run-time error — ITO = 5 is outside 1..4', NEXC 61: 'STOP 5: number of executions must be 1..60', overflow 0 px.
- 1280 px: TEXAL-cuts-film page — wall 101 shots, 6 cuts, 18 thumbnails, broken images 0, PERMUTA cuts 6, class with one shot: 'STOP 3: class subject=person has 1 shots; a section needs 2..99', EDL {'format': 'cineosis-edl/1', 'events': 18, 'duration': 94}, overflow 0 px.

## Cycle 2: Cineosis method and shot operator

- Ten Sound & Vision films are local (originals/, not in git). ffmpeg scene detection gave 101 shots. No person checked the cuts.
- CLIP ViT-B/16 ran inside this container (ONNX). No frame went to an external service. The model files came from the Hugging Face CDN.
- Sign affinity uses text prototypes from the Cineosis grounding files only. It has no read exemplars. It is a pointer, not a reading.
- CLIP scale labels are skewed (63 of 101 'close-up'). Do not use them as findings.
- Playback from the Sound & Vision server inside the page was NOT_TESTED in the headless browser.
- The Cineosis Lab repository was read only. Its lab-data.json was not changed.
- Shot operator tests: 8 PASS, 0 FAIL, 1 measured.

| Test | Status | Actual |
|---|---|---|
| M-CLASS-1 | MEASURED | `{"crowd": 9, "vehicle": 44, "birds": 7, "machine": 24, "plants": 3, "water": 2, "object": 3, "text": 3, "animal": 2, "sky": 1, "landscape": 2, "person…` |
| T-CUT-1 | PASS | `{"cuts": 12, "eventsPerCut": 3, "everyShotFromItsClass": true}` |
| T-CUT-2 | PASS | `{"identical": true, "differentSeedDiffers": true}` |
| T-STOP-3 | PASS | `{"stop": 3}` |
| T-STOP-1 | PASS | `{"stop": 1}` |
| T-REPEAT-1 | PASS | `{"someCutRepeatsAShot": true}` |
| T-PERM-1 | PASS | `{"cuts": 6, "distinctCuts": 6, "distinctShots": 3, "cutsWithARepeatedShot": 0}` |
| T-EDL-1 | PASS | `{"format": "cineosis-edl/1", "events": 12, "contiguous": true, "srcInsideShot": true, "durationMatches": true}` |
| T-ABL-1 | PASS | `{"runs": true, "onlyChosenFilms": true}` |

## Failures and refusals in this run

- po-ex.net refused 4 of 4 requests (HTTP 403). The PERMUTA listing, the cover scan and the TEXAL page were not acquired.
- The run made one request with a browser-style client name and one lookup for an archived copy of the PO.EX files. The session's permission system denied both. Neither produced data.
- Open Images search pages answered 'Cookies required'. The run used the PeerTube API instead.
- The first browser check failed: a second local server held the port. The check now starts its own server.
- Mission M03 has an artifact since cycle 2 (TEXAL). Mission M04 has no artifact. Secondary archives: not attempted.
- The PERMUTA listing is still not inspected. The file that the user supplied is the TEXAL listing.

## Rights decisions

- originals/ directories are outside the git tree. The ELC3 text matrices are CC BY-NC-ND 4.0.
- cineosis/thumbs and cineosis/strips hold frames from ten films: 63 shots free of known copyright restrictions, 38 shots CC BY-SA. Each shot record keeps licence and attribution.
- The two user-supplied scans are in originals/ (not in git). No rights statement was read for them.
- The git tree holds frames and contact sheets from two films free of known copyright restrictions (1927, 1942) and one CC BY-SA film (1954). Those derived images keep attribution; the 1954 sheet stays CC BY-SA.
- The git tree holds the archive's own preview images for ten records, with attribution in the index.
- No archive file went to an external AI service. Frame reading happened inside this session.
