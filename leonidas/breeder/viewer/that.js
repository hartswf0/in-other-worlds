// that.js: Put That There. Everybody has a hand. Everybody can see where your brick goes except you.
//
// The builders' game (Philosophical Investigations §2-§9) for a room full of people. To place a brick you need two
// pointings from somebody else: THAT (which one is yours) and THERE (where it goes). A point is worked out on the screen
// of the one who points, sent as a place in the yard, and drawn on everybody else's screen as a finger in that
// player's colour, from that player's side of the table. So "left" is no use to anybody. Only pointing works.
// The name and the idea of speech plus pointing go back to Richard Bolt's "Put-That-There" (MIT, 1980).
//
// that.html?yard=up-back is the same game in the yard of Up Back: you build a vehicle, then you bolt parts on to it.
// Where a part goes decides what it does, and only the others can point at the place. See `Up Back` below.
//
// One browser is the host and keeps the state G; the others draw it. With nobody else here, robots take the other hands.
import {THREE, loadKit, pages, asmOf, callWord, inventory, pose} from './kit.js';
import {V3, SCALE, Joints, turnAt, makeYard, BrickHand, Bits, loose, BrickCat, rng} from './yard.js';
import {makeSky, Eyes, Sparks, Band} from './world.js';
import {HandButter, BONES} from './handbutter.js';
import {myId, timeout, roomP, RoomNet, BCNet, PeerNet} from './net.js';
import qrcode from './lib/qrcode/qrcode.mjs';

const $ = id => document.getElementById(id), qs = new URLSearchParams(location.search), MANUAL = qs.has('manual'), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, u) => a + (b - a) * u, R1 = x => Math.round(x * 10), UP = V3(0, 1, 0), rnd = Math.random;
const COL = [['RED', 0xff3347], ['BLUE', 0x2b86ff], ['GREEN', 0x25c768], ['PINK', 0xff62b8], ['PURPLE', 0x9a5cff], ['AQUA', 0x1fd0d8], ['YELLOW', 0xffd21a]], GOLD = 0xffc400, css = c => '#' + c.toString(16).padStart(6, '0');
const VEH = ['truck', 'runner', 'wrecker', 'digger'], UPB = qs.get('yard') === 'up-back' || VEH.indexOf(qs.get('id')) > 0, coarse = matchMedia('(pointer: coarse)').matches;
const hintEl = $('hintT'), small = Math.min(innerWidth, innerHeight) < 560, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

// ---------------------------------------------------------------- the stage
const S = new THREE.Scene(), R = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: MANUAL, powerPreference: 'high-performance'}); let PR = MANUAL ? 1 : Math.min(devicePixelRatio, 1.7); R.setPixelRatio(PR); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; $('stage').append(R.domElement);
const cam = new THREE.PerspectiveCamera(46, 1, .5, 900); let aspect = 1; const size = () => { R.setSize(innerWidth, innerHeight, false); aspect = cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); }; size(); addEventListener('resize', size);
hintEl.textContent = 'Loading the bricks…'; if (UPB) document.title = 'Up Back: Put That There';
const sky = makeSky(S, true), YARD = await makeYard(S, {lite: small, up: UPB}), eyes = new Eyes(S, 60), sparks = new Sparks(S, 220), bits = new Bits(S), band = new Band(); let cat = await BrickCat.make(S, 'cat');
const MACH = ['refwheel', 'refwheel-45603', 'pat-s01a', 'pat-s01b', 'pat-s03a', 'shuttle', 'shuttle-p2', 'jamwheel', 'gearwheel', 'endstop', 'first-fight'],   // the ids in data/builds.json; that file is 350 KB of pictures, so the game does not wait for it
  has = id => VEH.includes(id) || MACH.includes(id), ORDER = (UPB ? ['runner', 'digger', 'wrecker'] : ['truck', 'refwheel', 'truck', 'gearwheel', 'truck', 'shuttle', 'truck', 'refwheel-45603']).filter(has);

const lit = (c, o) => new THREE.MeshBasicMaterial({color: c, transparent: true, opacity: o, depthTest: false, depthWrite: false, fog: false, side: THREE.DoubleSide});
const ringG = new THREE.RingGeometry(.86, 1, 48).rotateX(-Math.PI / 2), beamG = new THREE.CylinderGeometry(1, 1, 1, 10, 1, true).translate(0, .5, 0).rotateX(Math.PI / 2), discG = new THREE.CircleGeometry(1, 32).rotateX(-Math.PI / 2);
const mk = (g, m, o = 9) => { const q = new THREE.Mesh(g, m); q.renderOrder = o; q.visible = false; q.frustumCulled = false; S.add(q); return q; };

// ---------------------------------------------------------------- what gets built: real parts, in instruction order
const overlap = (a, b, e = .1) => a.min.x < b.max.x - e && a.max.x > b.min.x + e && a.min.z < b.max.z - e && a.max.z > b.min.z + e;
class Build {
  static next = new Map();
  static kit(id) { const M = Build.next; if (!M.has(id)) M.set(id, loadKit(id, {motion: !VEH.includes(id)}).catch(() => loadKit(id, {motion: false}))); return M.get(id); }
  static async make(id) { const K = await Build.kit(id); Build.next.delete(id); return new Build(id, K); }
  constructor(id, K) {
    this.id = id; this.K = K; const car = this.car = new THREE.Group(), W = this.W = new THREE.Group(); W.scale.setScalar(SCALE); W.add(K.root); car.add(W); S.add(car); this.J = new Joints(K); if (K.balls) K.balls.visible = false; K.customs.forEach(c => { c.visible = false; });
    this.all = K.linkParts.flat(); this.all.forEach(o => { o.visible = true; o.traverse(m => { if (m.isMesh) m.castShadow = m.receiveShadow = this.all.length < 320; }); }); K.linkNodes.forEach(n => { n.matrix.identity(); n.matrixWorldNeedsUpdate = true; }); car.updateMatrixWorld(true);
    const B = new THREE.Box3(); this.all.forEach(o => B.expandByObject(o)); const c = B.getCenter(V3()); W.position.set(-c.x, -B.min.y + .02, -c.z); car.updateMatrixWorld(true); B.translate(W.position); this.box = B; this.r = Math.max(B.max.x - B.min.x, B.max.z - B.min.z) / 2; this.top = B.max.y; this.truck = VEH.includes(id); this.slots = K.info.slots && Object.fromEntries(Object.entries(K.info.slots).map(([k, p]) => [k, V3(p[0] / 20 + W.position.x, -p[1] / 20 + W.position.y, -p[2] / 20 + W.position.z)]));
    const boxOf = l => { const b = new THREE.Box3(); l.forEach(o => b.expandByObject(o)); return b; };
    this.home = this.all.map(o => { const b = boxOf([o]); return {o, c: b.getCenter(V3()), s: b.getSize(V3())}; });
    // sub-assemblies are built on a tray beside the site, then go in whole
    this.bench = {}; let n = 0; this.trays = []; for (const a of K.steps.assemblies.filter(a => a.kind === 'sub')) { const b = boxOf(K.linkParts[a.link]), q = b.getCenter(V3()), side = n++ % 2 ? -1 : 1, at = V3(side * (this.r + 4.6), .4, n > 2 ? 9 : 0); this.bench[a.id] = {link: a.link, off: V3(at.x - q.x, at.y - b.min.y, at.z - q.z), at}; const t = new THREE.Mesh(new THREE.BoxGeometry(8, .4, 8), new THREE.MeshStandardMaterial({color: 0xe4cd9e, roughness: .5})); t.position.set(at.x, .2, at.z); t.receiveShadow = true; S.add(t); this.trays.push(t); }
    const names = new Map(inventory(K).map(q => [`${String(q.id).toLowerCase()}|${q.color}`, q.desc])), wordOf = o => callWord(names.get(`${(o.name || '').toLowerCase()}|${o.userData.colorCode}`) || '') || 'PART';
    const seq = []; for (const p of pages(K)) { const a = p.asm && asmOf(K, p.asm); if (p.kind === 'merge') seq.push({merge: a, objs: K.linkParts[a.link], word: 'THAT'}); else if (p.kind === 'step') K.linkParts[a.link].slice(p.s.start, p.s.start + p.s.count).forEach(o => seq.push({asm: a, objs: [o], word: wordOf(o)})); }
    const total = seq.filter(q => !q.merge).length, every = Math.max(1, total / (this.truck ? 17 : 21)); this.jobs = []; let fill = [], acc = every;   // which ones people place; the rest rain in by themselves
    const last = seq.map(q => !q.merge).lastIndexOf(true); seq.forEach((q, i) => { acc++; if (q.merge || acc >= every || i === last) { this.jobs.push({...q, fill}); fill = []; acc = 0; } else fill.push(q); });
    this.place = (l, off) => { this.J.set(l, new THREE.Matrix4().makeTranslation(off.x, off.y, off.z)); };
    const benchAll = () => { for (const k in this.bench) this.place(this.bench[k].link, this.bench[k].off); car.updateMatrixWorld(true); }, homeAll = () => { for (const k in this.bench) K.linkNodes[this.bench[k].link].matrix.identity(), K.linkNodes[this.bench[k].link].matrixWorldNeedsUpdate = true; car.updateMatrixWorld(true); }; this.homeAll = homeAll;
    benchAll(); for (const j of this.jobs) { j.all = new THREE.Box3(); for (const f of j.fill) { f.box = boxOf(f.objs); j.all.union(f.box); } if (!j.merge) this.measure(j, boxOf(j.objs)); else j.from = boxOf(j.objs).getCenter(V3()); }
    homeAll(); for (const j of this.jobs) if (j.merge) this.measure(j, boxOf(j.objs)); benchAll();
    this.jobs.forEach((j, i) => { j.i = i; j.need = this.jobs.slice(0, i).filter(k => j.merge ? k.asm === j.merge || overlap(k.box, j.box) : overlap(k.box, j.all.clone().union(j.box)) || (k.merge && k.merge === j.asm)).map(k => k.i); });
    this.all.forEach(o => { o.visible = false; }); this.st = this.jobs.map(() => 0); this.fall = []; this.count = this.done = 0; this.spin = 0;
    if (this.truck && K.linkNodes.length > 2) { this.stand = [-3, 3].map(x => { const m = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1.2, 24), new THREE.MeshStandardMaterial({color: 0xffd21a, roughness: .5})); m.position.set(x - c.x * 0 + W.position.x, .6, W.position.z); S.add(m); return m; }); }
  }
  measure(j, b) { j.box = b; j.c = b.getCenter(V3()); j.s = b.getSize(V3()); const l = loose(j.objs, S); j.f = l.g; }
  show(objs, on) { objs.forEach(o => { o.visible = on; }); }
  // bring the pile to a new state; what changes flies in, clicks, or is knocked off
  set(st, fx) {
    const was = this.st; let hit = null; this.jobs.forEach((j, i) => { const a = was[i], b = +st[i] || 0; if (a === b) return;
      if (a > b) { const gone = []; if (a === 2) { if (j.merge) { const t = this.bench[j.merge.id]; if (fx) gone.push(...j.objs); this.place(t.link, t.off); } else gone.push(...j.objs); } if (b === 0) j.fill.forEach(f => gone.push(...f.objs)); if (fx) gone.slice(0, 26).forEach(o => o.visible && fx.knock(o)); if (!(j.merge && a === 2 && b > 0)) this.show(gone.filter(o => !(j.merge && j.objs.includes(o))), false); hit = hit || j; }
      else { if (a === 0) j.fill.forEach((f, k) => { this.show(f.objs, true); if (fx) this.fall.push({o: f.objs[0], t: -k * .07, y0: null}); }); if (b === 2) { if (j.merge) this.K.linkNodes[j.merge.link].matrix.identity(), this.K.linkNodes[j.merge.link].matrixWorldNeedsUpdate = true; else this.show(j.objs, true); fx?.click(j); } }
    }); this.st = this.jobs.map((j, i) => +st[i] || 0); this.done = this.st.filter(x => x === 2).length; this.count = this.jobs.reduce((n, j, i) => n + (this.st[i] ? j.fill.length : 0) + (this.st[i] === 2 && !j.merge ? 1 : 0), 0); if (fx && hit) fx.crash(hit);
  }
  step(dt, fx) {   // the ones that rain in by themselves
    for (let i = this.fall.length - 1; i >= 0; i--) { const f = this.fall[i]; f.t += dt; f.y0 ??= f.o.position.clone(); const u = clamp(f.t / .32), h = (1 - u * u) * 14 / SCALE / .0004; f.o.position.copy(f.y0); f.o.position.y -= h; f.o.visible = f.t > 0; if (u >= 1) { f.o.position.copy(f.y0); f.o.visible = true; this.fall.splice(i, 1); fx.tap(i); } }
  }
  settle() { this.fall.forEach(f => { if (f.y0) f.o.position.copy(f.y0); f.o.visible = true; }); this.fall = []; }
  whole() { this.settle(); this.homeAll(); this.all.forEach(o => { o.visible = true; }); this.trays.forEach(t => S.remove(t)); }
  drive(p, yaw, d) { this.car.position.set(p.x, p.y || 0, p.z); this.car.rotation.set(p.roll || 0, yaw, p.pitch || 0, 'YZX'); this.spin -= d / 1.9; this.stand?.forEach(m => S.remove(m)); [4, -4].forEach((x, i) => { const l = this.K.linkNodes[i + 1]; if (l) this.J.set(i + 1, turnAt(V3(x, -.5, 0), 0, 0, this.spin)); }); }
  free() { this.settle(); this.all.forEach(o => { o.visible = true; }); this.homeAll(); if (this.K.balls) this.K.balls.visible = false; S.remove(this.car); this.W.remove(this.K.root); this.trays.forEach(t => S.remove(t)); this.stand?.forEach(m => S.remove(m)); }
}

// ---------------------------------------------------------------- the state everybody shares
let T = 0, build = null, loading = '', host = true, net = null, pin = null, peers = [], lastH = -99, joining = false, evSeen = 0, evN = 0, shake = 0, mouseSeen = false;
const G = {id: ORDER[0], rd: 0, ph: 'load', pt: 0, st: '', a: [], s: [myId], sc: {}, cat: {x: 60, z: 0, yaw: 0, m: 'away', t: 0, v: 0, hp: 3, lx: 0, ly: 4, lz: 0, id: 0}, car: {x: 0, z: 0, yaw: 0, v: 0, y: 0, vy: 0}, w: [], x: [], ev: []};
const cols = new Map([[myId, 0]]), bots = new Map(), views = new Map(), hands = new Map(), colOf = pid => COL[(cols.get(pid) || 0) % COL.length], nameOf = pid => pid === myId ? 'YOU' : colOf(pid)[0], isBot = pid => bots.has(pid) || String(pid).startsWith('bot');
const angOf = pid => { const i = Math.max(0, G.s.indexOf(pid)); return i / Math.max(1, G.s.length) * Math.PI * 2; }, seatDir = a => V3(Math.sin(a), 0, Math.cos(a));
const me = {p: [0, 60, 200], t: '', g: 0, w: 0, q: 0, on: 1}, presOf = pid => pid === myId ? me : bots.get(pid)?.pr || peers.find(q => q.id === pid)?.presence || null, posOf = pid => { const p = presOf(pid)?.p; return Array.isArray(p) && p.length === 3 && p.every(Number.isFinite) ? V3(p[0] / 10, p[1] / 10, p[2] / 10) : V3(0, 6, 20); };
const mine = () => G.a.find(a => a.o === myId), gold = () => G.a.find(a => a.gold), heldBy = pid => G.a.find(a => a.h === pid);
const lastFree = pid => G.s.length > 1 && G.a.filter(a => a.h && !a.gold && a.h !== pid).length >= G.s.length - 1;   // everybody else holds a brick: then this hand has to point
const ev = (type, a = '', b = '', n = 0, p = null) => { const e = [++evN, type, a, b, n, ...(p ? [R1(p.x), R1(p.y), R1(p.z)] : [])]; G.ev.push(e); if (G.ev.length > 7) G.ev.shift(); evSeen = evN; happen(e); };
const score = (pid, n) => { if (pid) G.sc[pid] = (G.sc[pid] || 0) + n; };

