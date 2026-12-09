// A07 test runner for the TEXAL restatement. Run: node tests/run_tests.mjs — writes ../../test_results.json
import fs from "node:fs"; import path from "node:path"; import os from "node:os"; import { fileURLToPath } from "node:url";
import { ENGINE_VERSION, TRUNC, TexalStop, validate, chooseIndex, seedFromKeyWait, aletorStandIn, executeOnce, printExecution, texal, spaceSize } from "../engine.js";
const item = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const env = { node: process.version, platform: `${os.platform()} ${os.arch()}`, date: new Date().toISOString(), engine_version: ENGINE_VERSION };
const results = []; const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
function test(test_id, engine, input, expected, fn, note) {
  let actual, status; try { actual = fn(); status = eq(actual, expected) ? "PASS" : "FAIL"; } catch (e) { actual = { error: String(e) }; status = "FAIL"; }
  results.push({ test_id, engine, input, expected, actual, status, note: note ?? null, execution_environment: env });
}
// Contemporary sample matrix (2026). Not Barbosa's text.
const M = [
  { fixed: "the water ", alternatives: ["remembers ", "forgets ", "carries "] },
  { fixed: "", alternatives: ["nothing", "the stone", "its bed", "a name"] },
];
const stop = (f) => { try { f(); return null; } catch (e) { return e instanceof TexalStop ? e.code : String(e); } };
const text = (r) => r.executions.map((x) => x.lines.join("/"));

test("T-BASE-1", "texal", { matrix: "2 sections, 3 and 4 alternatives", nexc: 60, keyWaitPasses: 988 },
  { executions: 60, everyLineStartsWithFixed: true, everyChoiceFromItsOwnSection: true, K: 1977 },
  () => { const r = texal(M, { nexc: 60, keyWaitPasses: 988 });
    return { executions: r.executions.length, everyLineStartsWithFixed: text(r).every((l) => l.startsWith("the water ")),
      everyChoiceFromItsOwnSection: r.executions.every((x) => x.trace.filter((t) => t.kind === "chosen").every((t) => M[t.section - 1].alternatives.includes(t.value))), K: r.K }; });

test("T-BASE-2", "texal", { nexc: 60, twice: true }, { identical: true },
  () => ({ identical: eq(text(texal(M, { nexc: 60, keyWaitPasses: 988 })), text(texal(M, { nexc: 60, keyWaitPasses: 988 }))) }),
  "The same seed gives the same run. The stand-in generator is not the historical ALETOR.");

test("T-BASE-3", "spaceSize", { matrix: "3 × 4" }, { space: "12", distinctIn60LessOrEqual12: true },
  () => { const r = texal(M, { nexc: 60, keyWaitPasses: 988 }); return { space: String(spaceSize(M)), distinctIn60LessOrEqual12: new Set(text(r)).size <= 12 }; });

results.push((() => { const r = texal(M, { nexc: 60, keyWaitPasses: 988 }); const t = text(r);
  return { test_id: "M-REPEAT-1", engine: "texal", input: { nexc: 60, keyWaitPasses: 988 }, expected: null,
    actual: { distinctTexts: new Set(t).size, space: 12, repeatedTexts: 60 - new Set(t).size }, status: "MEASURED",
    note: "TEXAL samples. Sixty executions over a space of 12 must repeat. A permutation program lists each arrangement once.", execution_environment: env }; })());

// Statement 30: bounds of ITO.
test("T-ITO-1", "chooseIndex", { r: [0, 0.5, 0.999999, 1], ntl: [2, 3, 24, 99] }, { min: 1, neverAboveNtl: true },
  () => { let min = 99, ok = true; for (const n of [2, 3, 24, 99]) for (const r of [0, 0.5, 0.999999, 1]) { const i = chooseIndex(r, n); min = Math.min(min, i); if (i > n) ok = false; } return { min, neverAboveNtl: ok }; },
  "With the factor .999999999, ALETOR = 1 still gives ITO = NTL.");

