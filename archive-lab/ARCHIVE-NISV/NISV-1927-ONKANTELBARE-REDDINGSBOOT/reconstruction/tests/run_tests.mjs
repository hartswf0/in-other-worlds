#!/usr/bin/env node
// Executes engine.js and writes ../../test_results.json (item directory).
// Every `expected` below is a literal written before the engine is called
// inside that test. Nothing is adjusted after the run: a failed prediction
// is recorded as FAIL and the process exits 1.
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';
import * as E from '../engine.js';

const here = dirname(fileURLToPath(import.meta.url));
const OUT = resolve(here, '../../test_results.json');
const env = {
  node: process.version, platform: `${process.platform} ${process.arch}`,
  date: new Date().toISOString(),
};
const DT = 0.02;
const r = (x, n = 5) => Number(x.toFixed(n));
const results = [];

function record(test_id, input, expected, fn, note) {
  let actual, status;
  try {
    const out = fn();
    actual = out.actual; status = out.pass ? 'PASS' : 'FAIL';
  } catch (e) { actual = { error: String(e && e.stack || e) }; status = 'FAIL'; }
  const rec = { test_id, engine: E.ENGINE_VERSION, input, expected, actual, status, execution_environment: env };
  if (note) rec.note = note;
  results.push(rec);
}

// Release at rest from an angle, no winch; report where it ends.
function release(cfg, fromDeg, steps = 15000) {
  const run = E.simulate(cfg, E.initialState(fromDeg), { dt: DT, steps });
  return { finalDeg: E.stateDeg(run.state), finalFoldedDeg: E.foldDeg(E.stateDeg(run.state)),
    finalOmega: run.state.omega, modelTime: run.state.t, hash: run.hash };
}
const eqList = cfg => E.equilibria(cfg).map(e => ({ thetaDeg: r(e.thetaDeg, 2), stability: e.stability, dGZdTheta: r(e.dGZdTheta) }));
const stableAngles = cfg => E.equilibria(cfg).filter(e => e.stability === 'stable').map(e => r(e.thetaDeg, 2));

// ---------------------------------------------------------------- T-BASE-1
record('T-BASE-1',
  { config: E.makeConfig(), sample: 'theta = 1..179 deg, step 1', release: { fromDeg: 175, omega: 0, dt: DT, steps: 15000 } },
  { gzPositiveOnOpenInterval: true, stableEquilibriaDeg: [0], settlesWithinDegOfUpright: 3 },
  () => {
    const cfg = E.makeConfig();
    const curve = E.rightingCurve(cfg, { from: 1, to: 179, stepDeg: 1 });
    const min = curve.reduce((m, p) => p.GZ < m.GZ ? p : m);
    const rel = release(cfg, 175);
    const stable = stableAngles(cfg);
    const actual = { minGZ: r(min.GZ, 6), minGZAtDeg: min.thetaDeg, maxGZ: (m => ({ thetaDeg: m.thetaDeg, GZ: r(m.GZ) }))(E.maxRightingArm(cfg)),
      equilibria: eqList(cfg), stableEquilibriaDeg: stable, release: { ...rel, finalDeg: r(rel.finalDeg, 4), finalFoldedDeg: r(rel.finalFoldedDeg, 4), finalOmega: r(rel.finalOmega, 8) } };
    return { actual, pass: min.GZ > 0 && stable.length === 1 && stable[0] === 0 && Math.abs(rel.finalFoldedDeg) <= 3 };
  });

// ---------------------------------------------------------------- T-BASE-2
record('T-BASE-2',
  { config: E.makeConfig(), quasiStatic: 'holding torque = displacement*GZ at theta from angle of max GZ to 175 deg, step 1',
    simulation: { start: 'upright at rest', winchTorque: E.DEFAULTS.winchTorque, winchUntilDeg: 150, thenRelease: true, dt: DT, steps: 20000 } },
  { holdingTorquePositiveEverywherePastMaxGZ: true, winchTorqueExceedsMaxHoldingTorque: true,
    boatReaches150DegUnderWinch: true, afterReleaseSettlesWithinDegOfUpright: 3 },
  () => {
    const cfg = E.makeConfig();
    const max = E.maxRightingArm(cfg);
    let minHold = Infinity, minHoldAt = null;
    for (let th = Math.ceil(max.thetaDeg); th <= 175; th++) {
      const tq = cfg.displacement * E.GZ(cfg, th);
      if (tq < minHold) { minHold = tq; minHoldAt = th; }
    }
    let released = false, releaseT = null, releaseDeg = null, peak = 0;
    const run = E.simulate(cfg, E.initialState(0), { dt: DT, steps: 20000,
      winch: s => { if (!released && E.stateDeg(s) >= 150) { released = true; releaseT = s.t; releaseDeg = E.stateDeg(s); } return released ? 0 : cfg.winchTorque; },
      observer: s => { const d = E.stateDeg(s); if (d > peak) peak = d; } });
    const fin = E.stateDeg(run.state);
    const actual = { angleOfMaxGZDeg: max.thetaDeg, maxHoldingTorque: r(cfg.displacement * max.GZ, 6), winchTorque: cfg.winchTorque,
      minHoldingTorquePastMax: r(minHold, 6), minHoldingTorqueAtDeg: minHoldAt,
      released, releaseModelTime: releaseT === null ? null : r(releaseT, 2), releaseDeg: releaseDeg === null ? null : r(releaseDeg, 3),
      peakDeg: r(peak, 3), finalDeg: r(fin, 4), finalFoldedDeg: r(E.foldDeg(fin), 4), wentRightThrough360: Math.abs(fin - 360) < 3, hash: run.hash };
    return { actual, pass: minHold > 0 && cfg.winchTorque > cfg.displacement * max.GZ && released && Math.abs(E.foldDeg(fin)) <= 3 };
  },
  'Film sequence: winched over, released, comes upright. The model does not decide whether the 1927 boat came back the way it went or turned on through; actual.wentRightThrough360 reports what this run did.');

