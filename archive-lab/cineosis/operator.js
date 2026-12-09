// TEXAL and PERMUTA as editing operators over film shots (contemporary experiment, 2026).
// The choice rule is the one in ARCHIVE-POEX/POEX-TEXAL-1977/reconstruction/engine.js. Only the items change: shots, not characters.
// A "class" of shots stands where a list of alternative strings stood. Classes come from the CLIP pass (a pointer, not a reading) or from the source film.
import { executeOnce, aletorStandIn, seedFromKeyWait, TexalStop, LIMITS } from "../ARCHIVE-POEX/POEX-TEXAL-1977/reconstruction/engine.js";
import { permutaDirect } from "../ARCHIVE-POEX/POEX-PERMUTA-1977/reconstruction/engine.js";
export const OPERATOR_VERSION = "shot-operator/1.0.0";

export const CLASSERS = {
  subject: (s) => s.subjects?.[0]?.label ?? null,
  scale: (s) => s.scale ?? null,
  sign: (s) => s.aff_top?.[0]?.[0] ?? null,
  film: (s) => s.source_item,
};
export function classes(shots, by) {
  const m = new Map();
  for (const s of shots) { const k = CLASSERS[by](s); if (k == null) continue; if (!m.has(k)) m.set(k, []); m.get(k).push(s.id); }
  return m;
}
// sections = [{ by, label, fixed: shotId | null }]. Returns a TEXAL matrix whose items are shot ids.
// The 1976 limits stay in force: 1..10 sections, 2..99 alternatives per section.
export function buildMatrix(shots, sections) {
  if (sections.length < LIMITS.NT[0] || sections.length > LIMITS.NT[1]) throw new TexalStop(1, "number of sections must be 1..10");
  return sections.map((sec) => {
    const alts = classes(shots, sec.by).get(sec.label) ?? [];
    if (alts.length < LIMITS.NTL[0] || alts.length > LIMITS.NTL[1]) throw new TexalStop(3, `class ${sec.by}=${sec.label} has ${alts.length} shots; a section needs 2..99`);
    return { fixed: sec.fixed ?? null, alternatives: alts, by: sec.by, label: sec.label };
  });
}
export function texalCut(shots, sections, { nexc = 1, keyWaitPasses = 0 } = {}) {
  if (nexc <= 0 || nexc > LIMITS.NEXC[1]) throw new TexalStop(5, "number of executions must be 1..60");
  const matrix = buildMatrix(shots, sections), K = seedFromKeyWait(keyWaitPasses), rnd = aletorStandIn(K);
  const cuts = [];
  for (let nex = 1; nex <= nexc; nex++) {
    const ev = [];
    for (const t of executeOnce(matrix, rnd)) {
      if (t.value == null) continue; // an empty fixed part writes nothing, as in the listing
      const sec = matrix[t.section - 1];
      ev.push({ shot: t.value, section: t.section, kind: t.kind, why: t.kind === "fixed" ? `section ${t.section} · fixed shot` : `section ${t.section} · ${sec.by}=${sec.label} · ITO ${t.ito} of ${sec.alternatives.length}` });
    }
    cuts.push({ nex, events: ev });
  }
  return { operator: "TEXAL", K, matrix, cuts };
}
// PERMUTA (candidate swap order — see POEX-PERMUTA-1977): draw one shot per section once, then list the six orders.
export function permutaCut(shots, sections, { keyWaitPasses = 0 } = {}) {
  if (sections.length !== 3) throw new TexalStop(1, "the three-group permutation needs exactly 3 sections");
  const matrix = buildMatrix(shots, sections), K = seedFromKeyWait(keyWaitPasses), rnd = aletorStandIn(K);
  const drawn = executeOnce(matrix, rnd).filter((t) => t.kind === "chosen");
  const rows = permutaDirect(drawn.map((t) => t.value));
  return { operator: "PERMUTA (candidate order)", K, matrix, cuts: rows.map((r, i) => ({ nex: i + 1,
    events: r.order.map((id) => { const d = drawn.find((t) => t.value === id); return { shot: id, section: d.section, kind: "chosen", why: `row ${i + 1} · exchange ${r.swap === null ? "none" : "1↔" + r.swap} · from ${matrix[d.section - 1].by}=${matrix[d.section - 1].label}` }; }) })) };
}
export function analyze(result) {
  const all = result.cuts.flatMap((c) => c.events.map((e) => e.shot));
  return { cuts: result.cuts.length, events: all.length, distinctShots: new Set(all).size,
    cutsWithARepeatedShot: result.cuts.filter((c) => new Set(c.events.map((e) => e.shot)).size < c.events.length).length,
    distinctCuts: new Set(result.cuts.map((c) => c.events.map((e) => e.shot).join(">"))).size };
}
// Export in the Cineosis Lab format. Each shot plays for its own source length, capped at maxDur seconds.
export function toEDL(result, shots, { maxDur = 6, title = "ARCHAIVE · operator cut" } = {}) {
  const by = Object.fromEntries(shots.map((s) => [s.id, s])); let t = 0; const events = [];
  for (const c of result.cuts) for (const e of c.events) {
    const s = by[e.shot], d = Math.min(maxDur, s.end - s.start);
    events.push({ n: events.length + 1, rec: [+t.toFixed(3), +(t + d).toFixed(3)], words: "", clip: { id: s.id, title: s.title, year: s.year, video: s.video, thumb: s.thumb },
      src: [+s.start.toFixed(3), +(s.start + d).toFixed(3)], by: result.operator, bet: "ARCHAIVE", why: `execution ${c.nex} · ${e.why}`, flag: false, mute: true });
    t += d;
  }
  return { format: "cineosis-edl/1", title, bet: "ARCHAIVE", made: new Date().toISOString(), clock: { audio: null, duration: +t.toFixed(3), fps: 25 },
    operator: { name: result.operator, version: OPERATOR_VERSION, scion: result.scion ?? null, K: result.K, sections: result.matrix.map((m) => ({ by: m.by, label: m.label, fixed: m.fixed, alternatives: m.alternatives.length })) },
    rights: "Each clip keeps the licence and attribution in shots.json. CC BY-SA clips make a rendered cut CC BY-SA.", events };
}

