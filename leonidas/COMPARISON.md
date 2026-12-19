# Comparing the four swarm prompts

This compares three generations of the Leonidas 300 conductor prompt for Up Back and one general form. The numbers come from `tools/build.py` (see [compare/metrics.md](compare/metrics.md)). The judgements are mine.

Some measurements depend on how I split each prompt into the thirteen facets. That mapping is the `MAP` table in `tools/build.py`. You can check it, and change it if you disagree.

## Lineage

| | v1 · Up Back | v2 · Second Impact | v3 · Create to Demolish | Spartan 300 |
|---|---|---|---|---|
| Arrived as | `Leonidas-Dispatch.zip` | `Leonidas-Swarm.zip` | pasted directive | written here |
| Runs against | `breakaway-v2.html?scans` | `breakaway-v2.html?practice`, compared with `mountain-build.html` | `mountain-build.html?animal=Raccoon&studs&parts` | `{{TARGET}}` |
| The first minute | One wheel, three destinations (hub, gate, press), 5 steps over 11 trials | Bent axle at a rail spur: choose, commit, pay, return | The last axle pinned crosswise as a hook on a shed diagonal | `{{FIRST_MOVE}}` |
| First experiment | none of its own (paired references) | Pilot of 10 trials, **065 first** (sled transfer) | **033 + 065 + 066** sled, locked rear vs traveling box | `{{FIRST_TRIAL}}`, with the same A/B rule |
| Role names | Observe → Build → Challenge | Observer → Builder → Critic | Observer → Builder → Critic | Observer → Builder → Critic |
| Sources per trial | 1 video (plus 87 reserves) | 2 videos (A and B, plus 53 reserves) | 1 video | 1 source of any kind |
| Governance | Ten gates, F1–F10 | S1–S5 with S3★ blind critic | S1–S5, ten seeds, failure list | S1–S5 plus council, warnings, release, path guard |
| Tooling | `dispatch.py`: receipt validator with dependency and critic≠builder checks | `dispatch.py`: selector with pilot gating, takes an `accepted.json`, no validation | none supplied (generated here) | `muster.py`: both, for any brief |
| Order length (median words) | 111 | 254 | 314 | depends on the card |

v3's register is a recombination, not new research. All 100 of its videos are v2's **A-side** videos, and all 100 of its tests are v2's tests word for word. 97 of its "Sample" lines are the *earlier note* that v1 kept from the first Leonidas register. The only video differences from v1 are trials 031, 032 and 060. v1 had already parked those three after failed metadata checks and replaced them with X23, X24 and X15. v2 and v3 use different videos for them.

## What each generation does best

**v1 · Up Back** has the strongest **player-facing proof**. One wheel can go to a hub, a gate or a press, and the player discovers who loses the use of it. Its first-minute steps are concrete enough to build. It is also the only version with **modes**: HANDOFF (deliver the plan), FULL (run it) and AUDIT (replay returned evidence). It says plainly: "never report queued work as executed." Its `dispatch.py` is the only shipped tool that *validates* returns. It checks receipt shape, dependency order, blocked prerequisites and that the critic is not the builder. Its ten F-gates give a reviewer a checklist with one piece of evidence per gate.
*Weak spots:* the first minute pulls on eleven trials at once. The physical contract drifts into heat trays and animal gliding, so its scope widens before the core move is proven. Its order prompts are short (median 111 words) and leave the worker to find the card context.

**v2 · Second Impact** has the strongest **evidence design**. Every trial gets a matched second video (B), so observers compare two sources rather than read one. It adds a **pilot gate**: ten trials, 065 first, with expansion waiting until the pilot passes. It adds the VSM layer (S1–S5 with a blind S3★), a LEGOS fixture (`pilot.yaml`), a collision and salvage contract with conservation of mass and stable ID order, and a technical desk. It also has three focused secondary swarms (vehicle, mechanic, cinema).
*Weak spots:* it is the longest. Its selector trusts whatever goes into `accepted.json` and validates nothing. Its four contracts lost their lead and borrowing companies, and the secondary swarms overlap the companies.

**v3 · Create to Demolish** has the strongest **review loop**. Its three nested prompts (observe the difference → change the mechanism → change how we decide) are the best new idea in the line. "Revise the test before revising the rig. Keep the rejected explanation in the log." It narrows the first experiment to the one sled test, with explicit failure readings: identical curves mean repair the load path, and a slow sled after the cause is disconnected means look for a hidden speed rule. It adds the seed rule ("do not force ten different crashes"), a named failure list, a 390 × 844 phone viewport and an explicit ledger schema. It is the shortest core (1,709 words) and the easiest to hold in mind.
*Weak spots:* it arrived without tooling or a job file (this repo generates both). It dropped v1's HANDOFF/FULL/AUDIT modes and v2's second source. Nothing in it names who watches for a result that passes without its cause: S5 rejects scripted results only after the fact.

