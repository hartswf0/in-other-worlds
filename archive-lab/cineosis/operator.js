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
    operator: { name: result.operator, version: OPERATOR_VERSION, K: result.K, sections: result.matrix.map((m) => ({ by: m.by, label: m.label, fixed: m.fixed, alternatives: m.alternatives.length })) },
    rights: "Each clip keeps the licence and attribution in shots.json. CC BY-SA clips make a rendered cut CC BY-SA.", events };
}
