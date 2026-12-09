// PERMUTA three-group study — engines.
// STATUS: candidate reconstruction. The 1977 printed listing was NOT inspected in this run
// (po-ex.net refused the request). The swap order below comes from the project brief, not from the scan.
// Engine A and Engine B are independent implementations. They share no code path for the permutation.

export const ENGINE_VERSION = "permuta-study/1.0.0";

// Candidate P3 swap order (source: ARCHIVE-SWARM.poml test fixture; epistemic type: INFERRED until the scan confirms it).
export const CANDIDATE_SWAPS = [2, 0, 2, 0, 2];

// Both engines accept only positions 0, 1, 2 in a swap list. (Defect found by the independent reviewer:
// without this check the two engines diverged for other values.)
export function checkSwaps(swaps) {
  for (const j of swaps) if (![0, 1, 2].includes(j)) throw new RangeError(`swap position must be 0, 1 or 2; got ${j}`);
  return swaps;
}

// ---------------------------------------------------------------- Engine A: direct array exchange
// Positions count from 0. "Group 1" in the filter name means the group that starts at position 0.
// Works on the strings themselves. Position 1 is the pivot. Each step exchanges position 1 with position j.
export function permutaDirect(groups, opts = {}) {
  const swaps = checkSwaps(opts.swaps ?? CANDIDATE_SWAPS);
  const swapEnabled = opts.swapEnabled ?? true; // ablation switch
  const a = [...groups];
  const rows = [{ step: 0, swap: null, order: [...a] }];
  swaps.forEach((j, i) => {
    if (swapEnabled) [a[1], a[j]] = [a[j], a[1]];
    rows.push({ step: i + 1, swap: j, order: [...a] });
  });
  return rows;
}

// ---------------------------------------------------------------- Engine B: register machine
// Primitive: integer register. Operations: SET, MOV, DEC, JZ, JMP, OUT, HALT.
// Encoding: the group at start position p (0,1,2) becomes the integer p+1 in register R0,R1,R2.
// Decoding: each OUT emits (R0,R1,R2); the decoder maps integer k back to groups[k-1].
// The machine never sees a string.
export function compileRegisterProgram(swaps = CANDIDATE_SWAPS, swapEnabled = true) {
  checkSwaps(swaps);
  const p = [
    ["SET", "R0", 1], ["SET", "R1", 2], ["SET", "R2", 3],
    ["OUT"],
  ];
  swaps.forEach((j, i) => {
    const L = (s) => `s${i}_${s}`;
    p.push(["SET", "J", j]);
    if (!swapEnabled) { p.push(["JMP", L("out")]); }
    p.push(["JZ", "J", L("with0")]);   // j = 0 → exchange R1 and R0
    p.push(["DEC", "J"]);
    p.push(["JZ", "J", L("out")]);     // j = 1 → exchange R1 with itself: no change
    p.push(["MOV", "T", "R1"], ["MOV", "R1", "R2"], ["MOV", "R2", "T"]); // j = 2
    p.push(["JMP", L("out")]);
    p.push(["LABEL", L("with0")]);
    p.push(["MOV", "T", "R1"], ["MOV", "R1", "R0"], ["MOV", "R0", "T"]);
    p.push(["LABEL", L("out")]);
    p.push(["OUT"]);
  });
  p.push(["HALT"]);
  return p;
}

export class RegisterMachine {
  constructor(program) {
    this.program = program;
    this.labels = {};
    program.forEach((ins, i) => { if (ins[0] === "LABEL") this.labels[ins[1]] = i; });
    this.reset();
  }
  reset() {
    this.reg = { R0: 0, R1: 0, R2: 0, T: 0, J: 0 };
    this.pc = 0; this.steps = 0; this.halted = false; this.out = [];
  }
  // Executes one instruction. Returns the instruction, or null after HALT.
  step() {
    if (this.halted) return null;
    const ins = this.program[this.pc];
    const [op, a, b] = ins;
    let next = this.pc + 1;
    switch (op) {
      case "SET": this.reg[a] = b; break;
      case "MOV": this.reg[a] = this.reg[b]; break;
      case "DEC": if (this.reg[a] > 0) this.reg[a] -= 1; break;
      case "JZ": if (this.reg[a] === 0) next = this.labels[b]; break;
      case "JMP": next = this.labels[a]; break;
      case "OUT": this.out.push([this.reg.R0, this.reg.R1, this.reg.R2]); break;
      case "LABEL": break;
      case "HALT": this.halted = true; next = this.pc; break;
      default: throw new Error("unknown instruction " + op);
    }
    if (op !== "LABEL") this.steps += 1; // labels cost no step
    this.pc = next;
    return ins;
  }
  run(limit = 10000) {
    while (!this.halted && this.steps < limit) this.step();
    if (!this.halted) throw new Error("step limit reached");
    return this.out;
  }
}

export function permutaRegister(groups, opts = {}) {
  const program = compileRegisterProgram(opts.swaps ?? CANDIDATE_SWAPS, opts.swapEnabled ?? true);
  const m = new RegisterMachine(program);
  const tuples = m.run();
  const swaps = opts.swaps ?? CANDIDATE_SWAPS;
  const rows = tuples.map((t, i) => ({
    step: i, swap: i === 0 ? null : swaps[i - 1], order: t.map((k) => groups[k - 1]), indices: t,
  }));
  return { rows, machineSteps: m.steps, programLength: program.filter((x) => x[0] !== "LABEL").length };
}

// ---------------------------------------------------------------- Acceptance filters
// "acceptAll" follows the brief's report that the published acceptance function accepts every permutation.
// That report is NOT verified against the scan. "group1First" is a contemporary experiment (2026).
export const FILTERS = {
  acceptAll: { label: "Accept every arrangement (reported behaviour; not verified against the scan)", contemporary: false,
    test: () => true },
  group1First: { label: "Require group 1 first (contemporary experiment, 2026)", contemporary: true,
    test: (row, groups) => row.order[0] === groups[0] },
};

// ---------------------------------------------------------------- Analysis
export function analyze(rows, groups, filterId = "acceptAll") {
  const f = FILTERS[filterId];
  const texts = rows.map((r) => r.order.join(" "));
  const accepted = rows.filter((r) => f.test(r, groups));
  return {
    positional: rows.length,
    uniqueTexts: new Set(texts).size,
    accepted: accepted.length,
    uniqueAccepted: new Set(accepted.map((r) => r.order.join(" "))).size,
    texts,
    acceptedFlags: rows.map((r) => f.test(r, groups)),
  };
}

// All 3! orders, by exhaustive recursion. Used only as a test oracle; neither engine calls it.
export function allPermutations(xs) {
  if (xs.length <= 1) return [xs];
  return xs.flatMap((x, i) => allPermutations([...xs.slice(0, i), ...xs.slice(i + 1)]).map((r) => [x, ...r]));
}

// ---------------------------------------------------------------- Second documented mechanism: slot substitution
// OBSERVED in the 2014 web reconstruction (Poemario.js, lines 384–391): for each verse, each listed word slot
// receives a uniformly random phrase from its category list. Sampling is independent and with replacement.
// This function restates that rule with a seeded generator so that a run is repeatable.
export function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export function slotSubstitute(verse, orders, taxons, categories, rng) {
  const words = verse.trim().split(" ");
  orders.forEach((ord, j) => {
    const list = categories[taxons[j]];
    words[ord - 1] = list[Math.floor(rng() * list.length)];
  });
  return words;
}
