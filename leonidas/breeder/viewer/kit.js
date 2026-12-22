// kit.js: shared by index.html (build + test), book.html (printed instructions) and together.html (Build Together).
// Loads one build's packed LDraw model, its steps (data/<id>.steps.json, from steps.py) and, if simulated,
// its recorded referee run (data/<id>.motion.json, from arena/record_motion.py).
import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {LDrawLoader} from 'three/addons/loaders/LDrawLoader.js';
export {THREE};

const base = new URL('.', import.meta.url).href;
const loader = new LDrawLoader(); loader.smoothNormals = true;
let mats = null;
const L2S = new THREE.Matrix4().set(.0004,0,0,0, 0,0,.0004,0, 0,-.0004,0,0, 0,0,0,1);   // LDraw LDU (-Y up) -> sim metres (Z up)
export const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

async function getText(url, onBytes) {
  const r = await fetch(new URL(url, base)); if (!r.ok) throw new Error(url + ' ' + r.status);
  if (!r.body || !onBytes) return r.text();
  const rd = r.body.getReader(); let n = 0; const parts = [];
  for (;;) { const {done, value} = await rd.read(); if (done) break; parts.push(value); n += value.length; onBytes(n); }
  return new TextDecoder().decode(await new Blob(parts).arrayBuffer());
}

// the embossed brand logo some LDraw parts carry is left off; the part itself is unchanged
function noLogo(mpd) {
  const names = []; let file = null; const L = mpd.split('\n');
  for (const l of L) { const m = /^0 FILE (.+?)\s*$/i.exec(l); if (m) file = m[1].toLowerCase(); else if (file && /^0 ~Logo "LEGO"/.test(l)) names.push(file.split(/[\\/]/).pop()); }
  return names.length ? L.filter(l => !(l[0] === '1' && names.some(n => l.trimEnd().toLowerCase().split(/[\s\\/]/).pop() === n))).join('\n') : mpd;
}