// Mutation (one rule change). Prediction written first: without the factor, ALETOR = 1 gives ITO = NTL + 1, one past the list.
test("T-MUT-1", "chooseIndex without the factor .999999999", { r: 1, ntl: 4, trunc: 1 }, { ito: 5, executeThrows: true },
  () => { let threw = false; try { executeOnce(M, () => 1, 1); } catch (e) { threw = e instanceof RangeError; } return { ito: chooseIndex(1, 4, 1), executeThrows: threw }; },
  "INFERRED purpose of the constant: to keep the index inside the list if ALETOR can return exactly 1. Whether ALETOR could return 1 is UNKNOWN.");

// Ablation: remove the random source. Prediction: every execution is the same text.
test("T-ABL-1", "texal with ALETOR fixed at 0", { nexc: 60 }, { distinctTexts: 1, text: "the water remembers nothing" },
  () => { const t = text(texal(M, { nexc: 60, aletor: () => 0 })); return { distinctTexts: new Set(t).size, text: t[0] }; });

// Validation: the five STOP codes.
const alt = (n, len = 1) => Array.from({ length: n }, () => "x".repeat(len));
test("T-STOP-1", "validate", "0 sections; 11 sections", [1, 1], () => [stop(() => validate([], 1)), stop(() => validate(Array.from({ length: 11 }, () => ({ fixed: "", alternatives: alt(2) })), 1))]);
test("T-STOP-2", "validate", "fixed string of 25 characters", 2, () => stop(() => validate([{ fixed: "x".repeat(25), alternatives: alt(2) }], 1)));
test("T-STOP-3", "validate", "1 alternative; 100 alternatives; 99 alternatives", [3, 3, null], () => [stop(() => validate([{ fixed: "", alternatives: alt(1) }], 1)), stop(() => validate([{ fixed: "", alternatives: alt(100) }], 1)), stop(() => validate([{ fixed: "", alternatives: alt(99) }], 1))]);
test("T-STOP-4", "validate", "alternative of 25 characters", 4, () => stop(() => validate([{ fixed: "", alternatives: ["x".repeat(25), "y"] }], 1)));
test("T-STOP-5", "validate", "0 executions; 61 executions; 60 executions", [5, 5, null], () => [stop(() => validate(M, 0)), stop(() => validate(M, 61)), stop(() => validate(M, 60))]);

// The printer: flush rule at more than 120 characters.
test("T-LINE-1", "printExecution", "6 strings of 24 characters (144 characters)", { lines: 2, first: 120, second: 24 },
  () => { const tr = Array.from({ length: 6 }, (_, i) => ({ value: String(i).repeat(24) })); const l = printExecution(tr); return { lines: l.length, first: l[0].length, second: l[1].length }; },
  "The sixth string would make 144. The program prints the first 120 and keeps the last string for the next line.");
test("T-LINE-2", "printExecution", "5 strings of 24 characters (exactly 120)", { lines: 1, first: 120 },
  () => { const l = printExecution(Array.from({ length: 5 }, () => ({ value: "a".repeat(24) }))); return { lines: l.length, first: l[0].length }; },
  "The test in the listing is NI .LE. 120, so exactly 120 does not flush.");

test("T-SEED-1", "seedFromKeyWait", [0, 1, 988], [1, 3, 1977], () => [0, 1, 988].map(seedFromKeyWait), "K = IABS(2*K + 1): always odd.");

// Observer change without engine change: the trace and the printed lines come from the same choices.
test("T-OBS-1", "executeOnce / printExecution", { keyWaitPasses: 988 }, { sameChoices: true },
  () => { const a = executeOnce(M, aletorStandIn(1977)), b = executeOnce(M, aletorStandIn(1977)); return { sameChoices: eq(a, b) && printExecution(a).join("") === a.map((t) => t.value).join("") }; });

fs.writeFileSync(path.join(item, "test_results.json"), JSON.stringify(results, null, 2) + "\n");
fs.writeFileSync(path.join(item, "experimental_log.jsonl"), results.map((r) => JSON.stringify({ at: env.date, test_id: r.test_id, status: r.status, actual: r.actual })).join("\n") + "\n");
const fails = results.filter((r) => r.status === "FAIL");
for (const r of results) console.log(r.status.padEnd(9), r.test_id.padEnd(11), JSON.stringify(r.actual));
console.log(`\n${results.length} records, ${fails.length} failed`); process.exit(fails.length ? 1 : 0);
