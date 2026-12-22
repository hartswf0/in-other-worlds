// yard.js: the LEGO yard for that.html. One unit = one stud. The ground is y = 0.
// The cat, the trees and every brick are real LDraw parts (toys.py). The ground's studs and the players' hands
// are drawn here in code, to LEGO sizes, because a hand made of bricks isn't in the parts library.
import {THREE, loadKit} from './kit.js';
export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const UP = V3(0, 1, 0), std = (color, rough = .45, extra = {}) => new THREE.MeshStandardMaterial({color, roughness: rough, ...extra});
export const rng = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const SCALE = 125;   // kit.js models are in metres

// turn a link of a kit by a transform given in studs. A = scale * root, once
export class Joints {
  constructor(K) { this.K = K; this.A = new THREE.Matrix4().makeScale(SCALE, SCALE, SCALE).multiply(K.root.matrix); this.I = this.A.clone().invert(); }
  set(i, M) { const n = this.K.linkNodes[i]; n.matrix.copy(this.I).multiply(M).multiply(this.A); n.matrixWorldNeedsUpdate = true; }
}
const _r = new THREE.Matrix4(), _t = new THREE.Matrix4(), _e = new THREE.Euler();
export const turnAt = (p, rx, ry, rz, out = new THREE.Matrix4()) => out.makeTranslation(p.x, p.y, p.z).multiply(_r.makeRotationFromEuler(_e.set(rx, ry, rz))).multiply(_t.makeTranslation(-p.x, -p.y, -p.z));

// many small part meshes -> one mesh per colour, so an animal costs a few draws and not two hundred
export function bake(node) {
  node.updateWorldMatrix(true, true); const inv = new THREE.Matrix4().copy(node.matrixWorld).invert(), M = new THREE.Matrix4(), N = new THREE.Matrix3(), B = new Map(), v = V3(), G = new THREE.Group();
  node.traverse(o => {
    if (!(o.isMesh || o.isLineSegments) || o.isConditionalLine || !o.visible) return; const g = o.geometry, p = g.attributes.position, n = g.attributes.normal, ix = g.index, tot = ix ? ix.count : p.count; M.multiplyMatrices(inv, o.matrixWorld); N.getNormalMatrix(M); const flip = M.determinant() < 0;
    const mats = Array.isArray(o.material) ? o.material : [o.material], groups = g.groups.length && Array.isArray(o.material) ? g.groups : [{start: 0, count: tot, materialIndex: 0}];
    for (const q of groups) { const m = mats[q.materialIndex || 0], k = (o.isMesh ? 'm' : 'l') + m.uuid; if (!B.has(k)) B.set(k, {m, line: !o.isMesh, p: [], n: []}); const b = B.get(k), end = Math.min(q.start + q.count, tot);
      for (let i = q.start; i < end; i++) { const j0 = flip && o.isMesh ? q.start + (i - q.start) - (i - q.start) % 3 + 2 - (i - q.start) % 3 : i, j = ix ? ix.getX(j0) : j0; v.fromBufferAttribute(p, j).applyMatrix4(M); b.p.push(v.x, v.y, v.z); if (n && o.isMesh) { v.fromBufferAttribute(n, j).applyMatrix3(N).normalize(); b.n.push(v.x, v.y, v.z); } } }
  });
  for (const b of B.values()) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(b.p, 3)); if (b.n.length) g.setAttribute('normal', new THREE.Float32BufferAttribute(b.n, 3)); const o = b.line ? new THREE.LineSegments(g, b.m) : new THREE.Mesh(g, b.m); if (o.isMesh) o.castShadow = o.receiveShadow = true; G.add(o); }
  return G;
}