// ---------------------------------------------------------------- T-MUT-1
record('T-MUT-1',
  { change: { cgHeight: { from: E.DEFAULTS.cgHeight, to: 0.62 } }, everythingElse: 'default',
    releases: [{ fromDeg: 5 }, { fromDeg: 175 }], dt: DT, steps: 15000 },
  { which: 'BOTH: upright (0 deg) becomes unstable AND a stable equilibrium appears at 180 deg',
    equilibriumAt0: 'unstable', equilibriumAt180: 'stable', releasedFrom5DegEndsWithinDegOf180: 3, releasedFrom175DegEndsWithinDegOf180: 3 },
  () => {
    const cfg = E.makeConfig({ cgHeight: 0.62 });
    const eq = E.equilibria(cfg);
    const at = d => eq.find(e => e.thetaDeg === d);
    const a = release(cfg, 5), b = release(cfg, 175);
    const off = x => Math.abs(Math.abs(x.finalFoldedDeg) - 180);
    const actual = { equilibria: eqList(cfg), GM_upright: r(E.solve(cfg, 0).GM), GM_inverted: r(E.solve(cfg, 180).GM),
      releaseFrom5: { finalFoldedDeg: r(a.finalFoldedDeg, 4), degFrom180: r(off(a), 4) },
      releaseFrom175: { finalFoldedDeg: r(b.finalFoldedDeg, 4), degFrom180: r(off(b), 4) } };
    return { actual, pass: at(0).stability === 'unstable' && at(180).stability === 'stable' && off(a) <= 3 && off(b) <= 3 };
  },
  'Disclosure: the value 0.62 was chosen after an exploratory scan of cgHeight (0.3..0.7) with this engine, so this is a check of a prediction informed by the engine, not a blind one. In that scan intermediate values behaved differently: 0.40 kept the upright stable and added a stable equilibrium near 154 deg with 180 deg still unstable.');

// ---------------------------------------------------------------- T-ABL-1
record('T-ABL-1',
  { change: { superstructure: { from: true, to: false } }, everythingElse: 'default', release: { fromDeg: 175, omega: 0, dt: DT, steps: 15000 } },
  { stableEquilibriumWithinDegOf180: 5, releasedFrom175StaysCapsized: true, finalWithinDegOf180: 5, uprightStillStable: true },
  () => {
    const cfg = E.makeConfig({ superstructure: false });
    const eq = E.equilibria(cfg);
    const near = eq.filter(e => e.stability === 'stable' && Math.abs(e.thetaDeg - 180) <= 5);
    const rel = release(cfg, 175);
    const off = Math.abs(Math.abs(rel.finalFoldedDeg) - 180);
    const curve = E.rightingCurve(cfg, { from: 1, to: 179, stepDeg: 1 });
    const min = curve.reduce((m, p) => p.GZ < m.GZ ? p : m);
    const actual = { equilibria: eqList(cfg), minGZ: r(min.GZ), minGZAtDeg: min.thetaDeg,
      release: { finalFoldedDeg: r(rel.finalFoldedDeg, 4), degFrom180: r(off, 4), finalOmega: r(rel.finalOmega, 8) } };
    return { actual, pass: near.length >= 1 && off <= 5 && eq.find(e => e.thetaDeg === 0).stability === 'stable' };
  });