// ---------------------------------------------------------------- load
const cache = {};
export async function loadKit(id, {progress = () => {}, motion = true} = {}) {
  if (cache[id] && (!motion || cache[id].motLoaded)) return cache[id];
  if (!mats) mats = loader.preloadMaterials(new URL('data/LDConfig.ldr', base).href);
  await mats;
  let K = cache[id];
  if (!K) {
    progress('Reading the instructions');
    // all three at once. The .mpd.txt is the same file as the .mpd: GitHub Pages compresses .txt (about 6 times smaller) but not .mpd
    const mb = n => progress(`Loading LEGO parts ${(n / 1048576).toFixed(1)} MB`);
    const [info, steps, mpd] = await Promise.all([getText(`data/${id}.json`).then(JSON.parse), getText(`data/${id}.steps.json`).then(JSON.parse), getText(`data/${id}.mpd.txt`, mb).catch(() => getText(`data/${id}.mpd`, mb)).then(noLogo)]);
    progress('Sorting the bricks');
    const g = await new Promise((ok, bad) => { try { loader.parse(mpd, ok); } catch (e) { bad(e); } });
    // three (Y up) <- sim (Z up): (x, z, -y)
    const root = new THREE.Group(); root.matrixAutoUpdate = false; root.matrix.set(1,0,0,0, 0,0,1,0, 0,-1,0,0, 0,0,0,1);
    const subs = {}; g.traverse(o => { if (o.name && /^link_\d+\.ldr$/i.test(o.name)) subs[o.name.toLowerCase()] = o; });
    const linkNodes = [], linkParts = [];
    info.links.forEach((ln, i) => {
      const n = new THREE.Group(); n.matrixAutoUpdate = false; root.add(n); linkNodes.push(n);
      const conv = new THREE.Group(); conv.matrixAutoUpdate = false; conv.matrix.copy(L2S); n.add(conv);
      const sg = subs[`link_${i}.ldr`];
      if (sg) { sg.parent?.remove(sg); sg.position.set(0, 0, 0); sg.quaternion.identity(); sg.scale.set(1, 1, 1); conv.add(sg); }
      const kids = sg ? sg.children.slice() : [];
      kids.forEach(k => { k.userData.home = k.position.clone(); k.userData.link = i; });
      linkParts.push(kids);
      if (sg) sg.traverse(o => { if (o.isConditionalLine) o.visible = false; });
    });
    // custom (not LEGO) parts: magenta boxes, labelled as such everywhere
    const customs = [];
    for (const c of info.custom || []) {
      const b = c.bounds_world_m || (c.bbox_mm && c.bbox_mm.map(v => v.map(x => x / 1000))); if (!b) continue;
      const s = [0, 1, 2].map(k => b[1][k] - b[0][k]);
      const m = new THREE.Mesh(new THREE.BoxGeometry(...s), new THREE.MeshStandardMaterial({color: 0xff2bd6, transparent: true, opacity: .6}));
      m.position.set(...[0, 1, 2].map(k => (b[0][k] + b[1][k]) / 2)); m.userData = {custom: c.name, home: m.position.clone(), link: c.link || 0};
      linkNodes[c.link || 0].add(m); customs.push(m);
    }
    // check the step data against what the loader built (it keeps part lines as children, in file order)
    let mismatch = 0;
    for (const a of steps.assemblies) {
      const kids = linkParts[a.link] || [];
      for (const s of a.steps) for (let k = 0; k < s.count; k++) if (!kids[s.start + k]) mismatch++;
    }
    K = {id, info, steps, root, linkNodes, linkParts, customs, mismatch, rest: [], restInv: []};
    info.links.forEach(ln => { const T = info.link_rest_T?.[ln]; const M = new THREE.Matrix4(); if (T) M.set(...T.flat()); K.rest.push(M); K.restInv.push(M.clone().invert()); });
    cache[id] = K;
  }
  if (motion && !K.motLoaded && !K.info.static) {
    K.mot = JSON.parse(await getText(`data/${id}.motion.json`, n => progress(`Loading the test run ${(n / 1048576).toFixed(1)} MB`)));
    const nb = K.mot.ball_d.length;
    K.balls = new THREE.InstancedMesh(new THREE.SphereGeometry(.5, 20, 14), new THREE.MeshStandardMaterial({roughness: .35}), nb);
    const pal = [0xff3b5c, 0xffc21a, 0x3ba7ff, 0x2ed47a, 0xff7a1a, 0xb05cff, 0xffffff, 0xff5fb0];
    for (let i = 0; i < nb; i++) K.balls.setColorAt(i, new THREE.Color(pal[i % pal.length]));
    K.balls.visible = false; K.root.add(K.balls);
    const f = K.mot.frames; K.t0 = f[0].t; K.dur = f[f.length - 1].t;
  }
  K.motLoaded = K.motLoaded || motion;
  return K;
}

// ---------------------------------------------------------------- instructions as pages
// One page per step. A sub-assembly (a moving link) is built on its own and then joined to the main build
// ("merge" page) just before the main step that would close it in.
export function pages(K) {
  const A = K.steps.assemblies, main = A[0], out = [];
  const pushAsm = a => {
    a.steps.forEach(s => out.push({kind: s.custom ? 'custom' : 'step', asm: a.id, step: s.n, s}));
    if (a.kind === 'sub') out.push({kind: 'merge', asm: a.id, step: a.steps.length});
  };
  const M = main ? main.steps.length : 0;
  for (let n = 1; n <= M + 1; n++) {
    for (const a of A.slice(1)) if ((a.merge?.before_step ?? M + 1) === n && a.steps.length) pushAsm(a);
    if (n <= M) { const s = main.steps[n - 1]; out.push({kind: s.custom ? 'custom' : 'step', asm: main.id, step: n, s}); }
  }
  out.push({kind: 'done'});
  out.forEach((p, i) => { p.i = i; p.n = i + 1; });
  return out;
}
export const asmOf = (K, id) => K.steps.assemblies.find(a => a.id === id);

// progress state: {a0: stepsDone, a1: stepsDone, ...} and merged {a1: true}
export function stateAt(K, P, i) {
  const done = {}, merged = {};
  K.steps.assemblies.forEach(a => done[a.id] = 0);
  for (let k = 0; k < i; k++) { const p = P[k]; if (p.kind === 'step' || p.kind === 'custom') done[p.asm] = Math.max(done[p.asm], p.step); if (p.kind === 'merge') merged[p.asm] = true; }
  return {done, merged};
}

