# Predict the next brick

A next token here means the **next supported part design** in an LDraw model or submodel. The browser can score an editable history without a network round trip.

[Open the build pad](https://hartswf0.github.io/in-other-worlds/legomorph/beacon/300/?build=1) · [29 input files](corpus.json) · [Code](fit.py) · [Fitted weights and counts](build/next.json) · [Per-kit results](../training.json)

## Training material

Use the repeated constructions in the actual kits. Green Grocer, Market Street, Pet Shop, Town Hall and the Parisian Restaurant supply walls, cornices, windows and repeated floors. The farm, car, excavator and mini vehicles add shorter sequences. The Tree House and Medieval Blacksmith add a different palette. The pinned Tractor MPDs make it possible to reproduce the experiment without a catalog crawl.

The manifest includes one demonstration car, 28 set files, exact commit paths and SHA-256 checksums. Six complete files stay out of training, including Detective’s Office, Mini Flyers and the lighthouse. Odyssey sets are available as play spaces and kept out of the fit. The scene archive includes alternate versions of the same structures. Randomly splitting those scenes would put near duplicates on both sides.

1. Split each MPD at FILE boundaries. Read type-1 DAT placements in the main model and each LDR submodel definition once. Exclude library primitives, DAT definitions and submodel calls. Map a small explicit set of aliases to the 100-design palette. Keep the remaining parts in file order. Skipping a design can make two supported parts consecutive in the projected sequence.
2. Use each nonempty prefix to predict its next design. Count global, one-part and two-part contexts with backoff. Estimate those counts out of fold, keeping each training kit together. Train an L2-regularized logistic scorer over 100 candidates per prefix. The 14 features include log frequencies, recent identity and counts, runs, recurrence of previous transitions and alternation.
3. Refit the counts on all 23 training files and ship those counts and 14 coefficients. The 11,632 supported tokens form 808 sequences, with 89 observed designs. The browser excludes unseen designs from learned suggestions. Browse gives manual access to all 100.
4. Rerank using observed vertical neighbours. Enumerate rotations and underside ports touching the target stud. Reject invalid seats, occupied volume and obstructions. Prefer supported area and aligned placement. A simple row rule can extend two matching placements. Colour defaults to the last build colour, a frequent colour for that part or a kit fallback.

## What the test measures

The test uses 1,909 held-out next-design decisions, before the geometric filter. Exact duplicates of training sequences are removed from the holdout. The test uses the same browser ranking function. It does not score colour, transform, instructions, final object quality or physical feasibility.

| Method | First choice | Within three |
| --- | ---: | ---: |
| Training-set frequency | 204 / 1,909 (10.7%) | 456 / 1,909 (23.9%) |
| Repeat the last design | 898 / 1,909 (47.0%) | — |
| Fitted ranker | 895 / 1,909 (46.9%) | 1,186 / 1,909 (62.1%) |
| Fitted ranker when the design changes | 2 / 1,011 (0.2%) | 291 / 1,011 (28.8%) |

The ranker leans heavily on repetition. First-choice accuracy trails repeat-last by three decisions. This is why the tool shows a shortlist and lets the builder choose. The six kits were also used to compare an earlier backoff model. Treat these as development results. Reserve a new set of unseen kit families for an independent benchmark.

## Reproduce

Use Python 3.12 and Node.js 20 or later. From this directory run

```sh
python3 -m pip install -r requirements.txt
python3 fetch_corpus.py
python3 verify.py
```

The loader checks all 29 files against the manifest. The verification step runs the fit, writes build/next.json and pub/training.json, then runs rank.js on every test prefix. The shipped model is already trained. To replace it in the playable source, copy build/next.json into the source package’s build folder and run its pack.py. Keep the report in sync.

## The next useful experiment

Record voluntary build sessions with the actual order, chosen stud, part, colour, quarter turn, valid alternatives, preview, acceptance, manual replacement and undo. The present page only saves the local working state. It sends no feedback or training traces. File order in a model may reflect how an author grouped a file. Real sessions can teach the model which move a person wants to make next.

Predict a joint action over the exposed connectors in a small neighbourhood. Train one head for the design and another for the relative anchor, orientation and colour. Include recent placements and the surrounding connection graph. Mine difficult negatives from legal placements that the builder bypassed. Keep an untouched test split grouped by kit family, donor subassembly and scene lineage. Measure top-three support on design changes, valid-pose recall, time to place, undo rate and acceptance against repeat-last, frequency and context-only baselines. Benchmark a small sequence transformer or graph encoder only after the collected sessions cover enough distinct builds.
