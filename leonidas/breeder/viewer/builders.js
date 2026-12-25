// builders.js: The Builders, from the point of view of the LEGO.
//
// You are the brick. You lie on a table. Somebody's giant hand calls your word, or just points: THIS.
// You fall out of the sky towards the place it points at: THERE. You click in, and for the first time you
// can say it yourself: HERE. Then you look up and the next brick is already coming down on top of you.
// This is Wittgenstein's builders' game (Philosophical Investigations §2-§9) seen by the slab: teaching by
// pointing (§6), the bare call (§2), number words and a colour sample (§8), and this / there (§8-9).
//
// What you build is the real machine, part by part, in instruction order (data/<id>.steps.json). At the end
// it runs its recorded physics simulation and you ride one of the simulated gumballs through it.
// No menus. The page opens playing; touch it and you are steering; let go and it plays on.
// With friends (party.js) one of you is the giant hand and the rest fall together.
import {THREE, loadKit, pages, asmOf, asmBox, callWord, inventory, showWhole, pose} from './kit.js';
import {smallFace, setMouth} from './face.js';
import {makeParty} from './party.js';
import {makeSky, makeTable, makeHand, makeCat, Eyes, Sparks, Band} from './world.js';

const $ = id => document.getElementById(id), V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V3(0, 1, 0);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, u) => a + (b - a) * u, ss = (a, b, x) => { const u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u); };
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, qs = new URLSearchParams(location.search), MANUAL = qs.has('manual');
let seed = 20261222; const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const SCALE = 125;   // 1 stud = 1 unit

// ---------------------------------------------------------------- the machine
const BUILDS = await fetch('data/builds.json').then(r => r.json()).then(b => b.filter(d => !d.dish)).catch(() => []);
const order = [...BUILDS].sort((a, b) => (a.pieces || 0) - (b.pieces || 0)).filter(b => (b.pieces || 0) > 20).map(b => b.id);
const ID = BUILDS.some(b => b.id === qs.get('id')) ? qs.get('id') : BUILDS.some(b => b.id === 'refwheel') ? 'refwheel' : order[0], INFO = BUILDS.find(b => b.id === ID) || {};
$('hint').textContent = 'waking up…';
const K = await loadKit(ID, {motion: false});
const S = new THREE.Scene(), W = new THREE.Group(); W.scale.setScalar(SCALE); W.add(K.root); S.add(W); W.updateMatrixWorld(true);
const heavy = (INFO.pieces || 0) > 320;
const R = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: MANUAL, powerPreference: 'high-performance'}); let PR = MANUAL ? 1 : Math.min(devicePixelRatio, heavy ? 1.4 : 1.8);
R.setPixelRatio(PR); R.shadowMap.enabled = !heavy; R.shadowMap.type = THREE.PCFSoftShadowMap; $('stage').append(R.domElement);
const cam = new THREE.PerspectiveCamera(70, 1, .06, 900);
let aspect = 1; const size = () => { const w = innerWidth, h = innerHeight; R.setSize(w, h, false); aspect = cam.aspect = w / h; }; size(); addEventListener('resize', size);

const P = pages(K), INV = inventory(K), keyOf = o => `${(o.name || '').toLowerCase()}|${o.userData.colorCode}`, DESC = new Map(INV.map(q => [`${String(q.id).toLowerCase()}|${q.color}`, q])), wordOf = k => callWord(DESC.get(k)?.desc || '');
const M0 = asmBox(K, 'a0'), mainC = M0.getCenter(V3()), GROUND = M0.min.y, siteR = Math.max(M0.max.x - M0.min.x, M0.max.z - M0.min.z) / 2;
K.root.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = !heavy; } });
K.linkParts.forEach(kids => kids.forEach(o => { o.updateMatrix(); o.userData.hm = o.matrix.clone(); o.matrixAutoUpdate = false; o.visible = false; }));
K.customs.forEach(m => { m.updateMatrix(); m.userData.hm = m.matrix.clone(); m.matrixAutoUpdate = false; m.visible = false; }); K.linkNodes.forEach(n => n.userData.hm = new THREE.Matrix4());
const cssOf = o => { let c = '#888'; o.traverse(m => { if (c === '#888' && m.isMesh) { const q = Array.isArray(m.material) ? m.material[0] : m.material; if (q?.color) c = '#' + q.color.getHexString(); } }); return c; };

// move a part (or a whole sub-assembly) by a world-space transform on top of where it belongs
const mA = new THREE.Matrix4(), mB = new THREE.Matrix4(), mI = new THREE.Matrix4(), qA = new THREE.Quaternion(), eA = new THREE.Euler(), ONE = V3(1, 1, 1);
function about(c, off, rx, ry, rz, s = 1, out = mA) { out.compose(V3(c.x + off.x, c.y + off.y, c.z + off.z), qA.setFromEuler(eA.set(rx, ry, rz, 'YXZ')), V3(s, s, s)); return out.multiply(mB.makeTranslation(-c.x, -c.y, -c.z)); }
function xf(o, M) { const PW = o.parent.matrixWorld; o.matrix.copy(PW).invert().multiply(M).multiply(PW).multiply(o.userData.hm); o.matrixWorldNeedsUpdate = true; }
function home(o) { o.matrix.copy(o.userData.hm); o.matrixWorldNeedsUpdate = true; }
const boxOf = objs => { const b = new THREE.Box3(); objs.forEach(o => b.expandByObject(o)); return b; };

// sub-assemblies are built beside the machine, on a coaster, and then fall in whole
const bench = {}, coasters = []; let bn = 0;
K.steps.assemblies.filter(a => a.kind === 'sub').forEach(a => {
  const b = asmBox(K, a.id), c = b.getCenter(V3()), side = bn++ % 2 ? -1 : 1, at = V3(mainC.x + side * (siteR + 9), GROUND + 1.1, mainC.z + 3);
  const off = V3(at.x - c.x, at.y - b.min.y, at.z - c.z), n = K.linkNodes[a.link]; bench[a.id] = {off, at, n}; xf(n, mA.makeTranslation(off.x, off.y, off.z));
  if (bn <= 2) { const co = new THREE.Mesh(new THREE.CylinderGeometry(6.4, 6.4, 1.1, 48), new THREE.MeshStandardMaterial({color: 0xc99b62, roughness: 1})); co.position.set(at.x, GROUND + .55, at.z); co.receiveShadow = true; S.add(co); coasters.push(co); }
}); W.updateMatrixWorld(true);

// ---------------------------------------------------------------- the list of calls
const N = P.reduce((n, p) => n + (p.kind === 'step' ? p.s.count : 0), 0), CALLS = [], stageOf = f => f < .15 ? 0 : f < .32 ? 1 : f < .62 ? 2 : 3;
{ let done = 0; const heard = new Set();
  for (const p of P) {
    const a = p.asm && asmOf(K, p.asm);
    if (p.kind === 'merge') CALLS.push({kind: 'merge', asm: a, objs: [K.linkNodes[a.link]], n: 0, st: 3, word: 'THIS', hero: true, f: done / N, count: (K.linkParts[a.link] || []).length});
    else if (p.kind === 'custom') CALLS.push({kind: 'custom', asm: a, objs: K.customs.filter(m => m.userData.link === a.link), n: 0, st: 0, word: 'PART', f: done / N});
    else if (p.kind === 'step') { const objs = K.linkParts[a.link].slice(p.s.start, p.s.start + p.s.count);
      for (let i = 0; i < objs.length;) { const st = stageOf(done / N), key = keyOf(objs[i]); let n = 1; if (st > 0) while (i + n < objs.length && n < 5 && keyOf(objs[i + n]) === key) n++;
        const word = wordOf(key); CALLS.push({kind: 'part', asm: a, objs: objs.slice(i, i + n), key, n, st, word, css: cssOf(objs[i]), teach: !heard.has(word), f: done / N}); heard.add(word); i += n; done += n; } }
  }
  // which calls you live through yourself; the rest rain down around you while you sit in the wall
  const parts = CALLS.filter(c => c.kind === 'part'), every = Math.max(2, parts.length / 21); let acc = every;
  CALLS.forEach((c, i) => { if (c.kind === 'part') { acc++; if (c.teach || acc >= every || i === CALLS.length - 1) { c.hero = true; acc = 0; } } });
  parts[parts.length - 1].hero = true;
  const H = CALLS.filter(c => c.hero && c.kind === 'part'); [.3, .55, .8].forEach((f, i) => { const c = H[Math.floor(H.length * f)]; if (c) c.cat = i % 2 ? -1 : 1; });
}

