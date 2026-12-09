// A07 test runner for the PERMUTA three-group study. Run: node tests/run_tests.mjs
// Writes ../../test_results.json and appends to ../../experimental_log.jsonl.
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { fileURLToPath } from "node:url";
import {
  ENGINE_VERSION, CANDIDATE_SWAPS, permutaDirect, permutaRegister, analyze, allPermutations,
  mulberry32, slotSubstitute,
} from "../engine.js";

const here = path.dirname(fileURLToPath(import.meta.url));
const item = path.resolve(here, "../..");
const env = { node: process.version, platform: `${os.platform()} ${os.arch()}`, date: new Date().toISOString(), engine_version: ENGINE_VERSION };
const results = [];
const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
function test(test_id, engine, input, expected, fn, note) {
  let actual, status;
  try { actual = fn(); status = eq(actual, expected) ? "PASS" : "FAIL"; }
  catch (e) { actual = { error: String(e) }; status = "FAIL"; }
  results.push({ test_id, engine, input, expected, actual, status, note: note ?? null, execution_environment: env });
}

const W = ["water", "remembers", "nothing"]; // contemporary sample text (2026), not Barbosa's
const texts = (rows) => rows.map((r) => r.order.join(" "));

// ---- Baseline
test("T-BASE-1", "A:direct", { groups: W, swaps: CANDIDATE_SWAPS },
  { positional: 6, uniqueTexts: 6, coversAllOrders: true },
  () => { const r = permutaDirect(W); const a = analyze(r, W);
    const all = new Set(allPermutations(W).map((p) => p.join(" ")));
    return { positional: a.positional, uniqueTexts: a.uniqueTexts, coversAllOrders: a.texts.every((t) => all.has(t)) && new Set(a.texts).size === all.size }; });

test("T-BASE-2", "A:direct", { groups: W, swaps: CANDIDATE_SWAPS },
  ["water remembers nothing", "water nothing remembers", "nothing water remembers", "nothing remembers water", "remembers nothing water", "remembers water nothing"],
  () => texts(permutaDirect(W)),
  "Order produced by the candidate swap sequence. It is NOT checked against the 1977 scan.");

// ---- Second independent engine
test("T-XENG-1", "B:register-machine vs A:direct", { groups: W, swaps: CANDIDATE_SWAPS },
  { sameSequence: true },
  () => ({ sameSequence: eq(texts(permutaRegister(W).rows), texts(permutaDirect(W))) }),
  "Same output sequence under the declared encoding. This shows agreement on this input, not equivalence of the engines.");

test("T-XENG-2", "B:register-machine vs A:direct", { cases: "all 3^5 = 243 swap sequences over {0,1,2}, groups a|b|c" },
  { cases: 243, disagreements: 0 },
  () => { let n = 0, bad = 0; const G = ["a", "b", "c"];
    for (let k = 0; k < 243; k++) { const s = []; let x = k; for (let i = 0; i < 5; i++) { s.push(x % 3); x = Math.floor(x / 3); }
      n++; if (!eq(texts(permutaRegister(G, { swaps: s }).rows), texts(permutaDirect(G, { swaps: s })))) bad++; }
    return { cases: n, disagreements: bad }; });

// Repair after the independent review: both engines must refuse a swap position outside 0..2.
test("T-NEG-1", "A:direct and B:register-machine", { groups: W, swaps: [3, 0, 2, 0, 2] }, { directThrows: true, registerThrows: true },
  () => { const thr = (f) => { try { f(); return false; } catch (e) { return e instanceof RangeError; } };
    return { directThrows: thr(() => permutaDirect(W, { swaps: [3, 0, 2, 0, 2] })), registerThrows: thr(() => permutaRegister(W, { swaps: [3, 0, 2, 0, 2] })) }; },
  "Before the repair the direct engine grew the array and the register machine treated 3 as 2.");

// Measured, not predicted: resource overhead of engine B (RULIAL dimension).
const rm = permutaRegister(W);
results.push({ test_id: "M-RULIAL-1", engine: "B:register-machine", input: { groups: W, swaps: CANDIDATE_SWAPS },
  expected: null, actual: { machineSteps: rm.machineSteps, programLength: rm.programLength, directExchanges: CANDIDATE_SWAPS.length },
  status: "MEASURED", note: "Register-machine instruction steps for one run, against 5 exchanges in engine A.", execution_environment: env });

