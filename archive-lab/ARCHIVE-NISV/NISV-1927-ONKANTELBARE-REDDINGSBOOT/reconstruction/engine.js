// engine.js — 2D transverse-section hydrostatics + roll dynamics.
// Dependency-free ES module (Node and browser).
//
// EPISTEMIC STATUS: every number in this file is SYNTHESIZED. The 1927 film
// gives no dimensions, masses or hull lines. Units are dimensionless:
// hull beam = 1, water density = 1, g = 1, so weight = displacement area.
//
// Conventions
//   Body frame: origin at the keel on the centreline, y up, x to starboard.
//   Roll angle theta: body rotated counter-clockwise by theta about the origin.
//   Water occupies world y <= h (h = waterline height found by the heave solve).
//   GZ = xG - xB in the world frame. With this sign, GZ > 0 for theta in
//   (0,180) is a torque toward upright (0 deg).
//   Equation of motion (roll only, heave quasi-static, i.e. the boat is
//   assumed to sit at its equilibrium draft at every instant; no added mass,
//   no waves, no sway, no flooding):
//     I * dω/dt = -Δ·GZ(θ) + winchTorque - damping·ω

export const ENGINE_VERSION = 'lifeboat-section-hydrostatics/1.0.0';

const DEG = Math.PI / 180;

// Half-sections (starboard side, keel -> deck / deck -> top); mirrored to port.
const HULL_HALF = [[0, 0], [0.25, 0.02], [0.42, 0.10], [0.5, 0.25], [0.5, 0.45]];
const SUPER_HALF = [[0.27, 0.45], [0.25, 0.70], [0.14, 0.80], [0, 0.82]];

function mirror(half) {
  const out = half.map(p => [p[0], p[1]]);
  for (let i = half.length - 1; i >= 0; i--) {
    if (half[i][0] !== 0) out.push([-half[i][0], half[i][1]]);
  }
  return out; // counter-clockwise
}

export const DEFAULTS = Object.freeze({
  cgHeight: 0.14,        // G above keel on the centreline (deck is at 0.45)
  superstructure: true,  // watertight buoyant volume above deck (ablation switch)
  displacement: 0.15,    // fixed submerged area (= weight, since rho = g = 1)
  gyrationRadius: 0.32,  // roll inertia I = displacement * k^2
  damping: 0.03,         // linear roll damping coefficient c in  -c·ω
  winchTorque: 0.045,    // torque applied while the winch is pulling
});

export function makeConfig(overrides = {}) {
  const c = { ...DEFAULTS, ...overrides };
  c.superstructure = !!c.superstructure;
  return c;
}

export function sectionPolygons(config) {
  const polys = [mirror(HULL_HALF)];
  if (config.superstructure) polys.push(mirror(SUPER_HALF));
  return polys;
}

export function polygonArea(poly) {
  let a = 0;
  for (let i = 0; i < poly.length; i++) {
    const p = poly[i], q = poly[(i + 1) % poly.length];
    a += p[0] * q[1] - q[0] * p[1];
  }
  return a / 2;
}

// Signed area and first moments (area*cx, area*cy) of a polygon.
function areaMoments(poly) {
  let a = 0, mx = 0, my = 0;
  for (let i = 0; i < poly.length; i++) {
    const p = poly[i], q = poly[(i + 1) % poly.length];
    const cr = p[0] * q[1] - q[0] * p[1];
    a += cr; mx += (p[0] + q[0]) * cr; my += (p[1] + q[1]) * cr;
  }
  return [a / 2, mx / 6, my / 6];
}

// Clip polygon to the half-plane y <= h (Sutherland–Hodgman, one plane).
export function clipBelow(poly, h) {
  const out = [];
  for (let i = 0; i < poly.length; i++) {
    const p = poly[i], q = poly[(i + 1) % poly.length];
    const pin = p[1] <= h, qin = q[1] <= h;
    if (pin) out.push(p);
    if (pin !== qin) {
      const t = (h - p[1]) / (q[1] - p[1]);
      out.push([p[0] + t * (q[0] - p[0]), h]);
    }
  }
  return out;
}