// ---------------------------------------------------------------- the ground: baseplates, studs, trees
const GRASS = [0x58ab41, 0x4b9f4a, 0x6ab544, 0x3f9142], PAD = [0xa3a2a4, 0xb4b3b0], AUTUMN = {g: [0x8a8f3c, 0xa8853f, 0x6f8a3a, 0xb58a4a], p: [0xb89464, 0xa9835a]}; let ground = GRASS, pad = PAD; const patchAt = (x, z, R) => { const px = Math.floor((x + 400) / 8), pz = Math.floor((z + 400) / 8), h = (px * 7919 + pz * 104729 + px * pz * 31) % 97; return Math.max(Math.abs(Math.floor(x / 8) * 8 + 4), Math.abs(Math.floor(z / 8) * 8 + 4)) < R ? pad[(px + pz) % 2] : ground[h % 4]; };
export async function makeYard(S, {lite = false, up = false} = {}) {   // up: the autumn yard of Up Back, with a shed and dirt jumps
  if (up) { ground = AUTUMN.g; pad = AUTUMN.p; }
  const G = new THREE.Group(), PADR = 16, R = lite ? 30 : 42; S.add(G);
  const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d'), hex = h => '#' + h.toString(16).padStart(6, '0');   // 64 x 64 studs to one picture, 16 px a stud
  for (let i = 0; i < 8; i++) for (let k = 0; k < 8; k++) { x.fillStyle = hex(ground[(i * 5 + k * 3 + i * k) % 4]); x.fillRect(i * 128, k * 128, 128, 128); x.strokeStyle = '#0003'; x.strokeRect(i * 128 + .5, k * 128 + .5, 127, 127); }
  for (let i = 0; i < 64; i++) for (let k = 0; k < 64; k++) { const X = i * 16 + 8, Y = k * 16 + 8; x.fillStyle = '#0002'; x.beginPath(); x.arc(X + 1, Y + 1.4, 5.4, 0, 7); x.fill(); x.fillStyle = '#fff3'; x.beginPath(); x.arc(X, Y, 4.8, 0, 7); x.fill(); }
  const far = new THREE.CanvasTexture(c); far.wrapS = far.wrapT = THREE.RepeatWrapping; far.repeat.set(420 / 64, 420 / 64); far.colorSpace = THREE.SRGBColorSpace; far.anisotropy = 4;
  const plain = new THREE.Mesh(new THREE.PlaneGeometry(420, 420).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({map: far, roughness: .6})); plain.position.y = -.05; plain.receiveShadow = true; G.add(plain);
  const pos = [], studs = []; for (let i = -R; i < R; i++) for (let k = -R; k < R; k++) if (Math.hypot(i + .5, k + .5) < R) studs.push([i + .5, k + .5]);
  const tiles = new THREE.InstancedMesh(new THREE.BoxGeometry(7.96, .4, 7.96), std(0xffffff, .5), 256), d = new THREE.Object3D(), col = new THREE.Color(); let n = 0;
  for (let i = -48; i < 48; i += 8) for (let k = -48; k < 48; k += 8) if (Math.hypot(i + 4, k + 4) < R + 3) { d.position.set(i + 4, -.2, k + 4); d.updateMatrix(); tiles.setMatrixAt(n, d.matrix); tiles.setColorAt(n++, col.set(patchAt(i + 4, k + 4, PADR))); } tiles.count = n; tiles.receiveShadow = true; G.add(tiles);
  const sg = new THREE.CylinderGeometry(.3, .3, .2, lite ? 7 : 9, 1, false); { const ix = [...sg.index.array], keep = sg.groups.filter(q => q.materialIndex < 2).flatMap(q => ix.slice(q.start, q.start + q.count)); sg.setIndex(keep); sg.clearGroups(); }
  const st = new THREE.InstancedMesh(sg, std(0xffffff, .42), studs.length); studs.forEach(([a, b], i) => { d.position.set(a, .1, b); d.updateMatrix(); st.setMatrixAt(i, d.matrix); st.setColorAt(i, col.set(patchAt(a, b, PADR))); }); st.receiveShadow = !lite; G.add(st);
  const things = {}, take = async (id, names) => { const P = await loadKit(id, {motion: false}), W = new THREE.Group(); W.scale.setScalar(SCALE); W.add(P.root); S.add(W); W.updateMatrixWorld(true); names.forEach((k, i) => { const b = bake(P.linkNodes[i]), o = new THREE.Group(), q = new THREE.Group(); q.matrixAutoUpdate = false; q.matrix.copy(P.linkNodes[i].matrixWorld); q.add(b); o.add(q); things[k] = o; }); S.remove(W); };
  await Promise.all([take('props', ['pine', 'tree', 'small', 'flowers', 'fence', 'brick']), up && take('upback', ['jet', 'plow', 'wing', 'lamp', 'jump', 'shed', 'orange', 'red', 'yellow', 'barrel'])]);
  const r = rng(77), trees = [];
  const plant = (k, X, Z, ry = r() * 6.28) => { const o = things[k].clone(true); o.position.set(X, 0, Z); o.rotation.y = ry; o.userData = {kind: k, r: k === 'flowers' ? 1 : 2.2, up: true}; G.add(o); trees.push(o); };
  for (let i = 0; i < (lite ? 16 : 26); i++) { const a = i * 2.39996 + r() * .5, q = 34 + (i % 3) * 8 + r() * 6; plant((up ? ['orange', 'red', 'pine', 'yellow'] : ['pine', 'tree', 'small', 'pine'])[i % 4], Math.sin(a) * q, Math.cos(a) * q); }
  for (let i = 0; i < 12; i++) { const a = r() * 6.28, q = 27 + r() * 9; plant('flowers', Math.round(Math.sin(a) * q), Math.round(Math.cos(a) * q)); }
  for (const s of [0, 1, 2, 3]) for (let i = -1; i <= 1; i++) { const a = s * Math.PI / 2 + .78; plant('fence', Math.sin(a) * 33 + Math.cos(a) * i * 4, Math.cos(a) * 33 - Math.sin(a) * i * 4, a); }
  const jumps = []; if (up) {
    const put = (k, X, Z, ry) => { const o = things[k].clone(true); o.position.set(X, 0, Z); o.rotation.y = ry; G.add(o); return o; };
    for (const a of [.55, 2.65, 4.75]) { const X = Math.sin(a) * 24, Z = Math.cos(a) * 24; put('jump', X, Z, a); jumps.push({x: X, z: Z, yaw: a}); }
    put('shed', -7, -43, Math.PI - .12); for (let i = 0; i < 9; i++) { const a = i * .698 + .15, X = Math.sin(a) * 30, Z = Math.cos(a) * 30; plant('barrel', X, Z); trees[trees.length - 1].userData.r = 1; }
    const clear = (t, d) => jumps.every(j => Math.hypot(j.x - t.position.x, j.z - t.position.z) > d); for (let i = trees.length - 1; i >= 0; i--) if (!clear(trees[i], 10) || Math.hypot(trees[i].position.x + 7, trees[i].position.z + 43) < 11) { G.remove(trees[i]); trees.splice(i, 1); }
  }
  // how high the ground is: 0, or somewhere on a jump (16 long, 8 wide, 3.6 high)
  const height = (X, Z) => { let h = 0; for (const j of jumps) { const dx = X - j.x, dz = Z - j.z, c = Math.cos(j.yaw), n = Math.sin(j.yaw), f = Math.abs(dx * c - dz * n), s = Math.abs(dx * n + dz * c); if (s < 5 && f < 8) h = Math.max(h, 3.6 * Math.min(1, (8 - f) / 6)); } return h; };
  let brick = null; things.brick.traverse(o => { if (o.isMesh && !brick) { o.updateWorldMatrix(true, false); brick = o.geometry.clone().applyMatrix4(o.matrixWorld); } }); brick.computeBoundingBox();
  return {G, trees, brick, things, jumps, height};
}