// ---------------------------------------------------------------- the world
const sky = makeSky(S, !heavy); makeTable(S, GROUND, siteR); const hand = makeHand(); S.add(hand.G);
const cat = makeCat(S, GROUND, siteR + 52), eyes = new Eyes(S), sparks = new Sparks(S), band = new Band(), face = smallFace($('face'), .06);
const addMat = (c, o, extra = {}) => new THREE.MeshBasicMaterial({color: c, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, ...extra});
const beam = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 60, 32, 1, true).translate(0, 30, 0), new THREE.ShaderMaterial({transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: {a: {value: 0}}, vertexShader: 'varying float y; void main(){ y=position.y/60.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying float y; uniform float a; void main(){ gl_FragColor=vec4(1.,.82,.2,a*pow(1.-y,2.2)); }'})); S.add(beam);
const ringG = new THREE.RingGeometry(.9, 1, 56).rotateX(-Math.PI / 2), mark = new THREE.Mesh(ringG, new THREE.MeshBasicMaterial({color: 0xffd21a, transparent: true, depthTest: false, side: THREE.DoubleSide, fog: false})), you = new THREE.Mesh(new THREE.RingGeometry(.5, .72, 40).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({color: 0xffffff, transparent: true, depthTest: false, fog: false})), wave = new THREE.Mesh(ringG, new THREE.MeshBasicMaterial({color: 0xffffff, transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false}));
mark.renderOrder = you.renderOrder = 9; S.add(mark, you, wave); wave.visible = mark.visible = you.visible = beam.visible = false;
const CAND = [0xff3b5c, 0xffc21a, 0x3ba7ff, 0x2ed47a, 0xff7a1a, 0xb05cff], TR = 9, trail = new THREE.InstancedMesh(new THREE.SphereGeometry(.62, 20, 14), new THREE.MeshStandardMaterial({roughness: .2, emissive: 0xffffff, emissiveIntensity: .08}), TR), dum = new THREE.Object3D(); trail.frustumCulled = false; for (let i = 0; i < TR; i++) trail.setColorAt(i, new THREE.Color(CAND[i % 6])); trail.visible = false; S.add(trail);
const ghostM = new THREE.MeshBasicMaterial({color: 0xffd21a, transparent: true, opacity: .34, depthTest: false, depthWrite: false, fog: false});
const all = K.linkParts.flat(), byKey = new Map(); all.forEach(o => { if (!byKey.has(keyOf(o))) byKey.set(keyOf(o), o); });
const tint = new Map(), ghostIn = c => { if (!tint.has(c)) { const m = ghostM.clone(); m.color.set(c); m.opacity = .5; tint.set(c, m); } return tint.get(c); };
function floatOf(o, ghost, gm = ghostM) {   // a free copy of a part, for the yard, the sky and the ghost
  o.parent.updateWorldMatrix(true, false); const g = new THREE.Group(), c = o.clone(true), PW = o.parent.matrixWorld.clone(); g.matrixAutoUpdate = false; c.matrix.copy(o.userData.hm); c.matrixAutoUpdate = false; c.visible = true; g.add(c); g.matrix.copy(PW); S.add(g); g.updateMatrixWorld(true);
  if (ghost) c.traverse(m => { if (m.isMesh) { m.material = gm; m.castShadow = m.receiveShadow = false; m.renderOrder = 8; } else if (m.isLine) m.visible = false; });
  const b = new THREE.Box3().setFromObject(g), ctr = b.getCenter(V3()), sz = b.getSize(V3());
  return {g, sz, r: Math.max(sz.x, sz.z) / 2, set(p, rx = 0, ry = 0, rz = 0, s = 1) { about(ctr, V3(p.x - ctr.x, p.y - ctr.y, p.z - ctr.z), rx, ry, rz, s).multiply(PW); g.matrix.copy(mA); g.matrixWorldNeedsUpdate = true; }, free() { S.remove(g); }};
}
{ const ks = [...byKey.values()];   // the yard: more of the same parts, lying about like hills
  for (let i = 0; i < (heavy ? 14 : 26); i++) { const f = floatOf(ks[Math.floor(rnd() * ks.length)]), a = rnd() * 6.283, d = siteR + 15 + rnd() * 26, ry = rnd() * 6.283, x = mainC.x + Math.sin(a) * d * 1.25, z = mainC.z + Math.cos(a) * d * .8; f.set(V3(x, GROUND + f.sz.y / 2, z), 0, ry, 0); if (Object.values(bench).some(b => Math.hypot(b.at.x - x, b.at.z - z) < 12)) f.free(); } }

// ---------------------------------------------------------------- what a brick thinks
const FIRST = {HUB: 'I’m the brain. Please don’t drop me.', PLATE: 'I’m thin. But I hold.', BRICK: 'I’m a brick. I was moulded for this.', MOTOR: 'I was born to spin.', GEAR: 'I have teeth. I use them gently.', AXLE: 'I’m long, and I go through things.', PIN: 'Small. But try it without me.', TILE: 'I’m smooth. Nobody ever stands on me.', PART: 'I don’t have a name. It pointed, so I went.', BEAM: 'I have holes. That’s my whole personality.', SLOPE: 'I’m the one that isn’t square.', WHEEL: 'Round. I’m round!'};
const SEAT = ['Click. So that is what my studs are for.', 'I can’t move. I’ve never been so happy.', 'Somebody shouted a word, and I flew. Is that what it means?', 'Oh. Here comes somebody else.', 'Nobody says what we’re building. The hand just points.', 'I used to be anything. Now I’m this.', 'There’s somebody standing on me. We’ll get along.', 'The ones below are humming.', 'That cat is looking at me in particular.', 'We’re getting tall.', 'From in here the sky is a small square.', 'It doesn’t say our names any more. It says THIS.', 'I think we’re a wall.', 'No. I think we’re a box.', 'Something down there is waiting to turn.', 'What if we’re a smile?', 'Goodnight, sky.', 'One more. I can feel it.'];
let seatI = 0, thT = 0; const think = (t, d = 2.6) => { $('think').textContent = t; $('think').style.opacity = 1; thT = T + d; };
let voice = false;
function speak(t, giant) { if (band.muted || !voice || !('speechSynthesis' in window)) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t.toLowerCase()); u.pitch = giant ? .1 : 2; u.rate = giant ? .72 : 1.25; u.volume = giant ? 1 : .8; speechSynthesis.speak(u); } catch {} }
function shout(t, c, mid) { const e = $('call'); e.replaceChildren(); if (c?.st === 2 && c.css && t) { const s = document.createElement('span'); s.className = 'sw'; s.style.background = c.css; e.append(s); } e.append(t); e.classList.toggle('mid', !!mid || t.length > 9); e.classList.remove('go'); void e.offsetWidth; if (t) e.classList.add('go'); }
const tags = {}; function tag(id, at, t = null) { tags[id] = {at, t0: T, dur: t}; }
const pv = V3(); function toScreen(p) { pv.copy(p).project(cam); return {x: (pv.x + 1) / 2 * innerWidth, y: (1 - pv.y) / 2 * innerHeight, ok: pv.z < 1}; }

// ---------------------------------------------------------------- state
let T = 0, state = 'wake', sT = 0, ci = -1, C = null, ts = 1, stopT = 0, shake = 0, kick = 0, placed = 0, score = 0, streak = 0, best = 0, perfects = 0, sweets = 0, human = false, touchT = -99, dragging = false, slam = false, hitA = 0, swayR = 0, jig = 0, wT = 9;
const g = V3(0, 0, -1), right = V3(1, 0, 0), seat = V3(mainC.x, GROUND + 1.1, mainC.z + siteR + 9), off = V3(), tgt = V3(), vel = V3(), camP = seat.clone(), camL = mainC.clone(), wantP = V3(), wantL = V3(); let camK = 8, fov = 74, wantF = 74;
let decoys = [], floaters = [], ghost = null, got = [], picked = false, Hh = 30, spin = 0, spinV = 0, S0 = V3(), Lp = {}, landQ = '', bonkFrom = V3(), queue = [], raining = [], callAt = 0, benchFrom = null, runT = 0, myEyes = null, mySeat = null;
const setG = (x, z) => { g.set(x, 0, z).normalize(); right.crossVectors(g, UP).normalize(); };
const hud = () => { $('score').textContent = score.toLocaleString('en'); $('streak').textContent = streak > 1 ? `×${Math.min(8, streak)} streak` : ''; const f = placed / N; $('bar').firstChild.style.width = f * 100 + '%'; setMouth(face, .04 + .96 * f, false); $('face').style.background = `hsl(${60 + f * 45} ${50 + f * 30}% ${72 - f * 8}%)`; band.layer = f <= 0 ? 0 : 1 + Math.floor(f * 4.99); };
const go = s => { state = s; sT = 0; };
const hint = t => { if ($('hint').textContent !== t) $('hint').textContent = t; };

function measure(c) {   // where this call belongs, in the world as it is now
  c.objs.forEach(home); W.updateMatrixWorld(true); c.box = boxOf(c.objs); c.c = c.box.getCenter(V3()); const s = c.box.getSize(V3()); c.r = Math.max(s.x, s.z) / 2; c.top = c.box.max.y; c.hy = s.y / 2;
}
function settle(c, quiet) {   // it is part of the machine now
  if (c.done) return c.box; c.done = true; c.objs.forEach(o => { home(o); o.visible = true; }); placed += c.n; const last = c.objs[c.objs.length - 1];
  if (c.kind === 'merge') eyes.drop(c.asm.id);
  else if (!quiet || c.objs.length < 3) { const b = c.objs.length > 1 ? new THREE.Box3().setFromObject(last) : c.box; if (eyes.cover(c.box, c.asm.id) && !quiet) thT = Math.min(thT, T); const e = eyes.add(b, c.asm.id); if (c.eye) e.col = c.eye; return b; }
  else eyes.cover(c.box, c.asm.id);
  return c.box;
}

