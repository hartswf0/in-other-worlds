// Tests for the shot operator. Run: node tests/run_tests.mjs — writes ../test_results.json
import fs from "node:fs"; import path from "node:path"; import os from "node:os"; import { fileURLToPath } from "node:url";
import { OPERATOR_VERSION, classes, texalCut, permutaCut, analyze, toEDL, pairingCut, palindromeCut, slotTable, slotsCut } from "../operator.js";
const dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const shots = JSON.parse(fs.readFileSync(path.join(dir, "shots.json"))).shots;
const env = { node: process.version, platform: `${os.platform()} ${os.arch()}`, date: new Date().toISOString(), operator_version: OPERATOR_VERSION, shots: shots.length };
const results = []; const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
function test(test_id, engine, input, expected, fn, note) { let actual, status; try { actual = fn(); status = eq(actual, expected) ? "PASS" : "FAIL"; } catch (e) { actual = { error: String(e) }; status = "FAIL"; }
  results.push({ test_id, engine, input, expected, actual, status, note: note ?? null, execution_environment: env }); }
const sub = classes(shots, "subject"); const sizes = Object.fromEntries([...sub].map(([k, v]) => [k, v.length]));
results.push({ test_id: "M-CLASS-1", engine: "classes(subject)", input: "101 shots", expected: null, actual: sizes, status: "MEASURED", note: "Class sizes from the CLIP top subject. A pointer, not a reading.", execution_environment: env });
const SEC = [{ by: "subject", label: "crowd" }, { by: "subject", label: "machine" }, { by: "subject", label: "vehicle" }];
const ids = (r) => r.cuts.map((c) => c.events.map((e) => e.shot));

test("T-CUT-1", "texalCut", { sections: SEC, nexc: 12, keyWaitPasses: 988 }, { cuts: 12, eventsPerCut: 3, everyShotFromItsClass: true },
  () => { const r = texalCut(shots, SEC, { nexc: 12, keyWaitPasses: 988 });
    return { cuts: r.cuts.length, eventsPerCut: r.cuts[0].events.length, everyShotFromItsClass: r.cuts.every((c) => c.events.every((e) => sub.get(SEC[e.section - 1].label).includes(e.shot))) }; });
test("T-CUT-2", "texalCut", { twice: true }, { identical: true, differentSeedDiffers: true },
  () => ({ identical: eq(ids(texalCut(shots, SEC, { nexc: 12, keyWaitPasses: 988 })), ids(texalCut(shots, SEC, { nexc: 12, keyWaitPasses: 988 }))),
    differentSeedDiffers: !eq(ids(texalCut(shots, SEC, { nexc: 12, keyWaitPasses: 988 })), ids(texalCut(shots, SEC, { nexc: 12, keyWaitPasses: 3 }))) }));
// Prediction: a class with one shot breaks the 1976 rule "2..99 alternatives" → STOP 3.
test("T-STOP-3", "buildMatrix", { section: "subject=person (1 shot)" }, { stop: 3 },
  () => { try { texalCut(shots, [{ by: "subject", label: "person" }]); return { stop: null }; } catch (e) { return { stop: e.code }; } },
  `Class 'person' holds ${sizes.person} shot(s). The 1976 limit refuses it.`);
test("T-STOP-1", "buildMatrix", { sections: 11 }, { stop: 1 }, () => { try { texalCut(shots, Array(11).fill(SEC[0])); return { stop: null }; } catch (e) { return { stop: e.code }; } });
// Same class in two sections: sampling can repeat a shot inside one cut. Prediction: over 60 executions at least one cut repeats a shot.
test("T-REPEAT-1", "texalCut", { sections: "crowd, crowd", nexc: 60 }, { someCutRepeatsAShot: true },
  () => ({ someCutRepeatsAShot: analyze(texalCut(shots, [SEC[0], SEC[0]], { nexc: 60, keyWaitPasses: 988 })).cutsWithARepeatedShot > 0 }),
  "This is the capacity that separates TEXAL from a permutation.");