// ---------------------------------------------------------------- the host's turn
const H = {next: 0, catAt: 13, goldAt: 5, did: 0, loose: rng(Date.now() & 0xffff), acc: new Map(), prevG: new Map(), phT: 0, noise: 0};
function spotFor() { const r0 = build.r + 3.4, r1 = r0 + 5.4; for (let k = 0; k < 40; k++) { const a = H.loose() * 6.283, r = mix(r0, r1, H.loose()), p = V3(Math.sin(a) * r, 0, Math.cos(a) * r); if (Object.values(build.bench).some(b => Math.hypot(b.at.x - p.x, b.at.z - p.z) < 6.4)) continue; if (G.a.some(q => Math.hypot(q.x - p.x, q.z - p.z) < 4.4)) continue; if (decoys.some(d => d.g.visible && Math.hypot(d.g.position.x - p.x, d.g.position.z - p.z) < 3.2)) continue; return p; } return V3(0, 0, r0 + 3); }
function freeJob() { return build.jobs.find((j, i) => build.st[i] < 2 && !G.a.some(a => a.j === i) && j.need.every(k => build.st[k] === 2)); }
function deal() {
  const setSt = i => { const s = [...G.st]; if (s[i] === '0') { s[i] = '1'; G.st = s.join(''); } };
  for (const d of decoys) if (d.g.visible && G.a.some(a => !a.h && Math.hypot(a.x - d.g.position.x, a.z - d.g.position.z) < 2.6)) d.bye = 1;
  if (gold()) return; const wantGold = H.did >= H.goldAt && build.done < build.jobs.length - 1;
  if (wantGold) { if (G.a.length) return; const j = freeJob(); if (!j || j.merge) { H.goldAt++; return; } H.goldAt += 6; H.goldT = T; setSt(j.i); const a = H.loose() * 6.28; G.a.push({j: j.i, o: '', x: Math.sin(a) * (build.r + 6), z: Math.cos(a) * (build.r + 6), h: '', t1: '', t2: '', gold: 1, T}); ev('gold', '', '', 0, V3(0, build.top + 4, 0)); return; }
  for (const pid of G.s) if (!G.a.some(a => a.o === pid)) { const j = freeJob(); if (!j) return; setSt(j.i); const p = j.merge ? j.from.clone() : spotFor(); G.a.push({j: j.i, o: pid, x: p.x, z: p.z, h: '', t1: '', t2: '', gold: 0, T}); }
}
function hostStep(dt) {
  if (!build || loading) return; G.pt += dt; seats();
  if (G.ph === 'build') buildStep(dt); else if (G.ph === 'built') { if (G.pt > 2.6) phase(build.slots ? 'rig' : build.truck ? 'drive' : build.K.mot ? 'run' : 'smash'); } else if (G.ph === 'rig') rigStep(dt); else if (G.ph === 'drive') driveStep(dt); else if (G.ph === 'run') { if (G.pt > 11) phase('smash'); } else if (G.ph === 'smash') { if (G.pt > 9 || G.pt > 1.5 && build.home.filter(h => h.o.visible).length < 4) phase('boom'); } else if (G.ph === 'boom' && G.pt > 2.8) { H.next++; G.id = G.nx || nextId(); phase('load'); G.rd++; }
  if (G.ph === 'build' || G.ph === 'drive' || G.ph === 'run' || G.ph === 'built' || G.ph === 'rig') catStep(dt);
}
function phase(p) {
  G.ph = p; G.pt = 0; if (p === 'rig') rigStart(); if (p === 'drive') { G.car = {x: 0, z: 0, yaw: 0, v: 0, y: 0, vy: 0}; G.air = 0; G.hop = 2; G.a = []; G.w = []; for (const s of G.s) for (let i = 0; i < 2; i++) addWall(s); if (G.cat.m === 'away') { H.catAt = T + 4; } } if (p === 'smash') { G.cat.m = 'away'; G.a = []; }
  if (p === 'build') { G.a = []; G.x = []; { // enough is already lying there for three people to have something to do at once
      const st = build.jobs.map(() => '0'), free = () => build.jobs.filter((j, i) => st[i] === '0' && j.need.every(k => st[k] === '2')).length; for (let i = 0; i < 4 && free() < 3; i++) st[i] = '2'; G.st = st.join(''); } H.did = 0; H.goldAt = 5; H.catAt = T + (G.rd ? 9 : 14); G.cat.m = 'away'; }
  if (p === 'built') G.nx = nextId(); ev('phase', p);
}
const nextId = () => ORDER[(H.next + 1) % ORDER.length];
function addWall(s) { for (let k = 0; k < 30; k++) { const a = H.loose() * 6.28, r = 17 + H.loose() * 10, x = Math.sin(a) * r, z = Math.cos(a) * r; if (Math.hypot(x - G.car.x, z - G.car.z) > 11 && YARD.jumps.every(j => Math.hypot(j.x - x, j.z - z) > 10) && G.w.every(w => !w.up || Math.hypot(w.x - x, w.z - z) > 7)) { const e = G.w.find(w => !w.up && w.s === s); const n = {s, x, z, up: 1, n: (e?.n || 0) + 1}; if (e) Object.assign(e, n); else G.w.push(n); return; } } }
function seats() {   // who sits where; robots take the empty hands when you are alone
  const live = net ? peers.filter(p => !gone(p) && p.presence && (p.me || p.presence.on)).map(p => p.id) : [myId]; if (!live.includes(myId)) live.unshift(myId); live.sort((a, b) => (G.s.indexOf(a) + 99) % 99 - (G.s.indexOf(b) + 99) % 99); const people = live.slice(0, 6);
  const nb = qs.has('bots') ? +qs.get('bots') : people.length > 1 ? 0 : 2, want = [...people]; for (let i = 0; i < nb; i++) want.push('bot' + (i + 1));
  if (want.join() === G.s.join() || want.length === G.s.length && want.every(p => G.s.includes(p))) return;
  for (const p of want) if (!cols.has(p)) { let c = 0; while ([...cols].some(([q, v]) => v === c && want.includes(q))) c++; cols.set(p, c); if (p.startsWith('bot')) bots.set(p, {pr: {p: [0, 80, 200], t: '', g: 0, w: 0, q: 0}, m: {}}); else ev('join', p); }
  for (const p of G.s) if (!want.includes(p)) { G.a = G.a.filter(a => a.o !== p); G.a.forEach(a => { if (a.h === p) a.h = ''; }); G.x.forEach(i => { if (i.h === p) i.h = ''; delete i.of[p]; }); G.w = G.w.filter(w => w.s !== p); bots.delete(p); if (!p.startsWith('bot')) ev('left', p); cols.delete(p); hands.get(p)?.free(); hands.delete(p); }
  G.s = want; if (G.ph === 'drive') for (const s of want) if (!G.w.some(w => w.s === s)) addWall(s);
}
function buildStep(dt) {
  deal();
  for (const a of [...G.a]) {
    const j = build.jobs[a.j], bc = `b${a.j}`, gc = `g${a.j}`;
    for (const pid of G.s) { const q = presOf(pid); if (!q) continue; const was = H.prevG.get(pid) || 0;
      if (q.g && !was && q.t === bc && T > (stun.get(pid) || 0)) { if (!a.h && (a.gold || a.o === pid)) { if (heldBy(pid) || !a.gold && lastFree(pid)) continue; a.h = pid; a.hT = T; a.t2 = ''; ev('grab', pid, a.o, a.j, posOf(pid)); } else if (a.gold && a.h && a.h !== pid && T - a.hT > .8) { ev('yoink', pid, a.h, a.j, posOf(pid)); a.h = pid; a.hT = T; } }
      if (pid !== a.o && !a.gold) { const k = pid + (a.h ? gc : bc), on = q.t === (a.h ? gc : bc), v = clamp((H.acc.get(k) || 0) + (on ? dt : -dt * 2), 0, .3); H.acc.set(k, v); const f = a.h ? 't2' : 't1'; if (on && v > .2 && a[f] !== pid && (!a[f] || T - (a[f + 'T'] || 0) > .5)) { a[f] = pid; ev(a.h ? 'there' : 'that', pid, a.o, a.j, posOf(pid)); if (!a.h) a.by = pid; else a.by2 = pid; } if (on && a[f] === pid) a[f + 'T'] = T; }
    }
    for (const f of ['t1', 't2']) if (a[f] && T - (a[f + 'T'] || 0) > (a[f] === '*' ? 99 : 5)) a[f] = '';   // a place stays pointed at for a while after the finger has left it
    if (!a.gold && !a.h && !a.t1 && !isBot(a.o) && T - a.T > 16 && G.s.length > 1) { a.t1 = '*'; ev('psst', a.o, '', a.j); }   // nobody helps? then the brick speaks up itself
    if (a.h && !a.gold && !a.t2 && !isBot(a.h) && T - a.hT > 12) { a.t2 = '*'; ev('psst2', a.h, '', a.j); }
    if (a.h) { const q = presOf(a.h), p = posOf(a.h); if (!q || !G.s.includes(a.h)) a.h = ''; else if (!q.g) release(a, j, p); else if (a.gold && T - (H.goldT || 0) > 26) release(a, j, j.c); }
    else if (a.gold && T - (H.goldT || 0) > 30) release(a, j, j.c, true);
  }
  for (const pid of G.s) H.prevG.set(pid, presOf(pid)?.g ? 1 : 0);
  if (G.st.length && [...G.st].every(c => c === '2')) phase('built');
}
function release(a, j, p, free) {
  const who = a.h, d = Math.hypot(p.x - j.c.x, p.z - j.c.z), i = G.a.indexOf(a); a.h = '';
  if (d < 2.4) { const s = [...G.st]; s[a.j] = '2'; G.st = s.join(''); G.a.splice(i, 1); H.did++; const quick = T - a.T < 7; if (a.gold) { score(who, 300); ev('goldin', who, '', a.j, j.c); } else { const by = a.t2 && a.t2 !== '*' ? a.t2 : a.by2 || ''; score(who, quick ? 150 : 100); score(by, quick ? 150 : 100); ev('put', who, by, quick ? 1 : 0, j.c); } }
  else { const r = Math.max(Math.hypot(p.x, p.z), build.r + 3.4), k = Math.atan2(p.x || .1, p.z || .1), rr = Math.min(r, build.r + 11); a.x = Math.sin(k) * rr; a.z = Math.cos(k) * rr; if (j.merge) { a.x = j.from.x; a.z = j.from.z; } a.t1 = a.gold ? '' : a.t1; a.t2 = ''; if (d < build.r * 1.4) ev('bonk', who, '', a.j, p); else ev('drop', who, '', a.j, p); }
}

// ---------------------------------------------------------------- the cat chases whichever finger wiggles most
const stun = new Map();
function lure(range) { let best = null, bw = 13; for (const pid of G.s) { const q = presOf(pid); if (!q || T < (stun.get(pid) || 0)) continue; const p = posOf(pid), d = Math.hypot(p.x - G.cat.x, p.z - G.cat.z); if (d < range && q.w > bw) { bw = q.w; best = pid; } } return best; }
function catStep(dt) {
  const c = G.cat; c.t += dt; const look = (x, y, z) => { c.lx = x; c.ly = y; c.lz = z; }, go = m => { c.m = m; c.t = 0; }, walk = (x, z, v) => { const dx = x - c.x, dz = z - c.z, d = Math.hypot(dx, dz), want = Math.atan2(-dz, dx); let a = want - c.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); c.yaw += clamp(a, -5 * dt, 5 * dt); const s = Math.min(v * Math.max(.1, Math.cos(a)), d / Math.max(dt, .001)); c.v = s; if (d > .05) { c.x += Math.cos(c.yaw) * s * dt; c.z -= Math.sin(c.yaw) * s * dt; } return d; };
  if (c.m === 'away') { c.v = 0; if (T > H.catAt && G.ph !== 'built' && G.ph !== 'rig') { const a = H.loose() * 6.28; c.x = Math.sin(a) * 44; c.z = Math.cos(a) * 44; c.yaw = Math.atan2(c.z, -c.x); c.hp = 3; c.id++; go('walk'); ev('cat', '', '', 0, V3(c.x, 5, c.z)); } return; }
  const reach = build.r + 5.5, car = G.ph === 'drive', L = lure(car ? 14 : 26), lamp = car && G.x.find(i => EX[i.k] === 'lamp' && i.s); if (G.ph === 'rig' && c.m !== 'leave' && c.m !== 'splat' && c.m !== 'leap') { go('leave'); return; }
  if (car && (G.car.y || 0) < 5 && Math.hypot(G.car.x - c.x, G.car.z - c.z) < 6.5 && Math.abs(G.car.v) > 7 && c.m !== 'leap') { ev('burst', H.lead || '', 'car', 300, V3(c.x, 4, c.z)); score(H.lead, 300); go('away'); H.catAt = T + 7; return; }
  if (c.m === 'walk' || c.m === 'chase') {
    if (L) { const p = posOf(L); look(p.x, p.y, p.z); c.who = L; if (c.m !== 'chase') { go('chase'); ev('chase', L); } const d = walk(p.x, p.z, 12); if (d < 8.5 && c.t > .35) { go('crouch'); c.v = 0; } }
    else if (car) { c.m = 'walk'; const o = lamp ? carOut(lamp.s, 12) : V3(G.car.x, 0, G.car.z); look(o.x, 3, o.z); walk(o.x, o.z, lamp ? 15 : 9.5); }
    else if (G.ph === 'run' || G.ph === 'built') { look(0, 5, 0); c.m = 'walk'; const a = Math.atan2(c.x, c.z); if (walk(Math.sin(a) * (reach + 8), Math.cos(a) * (reach + 8), 7) < .6) { c.v = 0; go('sit'); } }
    else { if (c.m === 'chase' && c.t > 1) c.m = 'walk'; look(0, 4, 0); const a = Math.atan2(c.x, c.z), d = walk(Math.sin(a) * reach, Math.cos(a) * reach, 6.2); if (d < .7 && c.m === 'walk') { c.yaw = Math.atan2(c.z, -c.x); c.v = 0; go('swat'); ev('raise', '', '', 0, V3(c.x, 8, c.z)); } }
  } else if (c.m === 'crouch') { const p = posOf(c.who); look(p.x, p.y, p.z); const w = Math.atan2(-(p.z - c.z), p.x - c.x); let a = w - c.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); c.yaw += a * Math.min(1, dt * 9); if (c.t > .62) { c.x0 = c.x; c.z0 = c.z; const d = Math.hypot(p.x - c.x, p.z - c.z), k = Math.min(1, 13 / Math.max(d, .1)); c.x1 = c.x + (p.x - c.x) * k; c.z1 = c.z + (p.z - c.z) * k; const r = Math.hypot(c.x1, c.z1); if (r < build.r + 1 && !car) { const e = (build.r + 1) / Math.max(r, .1); c.x1 *= e; c.z1 *= e; } go('leap'); ev('leap', c.who); } }
  else if (c.m === 'leap') { const u = clamp(c.t / .42); c.x = mix(c.x0, c.x1, u); c.z = mix(c.z0, c.z1, u); c.y = Math.sin(u * Math.PI) * 4.4; if (u >= 1) { c.y = 0; const p = posOf(c.who), hit = Math.hypot(p.x - c.x, p.z - c.z) < 4.2; if (hit) { stun.set(c.who, T + 1.3); const a = heldBy(c.who); if (a) { a.h = ''; const r = build.r + 5, k = Math.atan2(p.x, p.z); a.x = Math.sin(k) * r; a.z = Math.cos(k) * r; if (build.jobs[a.j].merge) { a.x = build.jobs[a.j].from.x; a.z = build.jobs[a.j].from.z; } } ev('caught', c.who, '', 0, p); go('sit'); } else { c.hp--; score(c.who, 50); if (c.hp <= 0) { score(c.who, 300); ev('burst', c.who, '', 300, V3(c.x, 4, c.z)); go('away'); H.catAt = T + 17 + H.loose() * 8; } else { ev('miss', c.who, '', c.hp, V3(c.x, 2, c.z)); go('splat'); } } } }
  else if (c.m === 'splat') { c.v = 0; if (c.t > .95) go('walk'); }
  else if (c.m === 'swat') { c.v = 0; if (L && c.t < .7) { go('walk'); return; } if (c.t > .86 && !c.sw) { c.sw = 1; knockOff(V3(c.x, 6, c.z)); } if (c.t > 1.4) { c.sw = 0; go('sit'); c.full = 1; } }
  else if (c.m === 'sit') { c.v = 0; const p = L && posOf(L); if (p) look(p.x, p.y, p.z); if (c.t > (c.full ? 2.4 : 1.3)) { if (c.full) { c.full = 0; go('leave'); } else if (G.ph === 'build' || L) go('walk'); } }
  else if (c.m === 'leave') { const a = Math.atan2(c.x, c.z); look(c.x * 2, 4, c.z * 2); if (L) go('walk'); else if (walk(Math.sin(a) * 48, Math.cos(a) * 48, 11) < 1) { go('away'); H.catAt = T + 13 + H.loose() * 7; } }
}
function knockOff(p) {   // the last few bricks come off, with everything that was put on after them
  if (G.ph !== 'build') return; const s = [...G.st]; let k = 2, m = s.length; for (let i = s.length - 1; i >= 0 && k > 0; i--) if (s[i] === '2') { m = i; k--; } if (m >= s.length) return; const deps = new Set([m]); for (let i = m; i < s.length; i++) { s[i] = '0'; } G.a = G.a.filter(a => a.j < m); G.st = s.join(''); ev('swat', '', '', deps.size, p);
}