// ---------------------------------------------------------------- one brick's life: look up, be called, fall, click
function nextHero() {
  queue = []; ci++; while (ci < CALLS.length && !CALLS[ci].hero) queue.push(CALLS[ci++]);
  C = CALLS[ci] || null; line(); if (C) prep(); go('look');
}
function line() { raining = []; const gap = queue.length ? Math.min(.2, 1.5 / queue.length) : 0; queue.forEach((c, i) => raining.push({c, t0: .12 + i * gap, on: false}));
  callAt = queue.length ? Math.min(1.7, .35 + queue.length * gap) : .45; picked = false; shout(''); trail.visible = false; }
function prep(s0) {
  {   // turn towards the middle of the work, but never spin right round
    if (C.kind === 'merge') { C.objs.forEach(home); W.updateMatrixWorld(true); C.box = boxOf(C.objs); measure(C); benchFrom = bench[C.asm.id].off.clone(); xf(C.objs[0], mA.makeTranslation(benchFrom.x, benchFrom.y, benchFrom.z)); } else { benchFrom = null; measure(C); }
    const want = V3(C.c.x - seat.x, 0, C.c.z - seat.z); if (want.length() < 3) want.copy(g); want.normalize(); want.addScaledVector(V3(0, 0, -1), .75); const a0 = Math.atan2(g.x, -g.z); let da = Math.atan2(want.x, -want.z) - a0; da = Math.atan2(Math.sin(da), Math.cos(da)); const a1 = a0 + clamp(da, -.9, .9); setG(Math.sin(a1), -Math.cos(a1));
    if (s0) { setG(0, -1); Hh = s0.y; S0 = V3(s0.x, 0, s0.z); off.copy(s0); } else { Hh = 30; S0 = right.clone().multiplyScalar((rnd() - .5) * 16).addScaledVector(g, 3 + rnd() * 5); off.set(S0.x, Hh, S0.z); }
    if (!benchFrom) C.objs.forEach(o => { o.visible = false; });
    decoys.forEach(d => d.f.free()); decoys = [];
    if (C.kind === 'part' && !s0) { const same = q => String(q.color) === C.key.split('|')[1]; let pool = INV.filter(q => `${String(q.id).toLowerCase()}|${q.color}` !== C.key && byKey.has(`${String(q.id).toLowerCase()}|${q.color}`)); if (C.st <= 1) pool = pool.filter(q => callWord(q.desc) !== C.word); else if (C.st === 2) pool = pool.filter(q => !(callWord(q.desc) === C.word && same(q)));
      pool.sort((a, b) => ((callWord(b.desc) === C.word) + same(b) + rnd() * .5) - ((callWord(a.desc) === C.word) + same(a) + rnd() * .5)); pool.slice(0, 2).forEach((q, i) => { const f = floatOf(byKey.get(`${String(q.id).toLowerCase()}|${q.color}`)); f.g.visible = false; decoys.push({f, side: i ? 1 : -1, p: V3()}); }); }
  }
}
const stoneAt = (o = off) => V3(C.c.x + o.x, C.c.y + o.y, C.c.z + o.z);
const place = (rx, ry, rz) => { const M = about(C.c, off, rx, ry, rz).clone(); C.objs.forEach(o => xf(o, M)); if (myEyes) { myEyes.a.copy(myEyes.a0).applyMatrix4(M); myEyes.b.copy(myEyes.b0).applyMatrix4(M); } };
function growEyes() {   // you have eyes too; they look where you are going
  const o = C.kind === 'merge' ? null : C.objs[C.objs.length - 1], b = o ? new THREE.Box3().setFromObject(o) : C.box; myEyes = eyes.add(b, 'me'); myEyes.a0 = myEyes.a.clone(); myEyes.b0 = myEyes.b.clone(); myEyes.pop = 1; myEyes.keep = 1; myEyes.look = V3(C.c.x, C.top, C.c.z); if (party.on) myEyes.col = C.eye = party.eyeCol(); }
function answer(right_) { if (picked) return; picked = true; if (right_ === true) { score += 50; pts('+50 THAT’S ME', stoneAt()); band.tick(6); hud(); } else if (right_ === false) { pts('not you!', stoneAt()); band.bonk(); } become(); }
function become() {
  C.objs.forEach(home); W.updateMatrixWorld(true); growEyes(); go('become'); band.whoosh(.55, true); kick = 1; decoys.forEach(d => d.v = V3((rnd() - .5) * 10, 14 + rnd() * 8, -6)); $('think').style.opacity = 0;
  const u = C.f; spin = (Math.floor(rnd() * 2) * 2 - 1) * (Math.PI * (.5 + (rnd() < .5 ? 0 : .5))); if (benchFrom) spin *= .5; if (party.on) spin = Math.PI; spinV = 0; slam = false; vel.set(0, 0, 0); got = Array(TR).fill(false); tgt.set(S0.x, 0, S0.z);
  Lp = {a: (rnd() < .5 ? -1 : 1) * (2 + rnd() * (2.5 + u * 3)), b: (rnd() - .5) * (2 + u * 5), w: 1 + (rnd() < u ? 1 : 0)}; if (C.cat) Lp = {a: 7.5 * C.cat, b: 0, w: 1}; else if (party.on) Lp.a *= .5;
  floaters.forEach(f => f.f.free()); floaters = []; const nf = party.on || C.cat || u < .22 ? 0 : u < .5 ? 2 : 4, ks = [...byKey.values()].filter(o => { const d = DESC.get(keyOf(o)); return d && !/hub|baseplate/i.test(d.desc || ''); });
  for (let i = 0; i < nf; i++) { const f = floatOf(ks[Math.floor(rnd() * ks.length)]), uu = .2 + (i + .5) / nf * .58, q = lat(uu), s = i % 2 ? 1 : -1; if (f.r > 4.5) { f.free(); continue; } floaters.push({f, u: uu, p: q.addScaledVector(right, s * (3.3 + f.r * .8)).addScaledVector(g, (rnd() - .5) * 2), r: 1.3 + f.r * .8, ph: rnd() * 6, hit: false}); }
  ghost?.g && ghost.free(); ghost = null; const gs = C.objs.slice(0, 5).map(o => { const save = o.matrix.clone(); home(o); W.updateMatrixWorld(true); const f = floatOf(o, true); o.matrix.copy(save); return f; }); ghost = {g: 1, free() { gs.forEach(f => f.free()); }};
  for (let i = 0; i < TR; i++) { const u = .1 + i / TR * .8; const q = lat(u); got[i] = {p: V3(C.c.x + q.x, C.c.y + Hh * (1 - u), C.c.z + q.z), u, on: true}; }
}
function lat(u) { const k = Math.pow(1 - u, 1.4), e = C.cat ? Math.exp(-Math.pow((u - .5) / .2, 2)) : Math.sin(Math.PI * u) * Math.cos(Math.PI * (Lp.w - 1) * u); return V3(S0.x, 0, S0.z).multiplyScalar(k).addScaledVector(right, Lp.a * e).addScaledVector(g, Lp.b * Math.sin(Math.PI * u) * (1 - u)); }
function pts(t, at) { $('tPts').textContent = t; $('tPts').style.color = /BONK|OOF|SWIPED|not you/.test(t) ? '#ff8a70' : ''; tag('tPts', at.clone(), .9); }
function oof(msg, dir) { if (streak > 1) pts(msg + ' streak lost', stoneAt()); else pts(msg, stoneAt()); streak = 0; hitA = 1; shake = 1; band.bonk(); spinV = 14; vel.addScaledVector(dir, 26); tgt.addScaledVector(dir, 4.5); stopT = .06; hud(); if (navigator.vibrate && voice) navigator.vibrate(60); }
function land() {
  const d = Math.hypot(off.x, off.z), slamB = slam ? 50 : 0; landQ = d < .7 ? 'PERFECT' : d < 2.3 ? 'CLICK' : 'BONK';
  if (landQ === 'BONK') { streak = 0; bonkFrom.copy(off); shake = .8; band.bonk(); go('bonk'); pts('BONK', C.c); think('Ow. Not there. THERE.', 1.4); hud(); return; }
  if (landQ === 'PERFECT') { perfects++; streak++; } else streak = Math.max(1, streak); best = Math.max(best, streak);
  const p = ((landQ === 'PERFECT' ? 100 : 50) + slamB) * Math.min(8, Math.max(1, streak)); score += p; pts(`${slam ? 'SLAM ' : ''}${landQ} +${p}`, V3(C.c.x, C.top + 2.4, C.c.z)); click();
}
function click() {
  eyes.drop('me'); myEyes = null; const b = settle(C); mySeat = eyes.list[eyes.list.length - 1]; stopT = landQ === 'PERFECT' ? .09 : .05; shake = landQ === 'PERFECT' ? .75 : .45; if (slam) shake *= 1.5; jig = 1; wT = 0; wave.position.set(C.c.x, C.top + .1, C.c.z); wave.userData.r = C.r; if (party.on) party.home = true, party.landedMe(landQ === 'PERFECT' ? 2 : 1);
  sparks.burst(V3(C.c.x, C.top, C.c.z), landQ === 'PERFECT' ? 34 : 14, slam ? 13 : 9, C.css ? [C.css, '#ffffff', '#ffd21a'] : CAND); band.slow(false); band.click(streak, landQ === 'PERFECT'); C.objs.forEach((o, i) => i && band.tap(i * .06));
  tag('tHere', V3(C.c.x, C.top + 1.2, C.c.z), 1.0); speak('Here!', false); shout(''); ghost?.free(); ghost = null; floaters.forEach(f => f.f.free()); floaters = [];
  b.getCenter(seat); seat.y = b.max.y + 1.0; if (!calm) { $('face').classList.add('pop'); after(.25, () => $('face').classList.remove('pop')); } hud();
  hand.away(cam.position); go('sit');
  const cc = C; after(.55, () => state === 'over' || think(cc.kind === 'merge' ? `I’m not one brick any more. I’m ${cc.count}.` : cc.teach && FIRST[cc.word] && cc.f < .8 ? FIRST[cc.word] : SEAT[Math.min(SEAT.length - 1, Math.floor(placed / N * (SEAT.length - 3)) + (seatI++ % 3))], 2.5));
}
let jobs = []; const after = (s, f) => jobs.push({t: T + s, f});