// PERMUTA: six cuts, the same three shots in every cut, no shot twice in a cut.
test("T-PERM-1", "permutaCut", { sections: SEC, keyWaitPasses: 988 }, { cuts: 6, distinctCuts: 6, distinctShots: 3, cutsWithARepeatedShot: 0 },
  () => { const a = analyze(permutaCut(shots, SEC, { keyWaitPasses: 988 })); return { cuts: a.cuts, distinctCuts: a.distinctCuts, distinctShots: a.distinctShots, cutsWithARepeatedShot: a.cutsWithARepeatedShot }; },
  "The swap order is the candidate from the brief, not a verified 1977 order.");
// EDL shape.
test("T-EDL-1", "toEDL", { operator: "TEXAL", nexc: 4 }, { format: "cineosis-edl/1", events: 12, contiguous: true, srcInsideShot: true, durationMatches: true },
  () => { const e = toEDL(texalCut(shots, SEC, { nexc: 4, keyWaitPasses: 988 }), shots); const by = Object.fromEntries(shots.map((s) => [s.id, s]));
    return { format: e.format, events: e.events.length, contiguous: e.events.every((x, i) => i === 0 ? x.rec[0] === 0 : x.rec[0] === e.events[i - 1].rec[1]),
      srcInsideShot: e.events.every((x) => x.src[0] >= by[x.clip.id].start - 1e-9 && x.src[1] <= by[x.clip.id].end + 1e-6), durationMatches: e.clock.duration === e.events.at(-1).rec[1] }; });
// Ablation: classes by source film instead of CLIP. Prediction: the operator still runs; the cut then never leaves the three chosen films.
test("T-ABL-1", "texalCut with classes by film (CLIP removed)", { nexc: 6 }, { runs: true, onlyChosenFilms: true },
  () => { const S = [{ by: "film", label: "NISV-1927-ONKANTELBARE-REDDINGSBOOT" }, { by: "film", label: "NISV-1942-FIETSEN-BENEN-ARMEN" }, { by: "film", label: "NISV-1954-TRAPPEN-VRIJWIELEN" }];
    const r = texalCut(shots, S, { nexc: 6, keyWaitPasses: 988 }); const by = Object.fromEntries(shots.map((s) => [s.id, s]));
    return { runs: r.cuts.length === 6, onlyChosenFilms: r.cuts.every((c) => c.events.every((e, i) => by[e.shot].source_item === S[i].label)) }; },
  "The operator does not need CLIP. CLIP only supplies one way to form classes.");
// ---- SCION enactments. Each test checks an invariant that the SCION instruction states itself.
const cj = JSON.parse(fs.readFileSync(path.join(dir, "clip.json"))); const vec = Object.fromEntries(cj.ids.map((id, i) => [id, cj.vectors[i]]));
const byS = Object.fromEntries(shots.map((s) => [s.id, s]));
test("T-SCION-PAIR-1", "pairingCut (ALL:056)", { pairs: 3, keyWaitPasses: 988 }, { pairs: 3, everyPairCrossesFilms: true, noShotTwice: true, oneDeclaredMismatch: true, mismatchIsLeastSimilar: true },
  () => { const r = pairingCut(shots, vec, { pairs: 3, keyWaitPasses: 988 }); const ev = r.cuts[0].events.map((e) => e.shot);
    return { pairs: r.pairs.length, everyPairCrossesFilms: r.pairs.every((p) => byS[p.a].source_item !== byS[p.b].source_item), noShotTwice: new Set(ev).size === ev.length,
      oneDeclaredMismatch: r.pairs.filter((p) => p.mismatch).length === 1, mismatchIsLeastSimilar: r.pairs.at(-1).sim < Math.min(...r.pairs.slice(0, -1).map((p) => p.sim)) }; },
  "Invariant from the instruction: every panel has a different source identity; one pair keeps a conspicuous mismatch. 'Agreement' is CLIP similarity here, which is this lab's reduction.");