// ---------------------------------------------------------------- the truck goes where you point. All of you.
const NOFX = {push: 0, spin: 0, hop: 0, plow: {}, glide: 0, tilt: 0};
function carFx() {   // what the bolted-on parts do: it depends on where they are
  const f = {...NOFX, plow: {}}; for (const i of G.x) if (i.s) { const k = EX[i.k], s = i.s, side = s === 'left' ? 1 : s === 'right' ? -1 : 0;
    if (k === 'jet') { if (s === 'back') f.push++; else if (s === 'front') f.push--; else if (s === 'roof') f.hop++; else f.spin -= side; }
    else if (k === 'plow') f.plow[s] = 1; else if (k === 'wing') { f.glide++; f.tilt += side; } } return f;
}
const carOut = (s, d) => { const c = G.car, a = c.yaw + ({front: 0, back: Math.PI, left: Math.PI / 2, right: -Math.PI / 2}[s] || 0); return V3(c.x + Math.cos(a) * d, 0, c.z - Math.sin(a) * d); };
function driveStep(dt) {
  const c = G.car, sum = V3(), F = carFx(), rev = F.push < 0 ? -1 : 1; let n = 0, lead = null, best = -9; const people = G.s.some(p => !isBot(p) && !presOf(p)?.i);
  for (const pid of G.s) { const q = presOf(pid); if (!q || T < (stun.get(pid) || 0)) continue; const p = posOf(pid), d = V3(p.x - c.x, 0, p.z - c.z), l = d.length(), w = isBot(pid) && people ? .45 : 1; if (l > .1) sum.addScaledVector(d, Math.min(1, l / 7) / l * w); n += w; }
  sum.divideScalar(Math.max(1, n)); const r = Math.hypot(c.x, c.z); if (r > 30) sum.addScaledVector(V3(-c.x / r, 0, -c.z / r), (r - 30) * .25);
  const pull = Math.min(1, sum.length() * 1.5), want = Math.atan2(-sum.z * rev, sum.x * rev); let a = want - c.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); const top = 21 * (1 + .4 * Math.abs(F.push)), onG = c.y <= YARD.height(c.x, c.z) + .05;
  if (onG) c.v += (rev * pull * top * Math.max(.25, Math.cos(a)) - c.v) * (1 - Math.exp(-1.9 * dt)); c.yaw += (clamp(a, -1, 1) * 3.1 * clamp(Math.abs(c.v) / 6, .25, 1) + F.spin * 1.35) * dt; const h0 = YARD.height(c.x, c.z); c.x += Math.cos(c.yaw) * c.v * dt; c.z -= Math.sin(c.yaw) * c.v * dt;
  // up the jump, off the end, down again
  const h = YARD.height(c.x, c.z); if (F.hop && onG && (G.hop -= dt) < 0) { G.hop = 2.4; c.y = h + .1; c.vy = 13 + 4 * F.hop; ev('jet', lead || '', '', 0, V3(c.x, c.y + 5, c.z)); }
  if (c.y > h + .05 || c.vy > 0 && !onG) { c.vy -= 34 * (F.glide ? .42 : 1) * dt; c.y += c.vy * dt; G.air += dt; if (c.y <= h) { c.y = h; if (G.air > .45) { const pts = Math.round(G.air * 6) * 50; if (H.lead) score(H.lead, pts); ev('air', H.lead || '', '', pts, V3(c.x, c.y + 4, c.z)); } G.air = 0; c.vy = 0; } }
  else { const up = (h - h0) / Math.max(dt, .001); if (up < -1 && c.vy > 3) { c.y = h0; c.y += c.vy * dt; } else { c.vy = clamp(up, -16, 16) * (up > 0 ? 1.25 : 0); c.y = h; G.air = 0; } }
  for (const pid of G.s) { const p = posOf(pid), k = ((p.x - c.x) * Math.cos(c.yaw) - (p.z - c.z) * Math.sin(c.yaw)) * rev; if (k > best) { best = k; lead = pid; } } H.lead = lead;
  for (const w of G.w) if (w.up && c.y < 3.4) { const dx = w.x - c.x, dz = w.z - c.z, f = dx * Math.cos(c.yaw) - dz * Math.sin(c.yaw), s = dx * Math.sin(c.yaw) + dz * Math.cos(c.yaw), P = F.plow, wide = s < 0 ? P.left : P.right; if (Math.abs(f) < 9 && Math.abs(s) < 5.4 + (wide ? 5 : 0)) { const big = wide || (f * rev > 0 ? P[rev > 0 ? 'front' : 'back'] : 0); w.up = 0; score(w.s, big ? 300 : 200); ev('wall', w.s, big ? 'plow' : '', Math.round(Math.abs(c.v)), V3(w.x, 2, w.z)); c.v *= big ? .97 : .72; } }
  for (const s of G.s) if (G.w.filter(w => w.s === s && w.up).length < 1 && G.pt < 24) addWall(s);
  if (G.pt > (build.slots ? 38 : 30) && !G.air) phase('smash');
}

// ---------------------------------------------------------------- Up Back: PUT (one of these) THERE. You choose the part, somebody else points at the place
const EX = ['jet', 'plow', 'wing', 'lamp'], EXN = {jet: 'JETS', plow: 'PLOW', wing: 'WING', lamp: 'LAMPS'}, KIT = [0, 1, 0, 2, 3], SN = {front: 'FRONT', back: 'BACK', left: 'LEFT', right: 'RIGHT', roof: 'ROOF'}, SR = {front: 0, back: Math.PI, left: Math.PI / 2, right: -Math.PI / 2, roof: Math.PI};
const DOES = {jet: {front: 'It drives backwards now.', back: 'It is faster now.', left: 'It pulls to the right now.', right: 'It pulls to the left now.', roof: 'It jumps now.'},
  plow: {front: 'Each wall gives 300 points now.', back: 'It pushes only when you drive backwards.', left: 'It hits walls far to the left now.', right: 'It hits walls far to the right now.', roof: 'It does nothing there. It is a hat.'},
  wing: {front: 'It flies farther from a jump now.', back: 'It flies farther from a jump now.', left: 'It flies farther and leans now.', right: 'It flies farther and leans now.', roof: 'It flies farther from a jump now.'},
  lamp: {front: 'The cat runs in front of it now. Hit the cat.', back: 'The cat runs behind it now.', left: 'The cat runs on the left now.', right: 'The cat runs on the right now.', roof: 'The cat runs to the car now.'}};
const freeSlots = () => Object.keys(build?.slots || {}).filter(s => !G.x.some(i => i.s === s)), xHeld = pid => G.x.findIndex(i => i.h === pid), slotAt = s => build.slots[s].clone(), xTurn = () => G.s[G.x.filter(i => i.s).length % Math.max(1, G.s.length)];
function rigStart() { const n = KIT.length; G.x = KIT.map((k, i) => { const a = (i + .5) / n * 6.283 + .3, r = build.r + 5.2; return {k, x: Math.sin(a) * r, z: Math.cos(a) * r, h: '', s: '', of: {}}; }); G.xt = 0; H.xT = T; H.acc.clear(); H.prevG.clear(); }
function rigStep(dt) {
  const most = Math.max(1, Math.floor(G.s.length / 3)), open_ = freeSlots();
  for (const pid of G.s) { const q = presOf(pid); if (!q) continue; const was = H.prevG.get(pid) || 0, m = /^x(\d)$/.exec(q.t); if (q.g && !was && m && T > (stun.get(pid) || 0) && xHeld(pid) < 0 && G.x.filter(i => i.h).length < most) { const it = G.x[+m[1]]; if (it && !it.h && !it.s) { it.h = pid; it.of = {}; it.T = T; H.xT = T; ev('xgrab', pid, '', it.k, posOf(pid)); } }
    for (const it of G.x) if (it.h && it.h !== pid) { const s = q.t[0] === 'k' ? q.t.slice(1) : '', key = pid + it.k, ok = s && open_.includes(s), was_ = H.acc.get(key) || {s: '', t: 0}; H.acc.set(key, ok ? {s, t: was_.s === s ? was_.t + dt : 0} : {s: '', t: 0}); if (ok && was_.s === s && was_.t > .18 && it.of[pid] !== s) { it.of[pid] = s; ev('there', pid, it.h, 0, posOf(pid)); } } }
  for (const it of G.x) if (it.h) { const q = presOf(it.h); if (!q || !G.s.includes(it.h)) { it.h = ''; continue; } if (q.g) continue; const p = posOf(it.h), who = it.h; let hit = '', bd = 2.6; for (const s of new Set(Object.values(it.of))) { const d = slotAt(s).setY(slotAt(s).y + 1).distanceTo(p); if (d < bd && open_.includes(s)) { bd = d; hit = s; } } it.h = '';
    if (hit) { const by = Object.keys(it.of).find(k => it.of[k] === hit); it.s = hit; score(who, 150); score(by, 150); H.xT = T; ev('fit', who, by, it.k * 10 + Object.keys(SN).indexOf(hit), slotAt(hit)); } else { const k = Math.atan2(p.x || .1, p.z || .1), r = build.r + 5; it.x = Math.sin(k) * r; it.z = Math.cos(k) * r; ev('drop', who, '', 0, p); } it.of = {}; }
  for (const pid of G.s) H.prevG.set(pid, presOf(pid)?.g ? 1 : 0);
  if (G.x.every(i => i.s)) { G.xt += dt; if (G.xt > 2.6) phase('drive'); } else if (G.pt > 75 || T - H.xT > 22) phase('drive');
}
function rigBrain(pid, m) {   // a robot in the yard: it takes its turn, or it points at a place that nobody else points at
  const i = xHeld(pid), out = {goal: null, code: '', close: 0, sp: 26}; if (i >= 0) { const it = G.x[i], of = Object.entries(it.of), h = of.find(([p]) => !isBot(p)) || of[0]; out.close = 1; if (h && T - (H.xG || 0) > 1.5) { out.goal = slotAt(h[1]); out.goal.y += 1.1; if (m.p.distanceTo(out.goal) < .7) out.close = 0; } else out.goal = seatDir(angOf(pid) + Math.sin(T * 1.3) * .3).multiplyScalar(build.r + 2).setY(build.top + 3); return out; }
  const held = G.x.find(q => q.h); if (held) { const no = Object.entries(held.of).filter(([p]) => p !== pid).map(([, s]) => s), k = held.k + ':' + H.xG; let list = freeSlots().filter(s => !no.includes(s)); if (!list.length) list = freeSlots(); if (m.xk !== k || !list.includes(m.xs)) { m.xk = k; const good = {jet: ['back', 'left', 'roof', 'right'], plow: ['front', 'right', 'left'], wing: ['roof', 'back'], lamp: ['front', 'roof', 'left']}[EX[held.k]].filter(s => list.includes(s)); m.xs = good.length && rnd() < .75 ? good[Math.floor(rnd() * Math.min(2, good.length))] : list[Math.floor(rnd() * list.length)]; m.xw = T + .5 + rnd() * .7; } if (T > m.xw && m.xs) { out.goal = slotAt(m.xs); out.code = 'k' + m.xs; } return out; }
  if (xTurn() === pid || T - H.xT > 9) { const people = G.s.some(p => p !== pid && !isBot(p) && !presOf(p)?.i); if (T - H.xT > (xTurn() === pid ? people ? 2.4 : .8 : 9)) { let b = null, bd = 1e9; for (const [n, q] of G.x.entries()) if (!q.s && !q.h) { const d = Math.hypot(q.x - m.p.x, q.z - m.p.z); if (d < bd) { bd = d; b = n; } } if (b !== null) { out.goal = V3(G.x[b].x, 1.4, G.x[b].z); out.code = 'x' + b; out.close = m.p.distanceTo(out.goal) < .8 ? 1 : 0; } } } return out;
}
const xg = [], slotM = {}; function drawRig(dt) {
  while (xg.length > G.x.length) { const g = xg.pop(); g.removeFromParent(); g.ring && S.remove(g.ring); tag('x' + xg.length, '', V3(), 0, false); } const on = !!build && (G.ph === 'rig' || G.ph === 'built' && G.x.length || G.ph === 'drive' || G.ph === 'smash'), holder = G.x.find(i => i.h), pulse = .5 + .5 * Math.sin(T * 7), offers = new Map(); if (holder) for (const [p, s] of Object.entries(holder.of)) offers.set(s, p);
  G.x.forEach((it, i) => { let g = xg[i]; if (g && g.k !== it.k) { g.removeFromParent(); S.remove(g.ring); g = null; } if (!g) { g = xg[i] = YARD.things[EX[it.k]].clone(true); g.k = it.k; g.ring = mk(ringG, lit(0xffffff, .9)); g.pos = V3(it.x, 12, it.z); S.add(g); } g.visible = on && !g.gone; g.ring.visible = false; if (!on) return;
    if (it.s) { if (g.parent !== build.car) { build.car.add(g); g.position.copy(build.slots[it.s]); g.rotation.set(0, SR[it.s], EX[it.k] === 'jet' && it.s === 'roof' ? -.5 : 0); if (EX[it.k] === 'wing' && it.s === 'roof') g.rotation.y = Math.PI; g.scale.setScalar(1); } tag('x' + i, '', V3(), 0, false); return; }
    if (g.parent !== S) S.add(g); const h = my.hx === i && me.g ? myId : it.h, q = h ? h === myId ? V3(me.p[0] / 10, me.p[1] / 10, me.p[2] / 10) : hands.get(h)?.pos || posOf(h) : V3(it.x, 0, it.z); g.pos.lerp(q, 1 - Math.exp(-(h ? 30 : 12) * dt)); g.position.copy(g.pos); if (h) g.position.y -= 1.3; g.rotation.set(0, g.rotation.y + dt * (h ? 0 : .7), 0); const free = !h && !holder && G.ph === 'rig'; g.ring.visible = free; g.ring.position.set(g.pos.x, .3, g.pos.z); g.ring.scale.setScalar(2.9 + pulse * .4); g.ring.material.color.set(colOf(xTurn())[1]); tag('x' + i, EXN[EX[it.k]], V3(g.pos.x, 3.6, g.pos.z), 0xffffff, free); });
  for (const s in SN) { const m = slotM[s] ||= {a: mk(ringG, lit(0xffffff, .95)), b: mk(discG, lit(0xffffff, .35), 8)}, by = offers.get(s), see = on && G.ph === 'rig' && holder && build.slots?.[s] && freeSlots().includes(s) && (holder.h === myId ? !!by : true); for (const q of [m.a, m.b]) { q.visible = !!see; if (see) { q.position.copy(build.slots[s]).add(v1.set(0, .35, 0)); q.scale.setScalar(2 + pulse * .3); q.material.color.set(by ? colOf(by)[1] : colOf(holder.h)[1]); } } m.b.visible = !!see && !!by; tag('k' + s, SN[s], build.slots?.[s] ? slotAt(s).add(v1.set(0, 1.4, 0)) : V3(), by ? colOf(by)[1] : 0xffffff, !!see); }
  if (G.ph === 'drive' && !calm) for (const it of G.x) if (EX[it.k] === 'jet' && it.s && rnd() < dt * 16) { const g = xg[G.x.indexOf(it)]; v1.set(3.2, 1.4, (rnd() - .5) * 2).applyMatrix4(g.matrixWorld); sparks.burst(v1, 1, 3, ['#ff7a1a', '#ffd21a', '#ffffff']); }
}
function flingRig() { build.car.updateMatrixWorld(true); G.x.forEach((it, i) => { const g = xg[i]; if (!g || g.gone) return; g.gone = 1; g.visible = false; const q = YARD.things[EX[it.k]].clone(true); g.getWorldPosition(q.position); q.rotation.y = rnd() * 6; bits.add(q, V3((rnd() - .5) * 24, 16 + rnd() * 10, (rnd() - .5) * 24), {h: .3, life: 4}); }); }

