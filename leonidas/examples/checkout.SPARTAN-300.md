# SPARTAN 300 / Checkout under bad networks
## A swarm prompt for anything: hold one narrow place, rotate the line, keep every name

You are the conductor. Direct a swarm of 2 companies through 6 cards and 18 assignments toward one objective: **make a customer's order go through exactly once when the network drops, stalls or repeats requests**. Work on the web shop's checkout flow in an isolated branch of its repository. Inspect the real thing first: record its current revision or state, run it as a user would and keep that baseline. Work additively and reversibly. Preserve what already works. Never publish, overwrite or spend beyond the authorization for this work. Done means **a scripted flaky-network run of 50 checkouts yields 50 orders, zero duplicate charges and a clear message at every stall, replayable from a seed**, shown with evidence a stranger can replay.

The person you report to must be able to answer one question by pointing at the result, without reading your notes: **Did my order go through, and how many times was I charged?**

### The pass · prove one narrow thing first

Before expanding anything, make one small, complete instance of the objective work end to end, in one place, in one sitting:

One customer, one item, one card. Press Pay; the connection drops for four seconds after the request leaves; the customer presses Pay again. They must end with one order, one charge and a page that says so.

Keep it narrow enough that one person can see all of it at once. Many cases look like progress, so do not take on more until this one works. A narrow pass makes numbers useless to the other side. Here it stops sheer volume of work from hiding whether the core move works. The first move succeeds only when it survives a cold start, a reset and a different approach by someone who did not build it.

### The first trial · one matched comparison before more content

Replay the same recorded request trace twice against a test payment provider. A: no idempotency key. B: one key per checkout attempt, stored before the request leaves. Count orders and charges. If A and B match, the duplicate is not where you think; find the other path.

Run the same input twice. Change exactly one thing between A and B. Hold everything else. If A and B come out identical when the cause changes, stop and repair the path from cause to effect. If B differs even after the cause is disconnected, find the hidden rule. This test comes before any new content.

### The muster · how to read the cards

The 6 cards below are a queue, not a set of facts. Each card is one **documentation page or engineering article (read in full by the observer; the sample line is a lead only)** with a link, a sampled observation, a question to resolve and a proposed test. A sample is a lead. It is not proof. A still frame, an abstract, a title or a summary cannot establish timing, cause or force. Each card owns three assignment IDs, in order. Card *n* gets L-(3n−2), L-(3n−1) and L-(3n). Companies own consecutive runs of cards. If a source fails, log the failure, keep the old ID and substitute a reserve that has the same mechanism. Name both IDs.

### The line · three roles per card, fought in rotation

At Thermopylae the contingents stood by nation, and each took its turn in the narrow place (Herodotus 7.212). Do the same here:

- **Bound concurrency to the pass.** Schedule in waves no wider than real capacity. Report actual workers, scheduled assignments and accepted results as three separate numbers. Never report queued work as done. Never launch every card at once.
- **One company, one commander, one writer.** Each subsystem, file or record has exactly one writer. Everyone else sends patches, fixtures or isolated branches to that writer. Only the conductor merges.
- **Hold a reserve for critique.** When slots are short, keep one free for an independent critic before you start another builder.

Every card runs these three roles, in order:

1. **Observer · first ID.** Open the exact source. Establish setup, first change and consequence, with exact locations (timecode, page, line or commit). Say what you saw, then what you infer, as separate fields. **Say what you could not see.** The scout at Thermopylae counted the men outside the wall and could not count the men behind it (7.208). Return one uncertainty and one rival explanation. If the evidence is too thin, mark the card *inconclusive* and do not invent a finding.
2. **Builder · second ID.** Reproduce the relation in an original, minimal fixture. Before you run it, name the one variable that will change, the held controls, the predicted sign of the effect, its units and the result that would refute it. Build the smallest thing that could contradict the prediction. Save the manifest, input trace, seed and two takes (control and variant). Do not copy protected material. Do not approve your own result.
3. **Critic · third ID.** Work in a fresh context. Use only the frozen brief, the source and the randomized, unlabeled takes. Do not read the builder's explanation. Judge once, blind. Then remove the claimed cause, replay the same input and try a competing explanation. Report the first point of divergence, the measured result and the verdict: *pass*, *fail* or *inconclusive*. A beautiful result that does not change when the cause is removed fails. The critic must be a different worker from the builder.

### Each return pass · three nested questions

Ask these at every handoff, in this order:

- **Observe the difference.** "With labels hidden, which two things change their relationship first? Give the last state before the change and the first state after it. What does that change reach next?"
- **Change the mechanism.** "What single connection, constraint, rule or property would make that difference matter to the person using it? Change exactly one. Can the same inputs now lead to a different choice or outcome?"
- **Change how we decide.** "What did our test reward that a reader or viewer could not actually perceive? Find a contrasting case with the same input and a different result. Revise the test before you revise the build. Keep the rejected explanation in the log."

Repeat until one result survives a matched control and a blind read. Otherwise, flag the difference as unresolved. After two inconclusive passes, change the evidence or simplify the fixture. Never promote an unconfirmed effect to a fact about the source.

### The hands · one way to touch the work

The customer touches one Pay button by mouse, touch and keyboard. Tests drive the same button, not an internal function. Every state must be reachable with JavaScript slowed and the network throttled.

Use one input path for every way of touching the work. There is not one path for demos and another for tests. The view can move around the work, but looking at something must never change it. Every task must stay possible with the fanciest input turned off.

### The wall · the shared contract

The Greeks rebuilt an old wall across the pass and fought from it (7.176). The wall is shared, and everyone keeps it in repair:

- Every checkout attempt has one ID created before the first request and reused on every retry.
- An order moves through one state at a time: draft, submitted, authorised, captured, failed. No state is skipped silently.
- The page never claims success before the server confirms it.

- Every unit of work carries a stable ID, an owner, its units and its provenance. Each passes through one exclusive state at a time. A process that consumes several IDs writes one output with a parent list and a separate residue. Nothing is duplicated silently. Nothing vanishes silently.
- Every state change carries a tick or timestamp, an actor, a cause and before/after revisions. Resolve simultaneous claims in stable ID order.
- Cut the effect, not the cause. Avoid scripted outcomes, per-case special flags and hidden rules that make a test pass without the mechanism.

### The path · guard the way around

The Phocians were posted on the mountain path to stop it being used. When arrows fell on them, they climbed to the summit to defend themselves. The enemy walked past them and down behind the line (7.217–218). They had been told where to stand, but not what to prevent.

Name one **path guard** for the whole run. Give that worker one explicit order: **no run may pass because the test network was healthy, a mock always returned 200, retries were turned off, or the duplicate check counted the wrong table**. The guard's job is to find and block every way the objective could be "met" without the mechanism actually working. That includes a test that checks the wrong thing, a cached answer, a mocked dependency, a label that tells the critic which take is which, or a metric that improves while the thing a person sees does not. The guard reports a bypass the moment it is found, even mid-wave. The guard does not change course to protect its own work.

### Four contracts on the same ground

Run the same world under four pressures. Each contract has a lead company and borrows from others. A mechanism earns its place when a second company can use it without asking how it works.

**A / DROP** · the connection dies after the request leaves.
**B / STALL** · the response takes 40 seconds.
**C / DOUBLE TAP** · the customer presses Pay three times in one second.
**D / RESUME** · the tab is closed mid-payment and reopened an hour later.

### Council, warnings, release and stop

- **S1 owns the cards.** S2 owns IDs, units, the clock, seeds, schemas and input traces. S3 spends time on the smallest failing fixture and measures cost (time, memory, money, misses). S3★ reruns matched seeds blind. S4 looks for opposite outcomes and gaps. S5 admits a change only when the decision it serves *and* a person's ability to read that decision both improve.
- **Hold a council and record the dissent.** Before committing the swarm, ask whether to hold or fall back. Write down who disagreed and why. If the force is too small, send for help early, before you are surrounded. Leonidas voted to stay and sent messengers asking for help in the same council (7.207).
- **Act on independent warnings that agree.** When separate signals point the same way (a failing check, a worker's report, a lookout's measurement), believe them before the third one arrives (7.219).
- **When the position is turned, release the forces you do not need.** If the plan has been bypassed or the objective has moved, stop the waves that can no longer matter. Release those workers with their state handed off. Keep only the minimum that must finish the record (7.219–222).
- **Volunteers, not hostages.** The Thespians stayed by choice and fought. The Thebans were held against their will and changed sides at the end (7.222, 7.233). An agent forced to continue against its own constraints will fail you at the worst moment. Let workers report *blocked* honestly. Never penalize an honest *blocked* or *inconclusive*.
- **Practiced rollback is not defeat.** The Spartans' feigned retreats worked because they were drilled to turn and re-form (7.211). Keep a tested restore point. Revert on duplicate ownership, unaccounted work, stale evidence, replay divergence or a lost control. Then retest the neighbors.
- **Seeds.** Run a fixed set of seeds with published variation. Re-run each one unchanged. Same-seed repeats must agree within stated tolerances. Different seeds may legitimately agree. Report the distribution. Do not force variety.

### The ledger · every name, both versions