// ---- Filter (contemporary experiment)
test("T-FILTER-1", "A:direct + filter group1First", { groups: W, filter: "group1First" },
  { accepted: 2, acceptedTexts: ["water remembers nothing", "water nothing remembers"] },
  () => { const r = permutaDirect(W); const a = analyze(r, W, "group1First");
    return { accepted: a.accepted, acceptedTexts: a.texts.filter((_, i) => a.acceptedFlags[i]) }; });

test("T-FILTER-2", "B:register-machine + filter group1First", { groups: W, filter: "group1First" },
  { accepted: 2 },
  () => ({ accepted: analyze(permutaRegister(W).rows, W, "group1First").accepted }));

// ---- Duplicate groups: positional permutations against unique texts
test("T-DUP-1", "A:direct", { groups: ["water", "water", "nothing"] }, { positional: 6, uniqueTexts: 3 },
  () => { const G = ["water", "water", "nothing"]; const a = analyze(permutaDirect(G), G); return { positional: a.positional, uniqueTexts: a.uniqueTexts }; });
test("T-DUP-2", "A:direct", { groups: ["water", "water", "water"] }, { positional: 6, uniqueTexts: 1 },
  () => { const G = ["water", "water", "water"]; const a = analyze(permutaDirect(G), G); return { positional: a.positional, uniqueTexts: a.uniqueTexts }; });
test("T-DUP-3", "A:direct + filter group1First", { groups: ["water", "water", "nothing"], filter: "group1First" },
  { accepted: 4, uniqueAccepted: 2 },
  () => { const G = ["water", "water", "nothing"]; const a = analyze(permutaDirect(G), G, "group1First"); return { accepted: a.accepted, uniqueAccepted: a.uniqueAccepted }; },
  "The filter compares text, so a duplicate of group 1 also passes. Positional identity is lost at the filter.");

// ---- Mutation: one rule change. Prediction written before the run.
// Prediction: with swaps [2,2,2,2,2] the same exchange repeats, so the state alternates between 2 arrangements.
test("T-MUT-1", "A:direct", { groups: W, swaps: [2, 2, 2, 2, 2] }, { positional: 6, uniqueTexts: 2 },
  () => { const a = analyze(permutaDirect(W, { swaps: [2, 2, 2, 2, 2] }), W); return { positional: a.positional, uniqueTexts: a.uniqueTexts }; });
// Prediction: with swaps [0,2,0,2,0] the walk still visits all 6 orders, but in a different sequence.
test("T-MUT-2", "A:direct", { groups: W, swaps: [0, 2, 0, 2, 0] }, { uniqueTexts: 6, sameSequenceAsCandidate: false },
  () => { const r = permutaDirect(W, { swaps: [0, 2, 0, 2, 0] }); return { uniqueTexts: analyze(r, W).uniqueTexts, sameSequenceAsCandidate: eq(texts(r), texts(permutaDirect(W))) }; });

// ---- Ablation: disable the exchange. Prediction: 6 rows, 1 unique text, on both engines.
test("T-ABL-1", "A:direct", { groups: W, swapEnabled: false }, { positional: 6, uniqueTexts: 1 },
  () => { const a = analyze(permutaDirect(W, { swapEnabled: false }), W); return { positional: a.positional, uniqueTexts: a.uniqueTexts }; });
test("T-ABL-2", "B:register-machine", { groups: W, swapEnabled: false }, { positional: 6, uniqueTexts: 1 },
  () => { const a = analyze(permutaRegister(W, { swapEnabled: false }).rows, W); return { positional: a.positional, uniqueTexts: a.uniqueTexts }; });

// ---- Observer change without engine change
test("T-OBS-1", "A:direct", { groups: W, views: ["text lines", "index tuples"] }, { engineRowsIdentical: true },
  () => { const r1 = permutaDirect(W); const asText = texts(r1); const r2 = permutaDirect(W);
    const asIdx = r2.map((r) => r.order.map((g) => W.indexOf(g) + 1).join(""));
    return { engineRowsIdentical: eq(r1, r2) && asText.length === asIdx.length }; },
  "Two views read the same rows. The view changes what a reader sees, not what the engine does.");