// ============================================================ SCION enactments (2026)
// Each function below enacts ONE clause of a SCION instruction over the shot set. It is a reduced enactment, not a run of the full instruction.
// The instruction text stays in its registry. `scion` gives its catalog id (SCION Atlas, snapshot 2026-12-09) and the clause used.
const cos = (a, b) => { let s = 0; for (let i = 0; i < a.length; i++) s += a[i] * b[i]; return s; };
const film = (shots) => Object.fromEntries(shots.map((s) => [s.id, s.source_item]));
const cut1 = (operator, scion, events, extra = {}) => ({ operator, scion, K: extra.K ?? null, matrix: extra.matrix ?? [], cuts: [{ nex: 1, events }], ...extra });

// ALL:056 "Symmetry — Imperfect Pairing". Clause: pairs that agree first and then differ; "every displayed panel has a different source identity";
// "at least one pair preserves a conspicuous mismatch". Here: agreement = CLIP image similarity; difference = the two shots come from different films.
// The last pair is the declared mismatch: the least similar cross-film partner of its first shot.
export function pairingCut(shots, vectors, { pairs = 3, keyWaitPasses = 0 } = {}) {
  const K = seedFromKeyWait(keyWaitPasses), rnd = aletorStandIn(K), f = film(shots), ids = shots.map((s) => s.id), used = new Set(), out = [];
  const pick = () => { let id; do id = ids[Math.trunc(rnd() * ids.length * 0.999999999)]; while (used.has(id)); return id; };
  const partner = (a, far) => { let best = null, bv = far ? Infinity : -Infinity;
    for (const b of ids) { if (b === a || used.has(b) || f[b] === f[a]) continue; const v = cos(vectors[a], vectors[b]); if (far ? v < bv : v > bv) { bv = v; best = b; } } return [best, bv]; };
  for (let i = 0; i < pairs; i++) { const mismatch = i === pairs - 1, a = pick(); used.add(a); const [b, sim] = partner(a, mismatch); used.add(b); out.push({ a, b, sim: +sim.toFixed(4), mismatch }); }
  return cut1("SCION ALL:056 · imperfect pairing (reduced)", { id: "ALL:056", clause: "pairs from different sources; one preserved mismatch" },
    out.flatMap((p, i) => [p.a, p.b].map((id, j) => ({ shot: id, section: i + 1, kind: "chosen", why: `pair ${i + 1}${j ? "b" : "a"} · CLIP similarity ${p.sim}${p.mismatch ? " · declared mismatch" : ""}` }))), { K, pairs: out });
}
// OUL:cercle-vicieux "Long-form panel palindrome". Clause: n unique panels, one hinge, the others on each side in reverse order ([A,B,C,X,C,B,A]).
// The proof scene asks for nine unique panels and 17 occurrences. Every mirrored occurrence points to the exact original.
export function palindromeCut(shots, { unique = 9, keyWaitPasses = 0, by = null, label = null } = {}) {
  const K = seedFromKeyWait(keyWaitPasses), rnd = aletorStandIn(K), pool = (by ? classes(shots, by).get(label) ?? [] : shots.map((s) => s.id)).slice();
  if (unique < 2 || pool.length < unique) throw new TexalStop(3, `the palindrome needs ${unique} different shots; the pool has ${pool.length}`);
  const seq = []; for (let i = 0; i < unique; i++) seq.push(pool.splice(Math.trunc(rnd() * pool.length * 0.999999999), 1)[0]);
  const order = [...seq, ...seq.slice(0, -1).reverse()], hinge = unique - 1;
  return cut1("SCION OUL:cercle-vicieux · palindrome (reduced)", { id: "OUL:cercle-vicieux", clause: "single hinge; mirrored suffix derived from the same ids" },
    order.map((id, i) => ({ shot: id, section: i + 1, kind: "chosen", why: i === hinge ? "hinge" : i < hinge ? `prefix ${i + 1}` : `mirror of ${order.length - i}` })), { K, hinge });
}
// IOW:S064 "Cent mille milliards de poèmes — sonnet possibility engine". Clause: preserve line-slot constraints; count combinations exactly;
// distinguish numerical cardinality from experienced diversity. Here: a film is a sonnet, a slot is a relative position in the film,
// and slot k of a cut takes the k-th shot (by position) of any film.
export function slotTable(shots, slots = 7) {
  const byFilm = new Map(); for (const s of [...shots].sort((a, b) => a.start - b.start)) { if (!byFilm.has(s.source_item)) byFilm.set(s.source_item, []); byFilm.get(s.source_item).push(s.id); }
  const films = [...byFilm].filter(([, v]) => v.length >= slots).map(([k, v]) => ({ film: k, line: Array.from({ length: slots }, (_, i) => v[Math.round(i * (v.length - 1) / (slots - 1))]) }));
  return { slots, films, cardinality: BigInt(films.length) ** BigInt(slots) };
}
export function slotsCut(shots, { slots = 7, nexc = 1, keyWaitPasses = 0 } = {}) {
  const K = seedFromKeyWait(keyWaitPasses), rnd = aletorStandIn(K), t = slotTable(shots, slots), cuts = [];
  if (t.films.length < 2) throw new TexalStop(3, `fewer than 2 films have ${slots} shots`);
  for (let nex = 1; nex <= nexc; nex++) cuts.push({ nex, events: Array.from({ length: slots }, (_, k) => { const i = Math.trunc(rnd() * t.films.length * 0.999999999);
    return { shot: t.films[i].line[k], section: k + 1, kind: "chosen", why: `slot ${k + 1} of ${slots} · from ${t.films[i].film}` }; }) });
  return { operator: "SCION IOW:S064 · slot engine (reduced)", scion: { id: "IOW:S064", clause: "slot constraint; exact count; cardinality vs. experienced diversity" }, K, matrix: [], cuts, cardinality: String(t.cardinality), films: t.films.length };
}