// ---------------------------------------------------------------- your hands on it
const el = R.domElement; let px = 0, py = 0, moved = 0, downT = 0;
const touch = () => { human = true; touchT = T; voice = true; band.wake(); };
el.addEventListener('pointerdown', e => { touch(); try { el.setPointerCapture(e.pointerId); } catch {} px = e.clientX; py = e.clientY; moved = 0; downT = performance.now(); dragging = true;
  if (party.iAmHand) { party.point(px, py, true, 'touch'); return; }
  if (state === 'look' && C && sT > callAt) { const me = toScreen(stoneAt(benchFrom && sT < 9 ? benchFrom : off)), d0 = Math.hypot(me.x - px, me.y - py); let bad = null; for (const d of decoys) { const q = toScreen(d.p); if (Math.hypot(q.x - px, q.y - py) < Math.min(80, d0)) bad = d; } if (!bad && d0 < 150) answer(true); else if (bad) answer(false); } });
el.addEventListener('pointermove', e => { if (party.iAmHand) { if (dragging || e.pointerType === 'mouse') party.point(e.clientX, e.clientY, dragging, e.pointerType); return; } if (!dragging) return; touchT = T; const dx = e.clientX - px, dy = e.clientY - py; px = e.clientX; py = e.clientY; moved += Math.abs(dx) + Math.abs(dy); if (state === 'dive') steer(dx, dy); });
const steer = (dx, dy) => { const d = cam.position.distanceTo(stoneAt()), k = 2 * d * Math.tan(cam.fov * Math.PI / 360) / innerHeight * 1.25; tgt.addScaledVector(right, dx * k).addScaledVector(g, -dy * k * 1.25); const l = Math.hypot(tgt.x, tgt.z); const L = party.on ? 34 : 17; if (l > L) tgt.multiplyScalar(L / l); };
const doSlam = () => { if (state === 'dive' && !slam) { slam = true; kick = 1.3; band.whoosh(.35, false); } };
addEventListener('pointerup', () => { if (party.iAmHand) { if (dragging) party.point(px === party.P.x ? px : party.P.x, party.P.y, false, party.P.src); dragging = false; return; } if (dragging && moved < 12 && performance.now() - downT < 260 && sT > .25) doSlam(); dragging = false; });
const keys = {}; addEventListener('keydown', e => { keys[e.key] = 1; if (/Arrow| |[wasd]/.test(e.key)) { touch(); if (e.key === ' ') { if (state === 'look') answer(null); else doSlam(); e.preventDefault(); } } }); addEventListener('keyup', e => { keys[e.key] = 0; });
const SON = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z" fill="currentColor"/><path d="M15.5 9a4.2 4.2 0 010 6M18 6.5a8 8 0 010 11"/></svg>', SOFF = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z" fill="currentColor"/><path d="M16 9.5l5 5M21 9.5l-5 5"/></svg>';
$('mute').innerHTML = band.muted ? SOFF : SON; $('mute').onclick = () => { band.wake(); band.mute(!band.muted); $('mute').innerHTML = band.muted ? SOFF : SON; };
addEventListener('pointerdown', () => { voice = true; band.wake(); }, {capture: true});
document.addEventListener('visibilitychange', () => { band.on = !document.hidden; last = performance.now(); });

// ---------------------------------------------------------------- the clock
const tipDir = V3(), v1 = V3(), v2 = V3();
function step(dt) {
  T += dt; { const due = jobs.filter(j => j.t <= T); if (due.length) { jobs = jobs.filter(j => j.t > T); due.forEach(j => j.f()); } } if (T > thT) $('think').style.opacity = 0;
  let sdt = dt; if (stopT > 0) { stopT -= dt; sdt = 0; } sT += sdt; const f = placed / N; if (human && !dragging && T - touchT > 5) human = false;
  camK = 8; wantF = 72;
  ACT[state](sdt, dt); party.step(dt);
  // the others, raining down around you
  for (const r of raining) { const u = (sT0() - r.t0) / .4; if (u < 0 || r.done) continue; if (!r.on) { r.on = true; measure(r.c); r.c.objs.forEach(o => o.visible = true); } const e = Math.min(1, u); r.c.objs.forEach((o, i) => xf(o, about(r.c.c, V3(0, 22 * (1 - e * e) + i * .6 * (1 - e), 0), 0, (1 - e) * 2.4, 0))); if (u >= 1) { r.done = true; settle(r.c, true); band.tap(0); sparks.burst(V3(r.c.c.x, r.c.top, r.c.c.z), 4, 5, [r.c.css || '#fff', '#ffffff']); jig = Math.max(jig, .35); const b = r.c.box; if (state === 'look' && seat.x > b.min.x - .3 && seat.x < b.max.x + .3 && seat.z > b.min.z - .3 && seat.z < b.max.z + .3 && b.max.y + 1 > seat.y) seat.y = b.max.y + 1; hud(); } }
  // camera
  const e = 1 - Math.exp(-camK * dt); camP.lerp(wantP, e); camL.lerp(wantL, 1 - Math.exp(-camK * 1.15 * dt)); kick *= Math.exp(-3.2 * dt); shake *= Math.exp(-6 * dt); fov += ((wantF + (calm ? 0 : kick * 16)) - fov) * (1 - Math.exp(-9 * dt));
  cam.position.copy(camP); const sh = calm ? 0 : shake * .55; cam.position.x += (Math.sin(T * 91) + Math.sin(T * 57)) * .5 * sh; cam.position.y += Math.sin(T * 83) * sh; if (cam.position.y < GROUND + .5) cam.position.y = GROUND + .5;
  cam.up.set(0, 1, 0); v1.copy(camL).sub(cam.position); if (Math.hypot(v1.x, v1.z) < .35 * v1.length()) cam.up.copy(g).multiplyScalar(v1.y < 0 ? 1 : -1).lerp(UP, .35).normalize(); cam.lookAt(camL); cam.rotateZ((calm ? 0 : swayR) + (calm ? 0 : Math.sin(T * 77) * shake * .02));
  cam.fov = 2 * Math.atan(Math.tan(fov * Math.PI / 360) * (aspect < .85 ? Math.min(1.45, .74 / aspect) : 1)) * 180 / Math.PI; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  jig *= Math.exp(-5 * dt); W.scale.y = SCALE * (1 - (calm ? 0 : Math.sin(T * 48) * jig * .008));
  sky.set(skyP(f, dt), T, cam.position); hand.step(dt, T); if (!autoHand) hand.G.visible = false; cat.st.want = state === 'wake' ? -17 : cat.up ?? mix(-12, 6, f); cat.step(dt, T, catLook(), happy); sparks.step(dt);
  const look = state === 'dive' || state === 'become' ? stoneAt() : state === 'look' && C ? stoneAt() : party.lookAt() || cam.position; eyes.step(dt, T, look, state === 'sit' || state === 'look' ? mySeat : null);
  wT += dt; wave.visible = wT < .5; if (wave.visible) { wave.scale.setScalar(wave.userData.r + wT * 26); wave.material.opacity = 1 - wT / .5; }
  hitA *= Math.exp(-4 * dt); $('hit').style.opacity = hitA; $('rush').style.opacity = calm ? 0 : clamp((state === 'dive' ? (slam ? .75 : .12 + ss(.2, .9, 1 - off.y / Hh) * .22) : state === 'become' ? .5 : 0) * (ts < .7 ? .2 : 1));
  for (const id of ['tThis', 'tThere', 'tHere', 'tPts']) { const q = tags[id], n = $(id); if (!q) { n.style.opacity = 0; continue; } const age = T - q.t0; if (q.dur && age > q.dur) { delete tags[id]; continue; } const at = typeof q.at === 'function' ? q.at() : q.at; if (!at) { delete tags[id]; continue; } const s = toScreen(at), pop = age < .16 ? 1.7 - age / .16 * .7 : 1; n.style.opacity = !s.ok ? 0 : q.dur ? clamp((q.dur - age) * 4) : 1; const hw = n.offsetWidth / 2 * pop; n.style.transform = `translate(${clamp(s.x, hw + 6, innerWidth - hw - 6)}px,${clamp(s.y - (q.dur ? age * 34 : 0), 90, innerHeight - 90)}px) translate(-50%,-50%) scale(${pop})`; }
}
const sT0 = () => party.on ? T - waveT : state === 'look' ? sT : 99, skyP = (() => { let p = 0; return (f, dt) => p += (f - p) * Math.min(1, dt * 1.5); })();
let happy = false; const catLook = () => rideBall || party.lookAt() || (C && state !== 'look' && state !== 'wake' ? stoneAt() : cam.position); let rideBall = null;