// ---- Structure check: the candidate walk alternates two exchanges, and every step changes exactly two positions.
test("T-STRUCT-1", "A:direct", { groups: W, swaps: CANDIDATE_SWAPS }, { everyStepMovesTwo: true, closesAfterOneMore: true },
  () => { const r = permutaDirect(W, { swaps: [...CANDIDATE_SWAPS, 0] });
    const moved = (x, y) => x.order.filter((g, i) => g !== y.order[i]).length;
    return { everyStepMovesTwo: r.slice(1).every((row, i) => moved(row, r[i]) === 2), closesAfterOneMore: eq(r[6].order, r[0].order) }; },
  "A sixth exchange returns to the start. The six orders form one closed cycle under the two alternating exchanges.");

// ---- Slot substitution (the mechanism observed in the 2014 reconstruction), on contemporary sample data.
test("T-SLOT-1", "C:slot-substitution (seeded)", { verse: "water remembers nothing", orders: [1, 2, 3], taxons: ["L1", "L1", "L1"], categories: { L1: W }, seed: 1977, draws: 600 },
  { allWordsFromCategory: true, repeatsWithinALineOccur: true, deterministic: true },
  () => { const run = () => { const rng = mulberry32(1977); const out = []; for (let i = 0; i < 600; i++) out.push(slotSubstitute("water remembers nothing", [1, 2, 3], ["L1", "L1", "L1"], { L1: W }, rng).join(" ")); return out; };
    const a = run(), b = run();
    return { allWordsFromCategory: a.every((l) => l.split(" ").every((w) => W.includes(w))),
      repeatsWithinALineOccur: a.some((l) => new Set(l.split(" ")).size < 3), deterministic: eq(a, b) }; },
  "Sampling with replacement can repeat a group inside one line. A permutation never does. The two mechanisms differ.");

results.push((() => { const rng = mulberry32(1977); const seen = new Set(); for (let i = 0; i < 600; i++) seen.add(slotSubstitute("water remembers nothing", [1, 2, 3], ["L1", "L1", "L1"], { L1: W }, rng).join(" "));
  return { test_id: "M-SLOT-2", engine: "C:slot-substitution (seeded)", input: { seed: 1977, draws: 600 }, expected: null,
    actual: { distinctLines: seen.size, possibleLines: 27, permutationLines: 6 }, status: "MEASURED",
    note: "3 slots × 3 phrases give 27 possible lines. Permutation gives 6.", execution_environment: env }; })());

// ---- Optional: structure of one acquired ELC3 matrix, if the local original is present. No text is copied into results.
const porto = path.resolve(item, "../POEX-BARBOSA-CYBERLIT/originals/porto_en.xml");
if (fs.existsSync(porto)) {
  const xml = fs.readFileSync(porto, "utf8");
  const m = xml.match(/<texto verso='([^']*)' ordem='([^']*)' taxon='([^']*)'/);
  const phrases = [...xml.matchAll(/<frase>([^<]*)<\/frase>/g)].map((x) => x[1]);
  results.push({ test_id: "M-ELC3-1", engine: "inspection of local original porto_en.xml", input: { file: "ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/originals/porto_en.xml" }, expected: null,
    actual: { slots: m[2].split(",").length, categories: [...new Set(m[3].split(","))], phrasesInCategory: phrases.length, distinctPhrases: new Set(phrases).size,
      possibleLinesUnderSlotSubstitution: Math.pow(phrases.length, m[2].split(",").length) },
    status: "MEASURED", note: "Counts only. The matrix text stays in originals/ (CC BY-NC-ND 4.0).", execution_environment: env });
} else {
  results.push({ test_id: "M-ELC3-1", engine: "inspection of local original porto_en.xml", input: null, expected: null, actual: null, status: "NOT_TESTED",
    note: "Local original absent. Run tools/reacquire.sh first.", execution_environment: env });
}

fs.writeFileSync(path.join(item, "test_results.json"), JSON.stringify(results, null, 2) + "\n");
fs.appendFileSync(path.join(item, "experimental_log.jsonl"),
  results.map((r) => JSON.stringify({ at: env.date, test_id: r.test_id, status: r.status, actual: r.actual })).join("\n") + "\n");
const fails = results.filter((r) => r.status === "FAIL");
for (const r of results) console.log(r.status.padEnd(10), r.test_id.padEnd(12), JSON.stringify(r.actual));
console.log(`\n${results.length} records, ${fails.length} failed`);
process.exit(fails.length ? 1 : 0);
