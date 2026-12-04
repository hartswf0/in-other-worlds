# Operator records (S274), editor's SCIONs, card 07, checkpoint r0

One record per SCION assigned to the montage editor. "Version" is the first 12 hex of the sha256 of the instruction text. The editor read each instruction's state unit, verification mechanism and proof clauses, **not every section in full**; that is the limit of what "read" means below. The cells' own SCIONs are recorded in each cell's `proof.md`.

| SCION | instruction version read | what was run | proof artifact | verdict |
|---|---|---|---|---|
| S183 Derivation Ledger | `183-w3c-prov.md` 1f30ee1b950a (in part) | Cells' ledgers merged into typed entities, activities and editor steps with hashes; per-frame hash table of the edit; claims (`state/miss.json`) kept apart from logs | `ledger.json`, `state/edl.json` | run. Limit: the cells' derivations are taken from their ledgers, not replayed. Not logged by any tool: the editor's choice of where each sound onset sits, and every look at a contact sheet. |
| S215 Chain of Reference | `215-circulating-reference.md` 0f0de18f1bb2 (in part) | The ring's chain written step by step with preserve / add / discard; two breaks found and named | `chain-of-reference.md` | run; the chain it documents is broken at steps 4 and 8 |
| S273 Constraint Proof Studio | `273-oulipo-screening-room.md` bdba4770260e (in part) | Strips cut for film and control; control variant built; protocol separating unprompted recognition from rule compliance written. **No reader verdict exists.** | `readers/`, `sources/edit/control.mp4`, `build/film.py --control` | **not run to completion**: candidate and control exist, the reader half was not run |
| S274 Instruction Foundry | `274-scion-operator-library.md` b6b1ea215b7e (in part) | This table | `operators.md` | run as a record only; no instruction was revised or promoted |
| S198 Discriminating Experiment Engine | `198-the-logic-of-scientific-discovery.md` db9985ab2a0b (in part) | Cell 2's three frozen predictions and outcomes re-hashed and filed with file times; one new prediction frozen for the whole film (control cut) before any reader | `state/predictions-filed.json`, `state/predictions-film.json` (+ `.sha256`), `state/outcome-film.json` | filed. Cell 2: inconclusive / H-hit, no miss. Film: NOT RUN, filed inconclusive |
| B54 Provenance Graph | swarms.json id 54, 36d56b4de421 (opening and task sections) | Audit: every film frame has a parent build frame (1392/1392); every layer file checked against its cell's ledger and build records | `state/audit.json` (`B54_layers`) | run. lift 150/150, see-through 7/7, press 46/46 layer files traceable by name or family; **put-back 16 and cover 214 layer files are not named in any ledger** (their ledgers describe them in prose by source frame range) |
| B29 GrabCut | swarms.json id 29, 00454770dd1f (opening) | Not run by the editor: the edit makes no matte. Audit of which cells used it | `state/audit.json` (`mattes`) | listed only. Used by lift (per frame) and see-through (operator); tried and rejected by press; not used by put-back or cover |
| B30 SAM 2 | swarms.json id 30, d7240f17f527 (opening) | Nothing | none | **not run: no SAM model is installed; not claimed anywhere** |
| B31 Alpha Matting | swarms.json id 31, f4d1c428cd9a (opening) | Not run by the editor. Cell put-back's halo test on three delivered frames is the only B31 result in the film | `cells/put-back/proof.json` | listed only |

## Checkpoint r1 (editor)

Same instruction versions as above; none was re-read in full for r1.

| SCION | what was run in r1 | proof artifact | verdict |
|---|---|---|---|
| S183 Derivation Ledger | Editor steps E6-E9 added (re-staging of cell 2, tilt and plan part of cell 5, assembly, audit) with parents and hashes; per-frame hash table rewritten | `ledger.json`, `state/edl.json`, `state/cell2-r1.json`, `state/plan-r1.json` | run. Limit: one known broken hash link (see-through's record of cover's pool layer) is recorded in `ledger.json` `r1_note` and not repaired |
| S215 Chain of Reference | r1 chain appended: the two r0 breaks (ring redrawn in cell 2; vector changed in cell 5) are closed; what the camera turn and the lid add is stated | `chain-of-reference.md` | run |
| S273 Constraint Proof Studio | r1 strips cut (`readers/r1-*.jpg`), control re-cut. Rule compliance measured in `state/audit-r1.json`. Unprompted recognition: **not tested by the editor**; the r0 review's two blind readers are the only reader records and they saw r0 | `readers/`, `sources/edit/control.mp4` | **not run to completion** |
| S274 Instruction Foundry | this table | `operators.md` | record only |
| S198 Discriminating Experiment Engine | Film-level outcome refiled with the r0 review's film-arm readers; control arm still has no reader. Cell 2: no new prediction was frozen for the r1 staging, so its visible-line numbers are a description, not a test | `state/outcome-film.json` | filed inconclusive |
| B54 Provenance Graph | 1355/1355 film frames have a parent build frame; every r1 layer the editor made has a script and parents (E6, E7) | `state/edl.json`, `ledger.json` | run. The r0 finding stands: put-back 16 and cover 214 layer files are described by range, not named, in their cells' ledgers |
| B29 GrabCut | not run by the editor | - | listed only (lift, see-through) |
| B30 SAM 2 | nothing | - | **not run: not installed, not claimed** |
| B31 Alpha Matting | The editor re-used cell put-back's difference mattes for cell 2 and changed one number: alpha is cut at 0.3, not 0.5, for every frame of both cups. No halo test was re-run on r1 frames | `build/cell2.py`, `state/cell2-r1.json` | used; not re-proved |