// ---------------------------------------------------------------- robots, and your own hand while you only watch
function brain(pid, pr, m, dt) {
  m.p ||= V3(...pr.p.map(x => x / 10)); const human = pid === myId, mem = m, a = G.a.find(q => q.o === pid), g0 = gold(), held = heldBy(pid); let goal = null, code = '', close = 0, sp = 30, wig = 0; m.need ||= new Map(); const st = T < (stun.get(pid) || 0);
  if (st) { pr.g = 0; pr.t = ''; pr.w = 0; return; }
  const lift = p => V3(p.x, Math.max(p.y, 1), p.z), brickAt = q => { const j = build.jobs[q.j]; return V3(q.x, j.merge ? j.from.y : j.s.y / 2, q.z); };
  if (!build || loading || G.ph === 'load' || G.ph === 'boom') { goal = seatDir(angOf(pid)).multiplyScalar(18).setY(9); }
  else if (G.ph === 'rig') { const o = rigBrain(pid, m); goal = o.goal || seatDir(angOf(pid) + Math.sin(T * .5 + (cols.get(pid) || 0)) * .35).multiplyScalar(build.r + 8).setY(4); code = o.code; close = o.close; sp = o.goal ? o.sp : 12; }
  else if (G.ph === 'drive') { const w = G.w.filter(w => w.s === pid && w.up).sort((x, y) => Math.hypot(x.x - G.car.x, x.z - G.car.z) - Math.hypot(y.x - G.car.x, y.z - G.car.z))[0]; goal = w ? V3(w.x, 2.5, w.z) : V3(G.car.x, 3, G.car.z); sp = 40; }
  else if (G.ph === 'smash') { if (!m.sm || T > m.smT) { const l = build.home.filter(h => h.o.visible); m.sm = l.length ? l[Math.floor(rnd() * l.length)].c.clone().applyMatrix4(build.car.matrixWorld).add(V3((rnd() - .5) * 5, 0, (rnd() - .5) * 5)) : V3(0, 2, 0); m.smT = T + .16 + rnd() * .2; } goal = m.sm; sp = 75; }
  else if (G.ph === 'run' && balls.size) { let b = null, bd = 1e9; for (const q of balls.values()) { const d = m.p.distanceTo(q.o.position); if (d < bd) { bd = d; b = q; } } goal = b.o.position.clone().addScaledVector(b.v, .12).setY(1.4); sp = human ? 30 : 19; }
  else if (G.ph !== 'build') goal = V3(0, build.top + 3, 0).addScaledVector(seatDir(angOf(pid)), build.r + 5);
  else {
    const c = G.cat, near = c.m !== 'away' && c.m !== 'leave' && Math.hypot(c.x, c.z) < build.r + 19, taken = G.s.some(q => q !== pid && (presOf(q)?.w || 0) > 13), brave = mem.brave ??= rnd();
    if (near && !held && !taken && (c.m === 'walk' || c.m === 'chase' || c.m === 'swat' || c.m === 'splat') && (mem.cat === c.id || (mem.cat !== -c.id && (rnd() < .5 || human ? (mem.cat = c.id) : (mem.cat = -c.id)) > 0)) && c.hp > 0) { m.out ??= T + 6 + rnd() * 4; if (T > m.out) { mem.cat = -c.id; m.out = null; } else { const o = Math.atan2(c.x, c.z) + .5, r = Math.hypot(c.x, c.z) - 3; goal = V3(Math.sin(o) * r + Math.sin(T * 13) * 2.6, 1.6, Math.cos(o) * r + Math.cos(T * 13) * 2.6); sp = 60; } }
    else if ((c.m === 'crouch' || c.m === 'leap') && c.who === pid) { if (m.dodge === undefined) m.dodge = rnd() < .8 ? .5 + rnd() * .1 : 9; const back = V3(c.x, 0, c.z).normalize(), side = V3(-back.z, 0, back.x); goal = c.m === 'leap' && c.t > .08 && m.dodge < 5 || c.m === 'crouch' && c.t > m.dodge ? V3(c.x1 ?? m.p.x, 2, c.z1 ?? m.p.z).addScaledVector(side, 9).addScaledVector(back, 3) : m.p.clone(); sp = 70; }
    if (c.m !== 'crouch' && c.m !== 'leap') m.dodge = undefined;
    if (!goal && g0) { const j = build.jobs[g0.j]; if (g0.h === pid) { goal = lift(j.c).add(V3(0, .8, 0)); sp = 17; close = 1; if (m.p.distanceTo(goal) < .7) close = 0; } else if (g0.h) { goal = posOf(g0.h); code = `b${g0.j}`; sp = 24; m.yk = m.p.distanceTo(goal) < 1.6 ? (m.yk || 0) + dt : 0; close = m.yk > .5 + brave * .7 ? 1 : 0; if (close) m.yk = 0; } else { goal = brickAt(g0); code = `b${g0.j}`; sp = 20 + brave * 7; close = m.p.distanceTo(goal) < .8 ? 1 : 0; } }
    if (!goal && held && !held.gold) { close = 1; if (held.t2) { const q = build.jobs[held.j].c; goal = V3(q.x, q.y + .6, q.z); sp = 22; if (Math.hypot(m.p.x - q.x, m.p.z - q.z) < .5) close = 0; } else { const d = seatDir(angOf(pid) + Math.sin(T * 1.3) * .4); goal = d.multiplyScalar(build.r + 3).setY(build.top * .6 + 4); } }
    if (!goal && a && !a.h && a.t1 && !lastFree(pid)) { goal = brickAt(a); code = `b${a.j}`; close = m.p.distanceTo(goal) < .8 ? 1 : 0; sp = 24; }
    if (!goal) { let best = null, bs = -9; for (const q of G.a) { if (q.gold || q.o === pid) continue; const k = q.j + (q.h ? 'g' : 'b'), c0 = q.h ? `g${q.j}` : `b${q.j}`, told = q.h ? q.t2 : q.t1; if (!m.need.has(k)) m.need.set(k, T + .3 + rnd() * .6); if (T < m.need.get(k)) continue; if (told && told !== pid) continue; if (G.s.some(o => o !== pid && presOf(o)?.t === c0) && m.job !== c0) continue; const soloLate = isBot(q.o) && !human && !me.i && T - Math.max(q.T, q.hT || 0) < 6 && G.s.filter(o => !isBot(o)).length === 1; if (soloLate) continue; const s = (isBot(q.o) ? 0 : 3) + (q.h ? 1 : 0) + (m.job === c0 ? 2 : 0); if (s > bs) { bs = s; best = [q, c0]; } } if (best) { const [q, c0] = best; m.job = c0; code = c0; goal = q.h ? build.jobs[q.j].c.clone() : brickAt(q); sp = 42; } else m.job = ''; }
    if (!goal) { const d = seatDir(angOf(pid) + Math.sin(T * .5 + (cols.get(pid) || 0)) * .35); goal = d.multiplyScalar(build.r + 8).setY(4 + Math.sin(T * 1.7 + (cols.get(pid) || 0) * 2)); sp = 12; }
  }
  const d = goal.clone().sub(m.p), l = d.length(); m.v = mix(m.v || 0, Math.min(sp, l * 9), 1 - Math.exp(-14 * dt)); if (l > .001) m.p.addScaledVector(d, Math.min(1, m.v * dt / l)); wiggle(pr, m, m.p, dt); pr.p = [R1(m.p.x), R1(m.p.y), R1(m.p.z)]; pr.t = l < 1.6 ? code : ''; pr.g = close; pr.q = 0; if (close && !heldBy(pid) && xHeld(pid) < 0) { m.gt = (m.gt || 0) + dt; if (m.gt > .35) { m.gt = 0; pr.g = 0; } } else m.gt = 0;   // nothing in the fingers? then pinch again
}
function wiggle(pr, m, p, dt) { m.h ||= []; m.h.push([T, p.x, p.z]); while (m.h.length > 2 && T - m.h[0][0] > .7) m.h.shift(); let len = 0; for (let i = 1; i < m.h.length; i++) len += Math.hypot(m.h[i][1] - m.h[i - 1][1], m.h[i][2] - m.h[i - 1][2]); const a = m.h[0], net_ = Math.hypot(p.x - a[1], p.z - a[2]); pr.w = Math.round((len - net_) / .7 * 10) / 10; }

