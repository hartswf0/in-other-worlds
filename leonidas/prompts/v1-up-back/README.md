# Up Back / Leonidas 300

Start with Leonidas-Up-Back.html in a browser. Choose First run to follow the 11 reference sequence for the last wheel. The screen opens the original YouTube pages. It stores marks and notes locally if the browser permits. Export them before switching devices. Thumbnails and videos require internet access. Source notes, assignments, filters and prompts are included locally.

Use Leonidas-Up-Back.md for the full prompt with 100 linked trials. Use master.md for the short conductor order. Each file in teams includes the shared order, its ten trials and thirty individual instructions. Supply the appropriate job and the shared brief to each worker. Six research agents assisted the original collection. The 300 jobs are future assignments. This package includes no fabricated receipts or video files.

## Dispatch

Unzip before use. Python 3.9 or later is sufficient. The commands print orders or check local files. They do not invoke a model, transmit data or spend credits.

```sh
python3 dispatch.py check
python3 dispatch.py next --limit 6
python3 dispatch.py order L-148
python3 dispatch.py template L-148
python3 dispatch.py next --team VI
```

The first order L-148 goes to the observer for trial 050. Give it to an available worker. Store the actual return as receipts/L-148.json. Use the template as a schema. All values are strings. Use complete only for finished work, including measured null results. If footage is ambiguous, an observer can use inconclusive with worker, evidence and uncertainty. That unlocks an independent design experiment. A blocked receipt needs id, worker, status and reason. It stops downstream orders until resolved. Preserve superseded receipts outside the receipts folder.

Run check after each batch. It checks shape and dependency order. Human review still has to verify timestamps, measurements and evidence. The builder and critic on a trial must have distinct worker names. Supply only the blind replay pair to the critic until an initial judgment is recorded. The conductor should remove revealing file names. Keep the solution key separate.

## Data

jobs.jsonl contains exactly one JSON object per order. sources.json and the CSV contain the same 193 source records. Match jobs.source to sources.source. The main deck is ordered by trial. The hold group preserves six older leads whose fresh metadata checks failed. The three trial substitutions are documented in the prompt. No duplicate video IDs.

The url field is the canonical watch page. The seek field starts up to five seconds before the cue. cueSeconds is zero when the link starts at the beginning. sampleSeconds contains the fresh timed frame positions, in seconds. An empty value means fresh timed positions were unavailable. earlierNote and earlierReview come from the previous Leonidas register, separate from this pass. Entries marked Archive have only the earlier visual notes. The proposals and tests are design work. A preview cannot establish continuity, audio, exact forces, or what solver a developer used.

Source lineage includes the supplied Up Back brief and Firewood link, the earlier Leonidas-300 and SCION orders, Leonidas-Sources.csv and 36 new YouTube leads. Channel and title fields use the latest available metadata, sometimes localized. The alternateTitle field retains the earlier label when available. The kit does not alter the live game.