## What moved between generations

- **The target moved** from Breakaway to Mountain Build.
- **The first scene moved** from a wheel to a bent axle. The axle stayed through v2 and v3, and v3 keeps the "same scratches, mass, bent end and instance ID".
- **The first experiment narrowed**: from none (v1), to a ten-trial pilot led by 065 (v2), to one three-card sled pair (v3).
- **Order prompts grew** (111 → 254 → 314 median words) while the conductor core shrank (2,156 → 1,709 words from v2 to v3). The context moved from the conductor into each order, which is the right direction for isolated workers.
- **Contract leads were reshuffled.** A stays IX with II and VII. B moves from I with II and VI (v1) to I with III and VI (v3). C moves from VI with V, VIII and X to VI with IV, V and VIII. D moves from III with IV and I to III with I and X.
- **Hand Butter, Head Butter and Cerebro** went from a section of their own (v1), to one paragraph of operations (v2), to three bullets inside the physical contract (v3).
- **Validation went backwards.** v1 shipped a receipt validator, v2 shipped a selector that trusts its input, and v3 shipped nothing.

## What Spartan 300 adds

Spartan 300 keeps v3's text where v3 is strongest and turns the Up Back specifics into slots. The research pass on Thermopylae ([research/thermopylae.md](research/thermopylae.md)) then supplied rules that none of the three had:

- **A path guard with an explicit order** (Herodotus 7.217–218). The Phocians were told where to stand, not what to prevent. When attacked, they defended themselves, and the Persians walked past. One worker's only job is to find every way the objective could be "met" without the mechanism working.
- **Observers report what they could not see** (7.208). The scout counted the men outside the wall and could not count the men behind it.
- **Observation, interpretation and decision kept apart** (7.208–209: the scout, Demaratus and Xerxes).
- **Council with recorded dissent, and send for help early** (7.207).
- **Act on independent warnings that agree** (7.219). **Release the forces you do not need once the position is turned** (7.219–222). Hand off their state first.
- **Volunteers, not hostages** (7.222, 7.233). Never penalize an honest *blocked*.
- **The ledger keeps both versions** when sources disagree (7.213–214, 7.220, and the epitaph's 4,000 against the muster list). **Absent workers are recorded honestly** (7.229–232). The prompt deliberately inverts Sparta's shaming of survivors.
- **No legend in the parameters.** *Molon labe* is from Plutarch, about six centuries later, and "only 300" is false. Every rule in the prompt cites the chapter it rests on, and the table says how far each analogy goes.

`tools/muster.py` joins the two tools. Like v1, it validates receipts (shape, dependencies, blocked and released prerequisites, critic ≠ builder, verdict values). Like v2, it gates the pilot and orders the work. It hands out waves no wider than `--wave`, and finishes open cards before opening new ones.

## If you can run only one

Run [`LEONIDAS.md`](LEONIDAS.md), not any of the 300-order kits. All three generations, and Spartan 300 driven by `muster.py`, are built to open every card: 300 worker runs, each with its own context. That is what exhausts a usage budget.

`LEONIDAS.md` takes v3's content (the axle minute, the sled fight, the nested questions, the contract) and changes the shape of the army:

- **Front line.** One squad of three (observer, builder, critic and path guard) works the playable minute. The squad watches the game, not the videos.
- **Reserve.** The 100 cards are a roster. A card is opened only by a written call after a *breakthrough* (something failed that the squad cannot explain) or an *opening* (something worked and could carry a second consequence). A trigger map says which card to call first for each kind of event.
- **Second-order watching.** A Spartan predicts what a player would expect before playing anything. It then watches at most 60 seconds of one card and returns five lines plus the *watching move* that produced the answer. Every fourth call, the conductor keeps the watching moves that changed a decision and drops the rest.
- **Budget.** 3 live workers and 8 calls, so about 11 worker runs instead of 300.

## Recommendation for a full Up Back run (if usage allows)

1. Run **Spartan 300 filled with `examples/up-back.brief.json`**. That is v3's content in the general frame, with the path guard order "no scripted flip, per-shot break flag, cloned salvage, whole-model scaling or visible label".
2. Restore v1's mode line before dispatch: say whether the run is HANDOFF, FULL or AUDIT, and report actual workers.
3. Restore v2's B-side video for the three pilot cards (033, 065, 066). One video cannot separate hitch torque from a bump. Two can.
4. Validate every return with `muster.py check` before it counts. `muster.py next --wave N` gives the next wave.

## Limits of this comparison

- No video was watched for this repo. The samples on every card are still leads.
- The Thermopylae brief was assembled from search extracts of the Godley and Macaulay translations. Perseus and Livius could not be reached, and the items the brief marks *unverified here* still need a check against a full text.
- The audio is read by a synthetic voice. Listen to it for structure and pace, not as a performance.