export function rotate(poly, theta) {
  const c = Math.cos(theta), s = Math.sin(theta);
  return poly.map(([x, y]) => [x * c - y * s, x * s + y * c]);
}

function submerged(polysWorld, h) {
  let a = 0, mx = 0, my = 0;
  for (const poly of polysWorld) {
    const m = areaMoments(clipBelow(poly, h));
    a += m[0]; mx += m[1]; my += m[2];
  }
  return [a, mx, my];
}

// Waterplane (here: waterline segments) width and second moment about its own centroid.
function waterplane(polysWorld, h) {
  let w = 0, m1 = 0, m2 = 0;
  for (const poly of polysWorld) {
    const xs = [];
    for (let i = 0; i < poly.length; i++) {
      const p = poly[i], q = poly[(i + 1) % poly.length];
      if ((p[1] <= h) !== (q[1] <= h)) xs.push(p[0] + (h - p[1]) / (q[1] - p[1]) * (q[0] - p[0]));
    }
    xs.sort((a, b) => a - b);
    for (let i = 0; i + 1 < xs.length; i += 2) {
      const a = xs[i], b = xs[i + 1];
      w += b - a; m1 += (b * b - a * a) / 2; m2 += (b * b * b - a * a * a) / 3;
    }
  }
  const xc = w > 0 ? m1 / w : 0;
  return { width: w, inertia: m2 - w * xc * xc };
}

/**
 * Hydrostatic solve at roll angle thetaDeg (degrees, any real number).
 * Returns the heave-balanced state: waterline, B, G, GZ, draft, submerged area.
 */
export function solve(config, thetaDeg) {
  const theta = thetaDeg * DEG;
  const polys = sectionPolygons(config).map(p => rotate(p, theta));
  let total = 0, lo = Infinity, hi = -Infinity;
  for (const poly of polys) {
    total += polygonArea(poly);
    for (const p of poly) { if (p[1] < lo) lo = p[1]; if (p[1] > hi) hi = p[1]; }
  }
  const target = config.displacement;
  if (!(target > 0) || target >= total) {
    throw new Error(`displacement ${target} must be in (0, ${total.toFixed(4)}) — the section would sink`);
  }
  const yMin = lo;
  for (let i = 0; i < 60; i++) {               // bisection on the waterline height
    const mid = (lo + hi) / 2;
    if (submerged(polys, mid)[0] < target) lo = mid; else hi = mid;
  }
  const h = (lo + hi) / 2;
  const [a, mx, my] = submerged(polys, h);
  const B = [mx / a, my / a];
  const G = rotate([[0, config.cgHeight]], theta)[0];
  const wp = waterplane(polys, h);
  return {
    thetaDeg,
    waterline: h,
    draft: h - yMin,
    submergedArea: a,
    B, G,
    GZ: G[0] - B[0],
    // Metacentric height from the waterline second moment (independent of the
    // GZ finite difference): GM = I_wl/A - (yG - yB). Equals dGZ/dθ (per rad).
    GM: wp.inertia / a - (G[1] - B[1]),
    waterlineWidth: wp.width,
    polygonsWorld: polys,
  };
}

export function GZ(config, thetaDeg) { return solve(config, thetaDeg).GZ; }

export function rightingCurve(config, { from = 0, to = 180, stepDeg = 1 } = {}) {
  const out = [];
  const n = Math.round((to - from) / stepDeg);
  for (let i = 0; i <= n; i++) {
    const th = from + i * stepDeg;
    const s = solve(config, th);
    out.push({ thetaDeg: th, GZ: s.GZ, draft: s.draft, submergedArea: s.submergedArea });
  }
  return out;
}

/**
 * Equilibria in [0, 360): angles where GZ = 0.
 * stable   <=> dGZ/dθ > 0 (a small heel produces a torque back to the angle).
 * 0 and 180 are always equilibria by port/starboard symmetry; others are
 * found by sign changes on a 0.5° grid, refined by bisection, and mirrored.
 */
