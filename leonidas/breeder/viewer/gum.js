// gum.js: where the bricks are solid, where they have studs, and how gumballs roll on them. No drawing, so node can test it.
// One unit = one stud (8 mm). A gumball is 12.7 mm = 1.5875 studs wide. All parts stand square on the grid, so a part is a box,
// or for a 45 degree slope a box with one corner cut off.
const B = 1.2, L = .4;
//            across, deep, high, studs on top
const SHAPE = {3001: [4, 2, B, 1], 3003: [2, 2, B, 1], 3004: [2, 1, B, 1], 3005: [1, 1, B, 1], 3007: [8, 2, B, 1], 3008: [8, 1, B, 1], 3009: [6, 1, B, 1], 3010: [4, 1, B, 1], 11211: [2, 1, B, 1], 3941: [2, 2, B, 1],
  3020: [4, 2, L, 1], 3021: [3, 2, L, 1], 3022: [2, 2, L, 1], 3023: [2, 1, L, 1], 3024: [1, 1, L, 1], 3034: [8, 2, L, 1], 3035: [8, 4, L, 1], 3460: [8, 1, L, 1], 3666: [6, 1, L, 1], 92438: [16, 8, L, 1], '4032a': [2, 2, L, 1],
  87079: [4, 2, L, 0], '3068b': [2, 2, L, 0], 4162: [8, 1, L, 0], 98138: [1, 1, L, 0], 3039: [2, 2, B, 2]};
export const R0 = .79375;   // half a gumball

// one LDraw part (row-major turn m, place t, in LDraw units) -> its box in studs, its stud places, and the cut corner of a slope
export function solidOf(id, m, t) {
  const s = SHAPE[String(id).toLowerCase().replace('.dat', '')]; if (!s) return null; const [w, d, h, k] = s, go = (x, y, z) => [(m[0] * x + m[1] * y + m[2] * z + t[0]) / 20, -(m[3] * x + m[4] * y + m[5] * z + t[1]) / 20, -(m[6] * x + m[7] * y + m[8] * z + t[2]) / 20];
  const z0 = k === 2 ? -30 : -10 * d, z1 = k === 2 ? 10 : 10 * d, a = go(-10 * w, 0, z0), b = go(10 * w, 20 * h, z1), o = {x0: Math.min(a[0], b[0]), x1: Math.max(a[0], b[0]), y0: Math.min(a[1], b[1]), y1: Math.max(a[1], b[1]), z0: Math.min(a[2], b[2]), z1: Math.max(a[2], b[2]), studs: []}, up = m[4] > .5;
  if (k && up) for (let i = 0; i < w; i++) for (let j = 0; j < (k === 2 ? 1 : d); j++) { const q = go((i - (w - 1) / 2) * 20, 0, k === 2 ? 0 : (j - (d - 1) / 2) * 20); o.studs.push([q[0], q[1], q[2]]); }
  if (k === 2) { const p = [[10, 0], [-10, 0], [-30, 20], [-30, 24], [10, 24]].map(([z, y]) => go(0, y, z)), ax = Math.abs(p[0][0] - p[2][0]) > Math.abs(p[0][2] - p[2][2]) ? 'x' : 'z'; o.ax = ax; o.poly = p.map(q => [ax === 'x' ? q[0] : q[2], q[1]]); }
  return o;
}
// the same solid for a part that is turned by quarter turns about (0, 0) and moved
export function put(o, x, y, z, q) {
  const c = [1, 0, -1, 0][q & 3], s = [0, 1, 0, -1][q & 3], P = (a, b) => [a * c + b * s + x, -a * s + b * c + z], a = P(o.x0, o.z0), b = P(o.x1, o.z1);   // as three.js turns about y
  const n = {...o, x0: Math.min(a[0], b[0]), x1: Math.max(a[0], b[0]), z0: Math.min(a[1], b[1]), z1: Math.max(a[1], b[1]), y0: o.y0 + y, y1: o.y1 + y, studs: o.studs.map(p => { const r = P(p[0], p[2]); return [r[0], p[1] + y, r[1]]; })};
  if (o.poly) { const ax = q & 1 ? (o.ax === 'x' ? 'z' : 'x') : o.ax; n.ax = ax; n.poly = o.poly.map(([u, v]) => { const r = o.ax === 'x' ? P(u, 0) : P(0, u); return [ax === 'x' ? r[0] : r[1], v + y]; }); } return n;
}
// how high a set of solids (at height 0) must stand to rest on the others, and if a stud holds it there
export function rest(own, others) {
  let y = 0; for (const a of own) for (const b of others) if (a.x0 < b.x1 - .05 && a.x1 > b.x0 + .05 && a.z0 < b.z1 - .05 && a.z1 > b.z0 + .05) y = Math.max(y, b.y1 - a.y0);
  let held = y < .01; if (!held) for (const b of others) { for (const p of b.studs) if (own.some(a => Math.abs(a.y0 + y - p[1]) < .02 && p[0] > a.x0 && p[0] < a.x1 && p[2] > a.z0 && p[2] < a.z1)) { held = true; break; } if (held) break; } return {y, held};
}

