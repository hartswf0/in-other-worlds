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
| G6 | PASS | An independent agent read only engine.js. 3 of 3 predictions correct; modification worked. Limit: the reviewer is an AI agent, not a person. |
| G7 | PASS |  |
| G8 | PASS |  |

## Tests (actual outputs)

| Test | Engine | Status | Actual |
|---|---|---|---|
| T-BASE-1 | A:direct | PASS | `{"positional": 6, "uniqueTexts": 6, "coversAllOrders": true}` |
| T-BASE-2 | A:direct | PASS | `["water remembers nothing", "water nothing remembers", "nothing water remembers", "nothing remembers water", "remembers nothing water", "remembers wat…` |
| T-XENG-1 | B:register-machine vs A:direct | PASS | `{"sameSequence": true}` |
| T-XENG-2 | B:register-machine vs A:direct | PASS | `{"cases": 243, "disagreements": 0}` |
| T-NEG-1 | A:direct and B:register-machine | PASS | `{"directThrows": true, "registerThrows": true}` |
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

Status: PASS. An independent agent read only engine.js. 3 of 3 predictions correct; modification worked. Limit: the reviewer is an AI agent, not a person.

- A-a: correct
- A-b: correct
- A-c: correct
- Modification: Added FILTERS.noAdjacentRepeat with test (row) => row.order.every((t,i) => i===0 || t !== row.order[i-1]). One entry in the FILTERS table; analyze() needed no change.

Reviewer difficulties: None blocking. Minor: (1) 'Position 1 is the pivot' is zero-based (the middle group), while the filter 'group1First' uses one-based naming for groups[0]; a reader can momentarily confuse the two. (2) With swapEnabled=false the compiler still emits the unreachable swap code after the JMP, so programLength does not shrink; harmless but surprising. (3) A swap index outside 0..2 behaves differently in the two engines (direct engine would write a[j] and grow the array; register machine treats any j>=2 as 2); no validation. (4) group1First compares text, not identity, so with duplicate groups 'group 1 first' also accepts lines where the other copy of the same text is first.

## Findings and untested conditions

- The historical listing was not inspected. Gates G1 and G2 are BLOCKED, not PASS.
- The page shows the candidate status above the instrument.
- Finding: the text filter accepts 4 rows for water | water | nothing (T-DUP-3). The filter cannot see positions.
- Finding: the 2014 web engine samples with replacement. It is a different mechanism from a permutation (T-SLOT-1, PX-05).
- Untested: browsers other than Chromium; real touch input; screen readers.