export function equilibria(config, { stepDeg = 0.5, eps = 1e-9 } = {}) {
  const res = [];
  const classify = th => {
    const slope = (GZ(config, th + 0.05) - GZ(config, th - 0.05)) / (0.1 * DEG);
    return { thetaDeg: th, stability: Math.abs(slope) < 1e-6 ? 'neutral' : slope > 0 ? 'stable' : 'unstable', dGZdTheta: slope };
  };
  res.push(classify(0));
  const inner = [];
  let pth = stepDeg / 2, pg = GZ(config, pth);
  for (let th = pth + stepDeg; th < 180 - stepDeg / 4; th += stepDeg) {
    const g = GZ(config, th);
    if ((pg < -eps && g > eps) || (pg > eps && g < -eps)) {
      let a = pth, b = th, ga = pg;
      for (let i = 0; i < 50; i++) {
        const m = (a + b) / 2, gm = GZ(config, m);
        if ((ga < 0) === (gm < 0)) { a = m; ga = gm; } else b = m;
      }
      inner.push((a + b) / 2);
    }
    pth = th; pg = g;
  }
  for (const th of inner) res.push(classify(th));
  res.push(classify(180));
  for (let i = inner.length - 1; i >= 0; i--) res.push(classify(360 - inner[i]));
  return res;
}

export function maxRightingArm(config, stepDeg = 0.5) {
  let best = { thetaDeg: 0, GZ: -Infinity };
  for (let th = 0; th <= 180; th += stepDeg) {
    const g = GZ(config, th);
    if (g > best.GZ) best = { thetaDeg: th, GZ: g };
  }
  return best;
}

// ---- Roll dynamics -------------------------------------------------------

export function initialState(thetaDeg = 0, omega = 0) {
  return { theta: thetaDeg * DEG, omega, t: 0, steps: 0 };
}

export function rollInertia(config) {
  return config.displacement * config.gyrationRadius * config.gyrationRadius;
}

/**
 * One deterministic time step (semi-implicit Euler, fixed dt in model units).
 * winchTorque > 0 pushes toward increasing theta. Returns a new state.
 * theta is in radians and is NOT wrapped: 2π means "turned right through".
 */
export function step(config, state, dt, winchTorque = 0) {
  const gz = solve(config, state.theta / DEG).GZ;
  const torque = -config.displacement * gz + winchTorque - config.damping * state.omega;
  const omega = state.omega + (torque / rollInertia(config)) * dt;
  const theta = state.theta + omega * dt;
  return { theta, omega, t: state.t + dt, steps: state.steps + 1 };
}

export function stateDeg(state) { return state.theta / DEG; }

// Angle folded to (-180, 180] — distance from upright.
export function foldDeg(deg) {
  let d = ((deg % 360) + 360) % 360;
  if (d > 180) d -= 360;
  return d;
}

// ---- State hashing (FNV-1a over the IEEE-754 bytes of theta, omega, t) ----

const _f64 = new Float64Array(3), _u8 = new Uint8Array(_f64.buffer);
export const HASH_SEED = 0x811c9dc5;
export function hashState(state, h = HASH_SEED) {
  _f64[0] = state.theta; _f64[1] = state.omega; _f64[2] = state.t;
  for (let i = 0; i < 24; i++) { h ^= _u8[i]; h = Math.imul(h, 0x01000193) >>> 0; }
  return h >>> 0;
}
export function hashHex(h) { return ('00000000' + (h >>> 0).toString(16)).slice(-8); }

/**
 * Run a fixed schedule. winch(state, stepIndex) -> torque. observer(state, cfg)
 * is called after every step and cannot affect the run (its return value is
 * only collected). Returns final state, chained hash of every state, observations.
 */
export function simulate(config, state, { dt = 0.02, steps = 1000, winch = null, observer = null } = {}) {
  let s = state, h = hashState(s);
  const observations = [];
  for (let i = 0; i < steps; i++) {
    const w = winch ? winch(s, i) : 0;
    s = step(config, s, dt, w);
    h = hashState(s, h);
    if (observer) { const o = observer(s, config, i); if (o !== undefined) observations.push(o); }
  }
  return { state: s, hash: hashHex(h), observations };
}