// ---------------------------------------------------------------- a hand built from bricks, in its player's colour
// Same 21 joints and the same frame as Hand Butter: the fingertip (or the pinch) is at the origin, fingers along +Z, back up.
const PTS = a => a.flat();
export const POSE = {
  point: PTS([[-1.3, -.3, -14.4], [.6, -.9, -12.6], [1.9, -1.5, -10.6], [1.7, -2.5, -8.2], [0, -3, -8.3], [0, 0, -9.4], [0, .1, -5.9], [0, .05, -3.2], [0, 0, -.9], [-2, .15, -9.6], [-2, -.1, -7.4], [-2, -2.3, -7.4], [-2, -2.8, -9.4], [-3.9, 0, -10], [-3.9, -.3, -7.9], [-3.9, -2.4, -7.9], [-3.8, -2.8, -9.8], [-5.6, -.3, -10.5], [-5.6, -.6, -8.7], [-5.5, -2.4, -8.7], [-5.4, -2.8, -10.2]]),
  pinch: PTS([[-1.9, 1.6, -13.4], [.2, .6, -11.8], [1.7, -.4, -9.4], [1.8, -1.4, -5.2], [.75, -.9, -1.1], [-.4, 2.2, -6.6], [-.2, 2.9, -3.7], [-.1, 1.9, -1.5], [-.5, .5, -.1], [-2.4, 2.4, -7], [-2.5, 2.8, -3.8], [-2.6, 1.6, -1.8], [-2.6, .2, -.9], [-4.2, 2.1, -7.6], [-4.4, 2.5, -4.6], [-4.5, 1.4, -2.7], [-4.6, .1, -1.8], [-5.8, 1.6, -8.5], [-6.1, 1.8, -6.3], [-6.2, 1, -4.8], [-6.3, .1, -3.9]])};
