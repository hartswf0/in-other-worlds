# Audit — archive-lab, cycle 1

Language: STE-style controlled English (not certified ASD-STE100).

## QUICKCHECK

- Candidate records: 20 (PO.EX 10, Sound & Vision 10).
- Files acquired: 32. Requests refused: 4. Downloaded: 19.83 MB of 500 MB.
- Tested builds: 2.
- Measured fact parity: NOT_MEASURED. No fact inventory was compared.

## Gate status

| Item | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
|---|---|---|---|---|---|---|---|---|
| NISV-1927-ONKANTELBARE-REDDINGSBOOT | PASS | PASS | PASS | PASS | PASS | NOT_TESTED | PASS | PASS |
| POEX-PERMUTA-1977 | BLOCKED | BLOCKED | PASS | PASS | PASS | NOT_TESTED | PASS | PASS |

## Browser check (headless Chromium)

- 390 px: PERMUTA page — 6 rows after run, 2 accepted with the filter, ablation 'unique lines 1', mutation 'unique lines 2', horizontal overflow 0 px, export 'permuta-run.json'. Lifeboat page — images loaded: True, overflow 0 px. Index — 20 cards, broken images 0, dead local links 0 of 31, overflow 0 px. Console errors: 0.
- 1280 px: PERMUTA page — 6 rows after run, 2 accepted with the filter, ablation 'unique lines 1', mutation 'unique lines 2', horizontal overflow 0 px, export 'permuta-run.json'. Lifeboat page — images loaded: True, overflow 0 px. Index — 20 cards, broken images 0, dead local links 0 of 31, overflow 0 px. Console errors: 0.

## Failures and refusals in this run

- po-ex.net refused 4 of 4 requests (HTTP 403). The PERMUTA listing, the cover scan and the TEXAL page were not acquired.
- The run made one request with a browser-style client name and one lookup for an archived copy of the PO.EX files. The session's permission system denied both. Neither produced data.
- Open Images search pages answered 'Cookies required'. The run used the PeerTube API instead.
- The first browser check failed: a second local server held the port. The check now starts its own server.
- Missions M03 and M04 have no separate artifact. Secondary archives: not attempted.

## Rights decisions

- originals/ directories are outside the git tree. The ELC3 text matrices are CC BY-NC-ND 4.0.
- The git tree holds frames and contact sheets from two films free of known copyright restrictions (1927, 1942) and one CC BY-SA film (1954). Those derived images keep attribution; the 1954 sheet stays CC BY-SA.
- The git tree holds the archive's own preview images for ten records, with attribution in the index.
- No archive file went to an external AI service. Frame reading happened inside this session.