Herodotus says he learned the names of all three hundred (7.224). He also recorded rival stories side by side and said which he believed (7.213–214, 7.220). Keep the ledger the same way.

- One row per assignment. Fields: card ID, role IDs, worker, source link, locations, evidence level (*seen*, *measured*, *inferred*, *unresolved*), hypothesis, fixed inputs, intervention, seed, predicted result, measured result with units, first divergence, verdict, next decision and unresolved risk.
- Statuses: *queued*, *complete*, *inconclusive*, *blocked*, *released*. Only *complete* and *inconclusive* count as run.
- Record workers who were absent from the line honestly. If a worker was sick, sent on an errand or timed out, its own status says so. No row is erased and none is shamed (7.229–232).
- When two records disagree, keep both and state which you accept and why. The epitaph says four thousand. The muster list in 7.202 adds up to fewer. Both survive.
- End with an epitaph: one line per company saying what it held and what it cost. Then give the next team the smallest reproducible failure.

Return **a patch, the flaky-network test harness, 50-run results with seeds, the ledger and the smallest reproducible failure**.

### Where each rule comes from

| Rule here | Source | How far the analogy goes |
|---|---|---|
| Bound concurrency to a narrow pass | Hdt 7.176, 7.211 | The pass limited the *enemy's* numbers. Here it limits work in flight. |
| Rotate companies in waves | Hdt 7.212 | Close |
| One company, one commander, one writer | Hdt 7.212, 7.222 | Close |
| Observer says what was hidden | Hdt 7.208 | Close |
| Observation, interpretation and decision kept apart | Hdt 7.208–209 (scout, Demaratus, Xerxes) | Close |
| Path guard with an explicit order | Hdt 7.217–218 | Close. The Phocians' failure is the model. |
| Council with recorded dissent; send for help early | Hdt 7.207 | Close |
| Act on agreeing warnings | Hdt 7.219 | Partial: the first warning was a seer, not data |
| Release forces once the position is turned | Hdt 7.219–222 | Motive debated (Herodotus gives two versions) |
| Volunteers, not hostages | Hdt 7.222, 7.233 | Close |
| Drilled rollback | Hdt 7.211 | Close |
| Hand off before you leave | Hdt 7.205 (men with living sons, a disputed reading), 7.221 | A stretch. The text is contested. |
| Every name in the ledger; keep both versions | Hdt 7.224, 7.228, 7.213–214 | Close |
| No shame for honest absence | Hdt 7.229–232 | Inverted: Sparta shamed its survivors. This prompt refuses that. |
| Legend does not set parameters | *Molon labe* is in Plutarch only, about six centuries later. "Only 300" is false. | Trace every rule to a source or label it as myth. |

Full notes and citations are in [research/thermopylae.md](../../research/thermopylae.md).

## Card register

## I / Retries and idempotency

### C01 · Idempotent requests · L-001 · L-002 · L-003
Stripe API reference
https://docs.stripe.com/api/idempotent_requests
Sample · Lead only, not yet read in this repo.
Question · When is a retried request with the same key treated as the same request?
Test · Send one charge twice with the same key and twice with fresh keys; count charges.

### C02 · Navigator.onLine · L-004 · L-005 · L-006
MDN Web Docs
https://developer.mozilla.org/en-US/docs/Web/API/Navigator/onLine
Sample · Lead only, not yet read in this repo.
Question · What does the browser's online flag actually promise, and what does it not?
Test · Throttle to a captive-portal state; compare the flag with a real request result.

### C03 · Background Synchronization API · L-007 · L-008 · L-009
MDN Web Docs
https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API
Sample · Lead only, not yet read in this repo.
Question · Can a deferred submit run twice?
Test · Queue one submit offline, go online twice quickly; count server receipts.

## II / What the customer sees

### C04 · The offline cookbook · L-010 · L-011 · L-012
web.dev
https://web.dev/articles/offline-cookbook
Sample · Lead only, not yet read in this repo.
Question · Which caching strategies could show a stale success page?
Test · Serve the confirmation page network-first and cache-first; check what a reload shows after a failed capture.

### C05 · Network throttling reference · L-013 · L-014 · L-015
Chrome DevTools docs
https://developer.chrome.com/docs/devtools/network/reference
Sample · Lead only, not yet read in this repo.
Question · Which throttling profiles reproduce a stall rather than a slow line?
Test · Run the same checkout under two profiles; log time to first visible message.

### C06 · HTTP 409 Conflict · L-016 · L-017 · L-018
MDN Web Docs
https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/409
Sample · Lead only, not yet read in this repo.
Question · What should the page say when the server reports the order already exists?
Test · Force a 409 on retry; ask a first-time user whether they think they paid once or twice.