// ---------------------------------------------------------------- your hand: mouse, finger, or Hand Butter
const ptr = {x: innerWidth / 2, y: innerHeight * .62, down: false, t: -99, src: '', was: false}, my = {hx: -1, keep: -9, held: null, hold: null, holdT: 0, m: {}, cand: null}, el = R.domElement; let voice = false;
const wake = () => { voice = true; band.wake(); };
el.addEventListener('pointerdown', e => { wake(); try { el.setPointerCapture(e.pointerId); } catch {} Object.assign(ptr, {x: e.clientX, y: e.clientY, down: true, t: T, src: e.pointerType || 'mouse'}); });
addEventListener('pointermove', e => { if (ptr.src === 'cam' && T - ptr.t < .5 && e.pointerType !== 'touch') return; if (e.pointerType === 'mouse' || ptr.down) Object.assign(ptr, {x: e.clientX, y: e.clientY, t: T, src: e.pointerType || 'mouse'}); });
for (const k of ['pointerup', 'pointercancel']) addEventListener(k, e => { if (ptr.src !== 'cam') ptr.down = false; ptr.t = T; });
const ray = new THREE.Ray(), pl = new THREE.Plane(), v1 = V3(), v2 = V3(), pv = V3();
const toScreen = p => { pv.copy(p).project(cam); return {x: (pv.x + 1) / 2 * innerWidth, y: (1 - pv.y) / 2 * innerHeight, ok: pv.z < 1}; };
function rayAt(y) { v1.set(ptr.x / innerWidth * 2 - 1, 1 - ptr.y / innerHeight * 2, .5).unproject(cam); ray.origin.copy(cam.position); ray.direction.copy(v1).sub(cam.position).normalize(); pl.set(UP, -y); const q = ray.intersectPlane(pl, V3()); if (!q) return ray.origin.clone().addScaledVector(ray.direction, 60); const r = Math.hypot(q.x, q.z); if (r > 42) q.multiplyScalar(42 / r).setY(y); return q; }
function rayPile() { const q = new THREE.Box3(V3(build.box.min.x, 0, build.box.min.z), V3(build.box.max.x, Math.max(1, ...build.jobs.map((j, i) => build.st[i] === 2 ? j.box.max.y : 0)), build.box.max.z)); rayAt(0); const h = ray.intersectBox(q, V3()); return h || rayAt(.2); }
function handStep(dt) {
  if (butter.on && butter.at2) { const c = butter.now(); if (c) Object.assign(ptr, {x: c.u * innerWidth, y: c.v * innerHeight, down: c.pinch, t: T, src: 'cam'}); }
  const human = T - ptr.t < (ptr.src === 'cam' ? 1.2 : ptr.src === 'mouse' ? 9 : 8) || ptr.down; me.on = 1; me.i = human ? 0 : 1; if (!human || !build) { my.hold = null; me.idle = 1; brain(myId, me, my.m, dt); my.auto = true; return; } me.idle = 0;
  const m = my.m; if (my.auto) { my.auto = false; m.p = null; m.job = ''; my.took = T; me.g = 0; const a = host && heldBy(myId), i = host && G.x.find(q => q.h === myId); if (a) { const j = build.jobs[a.j], k = angOf(myId) + .5; a.h = ''; a.t2 = ''; if (j.merge) { a.x = j.from.x; a.z = j.from.z; } else { a.x = Math.sin(k) * (build.r + 5); a.z = Math.cos(k) * (build.r + 5); } } if (i) { i.h = ''; i.of = {}; } } const edge = ptr.down && !ptr.was, up = !ptr.down && ptr.was; ptr.was = ptr.down; let code = '', p = null; const stunned = T < (stun.get(myId) || 0) || my.stun > T;
  if (G.ph === 'build') {
    let held = heldBy(myId); if (held && my.hold !== held.j) my.hold = held.j; if (my.hold !== null && !held && T - my.holdT > .7) my.hold = null; const act = my.hold !== null ? G.a.find(a => a.j === my.hold) : null;
    if (act && ptr.down && !stunned) { const j = build.jobs[act.j]; let best = null; const spot = act.gold || act.t2 ? j.c : null; if (spot) { const s = toScreen(spot); if (Math.hypot(s.x - ptr.x, s.y - ptr.y) < near()) best = spot; } if (best) { p = best.clone(); p.y += .3; } else p = rayAt(rayPile().y + j.s.y / 2 + .8); code = 'x'; my.at = best; }
    else { if (act && up) { me.g = 0; my.hold = null; } const list = cands(); let b = null, bd = near(); for (const c of list) { const s = toScreen(c.p), d = Math.hypot(s.x - ptr.x, s.y - ptr.y) + (c.decoy ? 14 : c.grab ? -20 : 0); if (d < bd) { bd = d; b = c; } } my.cand = b; if (b) { p = b.p.clone(); code = b.code; } else p = rayPile();
      if (!stunned && ptr.down && b && b.grab && (edge || b.gold)) { if (b.decoy) { if (edge) notMe(b.decoy); } else { my.hold = b.j; my.holdT = T; } } }
    me.g = my.hold !== null && ptr.down && !stunned ? 1 : 0; if (me.g && T - my.holdT < .5 && !held) code = 'b' + my.hold;
  } else if (G.ph === 'rig') {
    let h = xHeld(myId); if (h >= 0) my.hx = h; else if (my.hx >= 0 && T - my.holdT > .7) my.hx = -1; const list = [];
    if (my.hx >= 0 && ptr.down && !stunned) { for (const s of new Set(Object.values(G.x[my.hx]?.of || {}))) list.push({p: slotAt(s), s}); } else { if (up) my.hx = -1; const other = G.x.find(i => i.h && i.h !== myId); if (other) for (const s of freeSlots()) list.push({p: slotAt(s), code: 'k' + s}); else G.x.forEach((i, n) => { if (!i.s && !i.h) list.push({p: V3(i.x, 1.2, i.z), code: 'x' + n, grab: n}); }); }
    let b = null, bd = near() * 1.25; for (const c of list) { const s = toScreen(c.p), d = Math.hypot(s.x - ptr.x, s.y - ptr.y); if (d < bd) { bd = d; b = c; } } my.cand = b; if (b) { p = b.p.clone(); code = b.code || ''; if (b.s) p.y += 1.1; } else p = my.hx >= 0 ? rayAt(build.top * .6 + 2) : rayPile();
    if (!stunned && ptr.down && b && b.grab !== undefined && edge) { my.hx = b.grab; my.holdT = T; } me.g = my.hx >= 0 && ptr.down && !stunned ? 1 : 0; if (me.g && T - my.holdT < .5 && h < 0) code = 'x' + my.hx;
  } else { me.g = 0; my.hx = -1; if (G.ph === 'smash' || G.ph === 'boom') { p = rayParts(); if (edge) my.hammer = T; } else { p = rayAt(.4); p.y += .6; if (G.ph !== 'drive' && Math.abs(p.x) < build.r && Math.abs(p.z) < build.r) p = rayParts(); } }
  if (up && my.held) { my.keep = T + .14; my.kp = my.held; } my.held = me.g ? p.clone() : null; if (T < my.keep && !me.g) { p = my.kp.clone(); code = ''; }   // where you let go is where it was let go
  if (stunned) { me.g = 0; code = ''; p = m.last || p; } m.last = p; wiggle(me, m, p, dt); me.p = [R1(p.x), R1(p.y), R1(p.z)]; me.t = code; me.q = ptr.src === 'cam' && butter.pts ? butter.pts.map(x => Math.round(x * 10)) : 0;
}
const near = () => Math.max(ptr.src === 'touch' ? 52 : 40, Math.min(innerWidth, innerHeight) * .062);
function cands() {
  const l = []; for (const a of G.a) { const j = build.jobs[a.j], w = views.get(a.j); if (!w) continue; const other = a.o !== myId; if (!a.h) l.push({code: 'b' + a.j, j: a.j, p: w.p.clone(), grab: a.gold || !other, gold: a.gold}); else if (a.gold && a.h !== myId) l.push({code: 'b' + a.j, j: a.j, p: w.p.clone(), grab: 1, gold: 1}); else if (a.h !== myId && !a.gold) l.push({code: 'g' + a.j, p: j.c.clone()}); }
  for (const d of decoys) if (d.g.visible) l.push({code: '', p: d.g.position.clone(), grab: 1, decoy: d}); return l;
}
function rayParts() { rayAt(0); const inv = new THREE.Matrix4().copy(build.car.matrixWorld).invert(), r = ray.clone().applyMatrix4(inv), b = new THREE.Box3(); let best = null, bd = 1e9; for (const h of build.home) if (h.o.visible) { b.setFromCenterAndSize(h.c, h.s); const q = r.intersectBox(b, v2); if (q) { const d = q.distanceTo(r.origin); if (d < bd) { bd = d; best = q.clone(); } } } return best ? best.applyMatrix4(build.car.matrixWorld) : rayAt(1); }

// ---------------------------------------------------------------- the bricks that are nobody's
const decoys = []; function notMe(d) { if (d.v) return; d.v = 13; pop('NOT YOURS', d.g.position.clone().add(V3(0, 2, 0)), 0xffffff, 'sm'); band.bonk(); }
function scatter() { decoys.forEach(d => S.remove(d.g)); decoys.length = 0; const r = rng(9 + G.rd), n = small ? 7 : 10, pool = build.home.filter(h => h.s.x < 6.5 && h.s.z < 6.5 && !build.jobs.some(j => j.merge && j.objs.includes(h.o))); for (let i = 0; i < n && pool.length; i++) { const h = pool[Math.floor(r() * pool.length)], was = h.o.visible; h.o.visible = true; const l = loose([h.o], S); h.o.visible = was; const a = (i + r() * .6) / n * 6.28, q = build.r + 4.5 + r() * 7; l.g.position.set(Math.sin(a) * q, l.size.y / 2, Math.cos(a) * q); if (Object.values(build.bench).some(b => Math.hypot(b.at.x - l.g.position.x, b.at.z - l.g.position.z) < 6.5)) continue; l.g.rotation.y = Math.floor(r() * 4) * Math.PI / 2 + (r() - .5) * .5; S.add(l.g); const e = eyes.add(new THREE.Box3().setFromCenterAndSize(V3(), l.size), 'decoy'); e.keep = 1; e.off.copy(l.g.position); decoys.push({g: l.g, y: l.size.y / 2, e, v: 0}); } }

// ---------------------------------------------------------------- things that happen, on every screen
const fx = {
  knock(o) { const l = loose([o], S); l.g.position.copy(l.c); const v = V3().copy(l.c).setY(0); if (v.lengthSq() < .1) v.set(rnd() - .5, 0, rnd() - .5); v.normalize().multiplyScalar(5 + rnd() * 11); v.y = 9 + rnd() * 13; if (fx.from) v.addScaledVector(V3().copy(l.c).sub(fx.from).setY(0).normalize(), 9); bits.add(l.g, v, {h: l.size.y / 2, life: 2.6 + rnd() * 1.2}); },
  crash() { shake = 1.3; band.boom(); band.bonk(); },
  click(j) { shake = Math.max(shake, .35); band.click(build.done % 8, true); sparks.burst(V3(j.c.x, j.box.max.y, j.c.z), 20, 9, ['#ffffff', '#ffd21a']); eyes.cover(j.box, 'm'); const e = eyes.add(j.box, 'm'); e.pop = 0; if (eyes.list.filter(q => q.tag === 'm').length > 14) eyes.list.splice(eyes.list.findIndex(q => q.tag === 'm'), 1); },
  tap(i) { if (i % 2 === 0) band.tap(0); }
};
const say = (t, pid) => { if (band.muted || !voice || !('speechSynthesis' in window)) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.pitch = .5 + ((cols.get(pid) || 0) * .37) % 1.4; u.rate = 1.25; speechSynthesis.speak(u); } catch {} };
function happen(e) {
  const [, k, a, b, n, x, y, z] = e, p = x === undefined ? null : V3(x / 10, y / 10, z / 10), c = a && cols.has(a) ? colOf(a)[1] : 0xffffff, mineToo = b === myId;
  if (k === 'that') { pop('THAT', p.clone().add(V3(0, 2.4, 0)), c, mineToo ? 'xl' : ''); if (mineToo) band.tick(3); if (a === myId) skill('point'); say('That!', a); }
  else if (k === 'there') { pop('THERE', p.clone().add(V3(0, 2.4, 0)), c, mineToo ? 'xl' : ''); if (mineToo) band.tick(6); if (a === myId) skill('point'); say('There!', a); }
  else if (k === 'grab') { band.whoosh(.25, true); if (a === myId) skill('hold'); }
  else if (k === 'put') { pop('HERE!', p.add(V3(0, 2.6, 0)), c, 'xl'); if (a === myId || b === myId) flash(`+${n ? 150 : 100}`); if (a === myId) skill('put'); }
  else if (k === 'bonk') { if (a === myId && T - (my.took ?? -9) < 1.5) return; pop('NO', p, 0xffffff); band.bonk(); shake = Math.max(shake, .4); if (a === myId) hintNow('Wrong place. Put the brick under the finger.', 2.4); }
  else if (k === 'psst') { if (a === myId) hintNow('No finger came. The white ring shows your brick.', 2.4); }
  else if (k === 'psst2') { if (a === myId) hintNow('No finger came. The white circle shows the place.', 2.4); }
  else if (k === 'gold') { big('GOLD!', GOLD); band.click(7, true); }
  else if (k === 'yoink') { pop('MINE!', p.add(V3(0, 2, 0)), c, 'xl'); band.whoosh(.3, false); shake = Math.max(shake, .3); }
  else if (k === 'goldin') { big(a === myId ? 'YOURS!' : `${nameOf(a)}!`, c); sparks.burst(p, 60, 15, ['#ffc400', '#fff3b0', '#ffffff']); band.boom(); if (a === myId) flash('+300'); }
  else if (k === 'cat') { big('CAT!', 0xff9a2e); band.meow(true); hintNow(G.ph === 'drive' ? 'Drive into the cat to break it.' : 'The cat breaks the build. Move your finger fast. The cat follows it.', G.ph === 'drive' ? 3 : 6); }
  else if (k === 'raise') { pop('MOVE FAST!', V3(G.cat.x, 14, G.cat.z), 0xffffff, 'xl'); band.meow(true); }
  else if (k === 'leap') band.whoosh(.4, true);
  else if (k === 'miss') { pop('MISSED!', p.add(V3(0, 5, 0)), c, 'xl'); cat.burst(bits, 9, p); band.bonk(); shake = Math.max(shake, .6); if (a === myId) flash('+50'); }
  else if (k === 'caught') { pop('CAUGHT!', p.add(V3(0, 3, 0)), 0xff9a2e, 'xl'); const h = hands.get(a); if (h) h.squash = 1.3; if (a === myId) { my.stun = T + 1.2; my.hold = null; my.hx = -1; shake = .8; } band.meow(false); }
  else if (k === 'burst') { cat.burst(bits, Infinity, p, 17); big('CAT IN PIECES!', c); band.boom(); band.click(5, true); shake = 1.4; if (a === myId) flash('+300'); after(1.5, () => hintNow('The cat builds itself again. It comes back.', 3)); }
  else if (k === 'swat') { fx.from = p; pop('CRASH', p, 0xff9a2e, 'xl'); band.meow(false); after(.3, () => { fx.from = null; }); hintNow('The cat broke the build. Put the bricks back.', 2.6); }
  else if (k === 'wall') { knockWall(a, p, n); pop(a === myId ? b ? '+300' : '+200' : nameOf(a), p.clone().add(V3(0, 4, 0)), c, 'xl'); band.boom(); shake = Math.max(shake, .9); if (n > 13) loosen(); }
  else if (k === 'xgrab') { H.xT = H.xG = T; band.whoosh(.25, true); if (a === myId) skill('hold'); }
  else if (k === 'fit') { H.xT = T; const t = EX[Math.floor(n / 10)], sl = Object.keys(SN)[n % 10]; big(`${EXN[t]}: ${SN[sl]}`, c); hintNow(DOES[t][sl], 3.4); sparks.burst(p, 34, 12, ['#ffffff', css(c)]); band.boom(); band.click(6, true); shake = Math.max(shake, .6); if (a === myId || b === myId) flash('+150'); if (a === myId) skill('put'); }
  else if (k === 'air') { pop(`JUMP +${n}`, p, c, 'xl'); band.boom(); shake = Math.max(shake, .8); sparks.burst(p.setY(.5), 22, 9, ['#d8b070', '#a9835a']); if (a === myId) flash(`+${n}`); }
  else if (k === 'jet') { band.whoosh(.4, true); sparks.burst(p, 16, 8, ['#ff7a1a', '#ffd21a']); }
  else if (k === 'ball') dropBall(n, p);
  else if (k === 'yum') { const q = balls.get(n); if (q) { q.life = 0; q.keep = false; balls.delete(n); } pop(a === myId ? '+100' : nameOf(a), p.add(V3(0, 2, 0)), c, a === myId ? 'xl' : ''); sparks.burst(p, 14, 8, [css(COL[n % COL.length][1])]); band.tick(5); }
  else if (k === 'join') { hintNow(`${colOf(a)[0]} joined the table.`, 2.5); band.click(4, true); } else if (k === 'left') hintNow('A player left the table.', 2.5);
  else if (k === 'phase') phaseFx(a);
}
function phaseFx(p) {
  if (p === 'built') { big('BUILT!', 0xffffff); build?.whole(); outA = build ? outlet(build) : 0; after(.5, () => { if (has(G.nx)) Build.kit(G.nx).catch(() => {}); }); decoys.forEach(d => { d.keep = 1; }); band.boom(); for (let i = 0; i < 5; i++) after(i * .2, () => sparks.burst(V3((rnd() - .5) * 14, build.top + 3, (rnd() - .5) * 12), 26, 13, G.s.map(s => css(colOf(s)[1])))); eyes.drop('m'); }
  if (p === 'rig') { build?.whole(); if (build) build.wh = 1; eyes.drop('m'); H.xT = T; decoys.forEach(d => { if (d.g.visible) d.bye = 1; }); big('ADD PARTS', 0xffffff); after(1.8, () => big('')); }
  if (p === 'drive') { build?.whole(); eyes.drop('m'); big('DRIVE!', colOf(myId)[1]); after(1.6, () => big('')); }
  if (p === 'run') { build?.whole(); eyes.drop('m'); runT = build?.K.mot ? build.K.t0 + .5 : 0; big('ON!', 0xffffff); after(1.2, () => big('')); outA = build ? outlet(build) : 0; }
  if (p === 'smash') { big('SMASH IT!', 0xff5a3c); after(2, () => big('')); if (build?.K.balls && build.K.mot) build.K.linkNodes.forEach(n => { n.matrix.identity(); n.matrixWorldNeedsUpdate = true; }); }
  if (p === 'boom') { boom(); }
}
function knockWall(s, p, v) { const w = walls.find(q => q.s === s && Math.hypot(q.x - p.x, q.z - p.z) < 1.5 && q.G.visible); if (!w) return; w.G.visible = false; const d = V3(Math.cos(G.car.yaw), 0, -Math.sin(G.car.yaw)).multiplyScalar(G.car.v < 0 ? -1 : 1); w.G.children.forEach(o => { const q = o.clone(); q.position.add(w.G.position); bits.add(q, d.clone().multiplyScalar(v * (.5 + rnd() * .8)).add(V3((rnd() - .5) * 13, 7 + rnd() * 12, (rnd() - .5) * 13)), {h: .6, life: 3 + rnd()}); }); }
function off(h, v) { const w = h.o.visible; if (!w) return; const l = loose([h.o], S); h.o.visible = false; l.g.position.copy(l.c); bits.add(l.g, v, {h: l.size.y / 2, life: 2.8 + rnd() * 1.4}); }
function loosen() { const l = build.home.filter(h => h.o.visible && h.c.y > build.top * .55); if (l.length > 6) { const h = l.sort((a, b) => b.c.y - a.c.y)[Math.floor(rnd() * 4)]; build.car.updateMatrixWorld(true); off(h, V3((rnd() - .5) * 9, 12, (rnd() - .5) * 9)); } }
function boom() { if (!build) return; big('', 0); build.car.updateMatrixWorld(true); const c = build.car.position; if (build.slots) flingRig(); build.home.filter(h => h.o.visible).sort(() => rnd() - .5).forEach((h, i) => { if (i < 90) { const w = h.c.clone().applyMatrix4(build.car.matrixWorld), v = w.sub(c).setY(0).normalize().multiplyScalar(6 + rnd() * 16); v.y = 10 + rnd() * 20; off(h, v); } else h.o.visible = false; }); balls.clear(); if (build.K.balls) build.K.balls.visible = false; band.boom(); band.bonk(); shake = 1.6; after(.7, () => big('AGAIN!', 0xffffff)); }