// Show the model as it is at the START of a page plus what the page adds; returns the objects the page adds.
export function arrange(K, page, st) {
  const A = K.steps.assemblies; const focus = page && page.kind !== 'done' ? page.asm : null;
  const isolate = focus && focus !== 'a0' && page.kind !== 'merge';
  const added = [];
  A.forEach(a => {
    const kids = K.linkParts[a.link] || [];
    const nDone = st.done[a.id] || 0;
    const shownSteps = a.steps.slice(0, nDone);
    const visible = new Set();
    shownSteps.forEach(s => { for (let k = 0; k < s.count; k++) visible.add(kids[s.start + k]); });
    if (page && (page.kind === 'step') && page.asm === a.id) for (let k = 0; k < page.s.count; k++) { const o = kids[page.s.start + k]; if (o) { visible.add(o); added.push(o); } }
    let on = true;
    if (isolate) on = a.id === focus;
    else if (a.id !== 'a0') on = st.merged[a.id] || (page && page.kind === 'merge' && page.asm === a.id) || !page || page.kind === 'done';
    if (!page || page.kind === 'done') { kids.forEach(o => visible.add(o)); }
    kids.forEach(o => { o.visible = on && visible.has(o); if (o.userData.home) o.position.copy(o.userData.home); });
    K.customs.filter(m => m.userData.link === a.link).forEach(m => {
      const show = on && ((page && page.kind === 'custom' && page.asm === a.id) || nDone >= a.steps.length || !page || page.kind === 'done');
      m.visible = show; if (page && page.kind === 'custom' && page.asm === a.id) added.push(m);
    });
    K.linkNodes[a.link].matrix.identity(); K.linkNodes[a.link].matrixWorldNeedsUpdate = true;
  });
  if (page && page.kind === 'merge') { const a = asmOf(K, page.asm); added.push(K.linkNodes[a.link]); }
  if (K.balls) K.balls.visible = false;
  return added;
}

// world-space box of what an assembly will be when finished (so the camera holds still through its steps)
export function asmBox(K, id) {
  const a = asmOf(K, id); const b = new THREE.Box3();
  K.root.updateMatrixWorld(true);
  const kids = K.linkParts[a.link] || [];
  const was = kids.map(o => o.visible); kids.forEach(o => o.visible = true);
  kids.forEach(o => b.expandByObject(o));
  K.customs.filter(m => m.userData.link === a.link).forEach(m => b.expandByObject(m));
  kids.forEach((o, i) => o.visible = was[i]);
  if (b.isEmpty()) b.setFromCenterAndSize(new THREE.Vector3(), new THREE.Vector3(.05, .05, .05));
  return b;
}
export function modelBox(K) { const b = new THREE.Box3(); K.steps.assemblies.forEach(a => b.union(asmBox(K, a.id))); return b; }

// ---------------------------------------------------------------- the 3D stage
export class Stage {
  constructor(el, {controls = true, preserve = false} = {}) {
    this.el = el;
    this.R = new THREE.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: preserve});
    this.R.setClearColor(0, 0); this.R.setPixelRatio(Math.min(devicePixelRatio, 2)); this.R.localClippingEnabled = true;
    el.prepend(this.R.domElement);
    const S = this.S = new THREE.Scene();
    S.add(new THREE.HemisphereLight(0xffffff, 0x8a93a6, 2.4));
    const sun = new THREE.DirectionalLight(0xffffff, 2.0); sun.position.set(1, 2, 1.4); S.add(sun);
    const fill = new THREE.DirectionalLight(0xdfe8ff, 0.9); fill.position.set(-1.5, 0.6, -1); S.add(fill);
    this.cam = new THREE.PerspectiveCamera(30, 1, 0.002, 20);
    this.cam.position.set(.3, .25, .4);
    if (controls) { this.oc = new OrbitControls(this.cam, this.R.domElement); this.oc.enableDamping = true; }
    this.tweens = []; this.ticks = [];
    this.size(); new ResizeObserver(() => this.size()).observe(el);
    const loop = now => { requestAnimationFrame(loop); this.frame(now); };
    requestAnimationFrame(loop);
  }
  size() { const w = this.el.clientWidth || 300, h = this.el.clientHeight || 200; this.R.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); }
  tween(dur, fn, delay = 0) { return new Promise(ok => this.tweens.push({t0: performance.now() + delay, dur, fn, ok})); }
  clearTweens() { this.tweens.forEach(t => { t.fn(1); t.ok(); }); this.tweens = []; }
  frame(now) {
    this.tweens = this.tweens.filter(t => { const u = Math.min(1, Math.max(0, (now - t.t0) / t.dur)); if (now < t.t0) return true; t.fn(u); if (u >= 1) { t.ok(); return false; } return true; });
    this.ticks.forEach(f => f(now));
    if (this.oc) this.oc.update();
    this.R.render(this.S, this.cam);
  }
  // point the camera at a box from a direction (kept from the current view unless given)
  fit(box, {dir = null, animate = true, pad = 1.08} = {}) {
    const c = box.getCenter(new THREE.Vector3()), r = Math.max(.01, box.getSize(new THREE.Vector3()).length() / 2);
    const target = this.oc ? this.oc.target : new THREE.Vector3();
    const d = (dir ? dir.clone() : this.cam.position.clone().sub(target)).normalize();
    const dist = r * pad / Math.sin(THREE.MathUtils.degToRad(this.cam.fov / 2)) * (this.cam.aspect < 1 ? 1 / Math.max(.55, this.cam.aspect) : 1);
    const p1 = c.clone().addScaledVector(d, dist);
    this.cam.near = dist / 100; this.cam.far = dist * 20; this.cam.updateProjectionMatrix();
    const p0 = this.cam.position.clone(), t0 = target.clone();
    if (!animate || matchMedia('(prefers-reduced-motion: reduce)').matches) { this.cam.position.copy(p1); target.copy(c); this.cam.lookAt(c); return; }
    return this.tween(600, u => { const e = 1 - Math.pow(1 - u, 3); this.cam.position.lerpVectors(p0, p1, e); target.lerpVectors(t0, c, e); if (!this.oc) this.cam.lookAt(target); });
  }
}