// the heights where a set of solids can stand among the others without cutting into one, highest first; held = a stud (or the floor) holds it
export const cuts = (a, b, y) => a.x0 < b.x1 - .05 && a.x1 > b.x0 + .05 && a.z0 < b.z1 - .05 && a.z1 > b.z0 + .05 && a.y0 + y < b.y1 - .03 && a.y1 + y > b.y0 + .03;
export function stands(own, others) {
  const near = others.filter(b => own.some(a => a.x0 < b.x1 - .05 && a.x1 > b.x0 + .05 && a.z0 < b.z1 - .05 && a.z1 > b.z0 + .05)), ys = new Set([0]); for (const b of near) for (const a of own) { const y = b.y1 - a.y0; if (y > .01) ys.add(+y.toFixed(3)); }
  return [...ys].sort((a, b) => b - a).filter(y => !own.some(a => near.some(b => cuts(a, b, y)))).map(y => ({y, held: y < .01 || near.some(b => b.studs.some(p => own.some(a => Math.abs(a.y0 + y - p[1]) < .02 && p[0] > a.x0 && p[0] < a.x1 && p[2] > a.z0 && p[2] < a.z1)))}));
}

// nearest point of a solid's cut face, for slopes
function nearPoly(P, u, v) {
  let inside = true, best = 1e9, bu = 0, bv = 0, nu = 0, nv = 0, area = 0; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; area += a[0] * b[1] - b[0] * a[1]; } const sg = Math.sign(area);
  for (let i = 0; i < P.length; i++) { const [ax, ay] = P[i], [bx, by] = P[(i + 1) % P.length], ex = bx - ax, ey = by - ay, l2 = ex * ex + ey * ey, t = Math.min(1, Math.max(0, ((u - ax) * ex + (v - ay) * ey) / l2)), qx = ax + ex * t, qy = ay + ey * t, d = Math.hypot(u - qx, v - qy); if (((u - ax) * ey - (v - ay) * ex) * sg > 0) inside = false; if (d < best) { best = d; bu = qx; bv = qy; const l = Math.sqrt(l2); nu = ey / l * sg; nv = -ex / l * sg; } }
  return {inside, d: best, u: bu, v: bv, nu, nv};
}
export class Gum {
  constructor() { this.balls = []; this.solids = []; this.draw = []; this.still = 0; this.G = 170; }
  // solids: fixed boxes. draw: drawers {solids, dir: [x, z], pull, want, max}: a drawer moves its solids along dir
  add(x, y, z, c = 0) { if (this.balls.length >= 36) this.balls.shift(); const b = {x, y, z, vx: 0, vy: 0, vz: 0, c, n: this.id = (this.id || 0) + 1}; this.balls.push(b); this.still = 0; return b; }
  // a knock: the tongue closes with a thump, or somebody taps the head. 12 is a hop of 3.4 mm: enough to break most bridges of gumballs
  knock(k = 12, rnd = Math.random) { for (const b of this.balls) if (!b.held) { b.vx += (rnd() - .5) * k; b.vz += (rnd() - .5) * k; b.vy += (.5 + rnd() * .5) * k; } this.still = 0; }
  wake() { this.still = 0; }
  hit(b, s, ox, oz, vx, vz) {   // push the ball out of one solid; gives how deep it was
    const x = b.x - ox, z = b.z - oz, y = b.y; if (x < s.x0 - R0 || x > s.x1 + R0 || y < s.y0 - R0 || y > s.y1 + R0 || z < s.z0 - R0 || z > s.z1 + R0) return 0; let nx, ny, nz, pen;
    if (s.poly) { const X = s.ax === 'x', u = X ? x : z, o = X ? z : x, o0 = X ? s.z0 : s.x0, o1 = X ? s.z1 : s.x1, q = nearPoly(s.poly, u, y), dO = o < o0 ? o0 - o : o > o1 ? o - o1 : 0; let n1, n2, n3;
      if (q.inside && !dO) { n1 = q.nu; n2 = q.nv; n3 = 0; pen = R0 + q.d; } else { const e1 = q.inside ? 0 : u - q.u, e2 = q.inside ? 0 : y - q.v, e3 = dO ? (o < o0 ? -dO : dO) : 0, l = Math.hypot(e1, e2, e3) || 1e-6; if (l >= R0) return 0; n1 = e1 / l; n2 = e2 / l; n3 = e3 / l; pen = R0 - l; } nx = X ? n1 : n3; nz = X ? n3 : n1; ny = n2; }
    else { const cx = Math.min(s.x1, Math.max(s.x0, x)), cy = Math.min(s.y1, Math.max(s.y0, y)), cz = Math.min(s.z1, Math.max(s.z0, z)), dx = x - cx, dy = y - cy, dz = z - cz, l = Math.hypot(dx, dy, dz);
      if (l > 1e-6) { if (l >= R0) return 0; nx = dx / l; ny = dy / l; nz = dz / l; pen = R0 - l; } else { const f = [x - s.x0, s.x1 - x, y - s.y0, s.y1 - y, z - s.z0, s.z1 - z], i = f.indexOf(Math.min(...f)); nx = ny = nz = 0; if (i < 2) nx = i ? 1 : -1; else if (i < 4) ny = i === 3 ? 1 : -1; else nz = i === 5 ? 1 : -1; pen = R0 + f[i]; } }
    if (vx !== null) { b.x += nx * pen; b.y += ny * pen; b.z += nz * pen; const rx = b.vx - vx, rz = b.vz - vz, v = rx * nx + b.vy * ny + rz * nz; if (v < 0) { const j = v * (v < -6 ? 1.22 : 1); b.vx -= nx * j; b.vy -= ny * j; b.vz -= nz * j; const k = .004; b.vx -= (b.vx - vx) * k; b.vy -= b.vy * k; b.vz -= (b.vz - vz) * k; } } return pen;
  }
  step(dt) {
    const moving = this.draw.some(d => Math.abs(d.pull - d.want) > .002); if (moving) this.still = 0; if (this.still > .7) return false; const n = Math.max(1, Math.ceil(dt * 240)), h = dt / n; let fast = 0;
    for (let k = 0; k < n; k++) {
      for (const d of this.draw) { const w = Math.min(d.max, Math.max(0, d.want)), was = d.pull, go = Math.max(-(d.speed || 11) * h, Math.min((d.speed || 11) * h, w - was)); d.v = go / h; d.pull = was + go; d.was = was; if (d.pull > 2) d.far = true; if (d.far && d.pull < .01) { d.far = false; this.knock(); d.shut = (d.shut || 0) + 1; } }
      const B = this.balls; for (const b of B) { if (b.held) continue; b.vy -= this.G * h; const s = Math.hypot(b.vx, b.vy, b.vz); if (s > 60) { b.vx *= 60 / s; b.vy *= 60 / s; b.vz *= 60 / s; } b.x += b.vx * h; b.y += b.vy * h; b.z += b.vz * h; }
      for (let it = 0; it < 3; it++) {
        for (let i = 0; i < B.length; i++) { const a = B[i]; if (a.held) continue; for (let j = i + 1; j < B.length; j++) { const b = B[j]; if (b.held) continue; const dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, q = dx * dx + dy * dy + dz * dz; if (q >= 4 * R0 * R0 || q < 1e-9) continue; const l = Math.sqrt(q), p = (2 * R0 - l) / 2, nx = dx / l, ny = dy / l, nz = dz / l; a.x -= nx * p; a.y -= ny * p; a.z -= nz * p; b.x += nx * p; b.y += ny * p; b.z += nz * p; const v = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny + (b.vz - a.vz) * nz; if (v < 0) { const u = v * .55; a.vx += nx * u; a.vy += ny * u; a.vz += nz * u; b.vx -= nx * u; b.vy -= ny * u; b.vz -= nz * u; } } }
        for (const b of B) { if (b.held) continue; for (const d of this.draw) for (const s of d.solids) this.hit(b, s, d.dir[0] * d.pull, d.dir[1] * d.pull, d.dir[0] * d.v, d.dir[1] * d.v); for (const s of this.solids) this.hit(b, s, 0, 0, 0, 0); if (b.y < R0) { b.y = R0; if (b.vy < 0) b.vy *= b.vy < -6 ? -.3 : 0; b.vx *= .996; b.vz *= .996; } for (const a of ['x', 'z']) if (Math.abs(b[a]) > 19.2) { b[a] = 19.2 * Math.sign(b[a]); b['v' + a] *= -.3; } }
      }
      // a drawer pushes with a finger's force, not without limit: if a gumball is caught, the drawer waits
      for (const d of this.draw) if (d.v) { let deep = 0; for (const b of B) if (!b.held) for (const s of d.solids) deep = Math.max(deep, this.hit(b, s, d.dir[0] * d.pull, d.dir[1] * d.pull, null, 0)); d.stuck = deep > .09; if (d.stuck) d.pull = d.was; }
    }
    for (const b of this.balls) if (!b.held) fast = Math.max(fast, Math.hypot(b.vx, b.vy, b.vz)); this.still = fast < 1.3 && !moving ? this.still + dt : 0; return true;
  }
}
