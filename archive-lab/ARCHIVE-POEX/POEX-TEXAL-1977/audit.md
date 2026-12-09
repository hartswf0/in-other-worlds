# Audit — POEX-TEXAL-1977

Auditor role: A07. Language: STE-style controlled English (not certified ASD-STE100).

## Gates

| Gate | Status | Note |
|---|---|---|
| G1 | BLOCKED | Source identity read from the scan; rights statement not read. |
| G2 | PASS | User upload; PDF signature, size and SHA-256 recorded. |
| G3 | PASS |  |
| G4 | PASS |  |
| G5 | PASS |  |
| G6 | NOT_TESTED | No independent reviewer task ran for this build. |
| G7 | PASS |  |
| G8 | PASS |  |

## Tests (actual outputs)

| Test | Engine | Status | Actual |
|---|---|---|---|
| T-BASE-1 | texal | PASS | `{"executions": 60, "everyLineStartsWithFixed": true, "everyChoiceFromItsOwnSection": true, "K": 1977}` |
| T-BASE-2 | texal | PASS | `{"identical": true}` |
| T-BASE-3 | spaceSize | PASS | `{"space": "12", "distinctIn60LessOrEqual12": true}` |
| M-REPEAT-1 | texal | MEASURED | `{"distinctTexts": 12, "space": 12, "repeatedTexts": 48}` |
| T-ITO-1 | chooseIndex | PASS | `{"min": 1, "neverAboveNtl": true}` |
| T-MUT-1 | chooseIndex without the factor .999999999 | PASS | `{"ito": 5, "executeThrows": true}` |
| T-ABL-1 | texal with ALETOR fixed at 0 | PASS | `{"distinctTexts": 1, "text": "the water remembers nothing"}` |
| T-STOP-1 | validate | PASS | `[1, 1]` |
| T-STOP-2 | validate | PASS | `2` |
| T-STOP-3 | validate | PASS | `[3, 3, null]` |
| T-STOP-4 | validate | PASS | `4` |
| T-STOP-5 | validate | PASS | `[5, 5, null]` |
| T-LINE-1 | printExecution | PASS | `{"lines": 2, "first": 120, "second": 24}` |
| T-LINE-2 | printExecution | PASS | `{"lines": 1, "first": 120}` |
| T-SEED-1 | seedFromKeyWait | PASS | `[1, 3, 1977]` |
| T-OBS-1 | executeOnce / printExecution | PASS | `{"sameChoices": true}` |

## Independent reviewer (gate G6)

NOT_TESTED.

## Findings and untested conditions

- The lab read the listing from page images of a user-supplied scan (pp. 163–164). The evidence pointers were checked against the page images on 2026-12-09.
- ALETOR and NCHAVE are external to the listing. The random function in engine.js is a stand-in. No output of this build is a 1976 output.
- Finding: TEXAL chooses with replacement. This is the same family of rule as the 2014 Poemario engine (PX-05). Cycle 1 treated sampling as a possible change by the edition. That reading is revised.
- Finding: the factor .999999999 keeps the index in range when the random value is 1 (T-MUT-1).
- Gate G6 is NOT_TESTED. No independent reviewer worked with this build.
- Gate G1 is BLOCKED: no rights statement was read for the scan. The scan is not in the git tree.
- The same rule runs over film shots in cineosis/. That transfer is a contemporary experiment and has its own tests (cineosis/test_results.json).
- Untested: browsers other than Chromium; real touch input on the key-hold button; screen readers.
