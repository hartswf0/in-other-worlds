// TEXAL — a restatement in JavaScript of the FORTRAN listing "O PROGRAMA «TEXAL»"
// (job card "& JOB; TEXAL; 12/05/76;"), printed pages 163–164 of Literatura Cibernética 1 (1977).
// The listing was read from the scan the user supplied. Page and statement pointers are in ../evidence.jsonl.
//
// What the listing fixes (OBSERVED):
//   - a text has NT sections (1..10). Each section NO has a fixed string IT(NO) of 0..24 characters
//     and a list IL(NO, 1..NTL) of 2..99 alternative strings of 0..24 characters;
//   - one execution walks the sections in order: it writes the fixed string, then ONE alternative,
//     chosen by  ITO = ALETOR(K) * NTL(NO) * .999999999 ;  ITO = ITO + 1   (integer truncation);
//   - output goes through a 144-cell buffer LINHA and is flushed when it holds more than 120 characters;
//   - NEXC executions (1..60) run one after another;
//   - the seed K counts loop passes until the operator sets console key 2, then K = IABS(2*K + 1).
// What the listing does NOT fix (UNKNOWN): the body of ALETOR and of NCHAVE. They are external.
//   Here a seeded generator stands in for ALETOR. It is SYNTHESIZED, not historical.

export const ENGINE_VERSION = "texal-study/1.0.0";
export const LIMITS = { NT: [1, 10], NCT: [0, 24], NTL: [2, 99], NCL: [0, 24], NEXC: [1, 60], LINE: 120 };
export const TRUNC = 0.999999999; // the constant in statement 30

export class TexalStop extends Error {
  constructor(code, why) { super(`STOP ${code}: ${why}`); this.code = code; }
}

// matrix = [{ fixed: "…", alternatives: ["…", "…"] }, …]   (strings; cells = characters)
// The same checks as the listing, with the same STOP codes.
export function validate(matrix, nexc, cellLength = (s) => s.length) {
  const L = LIMITS;
  if (matrix.length > L.NT[1] || matrix.length < L.NT[0]) throw new TexalStop(1, "number of sections must be 1..10");
  for (const s of matrix) if (cellLength(s.fixed) > L.NCT[1]) throw new TexalStop(2, "fixed string longer than 24 characters");
  for (const s of matrix) {
    if (s.alternatives.length >= 100 || s.alternatives.length < L.NTL[0]) throw new TexalStop(3, "alternatives per section must be 2..99");
    for (const a of s.alternatives) if (cellLength(a) > L.NCL[1]) throw new TexalStop(4, "alternative longer than 24 characters");
  }
  if (nexc <= 0 || nexc > L.NEXC[1]) throw new TexalStop(5, "number of executions must be 1..60");
}

// Statement 30. `r` is the value of ALETOR, expected in [0, 1]. `trunc` is a parameter so that a test can remove it.
export function chooseIndex(r, ntl, trunc = TRUNC) {
  return Math.trunc(r * ntl * trunc) + 1; // 1-based, as in the listing
}

// The seed rule of statements 53–52. `passes` stands for the count the machine reached when the operator set the key.
export function seedFromKeyWait(passes) { return Math.abs(2 * passes + 1); }

// Stand-in for ALETOR (SYNTHESIZED). mulberry32, seeded with K.
export function aletorStandIn(K) {
  let a = K >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0; let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// One execution as a trace of choices. This is the mechanism without the printer.
// It works for any kind of item, so the same function can order film shots (see ../../../cineosis/operator.js).
export function executeOnce(matrix, aletor, trunc = TRUNC) {
  const trace = [];
  matrix.forEach((s, no) => {
    trace.push({ section: no + 1, kind: "fixed", value: s.fixed });
    const r = aletor(), ito = chooseIndex(r, s.alternatives.length, trunc);
    if (ito > s.alternatives.length) throw new RangeError(`ITO = ${ito} is outside 1..${s.alternatives.length}`);
    trace.push({ section: no + 1, kind: "chosen", r, ito, value: s.alternatives[ito - 1] });
  });
  return trace;
}

// The printer: the LINHA buffer and the flush rule of statements 20 and 40.
// When the buffer passes 120 characters, the program prints everything before the last string and keeps that string.
export function printExecution(trace, lineWidth = LIMITS.LINE) {
  const lines = []; let buf = "";
  for (const t of trace) {
    if (t.value.length === 0) continue;
    buf += t.value;
    if (buf.length > lineWidth) { lines.push(buf.slice(0, buf.length - t.value.length)); buf = t.value; }
  }
  if (buf.length > 0) lines.push(buf);
  return lines;
}

// The whole job: validate, seed, run NEXC executions.
export function texal(matrix, { nexc = 1, keyWaitPasses = 0, aletor = null, trunc = TRUNC } = {}) {
  validate(matrix, nexc);
  const K = seedFromKeyWait(keyWaitPasses);
  const rnd = aletor ?? aletorStandIn(K);
  const executions = [];
  for (let nex = 1; nex <= nexc; nex++) {
    const trace = executeOnce(matrix, rnd, trunc);
    executions.push({ nex, trace, lines: printExecution(trace) });
  }
  return { K, executions };
}

// Size of the space of one execution: the product of the alternative counts.
export function spaceSize(matrix) { return matrix.reduce((n, s) => n * BigInt(s.alternatives.length), 1n); }