const lid = u => { $('lidT').style.transform = `translateY(${-104 * clamp(u)}%)`; $('lidB').style.transform = `translateY(${104 * clamp(u)}%)`; };
const ACT = {
  wake(dt) {   // eyes open, on the table. The hand comes out of the sky and points at you.
    wantP.copy(seat); wantP.y = GROUND + 1.2; wantL.set(mainC.x, GROUND + 5.5, mainC.z - 10); camK = sT < .1 ? 99 : 5; wantF = 74;
    lid(ss(.3, .75, sT) * .34 - ss(.85, 1.05, sT) * .28 + ss(1.15, 1.75, sT) * .94); if (sT > 1.15 && !this.w2) { this.w2 = 1; think('I’m a brick. I’m lying on a table.', 1.6); }
    if (sT > 1.7) { v1.copy(cam.position).addScaledVector(v2.set(-.06, -.08, -1), 4.4); tipDir.set(-.62, -.62, 1); hand.to(v1, tipDir, 5.5); wantL.set(cam.position.x, cam.position.y + 1.2, cam.position.z - 10); }
    if (sT > 2.45 && !tags.tThis && !this.w1) { this.w1 = 1; shout('THIS'); speak('This.', true); band.boom(); shake = .5; think('Me?', 1.3); }
    if (sT > 3.7) { lid(1); hand.away(cam.position); ci = -1; nextHeroFirst(); }
    if (human && sT > 1.3 && sT < 2.4 && dragging) sT = 2.4;
  },
  look(dt) {   // sitting in the wall. First your neighbours arrive. Then, up in the sky, somebody is being called.
    wantP.copy(seat); const far = V3(seat.x + g.x * 12, seat.y + 1.2, seat.z + g.z * 12), t = sT - callAt; if (!C) { wantL.copy(far); if (sT > callAt + .3) finale(); return; }
    const s = benchFrom ? V3(C.c.x + benchFrom.x, C.c.y + benchFrom.y, C.c.z + benchFrom.z) : stoneAt(); wantL.copy(far).lerp(s, ss(-.12, .3, t)); camK = 7; wantF = party.on ? mix(76, C.kind === 'merge' ? 60 : 64, ss(.05, .5, t)) : mix(76, benchFrom ? 58 : clamp(2 * Math.atan((C.r + 5.5) / 30) * 57.3, 26, 52), ss(.05, .5, t));
    if (!benchFrom && t > -.25) { C.objs.forEach(o => o.visible = true); place(Math.sin(T * 1.7) * .22, T * .9, 0); const sp = 5.5 + C.r; decoys.forEach((d, i) => { d.f.g.visible = true; d.p.copy(s).addScaledVector(right, d.side * (sp + d.f.r)).add(V3(0, Math.sin(T * 2 + i * 2) * .5, 0)); d.f.set(d.p, Math.sin(T * 1.4 + i) * .22, T * -.8 + i, 0); }); }
    const points = C.st >= 2 || C.teach || C.kind === 'merge' || picked || party.on;
    if (t > -.2) { const d = v2.copy(right).multiplyScalar(-.55).addScaledVector(UP, benchFrom ? -.95 : -.5).addScaledVector(g, benchFrom ? -.1 : -.45).normalize(); v1.copy(s).addScaledVector(d, -(C.hy * .6 + Math.min(C.r, 2.4) * .5 + 1.1)); if (!points) v1.addScaledVector(d, -7).add(V3(0, 6, 0)); hand.to(v1, d, 8); }
    if (t > 0 && !C.said) { C.said = true; const num = C.n > 1 ? C.n + ' ' : ''; const txt = C.kind === 'merge' ? 'THIS' : C.st === 3 ? num + 'THIS' : num + C.word + (C.teach ? '' : '!'); shout(txt, C); speak(txt, true); band.boom(); if (points) tag('tThis', () => state === 'look' && C.st < 3 && C.kind !== 'merge' ? stoneAt() : null); if (C.cat) { cat.up = 9; band.meow(true); } if (C.f > .16 && C.teach && C.st < 2) think('A new word.', 1); }
    if (t > (C.cat && !party.on ? 1.35 : 1.15)) answer(null);
  },
  become(dt) {   // you ARE that brick now
    const u = clamp(sT / .55), s0 = benchFrom || off, s = benchFrom ? V3().copy(benchFrom).lerp(V3(S0.x, Hh, S0.z), ss(0, 1, u)).add(V3(0, Math.sin(u * Math.PI) * 6, 0)) : V3(S0.x, Hh, S0.z); off.copy(s); place(0, spin + (1 - u) * 1.5, 0);
    decoys.forEach(d => { d.p.addScaledVector(d.v, dt); d.f.set(d.p, T * 3, T * 2, 0, 1 - u * .9); }); chase(.0); camK = 9; pointThere(); showSocket(u); trailDraw();
    if (u >= 1) { decoys.forEach(d => d.f.free()); decoys = []; off.set(S0.x, Hh, S0.z); if (party.on && !party.told(ci)) { shout('WHERE?'); think('Where? Watch the hand.', 1.6); } else if (C.st >= 2) { shout(C.kind === 'merge' || C.st === 3 ? 'THERE!' : 'THERE!'); speak('There!', true); band.boom(); } else shout(''); tag('tThere', () => state === 'dive' && off.y > 7 && knows() ? V3(C.c.x, C.top + 1.5, C.c.z) : null); go('dive'); after(.9, () => shout('')); if (C.cat) { after(.15, () => { shout(C.cat > 0 ? 'CAT! DODGE →' : '← DODGE! CAT!', null, true); band.meow(true); }); after(1.5, () => shout('')); } }
  },
  dive(dt, rdt) {
    let u = 1 - off.y / Hh; const d = Math.hypot(off.x, off.z), near = off.y < 6.5 && d < 2.3; ts += ((near && !slam && !calm ? .4 : 1) - ts) * (1 - Math.exp(-12 * rdt)); band.slow(ts < .75); const q = dt * ts, know = knows(), hp = party.on && party.held(ci);
    if (hp) {   // somebody has picked you out of the sky
      if (!heldT) { heldT = T; think('It’s GOT me!', 1.6); band.whoosh(.4, true); shake = .4; } off.lerp(v1.set(hp[0] - C.c.x, hp[1] - C.c.y, hp[2] - C.c.z), 1 - Math.exp(-12 * dt)); vel.set(0, 0, 0); tgt.set(off.x, 0, off.z); slam = false; place(Math.sin(T * 9) * .15, spin * .5 + Math.sin(T * 5) * .3, Math.cos(T * 8) * .15); chase(clamp(u)); camK = 9; showSocket(know ? 1 : 0); trailDraw(); hint('the hand has you'); return; }
    if (heldT) { heldT = 0; band.whoosh(.4, false); kick = 1; }
    if (party.on && !know && u > .52) party.selfTold(ci);
    if (!human && !know) { tgt.set(S0.x * .6 + Math.sin(T * 1.7) * 5, 0, S0.z * .6 + Math.cos(T * 1.3) * 4); }
    else if (!human) { const a = lat(Math.min(1, u + .05)); tgt.set(a.x, 0, a.z); if (u > .56 && !C.cat && ci % 3 === 1) doSlam(); if (u > .82) tgt.set(0, 0, 0); }
    const kx = (keys.ArrowRight || keys.d ? 1 : 0) - (keys.ArrowLeft || keys.a ? 1 : 0), ky = (keys.ArrowUp || keys.w ? 1 : 0) - (keys.ArrowDown || keys.s ? 1 : 0); if (kx || ky) { touchT = T; human = true; tgt.addScaledVector(right, kx * 15 * q).addScaledVector(g, ky * 15 * q); }
    if (near) tgt.multiplyScalar(Math.exp(-3.2 * q));   // studs pull towards studs
    const tw = C.kind === 'merge' && party.on ? party.steerTogether(human ? [tgt.x, tgt.z] : null) : null, tx = tw ? tw[0] : tgt.x, tz = tw ? tw[1] : tgt.z;
    if (party.on && C.kind !== 'merge' && off.y > 3) { const bd = party.bumps(stoneAt(), C.r); if (bd) { vel.addScaledVector(bd, 20); tgt.addScaledVector(bd, 2.2); pts('BUMP!', stoneAt()); shake = .35; spinV = 9; band.tap(0); } }
    vel.x += ((tx - off.x) * 150 - vel.x * 22) * q; vel.z += ((tz - off.z) * 150 - vel.z * 22) * q; off.x += vel.x * q; off.z += vel.z * q;
    const v = (slam ? 46 : mix(9, 13.5 + C.f * 5, ss(0, .5, u))); const y0 = off.y; off.y = Math.max(0, off.y - v * q); u = 1 - off.y / Hh;
    spinV *= Math.exp(-3 * q); const face_ = spin * (1 - ss(.12, .62, u)) + (spinV * .12) * Math.sin(T * 20), side = vel.dot(right), fw = vel.dot(g); place(clamp(-fw * .022, -.4, .4) * g.z * -1 * (off.y > 1 ? 1 : 0), face_, clamp(-side * .022, -.45, .45) * (off.y > 1 ? 1 : 0)); swayR += (clamp(-side * .006, -.13, .13) - swayR) * .1;
    const me = stoneAt(); let gi = 0; for (const b of got) { gi++; if (!b.on || me.y > b.p.y) continue; b.on = false; if (Math.hypot(me.x - b.p.x, me.z - b.p.z) < 1.7 + Math.min(1.2, C.r * .4)) { sweets++; score += 10 * Math.min(8, Math.max(1, streak)); band.tick(gi); sparks.burst(b.p, 5, 5, [CAND[(gi - 1) % 6]]); hud(); } }
    for (const w of floaters) { const y = C.c.y + Hh * (1 - w.u); w.f.set(v1.set(C.c.x + w.p.x, y, C.c.z + w.p.z), T * 1.3 + w.ph, T * .9, 0); if (!w.hit && me.y <= y) { w.hit = true; v2.set(off.x - w.p.x, 0, off.z - w.p.z); if (v2.length() < w.r + .5) oof('OOF!', v2.normalize()); } }
    if (C.cat) { paw(C, u); if (!C.hitc && !C.shoo && u > .48 && u < .56) { if (pawHits(C, u, off)) { oof('SWIPED!', v2.copy(right).multiplyScalar(C.cat).clone()); think('The cat got me!', 1.4); } else { score += 200; pts('DODGED THE CAT +200', me); band.tick(9); sparks.burst(me, 16, 9, CAND); hud(); } } }
    chase(u); camK = slam ? 15 : 10; pointThere(u); showSocket(1); trailDraw();
    hint(!know ? 'where? watch the hand' : human ? 'drag to steer · tap to SLAM' : 'it plays itself · drag to be the brick');
    if (y0 > 0 && off.y <= 0) { ts = 1; heldT = 0; mark.visible = you.visible = beam.visible = false; trail.visible = false; cat.paw.visible = false; cat.up = undefined; swayR = 0; delete tags.tThere; band.slow(false); land(); }
  },
  bonk(dt) {   // wrong place: you bounce, and the hand picks you up and shows you again
    const u = clamp(sT / .85), e = ss(.45, .95, u); off.set(bonkFrom.x * (1 - e), Math.sin(clamp(u / .8) * Math.PI) * 5, bonkFrom.z * (1 - e)); place(0, Math.sin(u * 14) * (1 - u) * .8, 0); chase(1); v2.set(.2, -1, -.25).normalize(); hand.to(v1.copy(stoneAt()).add(V3(0, C.hy + 1, 0)), v2, 12);
    if (u >= 1) { off.set(0, 0, 0); score += 10; pts('+10', C.c); landQ = 'CLICK'; click(); }
  },
  sit(dt) {   // HERE. Your eyes settle in at the height of your own studs.
    wantP.copy(seat); wantL.set(seat.x + g.x * 12, seat.y + 1.5, seat.z + g.z * 12); camK = 6.5; wantF = 78; hint(''); if (sT > .72) party.on ? go('wait') : nextHero();
  },
  wait(dt) {   // you are home (or you have just arrived). Watch the others come down.
    const q = party.lookAt(); if (party.home) { wantP.copy(seat); wantP.y += 1.6; wantP.z += 4.5; wantL.set(seat.x + g.x * 12, seat.y + 2.5, seat.z + g.z * 12); if (q) wantL.lerp(q, .75); wantF = 76; } else { const v = party.handView(); wantP.copy(v.p).lerp(v.l, .22); wantL.copy(q || v.l).lerp(v.l, .4); wantF = 62; } camK = 4; lid(1); if (!q || sT > .3) hint(party.W ? '' : party.joining ? 'looking for your friends…' : 'here they come');
  },
  over(dt) {   // you are the hand: the whole table from above
    const v = party.handView(); wantP.copy(v.p); wantL.copy(v.l); camK = 3.2; wantF = 58; lid(1); hint(T - party.P.t > 4 ? 'move your hand · or a finger · or the mouse' : party.P.src === 'cam' ? 'point: THERE · pinch a brick to catch it' : 'point: THERE · press on a brick to catch it');
  },
  awake(dt) { const a = -.6 + sT * .33, d = siteR * 2.6 + 9; wantP.set(mainC.x + Math.sin(a) * d, M0.max.y + 7, mainC.z + Math.cos(a) * d); wantL.copy(mainC); wantF = 58; camK = 2.6; hand.away(cam.position); if (ride) { runT = Math.min(ride.t0, runT + dt); pose(K, runT); } if (sT > 3.4 && (ride || noRide)) { if (ride) startRide(); else youEnd(); } },
  ride(dt) {   // now you are the gumball: this path is one ball's own path in the recorded simulation
    runT += dt * (sT < .4 ? .3 : .85); const end = runT >= ride.t1; if (end) runT = ride.t1; pose(K, runT); K.balls.getMatrixAt(ride.b, mI); v1.setFromMatrixPosition(mI).applyMatrix4(K.root.matrixWorld);
    if (v1.length() < 200) rideBall.copy(v1); wantP.copy(rideBall).add(V3(ride.out.x * 3.6 + .8, 3.0, ride.out.z * 3.6 + 1.4)); wantL.copy(rideBall); camK = 7; wantF = 74; ringBall(); clearView(); ballEyes(v1.copy(rideBall).add(ride.out));
    if (sT > 1.7 && !ride.s1) { ride.s1 = 1; think('It’s round in here. Something is turning.', 2.2); } if (end) startOut();
  },
  out(dt) {   // out of the hole and across the table
    runT = Math.min(K.dur, runT + dt); pose(K, runT); const u = sT, x = Math.min(1, u / 2.3), roll = 1 - Math.pow(1 - x, 2.2), fall = Math.min(1, u / .32), y = mix(ride.from.y, GROUND + 1, fall * fall) + (u > .32 ? Math.abs(Math.sin((u - .32) * 6.2)) * 2.6 * Math.exp(-(u - .32) * 2.4) : 0); if (u > .32 && !ride.b1) { ride.b1 = 1; band.click(3, true); shake = .4; sparks.burst(rideBall, 24, 9, CAND); tag('tHere', () => rideBall.clone().add(V3(0, 2.2, 0)), 1.2); speak('Here!', false); happy = true; band.meow(false); }
    rideBall.set(ride.from.x + ride.out.x * 13 * roll, y, ride.from.z + ride.out.z * 13 * roll); ballEyes(cam.position); sweet.position.copy(rideBall); sweet.rotation.x += dt * 9 * (1 - x); wantP.copy(rideBall).add(V3(ride.out.x * 9 + 2, 3.4, ride.out.z * 9 + 5)); wantL.copy(rideBall).lerp(mainC, .3); wantF = 66; camK = 3.4; if (u > 3) youEnd();
  },
  you(dt) {   // and the finger turns round and points out of the page
    if (K.mot && (ride || noRide)) { runT += dt; if (runT > K.dur) runT = K.t0; pose(K, runT); }
    const a = .5 + Math.sin(sT * .16) * .5, d = siteR * 2.7 + 11; if (sT < 4.6) { wantP.set(mainC.x + 4, M0.max.y + 5, mainC.z + d); wantL.set(mainC.x, mainC.y + 4, mainC.z); v2.set(cam.position.x - mainC.x, 0, cam.position.z - mainC.z).normalize(); v1.copy(cam.position).addScaledVector(v2, -7).add(V3(-1.1, 1, 0)); if (sT > .5) hand.to(v1, tipDir.copy(v2).add(V3(-.6, -.5, 0)), 5); if (sT > 1.35 && !this.y1) { this.y1 = 1; shout('YOU'); speak('You.', true); band.boom(); shake = .5; think('You were every one of us.', 3); endUI(); } camK = 3.5; }
    else { if (this.y1 === 1) { this.y1 = 2; shout(''); think(noRide ? (K.mot ? 'We tried it in the simulation, and nothing came out. We jammed. Still: look at us.' : 'Look at us. We’re all in here.') : 'It’s a smile machine. We were a smile all along.', 5); hand.away(cam.position); } wantP.set(mainC.x + Math.sin(a) * d, M0.max.y + 7, mainC.z + Math.cos(a) * d); wantL.copy(mainC); camK = 1.4; } wantF = 60;
  }
};
function nextHeroFirst() { nextHero(); callAt = .15; seat.y = GROUND + 1.2; }
function chase(u) { const s = stoneAt(), r = Math.min(C.r, 7), D = 5 + r * 1.45, U = 4.2 + r * .95 + C.hy, w = ss(.55, 1, u); wantP.copy(s).addScaledVector(g, -D * mix(.82, 1.1, w)).addScaledVector(UP, U * mix(1.25, .85, w)); wantP.y = Math.max(wantP.y, C.top + 3); wantL.copy(s).lerp(v1.copy(C.c), mix(.42, .3, w)).addScaledVector(g, mix(2.4, .6, w)); wantF = mix(76, 60, w); }
function pointThere(u = 0) { if (party.on) return; const d = v2.copy(right).multiplyScalar(-.62).addScaledVector(UP, -.62).addScaledVector(g, -.42).normalize(), back = 2.6 + C.r * .7 + ss(.62, .85, u) * 16; hand.to(v1.set(C.c.x, C.top, C.c.z).addScaledVector(d, -back), d, 7); }
function showSocket(a) { if (!knows()) a = 0; if (!a) { beam.visible = mark.visible = you.visible = false; ghostM.opacity = 0; return; } const p = 1 + Math.sin(T * 9) * .07; beam.visible = mark.visible = true; beam.position.set(C.c.x, C.top, C.c.z); beam.scale.set(Math.max(1.1, C.r * .9), .5, Math.max(1.1, C.r * .9)); const near = state === 'dive' ? 1 - ss(.6, .92, 1 - off.y / Hh) : 1; beam.material.uniforms.a.value = .34 * a * (.12 + .88 * near); mark.position.set(C.c.x, C.top, C.c.z); mark.scale.setScalar((C.r + 1.1) * p); mark.material.opacity = a * (.35 + .65 * near); ghostM.opacity = (.2 + Math.sin(T * 9) * .1) * a * (.45 + .55 * near); you.visible = state === 'dive'; you.position.set(C.c.x + off.x, C.top + .02, C.c.z + off.z); const ok = Math.hypot(off.x, off.z) < .7; you.material.color.set(ok ? 0x5dff8a : 0xffffff); you.scale.setScalar(1.5); }
function trailDraw() { trail.visible = true; got.forEach((b, i) => { dum.position.copy(b.p); dum.position.y += Math.sin(T * 4 + i) * .15; dum.scale.setScalar(b.on ? 1 : 0); dum.updateMatrix(); trail.setMatrixAt(i, dum.matrix); }); trail.instanceMatrix.needsUpdate = true; }