// ---------------------------------------------------------------- the build animation
const hlCache = new Map();
function highlight(obj, on) {
  obj.traverse(o => {
    if (!o.isMesh || !o.material) return;
    if (on) {
      if (o.userData.mat0) return; o.userData.mat0 = o.material;
      const ms = Array.isArray(o.material) ? o.material : [o.material];
      const hm = ms.map(m => { if (!hlCache.has(m)) { const c = m.clone(); if (c.emissive) { c.emissive.set(0xffd400); c.emissiveIntensity = .35; } hlCache.set(m, c); } return hlCache.get(m); });
      o.material = Array.isArray(o.material) ? hm : hm[0];
    } else if (o.userData.mat0) { o.material = o.userData.mat0; delete o.userData.mat0; }
  });
}
let arrowMat = null;
function arrow(stage, from, to, size) {
  arrowMat = arrowMat || new THREE.MeshBasicMaterial({color: 0xe0115f, transparent: true, depthTest: false});
  const dir = to.clone().sub(from), len = dir.length(); if (len < 1e-6) return null;
  const g = new THREE.Group();
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(size * .06, size * .06, len * .7, 10), arrowMat);
  shaft.position.y = len * .35; g.add(shaft);
  const head = new THREE.Mesh(new THREE.ConeGeometry(size * .16, len * .3, 14), arrowMat);
  head.position.y = len * .85; g.add(head);
  g.position.copy(from); g.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize()); g.renderOrder = 10;
  stage.S.add(g); return g;
}
// parts fall into place one after another, glowing, with an arrow showing where they go
export async function animateIn(stage, K, objs, {merge = false} = {}) {
  stage.clearTweens();
  (stage._arrows || []).forEach(a => stage.S.remove(a)); stage._arrows = [];
  if (!objs.length) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const box = new THREE.Box3(); objs.forEach(o => box.expandByObject(o));
  const big = box.getSize(new THREE.Vector3()).length() || .02;
  const lift = merge ? Math.max(.03, big * .9) : Math.max(.025, Math.min(.06, big * .6));
  const up = new THREE.Vector3(0, 1, 0), side = new THREE.Vector3(1, .6, .4).normalize();
  const jobs = objs.map((o, k) => {
    highlight(o, true);
    const isNode = !o.userData.home;   // a whole sub-assembly (link node) joining the main build
    const parent = o.parent; parent.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(parent.matrixWorld).invert();
    const offW = (merge ? side : up).clone().multiplyScalar(lift);
    let endW;
    if (isNode) { const bb = new THREE.Box3().expandByObject(o); endW = bb.getCenter(new THREE.Vector3()); }
    else endW = o.getWorldPosition(new THREE.Vector3());
    const startW = endW.clone().add(offW);
    const offLocal = startW.clone().applyMatrix4(inv).sub(endW.clone().applyMatrix4(inv));
    const a = !reduce && (k < 6 || merge) ? arrow(stage, startW.clone().addScaledVector(merge ? side : up, lift * .1), endW.clone().addScaledVector(merge ? side : up, lift * .35), Math.max(.012, Math.min(.03, big * .25))) : null;
    if (a) stage._arrows.push(a);
    return {o, home: isNode ? null : o.userData.home.clone(), isNode, offLocal, delay: reduce ? 0 : Math.min(k, 14) * (merge ? 0 : 110)};
  });
  const set = (j, u) => {
    const e = 1 - Math.pow(1 - u, 3), r = 1 - e;
    if (j.isNode) { j.o.matrix.makeTranslation(j.offLocal.x * r, j.offLocal.y * r, j.offLocal.z * r); j.o.matrixWorldNeedsUpdate = true; }
    else j.o.position.copy(j.home).addScaledVector(j.offLocal, r);
  };
  jobs.forEach(j => set(j, reduce ? 1 : 0));
  if (reduce) { setTimeout(() => jobs.forEach(j => highlight(j.o, false)), 900); return; }
  await Promise.all(jobs.map(j => stage.tween(merge ? 900 : 520, u => set(j, u), j.delay)));
  setTimeout(() => { jobs.forEach(j => highlight(j.o, false)); (stage._arrows || []).forEach(a => stage.S.remove(a)); stage._arrows = []; }, 700);
}