// ---------------------------------------------------------------- T-OBS-1
record('T-OBS-1',
  { config: E.makeConfig(), run: { start: 'upright at rest', winchTorque: E.DEFAULTS.winchTorque, winchSteps: 150, totalSteps: 3000, dt: DT },
    observers: ['angle trace (theta in deg every 100 steps)', 'GZ-curve position (theta folded to 0..180 and GZ every 100 steps)', 'none'] },
  { engineStateHashesIdentical: true, observationsDiffer: true },
  () => {
    const cfg = E.makeConfig();
    const opts = obs => ({ dt: DT, steps: 3000, winch: (s, i) => i < 150 ? cfg.winchTorque : 0, observer: obs });
    const A = E.simulate(cfg, E.initialState(0), opts((s, c, i) => i % 100 === 99 ? r(E.stateDeg(s), 3) : undefined));
    const B = E.simulate(cfg, E.initialState(0), opts((s, c, i) => {
      if (i % 100 !== 99) return undefined;
      const f = Math.abs(E.foldDeg(E.stateDeg(s)));
      return { curveDeg: r(f, 3), GZ: r(E.GZ(c, f)) };
    }));
    const C = E.simulate(cfg, E.initialState(0), opts(null));
    const actual = { hashAngleTraceView: A.hash, hashGZCurveView: B.hash, hashNoObserver: C.hash,
      finalStateIdentical: JSON.stringify(A.state) === JSON.stringify(B.state),
      angleTraceHead: A.observations.slice(0, 6), gzCurveHead: B.observations.slice(0, 3),
      observationCounts: [A.observations.length, B.observations.length, C.observations.length] };
    return { actual, pass: A.hash === B.hash && B.hash === C.hash && actual.finalStateIdentical && JSON.stringify(A.observations) !== JSON.stringify(B.observations) };
  });

// ---------------------------------------------------------------- T-NEG-1
record('T-NEG-1',
  { configs: ['default', 'superstructure off', 'cgHeight 0.62'], angles: '0..360 deg step 0.5', tolerances: { area: 1e-9, gz0: 1e-9, gmVsSlope: 1e-3 } },
  { maxAreaErrorBelow: 1e-9, absGZat0Below: 1e-9, absGZat180Below: 1e-9, oddSymmetryErrorBelow: 1e-9,
    slopeOfGZat0MatchesMetacentricGMWithin: 1e-3, twoRunsIdentical: true, sinkingDisplacementThrows: true },
  () => {
    const cfgs = [E.makeConfig(), E.makeConfig({ superstructure: false }), E.makeConfig({ cgHeight: 0.62 })];
    let areaErr = 0, gz0 = 0, gz180 = 0, sym = 0, gmErr = 0;
    for (const cfg of cfgs) {
      for (let th = 0; th <= 360; th += 0.5) {
        const s = E.solve(cfg, th);
        areaErr = Math.max(areaErr, Math.abs(s.submergedArea - cfg.displacement));
        sym = Math.max(sym, Math.abs(s.GZ + E.GZ(cfg, -th)));
      }
      gz0 = Math.max(gz0, Math.abs(E.GZ(cfg, 0))); gz180 = Math.max(gz180, Math.abs(E.GZ(cfg, 180)));
      const slope = (E.GZ(cfg, 0.05) - E.GZ(cfg, -0.05)) / (0.1 * Math.PI / 180);
      gmErr = Math.max(gmErr, Math.abs(slope - E.solve(cfg, 0).GM));
    }
    const cfg = cfgs[0];
    const opts = { dt: DT, steps: 4000, winch: (s, i) => i < 500 ? cfg.winchTorque : 0 };
    const r1 = E.simulate(cfg, E.initialState(0), opts), r2 = E.simulate(cfg, E.initialState(0), opts);
    let threw = false; try { E.solve(E.makeConfig({ displacement: 0.9 }), 0); } catch { threw = true; }
    const actual = { maxAreaError: areaErr, maxAbsGZat0: gz0, maxAbsGZat180: gz180, maxOddSymmetryError: sym,
      maxSlopeVsGMError: r(gmErr, 6), GM_upright_default: r(E.solve(cfg, 0).GM), run1Hash: r1.hash, run2Hash: r2.hash,
      twoRunsIdentical: r1.hash === r2.hash && JSON.stringify(r1.state) === JSON.stringify(r2.state), sinkingDisplacementThrows: threw };
    return { actual, pass: areaErr < 1e-9 && gz0 < 1e-9 && gz180 < 1e-9 && sym < 1e-9 && gmErr < 1e-3 && actual.twoRunsIdentical && threw };
  });

writeFileSync(OUT, JSON.stringify(results, null, 2) + '\n');
for (const t of results) console.log(`${t.status}  ${t.test_id}\n  expected: ${JSON.stringify(t.expected)}\n  actual:   ${JSON.stringify(t.actual)}`);
const failed = results.filter(t => t.status !== 'PASS');
console.log(`\n${results.length - failed.length}/${results.length} passed -> ${OUT}`);
process.exit(failed.length ? 1 : 0);
