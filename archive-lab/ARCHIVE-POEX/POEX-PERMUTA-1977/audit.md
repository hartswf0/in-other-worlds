# Audit — POEX-PERMUTA-1977

Auditor role: A07. Language: STE-style controlled English (not certified ASD-STE100).

## Gates

| Gate | Status | Note |
|---|---|---|
| G1 | BLOCKED | Source identity known from the brief; item rights not read (host refused). |
| G2 | BLOCKED | Source file not acquired; record is reference-only. |
| G3 | PASS | Every historical claim carries INFERRED or UNKNOWN. |
| G4 | PASS | Two engines execute; controls change execution. |
| G5 | PASS |  |
| G6 | NOT_TESTED |  |
| G7 | PASS |  |
| G8 | PASS |  |

## Tests (actual outputs)

| Test | Engine | Status | Actual |
|---|---|---|---|
| T-BASE-1 | A:direct | PASS | `{"positional": 6, "uniqueTexts": 6, "coversAllOrders": true}` |
| T-BASE-2 | A:direct | PASS | `["water remembers nothing", "water nothing remembers", "nothing water remembers", "nothing remembers water", "remembers nothing water", "remembers wat…` |
| T-XENG-1 | B:register-machine vs A:direct | PASS | `{"sameSequence": true}` |
| T-XENG-2 | B:register-machine vs A:direct | PASS | `{"cases": 243, "disagreements": 0}` |
| M-RULIAL-1 | B:register-machine | MEASURED | `{"machineSteps": 44, "programLength": 65, "directExchanges": 5}` |
| T-FILTER-1 | A:direct + filter group1First | PASS | `{"accepted": 2, "acceptedTexts": ["water remembers nothing", "water nothing remembers"]}` |
| T-FILTER-2 | B:register-machine + filter group1First | PASS | `{"accepted": 2}` |
| T-DUP-1 | A:direct | PASS | `{"positional": 6, "uniqueTexts": 3}` |
| T-DUP-2 | A:direct | PASS | `{"positional": 6, "uniqueTexts": 1}` |
| T-DUP-3 | A:direct + filter group1First | PASS | `{"accepted": 4, "uniqueAccepted": 2}` |
| T-MUT-1 | A:direct | PASS | `{"positional": 6, "uniqueTexts": 2}` |
| T-MUT-2 | A:direct | PASS | `{"uniqueTexts": 6, "sameSequenceAsCandidate": false}` |
| T-ABL-1 | A:direct | PASS | `{"positional": 6, "uniqueTexts": 1}` |
| T-ABL-2 | B:register-machine | PASS | `{"positional": 6, "uniqueTexts": 1}` |
| T-OBS-1 | A:direct | PASS | `{"engineRowsIdentical": true}` |
| T-STRUCT-1 | A:direct | PASS | `{"everyStepMovesTwo": true, "closesAfterOneMore": true}` |
| T-SLOT-1 | C:slot-substitution (seeded) | PASS | `{"allWordsFromCategory": true, "repeatsWithinALineOccur": true, "deterministic": true}` |
| M-SLOT-2 | C:slot-substitution (seeded) | MEASURED | `{"distinctLines": 27, "possibleLines": 27, "permutationLines": 6}` |
| M-ELC3-1 | inspection of local original porto_en.xml | MEASURED | `{"slots": 4, "categories": ["L1"], "phrasesInCategory": 24, "distinctPhrases": 24, "possibleLinesUnderSlotSubstitution": 331776}` |

## Independent reviewer (gate G6)

NOT_TESTED.

## Findings and untested conditions

- The historical listing was not inspected. Gates G1 and G2 are BLOCKED, not PASS.
- The page shows the candidate status above the instrument.
- Finding: the text filter accepts 4 rows for water | water | nothing (T-DUP-3). The filter cannot see positions.
- Finding: the 2014 web engine samples with replacement. It is a different mechanism from a permutation (T-SLOT-1, PX-05).
- Untested: browsers other than Chromium; real touch input; screen readers.