// ---------------------------------------------------------------- the machine wakes up
let ride = null, noRide = false, sweet = null; const xr = new Map();
function xray() { K.customs.forEach(m => { m.material = m.material.clone(); m.material.opacity = .1; m.material.depthWrite = false; }); K.linkParts[0].forEach(o => o.traverse(m => { if (!m.material) return; const ms = Array.isArray(m.material) ? m.material : [m.material], x = ms.map(q => { if (!xr.has(q)) { const c = q.clone(); c.transparent = true; c.opacity = m.isMesh ? .15 : .1; c.depthWrite = false; xr.set(q, c); } return xr.get(q); }); m.userData.solid = m.material; m.castShadow = false; m.material = Array.isArray(m.material) ? x : x[0]; })); }
function solid() { K.root.traverse(m => { if (m.userData.solid) { m.material = m.userData.solid; delete m.userData.solid; } }); }
async function finale() {
  C = null; go('awake'); coasters.forEach(c => S.remove(c)); showWhole(K); K.linkNodes.forEach(home); K.linkParts.flat().forEach(home); placed = N; hud(); shout('BUILT!'); band.boom(); band.click(7, true); hint(''); shake = .6; cat.up = 8; eyes.list.forEach(e => e.keep = 1); think('Wait. We’re a machine?', 3); after(1.6, () => shout('')); for (let i = 0; i < 5; i++) after(i * .22, () => sparks.burst(V3(mainC.x + (rnd() - .5) * 14, M0.max.y + 3, mainC.z + (rnd() - .5) * 14), 26, 12, CAND));
  if (K.info.static || !INFO.run || INFO.run.kind === 'rig') { noRide = true; return; }
  try { await loadKit(ID, {motion: true}); } catch { noRide = true; return; }
  const cl = K.mot?.commands_log || [], fr = K.mot?.frames || [], at = t => fr.find(x => x.t >= t) || fr[fr.length - 1], all_ = {}; let pick = null;
  cl.forEach((c, k) => { if ((c.outcome !== 'one' && c.outcome !== 'double') || (pick && k > 4 && !party.on)) return; const a = at(c.t0), b = at(Math.min(c.t1, K.dur)); for (let i = 0; i < a.S.length; i++) if (a.S[i] === 0 && b.S[i] === 1) all_[k] = pick = {b: i, k, hit: fr.find(x => x.t >= c.t0 && x.S[i] === 1).t}; });
  if (!pick) { noRide = true; return; } if (party.on) { const L = Object.values(all_).filter(p => p.hit - K.t0 > 1); if (L.length) pick = L[party.col % L.length]; }
  const i = fr.findIndex(x => x.t >= pick.hit) - 1, t1 = fr[Math.max(0, i)].t, l = fr[Math.max(0, i)].B[pick.b], from = V3(l[0], l[2], -l[1]).multiplyScalar(SCALE), out = V3(from.x - mainC.x, 0, from.z - mainC.z); if (out.length() < .8) out.set(0, 0, 1); out.normalize();
  ride = {b: pick.b, t0: Math.max(K.t0, t1 - 4.4), t1, from, out}; runT = Math.max(K.t0, ride.t0 - 3);
}
function clearView() {   // gumballs that would sit between the camera and you step aside
  const a = cam.position, d = v2.copy(rideBall).sub(a), L = d.length(); d.divideScalar(L || 1); const inv = mB.copy(K.root.matrixWorld).invert();
  for (let i = 0; i < K.balls.count; i++) { if (i === ride.b) continue; K.balls.getMatrixAt(i, mI); pv.setFromMatrixPosition(mI).applyMatrix4(K.root.matrixWorld).sub(a); const t = pv.dot(d); if (t < L - .4 && pv.addScaledVector(d, -t).length() < 2.1) { mI.makeScale(0, 0, 0); K.balls.setMatrixAt(i, mI); } }
}
function ballEyes(at) { if (!ride.eyes) { ride.eyes = eyes.add(new THREE.Box3(V3(-1, -1, -1), V3(1, 1, 1)), 'ball'); Object.assign(ride.eyes, {keep: 1, r: .42, look: V3()}); } const e = ride.eyes; e.look.copy(at); pv.copy(cam.position).sub(rideBall).setY(0).normalize(); const sx = -pv.z, sz = pv.x, rr = K.mot.ball_d[ride.b] * SCALE / 2; e.a.set(rideBall.x + pv.x * rr * .62 + sx * .4, rideBall.y + rr * .62, rideBall.z + pv.z * rr * .62 + sz * .4); e.b.set(rideBall.x + pv.x * rr * .62 - sx * .4, rideBall.y + rr * .62, rideBall.z + pv.z * rr * .62 - sz * .4); }
const ringBall = () => { mark.visible = true; mark.position.copy(rideBall); mark.position.y -= .2; mark.scale.setScalar(1.35 + Math.sin(T * 9) * .1); mark.material.opacity = .9; };
function startRide() { rideBall = V3(); runT = ride.t0; pose(K, runT); K.balls.getMatrixAt(ride.b, mI); rideBall.setFromMatrixPosition(mI).applyMatrix4(K.root.matrixWorld); xray(); eyes.only = 'ball'; go('ride'); shout('THIS'); speak('This.', true); band.whoosh(.6, true); kick = 1; think('Now I’m the gumball.', 2); after(1.1, () => shout('')); $('fine').dataset.t = $('fine').textContent; $('fine').textContent = 'This ride is one ball’s path from the machine’s physics simulation. The machine has not been built for real.'; }
function startOut() { after(.4, () => { solid(); eyes.only = null; }); mark.visible = false; const c = new THREE.Color(); K.balls.getColorAt(ride.b, c); sweet = new THREE.Mesh(new THREE.SphereGeometry(K.mot.ball_d[ride.b] * SCALE / 2, 30, 22), new THREE.MeshStandardMaterial({color: c, roughness: .25})); sweet.castShadow = true; S.add(sweet); sweet.position.copy(ride.from); go('out'); }
function youEnd() { rideBall = sweet ? rideBall : null; go('you'); cat.up = 9; happy = true; }
function endUI() {
  const keep = party.net ? `&host=${party.pin}${party.wantHand ? '&hand=1' : ''}${party.extra()}` : party.wantHand ? '&hand=1' : '', guest = party.net && !party.host; if (guest) { document.body.classList.add('ended'); hint('stay: the next machine is coming'); return; }
  const next = order[(order.indexOf(ID) + 1) % order.length], a = (t, h, c = '') => { const n = document.createElement('a'); n.className = 'pill ' + c; n.textContent = t; n.href = h; return n; }, key = 'brick-best-' + ID; let hi = 0; try { hi = +localStorage.getItem(key) || 0; localStorage.setItem(key, Math.max(hi, score)); } catch {}
  $('end').replaceChildren(a('↻ Again', `builders.html?id=${ID}${keep}`), ...(noRide ? [] : [a('Smile at it', `smile.html?id=${ID}`)]), a('Next machine ›', `builders.html?id=${next}${keep}`, 'hot')); $('end').hidden = false; document.body.classList.add('ended'); $('think').style.bottom = '140px';
  hint(party.wantHand ? `you pointed ${party.count.told} times · caught ${party.count.caught} · shooed the cat ${party.count.shoo}` : `${perfects} perfect · best streak ${best} · ${sweets} gumballs${score > hi && hi ? ' · new best!' : ''}`);
  if (!MANUAL) { const t = setTimeout(() => location.assign(`builders.html?id=${next}${keep}`), 30000); addEventListener('pointerdown', () => clearTimeout(t), {once: true}); }
}