test("T-SCION-PAL-1", "palindromeCut (OUL:cercle-vicieux)", { unique: 9, keyWaitPasses: 988 }, { occurrences: 17, unique: 9, mirrored: true, hingeOnce: true },
  () => { const r = palindromeCut(shots, { unique: 9, keyWaitPasses: 988 }); const o = r.cuts[0].events.map((e) => e.shot);
    return { occurrences: o.length, unique: new Set(o).size, mirrored: o.every((id, i) => id === o[o.length - 1 - i]), hingeOnce: o.filter((id) => id === o[r.hinge]).length === 1 }; },
  "The proof scene of the instruction asks for nine unique panels and 17 occurrences.");
test("T-SCION-PAL-2", "palindrome fixture", { changed: "B → B′ in the mirrored half" }, { passesBefore: true, passesAfter: false },
  () => { const o = palindromeCut(shots, { unique: 4, keyWaitPasses: 988 }).cuts[0].events.map((e) => e.shot); const ok = (x) => x.every((id, i) => id === x[x.length - 1 - i]);
    const bad = o.slice(); bad[5] = shots.find((s) => !o.includes(s.id)).id; return { passesBefore: ok(o), passesAfter: ok(bad) }; }, "Fixture from section 7 of the instruction: [A,B,C,X,C,B′,A] fails.");
test("T-SCION-SLOT-1", "slotTable (IOW:S064)", { slots: 7 }, { films: 9, cardinality: "4782969", slotOrderKept: true },
  () => { const t = slotTable(shots, 7); return { films: t.films.length, cardinality: String(t.cardinality), slotOrderKept: t.films.every((f) => f.line.every((id, i) => i === 0 || byS[id].start >= byS[f.line[i - 1]].start)) }; },
  "Nine films have 7 or more shots. 9^7 = 4,782,969 cuts. The 1940 film has 4 shots and stays out.");
{ const r = slotsCut(shots, { slots: 7, nexc: 60, keyWaitPasses: 988 }); const filmsPerCut = r.cuts.map((c) => new Set(c.events.map((e) => byS[e.shot].source_item)).size);
  results.push({ test_id: "M-SCION-SLOT-2", engine: "slotsCut (IOW:S064)", input: { slots: 7, nexc: 60 }, expected: null, actual: { cardinality: r.cardinality, distinctCutsIn60: new Set(r.cuts.map((c) => c.events.map((e) => e.shot).join(">"))).size,
    meanFilmsPerCut: +(filmsPerCut.reduce((a, b) => a + b, 0) / 60).toFixed(2), shotsEverUsed: new Set(r.cuts.flatMap((c) => c.events.map((e) => e.shot))).size, shotsInTable: 63 }, status: "MEASURED",
    note: "The instruction asks to distinguish numerical cardinality from experienced diversity. The space is 4.78 million cuts; all of them are made from 63 shots.", execution_environment: env }); }
test("T-SCION-EDL-1", "toEDL over SCION cuts", {}, { allValid: true },
  () => ({ allValid: [pairingCut(shots, vec, { keyWaitPasses: 5 }), palindromeCut(shots, { keyWaitPasses: 5 }), slotsCut(shots, { nexc: 2, keyWaitPasses: 5 })].every((r) => { const e = toEDL(r, shots); return e.format === "cineosis-edl/1" && e.events.length > 0 && e.operator.scion?.id; }) }));
fs.writeFileSync(path.join(dir, "test_results.json"), JSON.stringify(results, null, 2) + "\n");
const fails = results.filter((r) => r.status === "FAIL");
for (const r of results) console.log(r.status.padEnd(9), r.test_id.padEnd(11), JSON.stringify(r.actual).slice(0, 230));
console.log(`\n${results.length} records, ${fails.length} failed`); process.exit(fails.length ? 1 : 0);