const BONES = [[1, 2, 1.8], [2, 3, 1.7], [3, 4, 1.6], [5, 6, 1.8], [6, 7, 1.8], [7, 8, 1.8], [9, 10, 1.7], [10, 11, 1.6], [11, 12, 1.5], [13, 14, 1.7], [14, 15, 1.6], [15, 16, 1.5], [17, 18, 1.6], [18, 19, 1.5], [19, 20, 1.4]];
let boxG, edgeG, studG;
export class BrickHand {
  constructor(S, color, scale = .6) {
    boxG ||= new THREE.BoxGeometry(1, 1, 1); edgeG ||= new THREE.EdgesGeometry(boxG); studG ||= new THREE.CylinderGeometry(.56, .56, .4, 14).translate(0, .2, 0);
    const G = this.G = new THREE.Group(); G.scale.setScalar(scale); G.visible = false; S.add(G); this.skin = std(color, .32); this.white = std(0xf4f4f4, .4); this.line = new THREE.LineBasicMaterial({color: 0x10131c, transparent: true, opacity: .55});
    const slab = m => { const o = new THREE.Mesh(boxG, m); o.add(new THREE.LineSegments(edgeG, this.line)); o.castShadow = true; G.add(o); return o; };
    this.bones = BONES.map(() => slab(this.skin)); this.palm = slab(this.skin); this.cuff = slab(this.white); this.arm = slab(this.skin); this.studs = Array.from({length: BONES.length + 6 + 8}, () => { const o = new THREE.Mesh(studG, this.skin); G.add(o); return o; });
    this.P = Array.from({length: 21}, (_, i) => V3(...POSE.point.slice(i * 3, i * 3 + 3))); this.Q = this.P.map(p => p.clone()); this.pos = V3(0, 40, 0); this.dir = V3(0, -1, 0); this.want = V3(0, 40, 0); this.wantDir = V3(0, -1, 0); this.k = 30; this.scale = scale; this.squash = 0; this.pin = 0; this.live = 0;
    this.M = new THREE.Matrix4(); this.a = V3(); this.b = V3(); this.c = V3(); this.u = V3();
  }
  color(c) { this.skin.color.set(c); }
  pose(pts) { for (let i = 0; i < 21; i++) this.Q[i].set(pts[i * 3], pts[i * 3 + 1], pts[i * 3 + 2]); this.live = 1; }
  pinch(u) { if (this.live > 0) return; for (let i = 0; i < 21; i++) this.Q[i].set(...[0, 1, 2].map(k => POSE.point[i * 3 + k] * (1 - u) + POSE.pinch[i * 3 + k] * u)); }
  to(p, d, k = 30) { this.want.copy(p); this.wantDir.copy(d).normalize(); this.k = k; if (!this.G.visible) { this.G.visible = true; this.pos.copy(p); this.dir.copy(this.wantDir); } }
  put(o, p, q, w, h, up) {   // a brick from p to q, its top towards `up`
    const {a, b, c, M} = this; a.copy(q).sub(p); const l = a.length() || .01; a.divideScalar(l); b.crossVectors(up, a); if (b.lengthSq() < 1e-4) b.set(1, 0, 0); b.normalize(); c.crossVectors(a, b); M.makeBasis(b, c, a); o.quaternion.setFromRotationMatrix(M); o.position.copy(p).addScaledVector(a, l / 2); o.scale.set(w, h, l + (this.gap ?? w * .12)); return c;
  }
  step(dt) {
    if (!this.G.visible) return; const e = 1 - Math.exp(-this.k * dt), f = 1 - Math.exp(-26 * dt), {G, P, Q, a, u} = this; this.live = Math.max(0, this.live - dt * 3); this.pos.lerp(this.want, e); this.dir.lerp(this.wantDir, Math.min(1, e * .6)).normalize(); P.forEach((p, i) => p.lerp(Q[i], f)); this.squash = Math.max(0, this.squash - dt * 1.2);
    G.position.copy(this.pos); G.lookAt(a.copy(this.pos).add(this.dir)); const s = this.scale; G.scale.set(s * (1 + this.squash * .5), s * (1 - this.squash * .6), s);
    let n = 0; const stud = (p, up, off, side = 0, ax = null, along = 0) => { const o = this.studs[n++]; o.position.copy(p).addScaledVector(up, off); if (ax) o.position.addScaledVector(ax, side); if (along) o.position.addScaledVector(this.a, along); o.quaternion.setFromUnitVectors(UP, up); };
    BONES.forEach(([i, j, w], k) => { const c = this.put(this.bones[k], P[i], P[j], w, w * .92, UP); stud(this.bones[k].position, c, w * .46); });
    const kn = this.k1 ||= V3(), wr = this.k2 ||= V3(); kn.copy(P[5]).add(P[17]).multiplyScalar(.5); wr.copy(P[0]).lerp(kn, .06); const pw = P[5].distanceTo(P[17]) + 2.2; u.set(0, 1, 0); this.b.copy(P[5]).sub(P[17]); this.c.copy(kn).sub(wr); u.crossVectors(this.c, this.b).normalize(); if (u.y < 0) u.negate();
    const up = this.put(this.palm, wr, kn, pw, 2.5, u).clone(), ax = V3().copy(this.b), al = V3().copy(this.a), m = this.palm.position.clone(); for (const z of [-1.7, 1.7]) for (const x of [-2, 0, 2]) { const o = this.studs[n++]; o.position.copy(m).addScaledVector(up, 1.25).addScaledVector(ax, x).addScaledVector(al, z); o.quaternion.setFromUnitVectors(UP, up); }
    const w0 = V3().copy(wr).addScaledVector(al, -.6), w1 = V3().copy(w0).addScaledVector(al, -2.4), w2 = V3().copy(w1).addScaledVector(al, -10.5); this.put(this.cuff, w1, w0, 5.8, 3.8, u); this.put(this.arm, w2, w1, 4.4, 3, u); const am = V3().copy(w1).addScaledVector(al, -4.2); for (let i = 0; i < 4; i++) for (const x of [-1.1, 1.1]) { const o = this.studs[n++]; o.position.copy(am).addScaledVector(al, 2.2 - i * 2.2).addScaledVector(up, 1.5).addScaledVector(ax, x); o.quaternion.setFromUnitVectors(UP, up); }
  }
  hide() { this.G.visible = false; }
  free() { this.G.removeFromParent(); }
}