// ---------------------------------------------------------------- part pictures for the callouts
let thumbR = null, thumbS = null, thumbC = null;
const thumbCache = new Map();
export function partThumb(K, ref, color, px = 160) {
  const key = ref + '|' + color + '|' + px; if (thumbCache.has(key)) return thumbCache.get(key);
  let src = null;
  for (const kids of K.linkParts) { src = kids.find(o => (o.name || '').toLowerCase() === String(ref).toLowerCase() && String(o.userData.colorCode) === String(color)) || kids.find(o => (o.name || '').toLowerCase() === String(ref).toLowerCase()); if (src) break; }
  if (!src) { thumbCache.set(key, null); return null; }
  if (!thumbR) {
    thumbR = new THREE.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: true}); thumbR.setClearColor(0, 0);
    thumbS = new THREE.Scene(); thumbS.add(new THREE.HemisphereLight(0xffffff, 0x8a93a6, 2.6));
    const l = new THREE.DirectionalLight(0xffffff, 1.8); l.position.set(1, 2, 1.5); thumbS.add(l);
    thumbC = new THREE.PerspectiveCamera(25, 1, .1, 100000);
  }
  thumbR.setSize(px, px, false);
  const c = src.clone(true); c.position.set(0, 0, 0); c.quaternion.identity(); c.visible = true;
  c.traverse(o => { o.visible = !o.isConditionalLine; if (o.userData.mat0) { o.material = o.userData.mat0; } });
  const holder = new THREE.Group(); holder.rotation.x = Math.PI; holder.add(c);   // LDraw -Y up -> three +Y up
  thumbS.add(holder); holder.updateMatrixWorld(true);
  const b = new THREE.Box3().setFromObject(holder), ctr = b.getCenter(new THREE.Vector3()), r = Math.max(1, b.getSize(new THREE.Vector3()).length() / 2);
  const d = r / Math.sin(THREE.MathUtils.degToRad(12.5)) * 1.05;
  thumbC.position.copy(ctr).add(new THREE.Vector3(-1, .9, 1.25).normalize().multiplyScalar(d)); thumbC.near = d / 50; thumbC.far = d * 4; thumbC.updateProjectionMatrix(); thumbC.lookAt(ctr);
  thumbR.render(thumbS, thumbC);
  const url = thumbR.domElement.toDataURL('image/png');
  thumbS.remove(holder);
  thumbCache.set(key, url); return url;
}