// ---------------------------------------------------------------- walls, one colour each
const outlet = b => { const f = b.K.mot?.frames, o = V3(); if (!f) return 0; for (let k = 1; k < f.length; k++) { const i = f[k].S.findIndex((v, n) => v === 1 && f[k - 1].S[n] === 0); if (i >= 0) { o.set(...f[k - 1].B[i]).applyMatrix4(b.K.root.matrixWorld); break; } } return Math.atan2(o.x, o.z); };
const walls = [], wallM = new Map(); function drawWalls() {
  for (const w of G.w) { let q = walls.find(v => v.s === w.s && v.n === w.n && v.x === w.x && v.z === w.z); if (w.up && !q) { const g = new THREE.Group(); if (!wallM.has(w.s)) wallM.set(w.s, new THREE.MeshStandardMaterial({roughness: .4})); const m = wallM.get(w.s); m.color.set(colOf(w.s)[1]); [[0, 0], [0, 1], [0, -1], [1, .5], [1, -.5], [2, 0]].forEach(([r, k]) => { const o = new THREE.Mesh(YARD.brick, m); o.position.set(k * 4.02, 1.2 + r * 1.2, 0); o.castShadow = true; g.add(o); }); g.position.set(w.x, 0, w.z); g.rotation.y = 0; S.add(g); walls.push({s: w.s, n: w.n, x: w.x, z: w.z, G: g, t: T}); } }
  for (let i = walls.length - 1; i >= 0; i--) { const v = walls[i]; if (!G.w.some(w => w.up && w.s === v.s && w.n === v.n && w.x === v.x) || G.ph !== 'drive') { S.remove(v.G); walls.splice(i, 1); } else { const u = clamp((T - v.t) * 3); v.G.scale.setScalar(calm ? 1 : .01 + u * (1.25 - .25 * u)); } }
}

// ---------------------------------------------------------------- words on the screen
let bigT = 0, hintT = 0, hintTxt = '', jobs = []; const after = (s, f) => jobs.push({t: T + s, f});
function big(t, c) { const e = $('call'); e.textContent = t; e.style.color = c ? css(c) : '#fff'; e.classList.remove('go'); void e.offsetWidth; if (t) e.classList.add('go'); bigT = T + 2.2; }
const hintNow = (t, d) => { hintTxt = t; hintT = T + d; };
function pop(t, p, c, cls = '') { const s = toScreen(p); if (!s.ok) return; const e = document.createElement('div'); e.className = 'pop big ' + cls; e.textContent = t; e.style.color = css(c); const w = Math.min(innerWidth * .4, t.length * (cls === 'xl' ? 21 : cls === 'sm' ? 6 : 13)); e.style.left = clamp(s.x, w, innerWidth - w) + 'px'; e.style.top = clamp(s.y, 110, innerHeight - 90) + 'px'; document.body.append(e); pops.push(e); while (pops.length > 4) pops.shift().remove(); after(.95, () => { e.remove(); const i = pops.indexOf(e); if (i >= 0) pops.splice(i, 1); }); }
const pops = [];
function flash(t) { const e = $('plus'); e.textContent = t; e.classList.remove('go'); void e.offsetWidth; e.classList.add('go'); }
const tagEls = new Map(); function tag(k, t, p, c, on) { let e = tagEls.get(k); if (!on) { if (e) { e.remove(); tagEls.delete(k); } return; } if (!e) { e = document.createElement('div'); e.className = 'need'; document.body.append(e); tagEls.set(k, e); } if (e.textContent !== t) e.textContent = t; e.style.background = css(c); const s = toScreen(p); e.style.transform = `translate(-50%,-100%) translate(${clamp(s.x, 40, innerWidth - 40).toFixed(1)}px,${clamp(s.y, 120, innerHeight - 70).toFixed(1)}px)`; e.style.opacity = s.ok ? 1 : 0; }
let chipKey = ''; function hud() {
  const k = G.s.map(s => s + (G.sc[s] || 0) + cols.get(s)).join(); if (k !== chipKey) { chipKey = k; $('chips').replaceChildren(...G.s.map(s => { const e = document.createElement('span'); e.className = 'chip' + (s === myId ? ' me' : ''); e.style.background = css(colOf(s)[1]); e.textContent = `${s === myId ? 'YOU' : colOf(s)[0] + (isBot(s) ? ' ROBOT' : '')} ${(G.sc[s] || 0).toLocaleString('en')}`; return e; })); }
  $('bar').firstChild.style.width = (build ? build.count / build.all.length * 100 : 0) + '%'; const a = mine(), g = gold(), h = a && (a.h === myId || my.hold === a.j), w = [$('w1'), $('w2'), $('w3')], P = G.ph === 'build' && (a || g); $('phrase').style.opacity = P ? 1 : 0;
  const on = (e, c) => { e.style.color = c ? css(c) : ''; e.classList.toggle('on', !!c); }, cc = p => p === '*' ? 0xffffff : colOf(p)[1]; if (P) { const y = colOf(myId)[1]; if (g) { on(w[0], GOLD); on(w[1], g.h ? cc(g.h) : 0); on(w[2], g.h === myId ? GOLD : 0); } else { on(w[0], y); on(w[1], h ? cc(a.by || myId) : a.t1 ? cc(a.t1) : 0); on(w[2], h && a.t2 ? cc(a.t2) : 0); } }
  const gd = guide(); let t = T < hintT ? hintTxt : gd?.t || '';
  if (hintEl.textContent !== t) { hintEl.textContent = t; hintEl.hidden = !t; } if (T > bigT && $('call').textContent) $('call').textContent = '';
}

// ---------------------------------------------------------------- what to do now: one instruction, and a drawn hand that shows it
// Every line is an order that can be done at once: the condition first, then one action. The hand shows the action
// at the real place, until this player has done it by themselves.
const SK = {point: 2, hold: 1, put: 1}, done = {point: 0, hold: 0, put: 0}; try { if (localStorage.getItem('ptt-known') && !qs.has('learn')) for (const k in SK) done[k] = SK[k]; } catch {}
const known = k => k ? done[k] >= SK[k] : Object.keys(SK).every(known), learning = () => !known() && !me.idle;
function skill(k) { if (me.idle || known(k)) return; done[k]++; if (known(k)) { const e = $('st-' + k); e.classList.add('ok'); band.click(5, true); if (known()) { try { localStorage.setItem('ptt-known', 1); } catch {} hintNow('You know all three moves. Build faster for more points.', 2.6); after(2.4, () => { $('steps').classList.remove('see'); }); } } }
const press = () => ptr.src === 'cam' ? 'Pinch' : ptr.src === 'touch' ? 'Touch and hold' : 'Press and hold', low = p => colOf(p)[0].toLowerCase(), aCol = p => p === '*' ? 'white' : low(p);
function guide() {   // -> {t: the instruction, k: the move, at: where, to: where to}
  if (!build || loading || G.ph === 'load') return {t: 'Loading the bricks…'}; const say_ = (t, k, at, to) => ({t, k, at, to});
  if (me.idle && ptr.t < 0 && !qs.has('demo')) return say_(coarse ? `It plays by itself. Touch the screen to take the ${low(myId)} hand.` : `It plays by itself. Move the mouse to take the ${low(myId)} hand.`);
  if (G.ph === 'build') {
    const a = mine(), g = gold(), h = a && (a.h === myId || my.hold === a.j), at = q => { const w = views.get(q.j); return w ? w.p.clone() : null; };
    if (g) return g.h === myId ? say_('Move it to the gold spot. Then let go.', 'put', at(g), build.jobs[g.j].c) : say_(g.h ? `${press()} the gold brick to take it from ${low(g.h)}.` : `${press()} the gold brick. Anyone can take it.`, 'hold', at(g));
    const need = G.a.find(q => q.o !== myId && !q.gold && (q.h ? !q.t2 || q.t2 === myId && !known('point') : !q.t1));
    if (h) { if (!a.t2) return say_('Keep hold. Wait for a finger to show the place.'); const q = build.jobs[a.j].c; return say_(`Move it to the ${aCol(a.t2)} circle. Then let go.`, 'put', at(a), q); }
    const free1 = lastFree(myId); if (need && (free1 || !known('point') || !(a && a.t1))) return need.h ? say_(`Point at the ${low(need.o)} spot.`, 'point', build.jobs[need.j].c) : say_(`Point at the ${low(need.o)} ring.`, 'point', at(need));
    if (a?.t1 && !free1) return say_(`${press()} the brick in the ${aCol(a.t1)} ring.`, 'hold', at(a));
    if (G.a.some(q => q.o !== myId && q.h && q.t2 === myId)) return say_('Good. Keep your finger there.');
    return a ? say_('Wait. A finger will show you your brick.') : null;
  }
  if (G.ph === 'built') return null;
  if (G.ph === 'rig') {
    const i = G.x.find(q => q.h), of = i ? Object.entries(i.of) : [], n = i && EXN[EX[i.k]].toLowerCase();
    if (i && i.h === myId || my.hx >= 0 && me.g) { const it = G.x[my.hx] || i, nm = EXN[EX[it.k]].toLowerCase(), o = Object.entries(it.of); return o.length ? say_(o.length > 1 ? `Choose a finger. Put the ${nm} there. Then let go.` : `Put the ${nm} at the ${low(o[0][0])} circle. Then let go.`, 'put', V3(me.p[0] / 10, me.p[1] / 10, me.p[2] / 10), slotAt(o[0][1])) : say_('Keep hold. Wait for a finger to show a place.'); }
    if (i) { const f = freeSlots(); return i.of[myId] ? say_(`You showed ${SN[i.of[myId]]}. Point at a different ring to change it.`) : f.length ? say_(`Point at the place for the ${n}. The place changes how it drives.`, 'point', slotAt(f[0])) : null; }
    const f = G.x.map((q, k) => [q, k]).filter(([q]) => !q.s); return f.length ? say_(xTurn() === myId ? `It is your turn. ${press()} a part.` : `${colOf(xTurn())[0]} takes a part now.`, xTurn() === myId ? 'hold' : '', V3(f[0][0].x, 1.4, f[0][0].z)) : say_('All parts are on. Get ready to drive.');
  }
  if (G.ph === 'drive') { const w = G.w.find(q => q.s === myId && q.up), F = build.slots ? carFx() : NOFX; return say_(F.push < 0 ? `It drives backwards. Point at your ${low(myId)} walls to hit them.` : YARD.jumps.length && G.pt > 9 && G.pt < 16 ? 'Point across a jump to fly.' : `Point at your ${low(myId)} walls. It drives to the fingers.`, G.pt < 9 ? 'point' : '', w && V3(w.x, 2, w.z)); }
  if (G.ph === 'run') { const b = [...balls.values()][0]; return say_('Touch each gumball.', 'point', b?.o.position.clone()); }
  if (G.ph === 'smash') return say_(coarse ? 'Swipe through the bricks to break them.' : 'Move fast through the bricks to break them.');
  return null;
}
let youS = 0, youT = 0; const ghost = $('ghost'), gPath = $('gPath'); let gT = 0, gKey = '', stillT = 0, lastP = '';
function drawGuide(dt) {   // the drawn hand: it goes to the real ring, brick or spot, and does the move
  const pk = ptr.x.toFixed(0) + ptr.y.toFixed(0) + ptr.down; stillT = pk === lastP ? stillT + dt : 0; lastP = pk; $('steps').classList.toggle('see', !me.idle && !known() && G.ph === 'build' || $('steps').classList.contains('see') && known() && T < hintT);
  const g = me.idle ? null : guide(), show = g && g.k && g.at && (!known(g.k) || stillT > 5); ghost.style.opacity = show ? 1 : 0; gPath.style.opacity = show && g.k === 'put' ? 1 : 0; for (const k in SK) $('st-' + k).classList.toggle('now', !!g && g.k === k && !known(k)); if (!show) { gKey = ''; return; }
  const key = g.k + g.t; if (key !== gKey) { gKey = key; gT = 0; } gT += dt; const a = toScreen(g.at), L = g.k === 'put' ? 2 : 1.5, u = (gT % L) / L, e = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x); let x = a.x, y = a.y, dn = 0;
  if (g.k === 'put') { const b = toScreen(g.to), q = e((u - .15) / .6); x = mix(a.x, b.x, q); y = mix(a.y, b.y, q); dn = u < .84 ? 1 : 0; gPath.firstElementChild.setAttribute('d', `M${a.x.toFixed(0)} ${a.y.toFixed(0)}L${b.x.toFixed(0)} ${b.y.toFixed(0)}`); }
  else { const q = 1 - e(u / .4); x += q * 60; y += q * 74; dn = g.k === 'hold' && u > .42 ? 1 : 0; } if (calm) { x = a.x; y = a.y; dn = g.k !== 'point'; }
  ghost.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; ghost.classList.toggle('dn', !!dn); ghost.classList.toggle('tap', u > .4 && u < .8);
}

