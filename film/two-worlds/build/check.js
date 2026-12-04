// Numerical checks on the score itself (not on pixels): node check.js > ../invariants.json
const f = require('./film.js'); const S = f.S, out = {};
const near = (a, b, e) => Math.abs(a - b) <= (e || 1e-6);
// I1 register: when a card's printed figure fades in, every disc is at the pose measured on that card
out.I1_register = { what: 'at each card landing, each disc is at the measured pose (frame px)', cards: {} };
for (const k of f.ORDER) { let worst = 0; for (const a in f.POSE[k]) { const s = f.state(a, S[k].a0), p = f.POSE[k][a]; worst = Math.max(worst, Math.abs(s.x - p.x), Math.abs(s.y - p.y), Math.abs(s.rx - p.rx), Math.abs(s.ry - p.ry)); } out.I1_register.cards[k] = { worst_px: +worst.toFixed(4), ok: worst < 0.01 }; }
// I2 the 3 : 2 relation of the two rings, and the alignments it produces
const w = S.worlds, al = [];
for (let n = 0; n < 6; n++) { const tau = 1 + 2 * n; let pairs = 0; for (const a of f.WORLDS) for (const b of f.WORLDS) if (a.ring === 0 && b.ring === 1) { const d = f.theta(a, tau) - f.theta(b, tau); if (Math.abs(Math.atan2(Math.sin(d), Math.cos(d))) < 1e-9) pairs++; } al.push({ t: +(w.t0 + tau).toFixed(2), aligned_pairs: pairs }); }
let between = 0; for (let tau = 0; tau < 12; tau += 0.01) { if (Math.abs(((tau - 1) % 2 + 2) % 2 - 1) < 0.7) for (const a of f.WORLDS) for (const b of f.WORLDS) if (a.ring === 0 && b.ring === 1) { const d = f.theta(a, tau) - f.theta(b, tau); if (Math.abs(Math.atan2(Math.sin(d), Math.cos(d))) < 0.02) between++; } }
out.I2_three_to_two = { ratio: f.rates.inner / f.rates.outer, inner_turns: f.rates.inner * w.span / (2 * Math.PI), outer_turns: f.rates.outer * w.span / (2 * Math.PI), alignments: al, alignments_away_from_the_six: between, ok: near(f.rates.inner / f.rates.outer, 1.5) && al.every(a => a.aligned_pairs === 2) && between === 0 };
// I3 one world all the way through: O is present, opaque and finite from the seed to the title
let minR = 1e9, minA = 1, bad = 0, n = 0;
for (let t = S.seed.end; t <= S.title.red1; t += 1 / f.FPS) { const s = f.state('O', t); n++; minR = Math.min(minR, s.rx); minA = Math.min(minA, s.fa); if (![s.x, s.y, s.rx, s.ry].every(Number.isFinite) || s.x < 0 || s.x > f.F || s.y < 0 || s.y > f.F) bad++; }
out.I3_one_world = { frames: n, smallest_radius_px: +minR.toFixed(2), lowest_alpha: minA, frames_off_screen_or_not_finite: bad, ok: minR > 10 && minA === 1 && bad === 0 };
// I4 every state finite on every frame
let nan = 0; for (let i = 0; i < f.DUR * f.FPS; i++) for (const a of ['SQ', 'G', 'P1', 'P2', 'P3', 'O', 'D1', 'D2', 'D3']) { const s = f.state(a, i / f.FPS); if (![s.x, s.y, s.rx, s.ry, s.fa, s.sa].every(Number.isFinite) || s.rx < -1e-9) nan++; }
out.I4_finite = { frames: f.DUR * f.FPS, bad_states: nan, ok: nan === 0 };
// I5 each printed line stays fully shown long enough to read
out.I5_reading_time = { what: 'seconds the second line of each card is fully visible', cards: {} };
for (const k of f.ORDER) { const s = +(S[k].h1 - (S[k].a0 + 1.9)).toFixed(2); out.I5_reading_time.cards[k] = { seconds: s, ok: s >= 1.5 }; }
out.all_ok = Object.values(out).every(v => v.ok !== false && (!v.cards || Object.values(v.cards).every(c => c.ok)));
console.log(JSON.stringify(out, null, 1));