// short, printed-instructions style name for a part ("Brick 1 x 2", "Technic Axle 4")
export function partName(desc, ref) {
  let d = (desc || '').replace(/^[~=_|]+/, '').replace(/\s+/g, ' ').trim();
  if (!d) d = String(ref).replace(/\.dat$/i, '');
  return d.length > 34 ? d.slice(0, 32) + '…' : d;
}
// the call word a builder shouts for a part (Wittgenstein's builders, PI §2)
export function callWord(desc) {
  const d = (desc || '').toLowerCase();
  const W = [['gear', 'GEAR'], ['axle', 'AXLE'], ['pin', 'PIN'], ['beam', 'BEAM'], ['liftarm', 'BEAM'], ['slope', 'SLOPE'], ['tile', 'TILE'],
    ['plate', 'PLATE'], ['brick', 'BRICK'], ['wheel', 'WHEEL'], ['tyre', 'WHEEL'], ['motor', 'MOTOR'], ['hub', 'HUB'], ['sub-model', 'PART'], ['bush', 'PIN'], ['connector', 'PIN']];
  for (const [k, w] of W) if (d.includes(k)) return w;
  return 'PART';
}
export function inventory(K) {
  const agg = new Map();
  for (const a of K.steps.assemblies) for (const s of a.steps) for (const p of s.parts) {
    const k = p.id + '|' + p.color; if (!agg.has(k)) agg.set(k, {...p, qty: 0}); agg.get(k).qty += p.qty;
  }
  return [...agg.values()].sort((x, y) => (x.desc || '').localeCompare(y.desc || '') || String(x.color).localeCompare(String(y.color)));
}

// ---------------------------------------------------------------- the recorded referee run
const tmpM = new THREE.Matrix4(), tq = new THREE.Quaternion(), tq2 = new THREE.Quaternion(), tp = new THREE.Vector3(), tp2 = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1), dummy = new THREE.Object3D();
export function showWhole(K) {
  K.linkParts.forEach(kids => kids.forEach(o => { o.visible = true; if (o.userData.home) o.position.copy(o.userData.home); }));
  K.customs.forEach(m => m.visible = true);
}
export function pose(K, time) {
  if (!K.mot) return null;
  const f = K.mot.frames; let lo = 0, hi = f.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (f[m].t <= time) lo = m; else hi = m; }
  const a = f[lo], b = f[hi]; const u = b.t > a.t ? Math.min(1, Math.max(0, (time - a.t) / (b.t - a.t))) : 0;
  K.linkNodes.forEach((n, i) => {
    const A = a.L[i], B = b.L[i]; if (!A) return;
    tp.set(A[0], A[1], A[2]).lerp(tp2.set(B[0], B[1], B[2]), u);
    tq.set(A[4], A[5], A[6], A[3]); tq2.set(B[4], B[5], B[6], B[3]); tq.slerp(tq2, u);
    tmpM.compose(tp, tq, one); n.matrix.multiplyMatrices(tmpM, K.restInv[i]); n.matrixWorldNeedsUpdate = true;
  });
  K.balls.visible = true;
  for (let i = 0; i < a.B.length; i++) {
    const p = a.B[i], q = b.B[i];
    if (Math.hypot(p[0], p[1], p[2]) > .35 || a.S[i] === 2) { dummy.position.set(0, 0, 0); dummy.scale.setScalar(0); }
    else { dummy.position.set(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, p[2] + (q[2] - p[2]) * u); dummy.scale.setScalar(K.mot.ball_d[i]); }
    dummy.updateMatrix(); K.balls.setMatrixAt(i, dummy.matrix);
  }
  K.balls.instanceMatrix.needsUpdate = true;
  return a;
}
export function runSummary(K) {
  if (!K.mot) return {text: K.info.note || 'Not simulated.', tone: 'none'};
  const c = K.mot.commands_log;
  if (K.mot.kind === 'rig') { const h = c.filter(x => x.outcome === 'home').length; return {text: `Test rig: ${h} of ${c.length} pulses reached the stop.`, tone: h === c.length && c.length ? 'good' : 'bad'}; }
  const n = c.length, ones = c.filter(x => x.outcome === 'one').length, jams = c.filter(x => x.outcome === 'jam').length, dbl = c.filter(x => x.outcome === 'double').length;
  const pl = K.mot.payload && K.mot.payload !== 'P1' ? ` (payload ${K.mot.payload})` : '';
  return {text: `${ones} of ${n} turns gave exactly one ball${pl}` + (jams ? `, ${jams} jammed` : '') + (dbl ? `, ${dbl} gave two` : '') + '.', tone: jams || !n ? 'bad' : ones === n ? 'good' : 'mixed'};
}