// ---------------------------------------------------------------- draw what everybody shares
const beams = new Map(), marks = {me: mk(ringG, lit(0xffffff, .95)), me2: mk(discG, lit(0xffffff, .28), 8)}, dot = mk(new THREE.RingGeometry(.28, .5, 28).rotateX(-Math.PI / 2), lit(0xffffff, .95), 10);
function view(a) {
  let w = views.get(a.j); if (!w) { const j = build.jobs[a.j], g = new THREE.Group(); g.add(j.f.clone(true)); S.add(g); const gh = j.f.clone(true), gm = lit(0xffffff, .5); gh.traverse(o => { if (o.isMesh) { o.material = gm; o.castShadow = false; o.renderOrder = 8; } else if (o.isLine || o.isLineSegments) o.visible = false; }); gh.position.copy(j.c); S.add(gh); const e = eyes.add(new THREE.Box3().setFromCenterAndSize(V3(), j.s), 'job'); e.keep = 1;
    w = {g, gh, gm, e, p: V3(a.x, 14, a.z), v: 0, ring: mk(ringG, lit(0xffffff, .9)), spot: mk(ringG, lit(0xffffff, .95)), j, t: T}; views.set(a.j, w); if (j.merge) build.show(j.objs, false); if (j.merge) w.p.copy(j.from); } return w;
}
function unview(k) { const w = views.get(k); if (!w) return; S.remove(w.g, w.gh, w.ring, w.spot); eyes.list = eyes.list.filter(e => e !== w.e); views.delete(k); tag('n' + k, '', V3(), 0, false); if (w.j.merge) build.show(w.j.objs, build.st[k] === 2 || w.j.merge && build.jobs.filter(q => q.asm === w.j.merge).every(q => build.st[q.i] === 2)); }
function drawJobs(dt) {
  const live = new Set(G.ph === 'build' ? G.a.map(a => a.j) : []); for (const k of [...views.keys()]) if (!live.has(k)) unview(k); marks.me.visible = marks.me2.visible = false; if (G.ph !== 'build') return;
  for (const a of G.a) {
    if (!build.jobs[a.j]) continue; const w = view(a), {j} = w, pred = my.hold === a.j && me.g, h = pred ? myId : a.h, own = a.o === myId, c = a.gold ? GOLD : colOf(a.o)[1], pulse = .5 + .5 * Math.sin(T * 7);
    if (h) { const q = h === myId ? V3(me.p[0] / 10, me.p[1] / 10, me.p[2] / 10) : hands.get(h)?.pos || posOf(h); w.p.lerp(q, 1 - Math.exp(-(h === myId ? 40 : 22) * dt)); w.v = 0; } else { const y = j.merge ? j.from.y : j.s.y / 2; const e = 1 - Math.exp(-14 * dt); w.p.x += (a.x - w.p.x) * e; w.p.z += (a.z - w.p.z) * e; w.v -= 50 * dt; w.p.y += w.v * dt; if (w.p.y < y) { w.p.y = y; w.v = w.v < -6 ? -w.v * .3 : 0; if (a.t1 && own && w.v === 0) w.v = 8; } }
    w.g.position.copy(w.p); w.g.rotation.z = h ? Math.sin(T * 9) * .05 : 0; w.e.off.copy(w.p); w.e.col = a.gold ? gC : null;
    // what you can see of somebody else's brick: which one, and where. Of your own: nothing, unless a finger is on it
    w.ring.visible = !h && (!own || !!a.t1); w.ring.position.set(w.p.x, .3, w.p.z); w.ring.scale.set(j.s.x / 2 + .9 + pulse * .3, 1, j.s.z / 2 + .9 + pulse * .3); w.ring.material.color.set(own && a.t1 ? a.t1 === '*' ? 0xffffff : colOf(a.t1)[1] : c);
    const show = h && (a.gold || !own); w.gh.visible = !!show; w.gm.color.set(c); w.gm.opacity = .3 + .3 * pulse; w.spot.visible = !!show; w.spot.position.set(j.c.x, j.box.max.y + .2, j.c.z); w.spot.scale.set(j.s.x / 2 + .9 + pulse * .4, 1, j.s.z / 2 + .9 + pulse * .4); w.spot.material.color.set(c);
    if (own && h && a.t2) { const q = j.c, k = a.t2 === '*' ? 0xffffff : colOf(a.t2)[1]; for (const m of [marks.me, marks.me2]) { m.visible = true; m.position.set(q.x, Math.max(.4, q.y + .3), q.z); m.scale.setScalar(2 + .3 * pulse); m.material.color.set(k); } }
    tag('n' + a.j, `${colOf(a.o)[0]}: ${h ? 'WHERE?' : 'WHICH?'}`, h ? V3(j.c.x, j.box.max.y + 1.4, j.c.z) : V3(w.p.x, w.p.y + 1.8, w.p.z), c, !own && !a.gold && (h ? !a.t2 : !a.t1) && T - w.t > .4);
  }
}
const gC = new THREE.Color(0xffe27a), hv = new Map();
function drawHands(dt) {
  for (const pid of G.s) {
    let h = hands.get(pid); if (!h) { h = new BrickHand(S, colOf(pid)[1], .42); hands.set(pid, h); beams.set(pid, mk(beamG, lit(colOf(pid)[1], .5), 7)); } h.color(colOf(pid)[1]); const q = presOf(pid), b = beams.get(pid); if (!q || !build) { h.hide(); b.visible = false; continue; } const p = posOf(pid), sd = seatDir(angOf(pid)), away = p.clone().addScaledVector(sd, -30).sub(p).normalize(), holding = !!q.g, self = pid === myId;
    const grab = holding ? 1 : 0; h.gr = mix(h.gr || 0, grab, 1 - Math.exp(-20 * dt)); if (Array.isArray(q.q) && q.q.length === 63) h.pose(q.q.map(x => x / 10)); else h.pinch(h.gr); const tilt = self ? .42 : .62; v1.copy(away).multiplyScalar(.8).addScaledVector(UP, -tilt); const at = p.clone(); if (!holding) at.addScaledVector(v1.normalize(), -.5); else at.y += .4; h.to(at, v1, self && !me.idle ? 60 : 24); h.step(dt);
    const o = hv.get(pid) || {p: h.pos.clone(), v: V3()}; o.v.lerp(v2.copy(h.pos).sub(o.p).divideScalar(Math.max(dt, .004)), .4); o.p.copy(h.pos); hv.set(pid, o);
    b.visible = !holding && G.ph !== 'smash' && G.ph !== 'boom' && G.ph !== 'run'; if (b.visible) { const g = V3(p.x, .25, p.z), t = at.clone(); b.position.copy(t); const d = g.sub(t), l = d.length(); if (l > .4) { b.lookAt(v2.copy(t).add(d)); b.scale.set(.13, .13, l); } else b.visible = false; b.material.color.set(colOf(pid)[1]); }
  }
  for (const [pid, b] of beams) if (!G.s.includes(pid)) { b.visible = false; S.remove(b); beams.delete(pid); }
  dot.visible = !me.idle && !!build; dot.position.set(me.p[0] / 10, Math.max(.35, me.p[1] / 10 + .1), me.p[2] / 10); dot.material.color.set(colOf(myId)[1]); dot.scale.setScalar(my.cand && (G.ph === 'build' || G.ph === 'rig') ? 1.7 : 1.1);
}
const cs = {x: 60, y: 0, z: 0, yaw: 0, v: 0}; function drawCat(dt) { const c = G.cat, e = 1 - Math.exp(-(host ? 60 : 14) * dt), jump = Math.hypot(c.x - cs.x, c.z - cs.z) > 25; for (const k of ['x', 'z']) cs[k] = jump ? c[k] : mix(cs[k], c[k], e); cs.y = mix(cs.y, c.y || 0, e); let a = c.yaw - cs.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); cs.yaw += jump ? a : a * e; cat.step(dt, T, {x: cs.x, y: cs.y, z: cs.z, yaw: cs.yaw, mode: c.m, t: c.t, speed: c.v, look: v2.set(c.lx, c.ly, c.lz)}); }
// the recorded physics run. The host says when a gumball drops, so everybody can chase the same one
let runT = 0, runS = null; const balls = new Map(); function drawRun(dt) {
  const K = build.K; if (!K.mot) return; runT += dt * 1.25; if (runT > K.dur) { runT = K.t0 + .4; runS = null; } pose(K, runT); if (!host) return; const f = K.mot.frames; let i = f.findIndex(q => q.t >= runT); if (i < 0) i = f.length - 1; const s = f[i].S;
  if (runS) s.forEach((v, b) => { if (v === 1 && runS[b] === 0) { const o = f[Math.max(0, i - 1)].B[b]; ev('ball', '', '', runN++, V3(o[0], o[1], o[2]).applyMatrix4(K.root.matrixWorld)); } }); runS = [...s];
  for (const [n, b] of balls) if (T - b.t > .3) for (const pid of G.s) if (posOf(pid).setY(1).distanceTo(v2.copy(b.o.position).setY(1)) < 2.6) { score(pid, 100); ev('yum', pid, '', n, b.o.position); break; }
}
function dropBall(n, p) { const c = COL[n % COL.length][1], m = new THREE.Mesh(ballG, new THREE.MeshStandardMaterial({color: c, roughness: .22})), a = Math.atan2(p.x, p.z) + Math.sin(n * 2.4) * 1.15; m.castShadow = true; m.position.copy(p).setY(Math.max(1, p.y)); const b = bits.add(m, V3(Math.sin(a) * 13, 6, Math.cos(a) * 13), {h: 1, life: 6, roll: true}); b.t = T; balls.set(n, b); after(5.8, () => balls.delete(n)); band.click(n % 8, true); }
let runN = 0, outA = 0; const ballG = new THREE.SphereGeometry(1, 24, 18);
function smash(dt) {   // every screen breaks its own copy; the hands are the same on all of them
  if (G.ph !== 'smash') return; build.car.updateMatrixWorld(true); let n = 0; const each = Math.max(2, Math.ceil(build.all.length / 45)); for (const pid of G.s) { const o = hv.get(pid); if (!o || T < (o.hit || 0)) continue; let m = 0; const tap = pid === myId && my.hammer === T, p = pid === myId ? posOf(myId) : o.p, sp = o.v.length(); if (sp < 13 && !tap) continue; for (const h of build.home) { if (!h.o.visible) continue; v1.copy(h.c).applyMatrix4(build.car.matrixWorld); if (v1.distanceTo(p) < (tap ? 3.2 : 1.7) + Math.min(1.6, h.s.length() * .22) && m < each) { n++; m++; o.hit = T + .11; const v = o.v.clone().clampLength(0, 26).multiplyScalar(.55); v.y = 8 + rnd() * 10; v.x += (rnd() - .5) * 8; v.z += (rnd() - .5) * 8; off(h, v); } } } if (n) { band.tap(0); band.tap(.04); shake = Math.max(shake, .25 + n * .06); if (rnd() < .3) band.bonk(); }
}

// ---------------------------------------------------------------- one step of everything
const camP = V3(0, 40, 60), camL = V3(0, 3, 0), wantP = V3(), wantL = V3(); let camA = 0;
// how far back, and how much towards you, so that every place a brick can lie is on the screen and not under the words
const fits = new Map(); function fit(rad, top, el, hi, lo) {
  const key = [rad, top, el, hi, lo, aspect].map(x => x.toFixed(2)).join(); if (fits.has(key)) return fits.get(key); const tan = Math.tan(cam.fov * Math.PI / 360), c = Math.cos(el), n = Math.sin(el); let best = null, more = 0, ks = [];
  for (let D = 18; D < 130 && !best; D += .5) { ks = []; for (let k = -4; k <= 9; k += .5) { const at = (z, y, x = 0) => { const dz = z - k, f = D - dz * c - y * n; return [x / (f * tan * aspect), (y * c - dz * n) / (f * tan)]; }, a = at(rad, 0), b = at(-rad * .8, 0), t = at(-3, top), w = at(rad * .55, 0, rad * .84); if (a[1] > lo && b[1] < hi && t[1] < hi + .12 && w[0] < .97) ks.push([Math.abs((a[1] - lo) - (hi - Math.max(b[1], t[1] - .12))), k]); } if (ks.length && more++ > 2) best = {D, k: ks.sort((a, b) => a[0] - b[0])[0][1]}; } best ||= {D: 90, k: 0}; fits.set(key, best); return best;
}
function camera(dt) {
  const show = G.ph === 'run' || G.ph === 'built' && build && !build.truck, tall = aspect < .8, drive = G.ph === 'drive', top = build?.top || 6, r = build?.r || 8; const rig = G.ph === 'rig'; let d = (show ? outA + .45 : angOf(myId) + (rig ? .62 : 0)) - camA; d = Math.atan2(Math.sin(d), Math.cos(d)); camA += d * (1 - Math.exp(-3 * dt));
  const el = (tall ? .9 : .74) + (show ? -.14 : rig ? .12 : clamp((top - 9) / 14) * .24), F = rig ? fit(r + (tall ? 8.4 : 6.6), top, el, tall ? .5 : .56, tall ? -.56 : -.66) : drive ? fit(19, 7, el, .7, -.78) : show ? fit(r + 5, top, el, .74, -.7) : fit(r + 8.8, top * .8, el, tall ? .62 : .66, tall ? -.6 : -.74), s = seatDir(camA); wantL.copy(s).multiplyScalar(F.k); if (drive || G.ph === 'smash' && build?.truck) { const k = UPB ? .88 : .6; wantL.x += G.car.x * k; wantL.z += G.car.z * k; }
  wantP.copy(wantL).addScaledVector(s, Math.cos(el) * F.D).setY(Math.sin(el) * F.D); const e = 1 - Math.exp(-3.2 * dt); camP.lerp(wantP, e); camL.lerp(wantL, e); cam.position.copy(camP); shake *= Math.exp(-7 * dt); if (!calm) cam.position.add(v1.set((rnd() - .5), (rnd() - .5), (rnd() - .5)).multiplyScalar(shake * .9)); cam.lookAt(camL); cam.updateMatrixWorld();
}
function step(dt) {
  T += dt; { const due = jobs.filter(j => j.t <= T); if (due.length) { jobs = jobs.filter(j => j.t > T); due.forEach(j => j.f()); } }
  sync(dt); if (G.id !== (build?.id || '') + '' || G.ph === 'load') reload(); camera(dt); handStep(dt); if (host) { for (const [pid, b] of bots) if (build) brain(pid, b.pr, b.m, dt); hostStep(dt); }
  if (build && !loading) {
    if (G.ph === 'build' && G.st && G.st.length === build.jobs.length && G.st !== build.st.join('')) { build.set(G.st, build.seen ? fx : null); build.seen = 1; } build.step(dt, fx); drawJobs(dt); if (build.slots) drawRig(dt); if (G.ph === 'drive' || G.ph === 'smash' && build.truck) { const c = G.car, o = build.pos ||= {x: 0, z: 0, yaw: 0}, e = 1 - Math.exp(-(host ? 60 : 13) * dt); o.x = mix(o.x, c.x, e); o.z = mix(o.z, c.z, e); let a = c.yaw - o.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); o.yaw += a * e; { const y0 = o.y || 0; o.y = mix(y0, c.y || 0, 1 - Math.exp(-34 * dt)); const F = build.slots ? carFx() : NOFX, fast = Math.max(4, Math.abs(c.v)); o.pitch = mix(o.pitch || 0, clamp(Math.atan2((o.y - y0) / Math.max(dt, .004), fast) * (c.v < 0 ? -1 : 1), -.6, .6), 1 - Math.exp(-9 * dt)); o.roll = mix(o.roll || 0, F.tilt * (c.y > .3 ? .5 : .14), 1 - Math.exp(-5 * dt)); } build.drive(o, o.yaw, c.v * dt * (G.ph === 'drive' ? 1 : 0)); plough(o, c.v); }
    drawWalls(); if (G.ph === 'run') drawRun(dt); smash(dt);
  }
  drawHands(dt); drawCat(dt); bits.step(dt); drawGuide(dt); if (host && learning() && G.ph === 'build') { H.catAt = Math.max(H.catAt, T + 6); H.goldAt = Math.max(H.goldAt, H.did + 2); } { const y = V3(me.p[0] / 10, me.p[1] / 10 + 3.4, me.p[2] / 10); tag('you', me.idle ? 'YOUR HAND' : 'YOU', y, colOf(myId)[1], !!build && !loading && G.ph !== 'rig' && (me.idle ? ptr.t < 0 && !qs.has('demo') : youT > T && !me.g)); if (!me.idle && !youS) { youS = 1; youT = T + 4; } }
  for (const d of decoys) { if (d.bye) { d.g.scale.multiplyScalar(Math.exp(-9 * dt)); if (d.g.scale.x < .05) { d.g.visible = false; d.bye = 0; eyes.list = eyes.list.filter(e => e !== d.e); } } if (d.v || d.g.position.y > d.y) { d.v -= 50 * dt; d.g.position.y += d.v * dt; d.g.rotation.y += dt * 5; if (d.g.position.y <= d.y) { d.g.position.y = d.y; d.v = 0; } } d.e.off.copy(d.g.position); }
  const f = build ? build.count / build.all.length : 0; sky.set(clamp(.22 + f * .3 + (G.ph === 'drive' ? .06 : 0) + (G.ph === 'smash' ? .08 : 0)), T, cam.position); band.layer = G.ph === 'build' ? 1 + Math.floor(f * 3.99) : G.ph === 'load' ? 1 : 5; const busy = [...G.s].map(p => [p, presOf(p)?.w || 0]).sort((a, b) => b[1] - a[1])[0]; eyes.step(dt, T, busy ? posOf(busy[0]) : cam.position); sparks.step(dt); hud(); send();
}
function plough(o, v) { if (G.ph !== 'drive') return; const hit = (p, r) => Math.hypot(p.x - o.x, p.z - o.z) < r; for (const d of decoys) if (d.g.visible && hit(d.g.position, 5)) { d.g.visible = false; const q = d.g.clone(true); q.visible = true; bits.add(q, V3(d.g.position.x - o.x, 0, d.g.position.z - o.z).normalize().multiplyScalar(9 + v * .4).setY(9), {h: d.y, life: 3}); eyes.list = eyes.list.filter(e => e !== d.e); band.tap(0); } for (const t of YARD.trees) if (t.userData.up && t.visible && hit(t.position, 4 + t.userData.r)) { t.visible = false; const q = t.clone(true); q.visible = true; bits.add(q, V3(t.position.x - o.x, 0, t.position.z - o.z).normalize().multiplyScalar(8 + v * .5).setY(12), {h: .6, life: 3.4, spin: 6}); band.bonk(); shake = Math.max(shake, .5); after(6, () => { t.visible = true; }); } }
function reload() {
  if (loading === G.id + G.rd || (build && build.id === G.id && build.rd === G.rd)) { return; } const key = loading = G.id + G.rd, rd = G.rd; Build.make(G.id).then(b => { if (loading !== key) return b.free(); for (const k of [...views.keys()]) unview(k); if (build && build.K !== b.K) build.free(); else if (build) { build.trays.forEach(t => S.remove(t)); build.stand?.forEach(m => S.remove(m)); if (build.car !== b.car) S.remove(build.car); } eyes.drop('m'); eyes.drop('decoy'); build = b; b.rd = rd; runS = null; scatter(); loading = ''; my.hold = null; if (host) { phase('build'); { const at = +qs.get('at') || 0; if (at && !G.rd) { const n = Math.floor(at * b.jobs.length); G.st = b.jobs.map((_, i) => i < n ? '2' : '0').join(''); b.set(G.st, null); H.did = 0; } } } else if (G.st) b.set(G.st, null); }).catch(e => { loading = ''; hintEl.textContent = 'The bricks did not load. Load the page again.'; console.error(e); G.ph = 'stop'; });
}