// ---------------------------------------------------------------- loose bricks that fly, bounce and lie still
export class Bits {
  constructor(S, max = 110) { this.S = S; this.max = max; this.L = []; }
  // o: a THREE object whose origin is its middle; h: half its height
  add(o, v, {h = .5, life = 4, spin = 9, keep = false, roll = false} = {}) { this.S.add(o); if (this.L.length >= this.max) this.drop(this.L.findIndex(b => !b.keep)); const b = {o, v: v.clone(), w: V3(Math.random() - .5, Math.random() - .5, Math.random() - .5).multiplyScalar(spin * 2), h, life, keep, roll, s: o.scale.x, still: false}; this.L.push(b); return b; }
  drop(i) { if (i < 0) return; this.S.remove(this.L[i].o); this.L.splice(i, 1); }
  clear() { this.L.forEach(b => this.S.remove(b.o)); this.L = []; }
  step(dt) {
    for (let i = this.L.length - 1; i >= 0; i--) { const b = this.L[i]; b.life -= dt; if (b.life < 0 && !b.keep) { this.drop(i); continue; } if (b.life < .5 && !b.keep) b.o.scale.setScalar(b.s * Math.max(.01, b.life * 2)); if (b.still) continue;
      b.v.y -= 42 * dt; b.o.position.addScaledVector(b.v, dt); b.o.rotation.x += b.w.x * dt; b.o.rotation.y += b.w.y * dt; b.o.rotation.z += b.w.z * dt;
      if (b.o.position.y < b.h) { b.o.position.y = b.h; if (b.v.y < -3) { b.v.y *= -.38; b.v.x *= .7; b.v.z *= .7; b.w.multiplyScalar(.6); b.hit?.(); } else if (b.roll) { const k = Math.exp(-.7 * dt); b.v.set(b.v.x * k, 0, b.v.z * k); b.w.set(b.v.z / b.h, 0, -b.v.x / b.h); } else { b.v.set(b.v.x * .8, 0, b.v.z * .8); const e = b.o.rotation, k = 1 - Math.exp(-14 * dt), snap = r => r + (Math.round(r / (Math.PI / 2)) * Math.PI / 2 - r) * k; e.x = snap(e.x); e.z = snap(e.z); b.w.multiplyScalar(.7); if (b.v.lengthSq() < .3) b.still = b.w.lengthSq() < .05; } } }
  }
}
// a free copy of parts whose own middle is the origin
export function loose(objs, S) {
  const g = new THREE.Group(), box = new THREE.Box3(); objs.forEach(o => { o.updateWorldMatrix(true, false); box.expandByObject(o); }); const c = box.getCenter(V3()), size = box.getSize(V3());
  objs.forEach(o => { const q = o.clone(true); q.visible = true; q.matrixAutoUpdate = false; q.matrix.makeTranslation(-c.x, -c.y, -c.z).multiply(o.matrixWorld); g.add(q); }); return {g, c, size};
}