// ---------------------------------------------------------------- with friends
let waveT = 0, autoHand = true, heldT = 0; const pawD = c => V3().copy(right).multiplyScalar(c.cat), firstLeft = () => CALLS.findIndex(c => !c.done);
function paw(c, u) { const e = c.shoo ? 0 : ss(.3, .5, u) * (1 - ss(.6, .8, u)), D = pawD(c), x = mix(-46, 1.2, e); cat.paw.visible = u > .2 && u < .85; pawX = pawX == null || !c.shoo ? x : pawX + (x - pawX) * .12; cat.paw.position.set(c.c.x + D.x * pawX, c.c.y + Hh * .5 + Math.sin(T * 5) * .4, c.c.z + D.z * pawX); cat.paw.rotation.set(0, Math.atan2(-D.z, D.x), -.1 + e * .12); } let pawX = null;
function pawHits(c, u, o) { if (c.hitc || c.shoo || u < .48 || u > .56) return false; c.hitc = true; const D = pawD(c), a = o.x * D.x + o.z * D.z, b = o.x * g.x + o.z * g.z; return a < 3.6 && Math.abs(b) < 5; }
const settleQuiet = c => { if (!c.done) { measure(c); settle(c, true); } };
function floatText(t, col, at) { const s = toScreen(at); if (!s.ok) return; const n = document.createElement('div'); n.className = 'pop big'; n.textContent = t; n.style.cssText = `left:${clamp(s.x, 60, innerWidth - 60)}px;top:${clamp(s.y, 90, innerHeight - 80)}px;color:${col}`; document.body.append(n); after(1, () => n.remove()); }
function flush() {   // finish what is in the air, so a new wave can start
  if (C && !C.done) settleQuiet(C); queue.forEach(settleQuiet); queue = []; raining = []; ghost?.free(); ghost = null; floaters.forEach(f => f.f.free()); floaters = []; decoys.forEach(d => d.f.free()); decoys = []; eyes.drop('me'); myEyes = null; benchFrom = null; heldT = 0;
  beam.visible = mark.visible = you.visible = trail.visible = false; cat.paw.visible = false; cat.up = undefined; pawX = null; ts = 1; band.slow(false); swayR = 0; delete tags.tThis; delete tags.tThere; shout(''); C = null; hud(); }