// ---------------------------------------------------------------- friends
const beat = new Map(), gone = p => { if (p.me) return false; const n = p.presence?.n, e = beat.get(p.id), t = performance.now(); if (!e || e.n !== n) { beat.set(p.id, {n, t}); return false; } return t - e.t > 4500; };
let bn = 0, sentAt = 0, lastG = 0; const heard = l => { peers = (l || []).filter(p => p && p.id && p.presence && typeof p.presence === 'object').slice(0, 8); };
function pack() { return {id: G.id, nx: G.nx || '', rd: G.rd, ph: G.ph, pt: R1(G.pt), st: G.st, s: G.s, co: G.s.map(p => cols.get(p) || 0), sc: G.s.map(p => G.sc[p] || 0), a: G.a.map(a => [a.j, a.o, R1(a.x), R1(a.z), a.h, a.t1, a.t2, a.gold, a.by || '']), c: [G.cat.x, G.cat.z, G.cat.yaw * 10, G.cat.t, G.cat.v, G.cat.y || 0, G.cat.lx, G.cat.ly, G.cat.lz].map(R1).concat(G.cat.m), r: [R1(G.car.x), R1(G.car.z), Math.round(G.car.yaw * 100), R1(G.car.v), R1(G.car.y || 0)], x: G.x.map(i => [i.k, R1(i.x), R1(i.z), i.h, i.s, i.of]), w: G.w.map(w => [w.s, R1(w.x), R1(w.z), w.up, w.n]), e: G.ev, b: Object.fromEntries([...bots].map(([k, b]) => [k, b.pr])), u: [...stun].filter(([, t]) => t > T).map(([p]) => p)}; }
function unpack(h) {
  if (!h || !has(h.id) || !Array.isArray(h.s) || !h.s.includes(myId)) return false; G.id = h.id; G.nx = h.nx; G.rd = +h.rd || 0; const ph = String(h.ph); G.pt = h.pt / 10; G.st = String(h.st || ''); h.s.forEach((p, i) => { cols.set(p, h.co[i] | 0); G.sc[p] = +h.sc[i] || 0; }); for (const p of G.s) if (!h.s.includes(p)) { hands.get(p)?.free(); hands.delete(p); } G.s = h.s.slice(0, 7).map(String);
  G.a = h.a.map(q => ({j: q[0] | 0, o: q[1], x: q[2] / 10, z: q[3] / 10, h: q[4], t1: q[5], t2: q[6], gold: q[7], by: q[8]})); const c = h.c; Object.assign(G.cat, {x: c[0] / 10, z: c[1] / 10, yaw: c[2] / 100, t: c[3] / 10, v: c[4] / 10, y: c[5] / 10, lx: c[6] / 10, ly: c[7] / 10, lz: c[8] / 10, m: String(c[9])}); G.car = {x: h.r[0] / 10, z: h.r[1] / 10, yaw: h.r[2] / 100, v: h.r[3] / 10, y: (h.r[4] || 0) / 10}; G.x = (h.x || []).map(q => ({k: q[0] | 0, x: q[1] / 10, z: q[2] / 10, h: q[3], s: q[4], of: q[5] || {}})); G.w = h.w.map(w => ({s: w[0], x: w[1] / 10, z: w[2] / 10, up: w[3], n: w[4]}));
  bots.clear(); for (const k in h.b || {}) bots.set(k, {pr: h.b[k], m: {}}); G.ph = ph; for (const e of h.e || []) if (e[0] > evSeen || e[0] < evSeen - 200) { evSeen = e[0]; if (!fresh && build && !loading) happen(e); } evSeen = Math.max(evSeen, ...(h.e || []).map(e => e[0])); fresh = false; if ((G.ph === 'drive' || G.ph === 'rig') && build && !build.wh) { build.whole(); build.wh = 1; } return true;
}
let fresh = true; function sync(dt) {
  if (!net || !joining && host) return; const h = peers.find(p => !p.me && p.presence.H && !gone(p));
  if (h && h.presence.H.s?.includes(myId)) { const n = h.presence.n; if (host) { host = false; joining = false; G.a = []; for (const k of [...views.keys()]) unview(k); bots.clear(); fresh = true; hintNow(`You are in. Your hand is ${colOf(myId)[0]}.`, 3.5); if (qs.has('hand')) camOn(); } lastH = T; if (n !== lastG) { lastG = n; try { unpack(h.presence.H); } catch (e) { console.warn(e); } } else { G.cat.t += dt; G.pt += dt; } }
  else if (!host && T - lastH > 6) { host = true; const was = net; net = null; was.leave?.(); peers = []; bots.clear(); H.catAt = T + 12; G.a = []; evN = evSeen; G.s = [myId]; joining = false; ui(); hintNow('The host left. Robots play now.', 4); }
}
function send(now) { me.n = ++bn; if (!net) return; const t = performance.now(), key = me.g + me.t; if (!now && t - sentAt < (key !== send.k ? 0 : 55)) return; send.k = key; sentAt = t; net.set(host && !joining ? {...me, H: pack()} : {...me}); }
async function open(p, asHost) {
  if (qs.get('net') !== 'bc') { const r = await timeout(roomP, 2500); if (r?.join) try { let f = () => {}, l = []; const N = new RoomNet(await r.join('pt-' + p), x => { l = x; f(x); }); N.late = g => { f = g; f(l); }; return N; } catch {} const q = await PeerNet.open(p, asHost, 'pt'); if (q) return q; }
  let f = () => {}, l = []; const N = new BCNet(p, x => { l = x; f(x); }, 'pt'); N.late = g => { f = g; f(l); }; return N;
}
const link = () => { const u = new URL('that.html', location.href), k = qs; u.search = ''; u.searchParams.set('join', pin); for (const n of ['yard', 'net', 'peer', 'manual', 'nocam', 'bots']) if (k.has(n)) u.searchParams.set(n, k.get(n)); return u.href; };
async function invite() { wake(); if (net) { $('qr').hidden = !$('qr').hidden; return; } if (invite.b) return; invite.b = 1; hintNow('Making a code for your friend…', 9); let N = null; for (let i = 0; i < 4 && (!N || N === 'taken'); i++) { pin = String(100000 + Math.floor(rnd() * 900000)); N = await open(pin, true); } invite.b = 0; hintT = 0; if (!N || N === 'taken') { hintNow('No connection. Press the button again.', 3); return; } net = N; host = true; (N.on ? N.on.bind(N) : N.late)(heard); send(true); drawQR(); $('qr').hidden = false; ui(); }
async function join(p) { pin = p; joining = true; hintNow('Connecting to the table…', 9); const N = await open(p, false); if (!N || N === 'taken') { joining = false; hintNow('No connection to that table. Robots play with you.', 5); return; } net = N; (N.on ? N.on.bind(N) : N.late)(heard); send(true); after(14, () => { if (joining) { joining = false; net?.leave?.(); net = null; hintNow('No answer from that table. Robots play with you.', 5); } }); ui(); }
function drawQR() { const c = qrcode(0, 'M'); c.addData(link()); c.make(); const n = c.getModuleCount(); let d = ''; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (c.isDark(y, x)) d += `M${x} ${y}h1v1h-1z`; $('qrImg').innerHTML = `<svg viewBox="-2 -2 ${n + 4} ${n + 4}" shape-rendering="crispEdges" role="img" aria-label="Scan to join"><rect x="-2" y="-2" width="${n + 4}" height="${n + 4}" fill="#fff"/><path d="${d}" fill="#0b1020"/></svg>`; $('qrTxt').textContent = net.kind === 'bc' ? 'Phones cannot connect here. Open the link in a second tab of this browser.' : 'Scan this code with a phone. The phone gets its own hand.'; }

// ---------------------------------------------------------------- the camera
const camC = $('camPic').getContext('2d'); function drawCam(raw) { const w = 160, h = 120; camC.save(); camC.translate(w, 0); camC.scale(-1, 1); camC.fillStyle = '#10131c'; camC.fillRect(0, 0, w, h); try { camC.globalAlpha = .55; camC.drawImage(butter.video, 0, 0, w, h); } catch {} camC.globalAlpha = 1; if (raw) { camC.strokeStyle = css(colOf(myId)[1]); camC.lineWidth = 3.4; camC.beginPath(); for (const [a, b] of BONES) { camC.moveTo(raw[a].x * w, raw[a].y * h); camC.lineTo(raw[b].x * w, raw[b].y * h); } camC.stroke(); } camC.restore(); }
const butter = new HandButter({onhand: h => { butter.at2 = 1; butter.pts = h.pts; drawCam(h.raw); $('camTxt').textContent = h.pinch ? 'Holding' : 'Pinch to hold'; }, onlost: () => { butter.at2 = 0; butter.pts = null; ptr.down = false; drawCam(null); $('camTxt').textContent = 'Show your hand to the camera'; }, onstate: (s, t) => { $('camTxt').textContent = t; if (s === 'off') { butter.at2 = 0; $('camBox').hidden = true; if (t) hintNow(t, 4); ui(); } }});
async function camOn() { wake(); if (butter.on) { butter.stop(); butter.at2 = 0; ptr.src = ''; $('camBox').hidden = true; ui(); return; } if (qs.has('nocam')) return; $('camBox').hidden = false; const p = butter.start(window.__stream || null); ui(); await p; ui(); }
function ui() { $('bHand').classList.toggle('on', butter.on); $('bHand').setAttribute('aria-pressed', butter.on); $('bHand').lastElementChild.textContent = butter.on ? 'Camera is on' : 'Use the camera'; $('bFriends').classList.toggle('on', !!net); $('mute').classList.toggle('off', band.muted); $('mute').setAttribute('aria-pressed', !band.muted); }
$('bFriends').onclick = invite; $('bHand').onclick = camOn; $('mute').onclick = () => { wake(); band.mute(!band.muted); ui(); }; $('qrX').onclick = () => { $('qr').hidden = true; }; $('qrShare').onclick = async () => { try { if (navigator.share) await navigator.share({title: 'Put that there', url: link()}); else { await navigator.clipboard.writeText(link()); $('qrShare').textContent = 'Link copied'; setTimeout(() => $('qrShare').textContent = 'Send the link', 1500); } } catch {} }; addEventListener('pagehide', () => { butter.stop(); net?.leave?.(); });

{ const id = qs.get('id'); if (id && has(id)) { G.id = id; H.next = Math.max(0, ORDER.indexOf(id)); } if (qs.has('raccoon')) { const old = cat; BrickCat.make(S, 'raccoon').then(c => { S.remove(old.G); cat = c; }); } const j = qs.get('join'); if (/^\d{6}$/.test(j || '')) join(j); else if (qs.has('hand')) camOn(); ui(); }
let last = performance.now(), slow = 0; const render = () => R.render(S, cam);
window.GAME = {G, me, my, ptr, H, step(dt, draw = true) { step(dt); if (draw) render(); }, get build() { return build; }, get host() { return host; }, get net() { return net; }, get T() { return T; }, link, scr: q => toScreen(V3(q.x, q.y, q.z)), cands, butter, band, R, bits, get peers() { return peers; }, get hint() { return hintEl.textContent; }, ID: myId, nameOf, posOf, views, stun, phase, guide, done, get slots() { return build?.slots; }, slotAt, freeSlots, carFx, YARD, xg};
if (!MANUAL) (function loop(now) { requestAnimationFrame(loop); const d = (now - last) / 1000; last = now; if (document.hidden || !(d > 0)) return; slow = slow * .97 + Math.min(d, .2) * .03; if (slow > .033 && T > 4 && PR > .75) { PR *= .84; R.setPixelRatio(PR); size(); slow = .02; } for (let r = Math.min(.25, d); r > 0; r -= .05) step(Math.min(.05, r)); render(); })(last);