// ---------------------------------------------------------------- the cat, 90 LDraw parts
const HIP = [[2.5, 4, -1.5], [2.5, 4, 1.5], [-3.5, 4, -1.5], [-3.5, 4, 1.5]].map(p => V3(...p)), NECK = V3(4, 7, 0), TAIL = [0, 1, 2, 3].map(i => V3(-4.5, 7.6 + i * 2.4, 0)), MID = V3(0, 4, 0);
export class BrickCat {
  static async make(S, id = 'cat') { const K = await loadKit(id, {motion: false}); return new BrickCat(S, K); }
  constructor(S, K) {
    this.S = S; const G = this.G = new THREE.Group(), W = new THREE.Group(); W.scale.setScalar(SCALE); W.add(K.root); G.add(W); S.add(G); G.updateMatrixWorld(true); this.J = new Joints(K); this.K = K;
    this.whole = K.linkParts.map(l => l.map(o => { const p = loose([o], S); return p; }));   // every part on its own, for when it falls to pieces
    K.linkNodes.forEach(n => { const b = bake(n); [...n.children].forEach(c => { c.visible = false; }); n.add(b); });
    this.root = V3(); this.yaw = 0; this.mode = 'away'; this.t = 0; this.walk = 0; this.look = V3(); this.sq = 0; this.M = Array.from({length: 10}, () => new THREE.Matrix4()); this.B = new THREE.Matrix4(); this.hx = this.hy = 0; G.visible = false; G.scale.setScalar(.82); this.lost = 0;
  }
  // mode: away, walk, chase, crouch, leap, splat, swat, sit
  step(dt, now, {x, z, y = 0, yaw, mode, t, speed = 0, look}) {
    const {G, J, M, B} = this; G.visible = mode !== 'away'; if (!G.visible) return; G.position.set(x, y, z); G.rotation.y = yaw; this.walk += speed * dt * .62; const w = Math.sin(this.walk), run = Math.min(1, speed / 7), mv = speed > .3 ? 1 : 0; const sitting = mode === 'sit' ? Math.min(1, t * 3) : 0;
    const cr = mode === 'crouch' ? 1 : 0, sp = mode === 'splat' ? 1 : 0, lp = mode === 'leap' ? 1 : 0; this.sq += ((cr || sp ? 1 : 0) - this.sq) * (1 - Math.exp(-18 * dt)); const drop = this.sq * (sp ? 3.4 : 1.9), bob = mv * Math.abs(w) * .35 * (.4 + run), wig = cr ? Math.sin(t * 34) * .09 : 0;
    B.makeTranslation(0, bob - drop, 0).multiply(turnAt(MID, wig * .6, wig, lp ? .28 : sp ? -.1 : sitting * .42 + mv * w * .02)); J.set(0, B);
    const g = V3().copy(look).sub(G.position).applyAxisAngle(UP, -yaw); g.sub(NECK); const hy = Math.max(-1.1, Math.min(1.1, Math.atan2(-g.z, g.x))), hz = Math.max(-.6, Math.min(.5, Math.atan2(g.y, Math.hypot(g.x, g.z)))), e = 1 - Math.exp(-9 * dt); this.hx += (hy - this.hx) * e; this.hy += (hz - this.hy) * e;
    M[1].copy(B).multiply(turnAt(NECK, sp ? Math.sin(now * 30) * .1 : 0, this.hx, this.hy - sitting * .42 + (cr ? -.12 : 0))); J.set(1, M[1]);
    let T = M[2].copy(B); for (let i = 0; i < 4; i++) { T = (i ? M[2 + i] : M[2]).copy(i ? M[1 + i] : B).multiply(turnAt(TAIL[i], Math.sin(now * (cr ? 16 : 3.2) - i * .8) * (cr ? .3 : .22), 0, i ? -.16 + Math.sin(now * 1.7 - i) * .1 : .55)); J.set(2 + i, T); }
    HIP.forEach((p, i) => { const s = (i === 0 || i === 3 ? 1 : -1), front = i < 2; let a = mv * w * s * (.35 + run * .5); if (lp) a = front ? 1.35 : -1.1; if (sp) a = (front ? 1.5 : -1.5); if (cr) a = front ? .5 : -.35; if (sitting && !front) a = 1.1 * sitting; let lift = sp ? drop : cr ? drop * .55 : 0; if (mode === 'swat' && i === 0) { const u = t; a = u < .75 ? 1.5 * Math.min(1, u * 4) : 1.5 - Math.min(1, (u - .75) * 9) * 2; } J.set(6 + i, M[6 + i].makeTranslation(0, bob - lift, 0).multiply(turnAt(p, 0, sp ? s * .3 : 0, a))); });
  }
  // pieces fly off: n of them (Infinity: the whole cat)
  burst(bits, n, from = null, power = 12) {
    this.G.updateMatrixWorld(true); const all = this.whole.flatMap((l, i) => l.map(p => ({p, i}))), pick = n >= all.length ? all : Array.from({length: n}, () => all[Math.floor(Math.random() * all.length)]), m = new THREE.Matrix4(), q = V3(), s = V3(), r = new THREE.Quaternion();
    for (const {p, i} of pick) { const g = p.g.clone(true); m.copy(this.G.matrixWorld).multiply(this.J.A).multiply(this.K.linkNodes[i].matrix).multiply(this.J.I).multiply(new THREE.Matrix4().makeTranslation(p.c.x, p.c.y, p.c.z)); m.decompose(q, r, s); g.position.copy(q); g.quaternion.copy(r); g.scale.setScalar(this.G.scale.x); const v = V3().copy(q).sub(from || this.G.position).setY(0).normalize().multiplyScalar(power * (.3 + Math.random() * .8)); v.y = power * (.5 + Math.random() * .9); bits.add(g, v, {h: p.size.y / 2, life: 3.2 + Math.random() * 1.6}); }
  }
}