const party = makeParty({S, cam, CALLS, ID, GROUND, mainC, eyes, measure, xf, about, toScreen, flush, settleQuiet, think, hint, finale, get T() { return T; }, get state() { return state; }, get score() { return score; },
  ghostOf: (o, c) => { const save = o.matrix.clone(); home(o); W.updateMatrixWorld(true); const f = floatOf(o, true, ghostIn(c)); o.matrix.copy(save); o.matrixWorldNeedsUpdate = true; return f; },
  benchOff: c => c.kind === 'merge' ? bench[c.asm.id].off : null, fallAt: () => callAt + 1.7, inAir: () => !!C && (state === 'look' && sT > callAt - .2 || state === 'become' || state === 'dive' || state === 'bonk') && !(benchFrom && state === 'look'), mePos: () => stoneAt(),
  myFlight: () => C && (state === 'become' || state === 'dive' || state === 'bonk') ? {x: off.x, y: off.y, z: off.z, ry: spin * (1 - ss(.12, .62, 1 - off.y / Hh)), tg: human ? [Math.round(tgt.x * 10) / 10, Math.round(tgt.z * 10) / 10] : null} : C || state === 'sit' || state === 'wait' ? {x: C && state === 'look' ? S0.x : 0, y: C && state === 'look' ? Hh : 0, z: C && state === 'look' ? S0.z : 0, ry: 0} : null,
  begin(i, qn, s0, idle) { ci = i; C = i < 0 ? null : CALLS[i]; queue = qn; setG(0, -1); line(); waveT = T; if (C) { C.said = false; prep(s0); go('look'); } else go(idle); lid(1); if (state !== 'over') hand.away(cam.position); },
  finishBefore(a) { for (let i = 0; i < a; i++) settleQuiet(CALLS[i]); hud(); },
  seatMe() { go('wait'); }, showAutoHand(on) { autoHand = on; },
  autoPoint(c) { if (!c) { if (state !== 'look' && state !== 'wake') hand.away(cam.position); return; } const d = v2.set(-.5, -.75, -.35).normalize(); hand.to(v1.set(c.c.x, c.top, c.c.z).addScaledVector(d, -(2.6 + c.r * .6)), d, 9); },
  paw: (c, u) => paw(c, u), pawHits, pawOut: () => cat.paw.visible, pawPos: () => cat.paw.position.clone(), catComes() { cat.up = 9; band.meow(true); }, shooed() { band.meow(false); band.whoosh(.4, false); cat.up = -16; pts('SHOO! +200', cat.paw.position); sparks.burst(cat.paw.position, 20, 12, CAND); shake = .3; },
  oofAt(p, t) { floatText(t, '#ff8a70', p); band.bonk(); },
  mateLands(c, col, q, name) { c.eye = new THREE.Color(col).lerp(new THREE.Color(0xffffff), .45); settle(c); const p = V3(c.c.x, c.top, c.c.z); sparks.burst(p, q > 1 ? 24 : 12, 9, [col, '#ffffff', c.css || '#ffd21a']); band.click(placed % 7, q > 1); floatText('HERE!', col, p.clone().add(V3(0, 1.5, 0))); jig = Math.max(jig, .7); shake = Math.max(shake, .22); if (state !== 'over') wT = 0, wave.position.copy(p), wave.userData.r = c.r; hud(); },
  toldTag(c, col, me, n) { if (me && (state === 'dive' || state === 'become')) { shout('THERE!'); speak('There!', true); band.boom(); kick = .5; after(.8, () => shout('')); } else { floatText('THERE', col, V3(c.c.x, c.top + 1, c.c.z)); band.tick(n * 2); } },
  allHere() { score += 300; shout('ALL HERE!'); band.click(8, true); after(.9, () => shout('')); hud(); }, addScore(n) { score += n; hud(); }, grabbed() { band.whoosh(.25, true); speak('Got you.', true); }, letGo() { band.whoosh(.35, false); },
  joined(n, c) { think(`${n} fell in.`, 2.4); band.click(4, true); }, solo(m) { flush(); if (m) think(m, 3); const i = firstLeft(); if (i < 0) { if (!K.mot && state !== 'you' && !noRide) finale(); return; } ci = i - 1; lid(1); nextHero(); }});
party.lookAt = () => { if (!party.on || state === 'dive' || state === 'become') return null; const m = party.mates.filter(x => !x.done); return m.length ? m.reduce((s, x) => s.add(x.at()), V3()).divideScalar(m.length) : null; };
const knows = () => !party.on || party.told(ci);

// ---------------------------------------------------------------- go
hint(''); hud(); hand.snap(V3(mainC.x + 10, GROUND + 70, mainC.z - 10), V3(-.2, -1, .3)); cat.st.rise = -17;
{ const at = +qs.get('at') || 0; if (at > 0) { let i = CALLS.findIndex(c => c.hero && c.f >= at); if (qs.has('cat')) i = CALLS.findIndex(c => c.cat && c.f >= at); if (i > 0 || at >= 1) { if (at >= 1) i = CALLS.length; for (const c of CALLS.slice(0, i)) { measure(c); settle(c, true); } lid(1); ci = i - 1; const b = CALLS[i - 1].box; b.getCenter(seat); seat.y = b.max.y + 1; camP.copy(seat); hud(); nextHero(); } } }
let last = performance.now(), slow = 0; const render = () => R.render(S, cam);
{ const j = qs.get('join'), h = qs.get('host'), okPin = p => /^\d{6}$/.test(p || ''); if (okPin(j)) { lid(1); go('wait'); party.join(j); } else { if (okPin(h)) party.open(h); if (qs.has('hand')) party.toggleHand(); } }
window.GAME = {party, scr: q => toScreen(V3(q.x, q.y, q.z)), paw: () => cat.paw.visible && toScreen(cat.paw.position), step(dt, draw = true) { step(dt); if (draw) render(); }, CALLS, N, get s() { return {state, T, ci, placed, score, streak, perfects, sweets, u: C ? 1 - off.y / Hh : 0, off: [off.x, off.z], human, callAt, sT}; }, me: () => C && toScreen(stoneAt()), lat: u => lat(u), steerTo(x, z) { tgt.set(x, 0, z); }, band, R};
if (!MANUAL) (function loop(now) { requestAnimationFrame(loop); const d = (now - last) / 1000; last = now; if (document.hidden || !(d > 0)) return; step(Math.min(.05, d)); render(); slow = slow * .97 + d * .03; if (slow > .034 && T > 2 && PR > .8) { PR *= .82; R.setPixelRatio(PR); size(); slow = .02; } })(last);
