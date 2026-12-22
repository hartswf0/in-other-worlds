// butter.js: Up Back in the Hand Butter room. One rule: pinch, move, open.
//   Pull parts onto the truck. Pull the truck: it drives. Throw it at a wall: it comes apart. Pull it together again.
// The room, the claw, the pull towards a near part, the outline where it lands and the camera hands are Hand Butter's and
// Head Butter's (tractor-dce-gyo). One unit = one stud. The floor is y = 0. A friend's claw is in the same room.
import {THREE, loadKit} from './kit.js';
import {myId, timeout, roomP, RoomNet, BCNet, PeerNet} from './net.js';
import {Track, OneEuro, bound} from './track.js';
import qrcode from './lib/qrcode/qrcode.mjs';
const $ = id => document.getElementById(id), qs = new URLSearchParams(location.search), V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), PI = Math.PI, mix = (a, b, k) => a + (b - a) * k, wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), ease = t => t < .5 ? 4 * t * t * t : 1 - (2 - 2 * t) ** 3 / 2;
const MANUAL = qs.has('manual'), HALF = 20, WALL = 20, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, INK = {idle: 0xffc81f, grab: 0xa8e03c, lost: 0x7f9094, dot: 0xf4f7f5, line: 0xc4f46a};
const COL = [['yellow', 0xffc81f], ['blue', 0x3d8bff], ['red', 0xff4a4a], ['white', 0xf2f5f4]];

// ---------------------------------------------------------------- the vehicles, cut into pieces big enough to grab
// part numbers are the order of the parts in data/<id>.mpd; need: what must be on before the edge offers this piece
const seq = (a, b) => Array.from({length: b - a + 1}, (_, i) => a + i);
const CARS = {
  runner: {base: seq(0, 8), v: 24, parts: [
    {id: 'wheels1', link: 1, wheel: 1}, {id: 'wheels2', link: 2, wheel: 1}, {id: 'front', p: [16, 17, 18, 19, 20, 51, 52], need: ['wheels1', 'wheels2']}, {id: 'back', p: [...seq(9, 13), 15], need: ['wheels1', 'wheels2']},
    {id: 'stripes', p: seq(21, 36), need: ['front', 'back']}, {id: 'cab', p: seq(37, 49), need: ['stripes']}, {id: 'barrel', p: [14], need: ['stripes']}, {id: 'roof', p: [50], need: ['cab']}]},
  wrecker: {base: [...seq(0, 4), 13, 14, 15], v: 21, parts: [
    {id: 'wheels1', link: 1, wheel: 1}, {id: 'wheels2', link: 2, wheel: 1}, {id: 'front', p: [...seq(5, 11), 16, 17, 18, 35, 36], need: ['wheels1', 'wheels2']}, {id: 'post', p: [12, 25, 30], need: ['wheels1', 'wheels2']},
    {id: 'hood', p: [...seq(19, 24), 28, 29], need: ['front']}, {id: 'cab', p: [26, 27, 31], need: ['hood']}, {id: 'roof', p: [34, 37, 38, 39], need: ['cab']}, {id: 'boom', p: [32, 33], need: ['post', 'cab']}]},
  digger: {base: seq(0, 11), v: 15, parts: [{id: 'seat', p: seq(12, 15)}, {id: 'cabin', p: seq(16, 20), need: ['seat']}, {id: 'lid', p: seq(21, 24), need: ['cabin']}, {id: 'arm', p: [25, 30, 31], need: ['lid']}, {id: 'bucket', p: [...seq(26, 29), 32, 33, 34], need: ['arm']}]}};
const NEXT = {runner: 'digger', digger: 'wrecker', wrecker: 'runner'};

// many LDraw meshes -> one mesh with colours in the points, and one for clear parts: a piece costs one draw
const solid = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .56}), clear = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .12, transparent: true, opacity: .5, depthWrite: false}), ghostMat = new THREE.MeshBasicMaterial({color: INK.line, transparent: true, opacity: .3, depthWrite: false});
function weld(objs) {
  const A = [{p: [], n: [], c: []}, {p: [], n: [], c: []}], box = new THREE.Box3(), v = V3(), N = new THREE.Matrix3();
  for (const root of objs) { root.updateWorldMatrix(true, true); root.traverse(o => {
    if (!o.isMesh) return; const g = o.geometry, pos = g.attributes.position, nor = g.attributes.normal, ix = g.index, tot = ix ? ix.count : pos.count, M = o.matrixWorld, flip = M.determinant() < 0; N.getNormalMatrix(M);
    const mats = [].concat(o.material), groups = Array.isArray(o.material) && g.groups.length ? g.groups : [{start: 0, count: tot, materialIndex: 0}];
    for (const q of groups) { const m = mats[q.materialIndex || 0], a = A[m.transparent || m.opacity < 1 ? 1 : 0], end = Math.min(q.start + q.count, tot);
      for (let i = q.start; i < end; i++) { const k = i - q.start, i0 = flip ? q.start + k - k % 3 + 2 - k % 3 : i, j = ix ? ix.getX(i0) : i0; v.fromBufferAttribute(pos, j).applyMatrix4(M); box.expandByPoint(v); a.p.push(v.x, v.y, v.z); v.fromBufferAttribute(nor, j).applyMatrix3(N).normalize(); a.n.push(v.x, v.y, v.z); a.c.push(m.color.r, m.color.g, m.color.b); } } }); }
  const c = box.getCenter(V3()), size = box.getSize(V3()), G = new THREE.Group();
  A.forEach((a, i) => { if (!a.p.length) return; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(a.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(a.c, 3)); g.translate(-c.x, -c.y, -c.z); const m = new THREE.Mesh(g, i ? clear : solid); m.castShadow = m.receiveShadow = !i; G.add(m); });
  return {G, c, size};
}
async function kitParts(id) { const K = await loadKit(id, {motion: false}), W = new THREE.Group(); W.scale.setScalar(125); W.add(K.root); K.linkParts.flat().forEach(o => { o.visible = true; }); W.updateMatrixWorld(true); return K; }

// ---------------------------------------------------------------- the room (Hand Butter's 40 x 40 studs, its colours and its grid)
const R = new THREE.WebGLRenderer({antialias: true, alpha: true, powerPreference: 'high-performance', preserveDrawingBuffer: MANUAL}); R.setClearColor(0, 0); R.autoClear = false; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.shadowMap.autoUpdate = false; $('stage').append(R.domElement);
const S = new THREE.Scene(), O = new THREE.Scene(), cam = new THREE.PerspectiveCamera(), glass = new THREE.OrthographicCamera(0, 1, 0, 1, .1, 4000), room = new THREE.Group(), car = new THREE.Group(), toys = new THREE.Group(); glass.position.z = 1800; S.add(room); room.add(car, toys);
for (const [w, top] of [[room, 0], [O, 1]]) { w.add(new THREE.HemisphereLight(0xe5f2ff, 0xb9c4bd, top ? 2 : 1.7)); const s = new THREE.DirectionalLight(0xfff4dc, 2.2); s.position.set(-16, 37, 23); w.add(s, s.target); const r = new THREE.DirectionalLight(0xe0faff, .9); r.position.set(2, 5, -6); w.add(r, r.target); if (!top) { s.castShadow = true; s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, {near: 5, far: 95, top: 29, bottom: -29, left: -29, right: 29}); s.shadow.bias = -.0006; s.shadow.normalBias = .02; } }
{ const face = (w, h, kind, x, y, z, rx, ry) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.ShaderMaterial({side: THREE.DoubleSide, uniforms: {span: {value: new THREE.Vector2(w, h)}, plane: {value: kind}}, vertexShader: 'varying vec2 v; void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 v; uniform vec2 span; uniform int plane;
  float grid(vec2 p,float w){vec2 r=abs(fract(p+.5)-.5)/max(vec2(.0001),fwidth(p));return 1.-smoothstep(.0,w,min(r.x,r.y));}
  void main(){vec2 u=v*span;float thin=grid(u,.92)*(1.-smoothstep(.25,.6,max(fwidth(u.x),fwidth(u.y)))),heavy=grid(u/5.,.94),edge=clamp(1.-2.2*length((v-.5)*vec2(.63,.75)),0.,1.);vec3 c;
   if(plane==0){c=mix(vec3(.545,.638,.649),vec3(.755,.82,.81),edge*.77+v.y*.15);c-=vec3(.074,.063,.063)*thin+vec3(.085,.08,.075)*heavy;c-=.073*smoothstep(.90,1.,v.y);c-=.067*smoothstep(.40,.50,abs(v.x-.5));}
   else{float rear=plane==2?1.:0.;c=mix(vec3(.065,.12,.14),vec3(.113,.19,.206),.28+edge*.55-v.y*.16);c+=vec3(.16,.213,.225)*(thin*.64+heavy*.38)*(1.-.64*rear);c+=vec3(.055,.08,.072)*pow(1.-v.y,3.);}
   gl_FragColor=vec4(c,1.);}`})); m.position.set(x, y, z); m.rotation.set(rx, ry, 0); room.add(m); };
  face(40, 40, 0, 0, -.012, 0, -PI / 2, 0); face(40, WALL, 1, -HALF, WALL / 2, 0, 0, PI / 2); face(40, WALL, 1, HALF, WALL / 2, 0, 0, -PI / 2); face(40, WALL, 2, 0, WALL / 2, -HALF, 0, 0);
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(39.98, 39.98), new THREE.ShadowMaterial({color: 0x0c252b, opacity: .34, transparent: true, depthWrite: false})); sh.rotation.x = -PI / 2; sh.position.y = .004; sh.receiveShadow = true; room.add(sh);
  const L = []; for (const a of [-HALF, HALF]) { L.push(a, 0, -HALF, a, WALL, -HALF, a, 0, HALF, a, 0, -HALF); } L.push(-HALF, 0, -HALF, HALF, 0, -HALF, -HALF, 0, HALF, HALF, 0, HALF); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(L, 3)); room.add(new THREE.LineSegments(g, new THREE.LineBasicMaterial({color: 0x8faeb8, transparent: true, opacity: .6}))); }

// ---------------------------------------------------------------- the view: a window that stays still while the eye moves (Head Butter)
let W = 1, H = 1, w = 1, dpr = 0, slowK = 1, dirty = true, shadowDirty = true, T = 0;
const eye = {x: 0, y: 0, z: 2.4}, goal = {x: 0, y: 0, z: 2.4}, view = {span: 24, x: 0, z: 0, y: 2, ready: false}, fil = {x: new OneEuro(), y: new OneEuro(), z: new OneEuro(1.02, .27)}, _i = new THREE.Matrix4(), _ray = new THREE.Ray(), caster = new THREE.Raycaster(), _v2 = new THREE.Vector2(), _v = V3();
function look() {
  const d = .1 / eye.z; cam.position.set(eye.x, eye.y, eye.z); cam.quaternion.identity(); cam.updateMatrixWorld(true); cam.projectionMatrix.makePerspective((-w - eye.x) * d, (w - eye.x) * d, (1 - eye.y) * d, (-1 - eye.y) * d, .1, 60); cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  const s = Math.min(2 * w * .92, 2.35) * 1.3 / view.span, th = w < .94 ? mix(.72, .92, bound((view.span - 21) / 13, 0, 1)) : .56, dz = -.6; room.scale.setScalar(s); room.rotation.x = th; _v.set(view.x, view.y, view.z).multiplyScalar(s).applyAxisAngle(V3(1, 0, 0), th); room.position.set(-_v.x, -.02 - _v.y, dz - _v.z); room.updateMatrixWorld(true);
}
function size() { W = innerWidth; H = innerHeight; w = W / H; tune(); R.setSize(W, H, false); glass.right = W; glass.bottom = -H; glass.updateProjectionMatrix(); dirty = shadowDirty = true; }
function tune() { const k = MANUAL ? 1 : Math.min(devicePixelRatio || 1, 1.75, Math.sqrt((track?.on ? 1250000 : 2000000) / (W * H))) * slowK; if (k !== dpr) { dpr = k; R.setPixelRatio(k); dirty = shadowDirty = true; } }
const toScreen = (x, y, z) => { _v.set(x, y, z).applyMatrix4(room.matrixWorld).project(cam); return {x: (_v.x + 1) * W / 2, y: (1 - _v.y) * H / 2}; };
function floorAt(x, y, level = 0) { caster.setFromCamera(_v2.set(2 * x / W - 1, 1 - 2 * y / H), cam); _ray.copy(caster.ray).applyMatrix4(_i.copy(room.matrixWorld).invert()); const t = (level - _ray.origin.y) / _ray.direction.y; if (!(t > 0)) return V3(bound((x / W - .5) * 60, -18, 18), level, -18); const q = _ray.at(t, V3()); q.x = bound(q.x, -19, 19); q.z = bound(q.z, -19, 19); return q; }

// ---------------------------------------------------------------- pieces
// st: 'wait' not offered yet, 'edge' at the side of the glass, 'held', 'loose' on the floor, 'fly', 'on' the vehicle
const C = {id: '', x: 0, z: 0, y: 0, yaw: 0, v: 0, vy: 0, air: false, gh: 0, pitch: 0, roll: 0, up: 0, to: null, by: '', hit: 0}; let P = [], base = null, stand = null, slots = {}, bank = {}, lift = 0, XP = null;
const byId = id => P.find(p => p.id === id), built = () => P.some(p => p.kind === 'part') && P.every(p => p.kind !== 'part' || p.st === 'on'), carM = () => { car.updateMatrixWorld(true); return car.matrix; };
function piece(id, kind, wd, extra = {}) {
  const g = new THREE.Group(), inn = new THREE.Group(); inn.add(wd.G); g.add(inn); const gh = new THREE.Group(); wd.G.children.forEach(m => gh.add(new THREE.Mesh(m.geometry, ghostMat))); gh.add(new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(wd.size.x + .1, wd.size.y + .1, wd.size.z + .1)), new THREE.LineBasicMaterial({color: INK.line}))); gh.visible = false;
  return {id, kind, g, inn, gh, size: wd.size, home: wd.c.clone(), st: 'wait', pos: V3(), yaw: 0, k: 1, by: '', at: 0, snap: '', ...extra};
}
const place = (p, where) => { if (p.in !== where) { p.in?.remove(p.g); where?.add(p.g); p.in = where; } };
async function getCar(id) { if (bank[id]) return bank[id]; const K = await kitParts(id), D = CARS[id], L = K.linkParts, pick = q => weld(q.link ? L[q.link] : q.p.map(i => L[0][i])), all = new THREE.Box3(); K.linkParts.flat().forEach(o => all.expandByObject(o)); return bank[id] = {id, D, base: weld(D.base.map(i => L[0][i])), parts: D.parts.map(q => ({q, wd: pick(q)})), lift: -all.min.y, slots: K.info.slots}; }
function setCar(B, x = 0, z = 0) {
  P.filter(p => p.kind === 'part').forEach(p => { place(p, null); p.gh.parent?.remove(p.gh); }); P = P.filter(p => p.kind !== 'part'); P.forEach(p => { if (p.kind === 'extra' && p.st === 'on') p.st = 'edge'; }); if (base) car.remove(base);
  base = B.base.G; base.position.copy(B.base.c); car.add(base); lift = B.lift; slots = Object.fromEntries(Object.entries(B.slots).map(([k, v]) => [k, V3(v[0] / 20, -v[1] / 20, -v[2] / 20)])); Object.assign(C, {id: B.id, x, z, y: 0, yaw: 0, v: 0, vy: 0, to: null, by: '', pitch: 0});
  C.legs = B.D.parts.some(q => q.wheel); C.top = B.D.v; for (const {q, wd} of B.parts) { const p = piece(q.id, 'part', wd, {need: q.need || [], wheel: q.wheel}); p.r = wd.size.y / 2; car.add(p.gh); p.gh.position.copy(p.home); P.push(p); } offer(); shadowDirty = dirty = true;
}
// the edge offers what fits now; the things to try come only after you have driven
let drove = 0, tried = 0;
function offer() {
  for (const p of P) if (p.kind === 'part' && p.st === 'wait' && p.need.every(n => byId(n)?.st === 'on')) { p.st = 'edge'; p.born = T; }
  if (drove < 3.5 || !built()) return; const show = (f, max) => { let n = P.filter(p => f(p) && p.st === 'edge').length; for (const p of P) if (n < max && f(p) && p.st === 'wait') { p.st = 'edge'; p.born = T + n++ * .15; } };
  show(p => p.kind === 'extra', 2); if (tried) show(p => p.kind === 'toy', 1); if (tried > 1 || seen.crash) show(p => p.kind === 'car', 1);
}
const freeSlots = () => Object.keys(slots).filter(s => !P.some(p => p.kind === 'extra' && p.st === 'on' && p.slot === s)), YAW = {front: 0, back: PI, left: PI / 2, right: -PI / 2, roof: 0};
const goalOf = (p, slot) => p.kind === 'part' ? {pos: p.home, yaw: 0} : {pos: slots[slot].clone().add(V3(0, p.size.y / 2, 0)).add(V3(p.off, 0, 0).applyAxisAngle(V3(0, 1, 0), YAW[slot])), yaw: YAW[slot]};
const fx = () => { const o = {top: C.top, back: false, pull: 0, hop: 0, glide: 1, wide: 0, plow: 0}; for (const p of P) if (p.kind === 'extra' && p.st === 'on') { const s = p.slot; if (p.what === 'jet') { if (s === 'back') o.top += 8; else if (s === 'front') o.back = !o.back; else if (s === 'roof') o.hop = 1; else o.pull += s === 'left' ? 1 : -1; } if (p.what === 'wing') o.glide = .42; } return o; };
const DOES = {jet: {back: 'It is faster now.', front: 'It drives backwards now.', left: 'It pulls to the right now.', right: 'It pulls to the left now.', roof: 'It hops now.'}, wing: 'It flies longer now.', plow: 'It pushes parts now.', lamp: 'The lamps are on.'};
const cos = Math.cos, sin = Math.sin;
function ground(x, z) { let h = 0; for (const j of P) if (j.what === 'jump' && (j.st === 'loose')) { const dx = x - j.pos.x, dz = z - j.pos.z, c = cos(j.yaw), n = sin(j.yaw), f = Math.abs(dx * c - dz * n), s = Math.abs(dx * n + dz * c); h = Math.max(h, 3.6 * bound((8 - f) / 6, 0, 1) * bound((6 - s) / 1.6, 0, 1)); } return h; }

// ---------------------------------------------------------------- picking, by hand, finger or mouse
const spots = new Map();   // where the edge pieces are on the glass
function layout() {
  const B = built(), E = P.filter(p => p.st === 'edge' && (B || p.kind === 'part')), tall = w < .94, L = E.filter(p => p.kind === 'part'), X = E.filter(p => p.kind === 'extra'), Y = E.filter(p => p.kind !== 'part' && p.kind !== 'extra'), sz = tall ? bound(W * .26, 72, 124) : bound(H * .21, 92, 190); spots.clear();
  const put = (l, fn) => l.forEach((p, i) => spots.set(p, {...fn(i, l.length), s: sz})), row = (i, n, y) => ({x: W * (i + 1) / (n + 1), y}), col = (i, n, x) => ({x, y: H * .5 + (i - (n - 1) / 2) * Math.min(sz * 1.22, H * .8 / n)});
  if (tall) { put(L, (i, n) => row(i, n, H * .74)); put(X, (i, n) => row(i, n, H * .74)); put(Y, (i, n) => row(i, n, H * .17)); } else { const m = Math.max(sz * .75, W * .12); put(L, (i, n) => n === 1 ? {x: m, y: H * .5} : {x: i % 2 ? W - m : m, y: H * .5}); put(X, (i, n) => col(i, n, W - m)); put(Y, (i, n) => col(i, n, m)); }
}
const box = p => { let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; const {x, y, z} = p.size, c = cos(p.yaw), n = sin(p.yaw); for (const a of [-.5, .5]) for (const b of [-.5, .5]) for (const h of [0, 1]) { const q = toScreen(p.pos.x + (a * x * c + b * z * n), p.pos.y + h * y, p.pos.z + (-a * x * n + b * z * c)); x0 = Math.min(x0, q.x); x1 = Math.max(x1, q.x); y0 = Math.min(y0, q.y); y1 = Math.max(y1, q.y); } return {x: (x0 + x1) / 2, y: (y0 + y1) / 2, rx: (x1 - x0) / 2, ry: (y1 - y0) / 2}; };
function targets() {
  const out = []; for (const [p, q] of spots) out.push({key: p.id, x: q.x, y: q.y, rx: q.s * .42, ry: q.s * .4}); for (const p of P) if (p.st === 'loose') out.push({key: p.id, ...box(p)});
  if (built()) { const q = box({size: V3(14, 6, 6), pos: V3(C.x, C.y, C.z), yaw: C.yaw}); out.push({key: 'car', ...q, rx: q.rx * .8, ry: q.ry * .8}); } return out;
}
// Head Butter's attract(): the claw leans towards the part you are about to reach
function attract(t, x, y, now, ratio, dt, fresh) {
  const el = bound(dt, 12, 95), k = 1 - Math.exp(-el / 30), vx = (x - (t.lx ?? x)) / el, vy = (y - (t.ly ?? y)) / el; t.lx = x; t.ly = y; t.vx = fresh ? 0 : (t.vx || 0) * (1 - k) + vx * k; t.vy = fresh ? 0 : (t.vy || 0) * (1 - k) + vy * k;
  const sp = Math.hypot(t.vx, t.vy), ah = Math.min(34, 24 / Math.max(.04, sp)), px = x + t.vx * ah, py = y + t.vy * ah, rad = bound(Math.min(W, H) * .075, 34, 62), prev = fresh ? null : t.focus; let best = null, score = Infinity;
  for (const c of targets()) { const hold = c.key === prev?.key, d = Math.hypot(Math.max(0, Math.abs(x - c.x) - c.rx), Math.max(0, Math.abs(y - c.y) - c.ry)), dp = Math.hypot(Math.max(0, Math.abs(px - c.x) - c.rx), Math.max(0, Math.abs(py - c.y) - c.ry)); if (d > rad * (hold ? 1.34 : 1.04) || !hold && dp > rad) continue; const s = d * .56 + dp * .44 + .1 * Math.hypot(x - c.x, y - c.y) - (hold ? 11 : 0) + (c.key === 'car' ? 9 : 0); if (s >= score) continue; score = s; const a = bound((1 - d / (rad * 1.45)) * (1 - Math.min(.62, sp * .38)), .16, .98), cl = (v, m, r) => v + (m - v) * a * Math.min(1, 17 / Math.max(1, r)); best = {key: c.key, x: cl(x, c.x, c.rx), y: cl(y, c.y, c.ry)}; }
  if (best && best.key !== prev?.key && sp < 1.25) { click(1.25, 'hover'); } return best;
}
let hold = null;   // what my claw has: {key, p, x, y, lift, yaw}
const offerFriend = () => peers.some(q => !q.me);
function take(key, x, y) {
  if (hold) return false; const p = key === 'car' ? null : byId(key); if (key === 'car' ? !built() || C.by && C.by !== myId : !p || p.by || !['edge', 'loose'].includes(p.st)) return false;
  hold = {key, p, x, y, x0: x, y0: y, lift: 0, turn: 0, t: T, from: p?.st}; if (p) { hold.yaw = p.kind === 'part' ? 0 : p.yaw; if (p.st === 'edge') { p.pos.copy(floorAt(x, y, 2)); p.k = .5; } p.st = 'held'; p.by = myId; p.snap = ''; p.at = T; } else { C.by = myId; } act(key); click(1, 'grab'); pulse(x, y, 0xffe573, 34); move(x, y, 0, 0); shadowDirty = dirty = true; return true;
}
const near = () => bound(Math.min(W, H) * .1, 48, 92);
function bestGoal(p, x, y) { let b = null, d = Infinity; for (const s of p.kind === 'part' ? ['home'] : p.kind === 'extra' && built() ? freeSlots() : []) { const g = goalOf(p, s).pos.clone().applyMatrix4(carM()), q = toScreen(g.x, g.y, g.z), e = Math.hypot(q.x - x, q.y - y); if (e < d) { d = e; b = s; } } return {s: b, d}; }
function move(x, y, up = 0, turn = 0) {
  if (!hold) return; hold.x = x; hold.y = y; if (turn !== hold.turn) { hold.yaw += (turn - hold.turn) * PI / 2; hold.turn = turn; click(1.2, 'hover'); } const p = hold.p;
  if (!p) { const q = floorAt(x, y, C.y + 1.5); C.to = {x: q.x, z: q.z}; dirty = true; return; }
  const b = bestGoal(p, x, y), was = p.snap; p.snap = b.s && b.d < near() * (was === b.s ? 1.25 : 1) ? b.s : ''; p.near = b.s; if (p.snap && p.snap !== was) { click(1.14, 'snap'); }
  if (p.kind === 'part') { const g = p.home.clone().applyMatrix4(carM()); hold.level = g.y + .6; } else hold.level = p.kind === 'extra' ? 3 : p.size.y / 2 + .3; const q = floorAt(x, y, hold.level + up); p.aim = V3(q.x, Math.max(0, q.y - p.size.y / 2), q.z); dirty = shadowDirty = true;
}
function drop(x, y) {
  if (!hold) return; const h = hold, p = h.p; if (!h.fly) move(x, y, 0, h.turn); hold = null; if (!p) { C.by = ''; C.to = null; act('letgo'); return; }
  p.by = ''; const b = bestGoal(p, x, y), tap = T - h.t < .3 && Math.hypot(x - h.x0, y - h.y0) < 10; if (p.kind === 'car') { p.st = 'edge'; if (!onEdge(x, y, h) || tap) swapCar(p.what); return; }
  if (b.s && (p.snap || b.d < near() * 1.6 || tap)) return attach(p, b.s, tap ? .5 : .14); if (onEdge(x, y, h) || tap) { if (h.from === 'edge') { p.st = 'edge'; p.born = T; click(.8); return; } }
  { const q = floorAt(bound(x, W * .12, W * .88), bound(y, H * .3, H * .74)); p.st = 'fly'; p.fly = {a: p.pos.clone(), b: V3(bound(q.x, -17, 17), 0, bound(q.z, -17, 17)), t: 0, d: .16, h: 0, then: 'loose'}; } act('loose'); click(.9); if (host) offer();
}
const onEdge = (x, y, h) => Math.hypot(x - h.x0, y - h.y0) < 60 && h.from === 'edge';
function attach(p, s, d) { p.slot = s; p.st = 'fly'; p.by = ''; p.snap = ''; p.fly = {a: p.pos.clone(), y0: p.yaw, t: 0, d, h: d > .3 ? 5 : 0, then: 'on'}; if (!host) { say({a: 'on', id: p.id, s}); } }
function seat(p) {   // it is on
  p.st = 'on'; place(p, car); const g = goalOf(p, p.slot || 'home'); p.g.position.copy(g.pos); p.g.rotation.set(0, g.yaw, 0); p.k = 1; click(1); buzz(17); const q = g.pos.clone().applyMatrix4(carM()), c = toScreen(q.x, q.y, q.z); pulse(c.x, c.y, INK.line, 62); if (p.kind === 'extra') { tried++; flash(typeof DOES[p.what] === 'string' ? DOES[p.what] : DOES[p.what][p.slot], 3); } if (p.kind === 'part' && built()) { click(1.5); setTimeout(() => click(2), 90); act('built'); } if (host) { offer(); } shadowDirty = dirty = true;
}
function crash(vx, vz) { C.hit++; shatter(vx, vz); }
function shatter(vx = 0, vz = 0) {
  const M = carM().clone(); C.v = 0; C.by = ''; C.to = null; if (hold?.key === 'car') hold = null; act('crash'); noise(); buzz(60); let i = 0; const on = P.filter(p => p.st === 'on'), a0 = Math.atan2(-vz, -vx);
  for (const p of on) { p.pos.setFromMatrixPosition(p.g.matrixWorld.copy(M).multiply(p.g.matrix)); p.pos.y -= p.size.y / 2; p.yaw = C.yaw + p.g.rotation.y; place(p, room); const a = a0 + (i++ + .5) / on.length * 2 * PI; p.st = 'fly'; p.fly = {a: p.pos.clone(), y0: p.yaw, y1: 0, b: V3(cos(a) * (w < .94 ? 13.5 : 16), 0, sin(a) * (w < .94 ? 14 : 11.5) - (w < .94 ? 0 : 2)), t: 0, d: .75 + .1 * (i % 4), h: 7 + i % 3 * 2, then: 'loose', spin: 2 * PI * (i % 2 ? 1 : -1)}; } C.home = true; shadowDirty = dirty = true;
}
async function swapCar(id) { const old = P.find(p => p.kind === 'car'); if (!host) return say({a: 'car', id}); const B = await getCar(id); if (C.id === id) return; click(.7); setCar(B, 0, 0); drove = 0; tried = 0; P.filter(p => p.kind !== 'part').forEach(p => { p.st = 'wait'; place(p, null); }); if (old) { old.g.parent?.remove(old.g); P = P.filter(p => p !== old); } nextCar(); offer(); act('new'); }
async function nextCar() { const id = NEXT[C.id], B = await getCar(id), G = new THREE.Group(), all = new THREE.Box3(); for (const q of [B.base, ...B.parts.map(p => p.wd)]) { const c = q.G.clone(); c.position.copy(q.c); G.add(c); all.expandByObject(c); } if (P.some(p => p.kind === 'car')) return; const c = all.getCenter(V3()); G.children.forEach(m => m.position.sub(c)); P.push(piece('next', 'car', {G: G, c, size: all.getSize(V3())}, {what: id})); P[P.length - 1].gh.clear(); }

// ---------------------------------------------------------------- the claw (Head Butter's grip: a socket with two jaws and a leading point)
const jawG = new THREE.TorusGeometry(13, 3.85, 10, 21, PI * .82), tipG = new THREE.SphereGeometry(3.86, 12, 8), ringG = new THREE.RingGeometry(.88, 1, 40);
const halo = (c, a) => { const r = new THREE.Mesh(ringG, new THREE.MeshBasicMaterial({color: c, transparent: true, opacity: a, depthWrite: false, depthTest: false})); r.renderOrder = 10; r.visible = false; O.add(r); return r; }, bursts = Array.from({length: 5}, () => halo(INK.line, .9)); let bi = 0;
function pulse(x, y, c = INK.line, reach = 38) { if (calm) return; const v = bursts[bi++ % bursts.length]; v.position.set(x, -y, 232); v.userData = {t: 0, reach}; v.material.color.setHex(c); v.visible = dirty = true; }
class Claw {
  constructor(color = INK.idle) {
    this.color = color; this.mat = new THREE.MeshStandardMaterial({color, roughness: .35}); const g = this.g = new THREE.Group(), wr = this.wr = new THREE.Group(), M = (geo, y) => { const m = new THREE.Mesh(geo, this.mat); m.position.y = y; wr.add(m); return m; }; M(new THREE.CylinderGeometry(5.7, 4.9, 13, 20), -18); M(new THREE.CylinderGeometry(6.4, 6.4, 3.6, 20), -15); M(new THREE.SphereGeometry(6.3, 14, 8), -12).scale.set(1.19, .67, .65);
    this.f = [-1, 1].map(s => { const m = new THREE.Group(), a = new THREE.Mesh(jawG, this.mat), t = new THREE.Mesh(tipG, this.mat), th = PI * .82; a.position.y = 13; a.rotation.z = -PI / 2; t.position.set(13 * sin(th), 13 - 13 * cos(th), 0); m.position.y = -13; m.scale.x = s; m.add(a, t); wr.add(m); return m; });
    this.dotM = new THREE.MeshBasicMaterial({color: INK.dot}); this.dot = new THREE.Mesh(new THREE.SphereGeometry(2.9, 10, 8), this.dotM); this.ring = halo(0xc2fa68, .9); g.add(wr); g.visible = this.dot.visible = false; O.add(g, this.dot); this.open = this.aim = .8; this.kick = 0; this.s = 1.6;
  }
  show(x, y, closed, twist = 0, open = 1, focus = false, wait = false, right = false) { if (x != null) { this.x = x; this.y = y; } if (closed && !this.closed) this.kick = 1; Object.assign(this, {closed, focus, wait, on: true}); this.aim = closed ? .03 : bound(open, 0, 1); this.rot = (right ? -.4 : .4) + bound(twist, -.9, .9); dirty = true; }
  hide() { if (this.on) { this.on = false; dirty = true; } }
  step(dt) {
    this.g.visible = this.dot.visible = !!this.on; this.ring.visible = !!this.on && this.focus && !this.closed; if (!this.on) return; const s = (Math.min(W, H) < 600 ? 1.35 : 1.75) * (1 - this.kick * .16); if (this.kick || Math.abs(this.aim - this.open) > .002) { this.kick = this.kick < .01 ? 0 : this.kick * Math.exp(-dt * 22); this.open += (this.aim - this.open) * (1 - Math.exp(-dt * 48)); dirty = true; }
    this.mat.color.setHex(this.wait ? INK.lost : this.closed ? this.color === INK.idle ? INK.grab : this.color : this.color); this.dotM.color.setHex(this.focus || this.closed ? INK.line : INK.dot); this.g.position.set(this.x, -this.y, 199); this.g.rotation.z = this.rot; this.g.scale.setScalar(s); this.dot.position.set(this.x, -this.y, 221); this.ring.position.set(this.x, -this.y, 199); this.ring.scale.setScalar((6 + this.open * 6) * 1.5); this.wr.position.y = -(this.closed ? 9 : 11.5); this.wr.rotation.x = -.23; this.f.forEach((j, n) => { j.rotation.z = (n ? 1 : -1) * (.215 - this.open * .39); });
  }
}
const claws = [new Claw(), new Claw()], mouse = new Claw(), pals = new Map();

// ---------------------------------------------------------------- sound: small clicks, and a crash
let AC = null, lastTick = 0; const wake = () => { try { AC ||= new (window.AudioContext || window.webkitAudioContext)(); if (AC.state !== 'running') AC.resume(); } catch {} }, buzz = n => { try { if (navigator.userActivation?.hasBeenActive) navigator.vibrate?.(n); } catch {} };
const tick = (dl, f, end, gain, len, type = 'triangle') => { const o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime + dl; o.type = type; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(end, t + len * .72); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(gain, t + .001); g.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(g); g.connect(AC.destination); o.start(t); o.stop(t + len + .01); };
function click(r = 1, mode = 'seat') { const n = performance.now(); if (AC?.state !== 'running') return; if (mode !== 'seat' && mode !== 'grab') { if (n - lastTick < 90) return; lastTick = n; return tick(0, 1450 * r, 620 * r, mode === 'hover' ? .025 : .055, .025); } const c = mode === 'grab'; tick(0, (c ? 2750 : 1840) * r, 660 * r, .12, .021); tick(c ? .009 : .015, (c ? 1040 : 670) * r, (c ? 380 : 190) * r, .15, .052); tick(.014, 428 * r, 176 * r, .045, .06); }
function noise() { if (AC?.state !== 'running') return; for (let i = 0; i < 16; i++) tick(i * .035 + Math.random() * .03, 900 + Math.random() * 1500, 200 + Math.random() * 300, .09, .04); tick(0, 150, 45, .3, .25, 'sine'); }

// ---------------------------------------------------------------- one line of text: the next thing to do, and nothing else
const seen = {part: 0, drive: 0, extra: 0, crash: 0}; let note = '', noteTo = 0, lastAct = -99, shown = null;
const flash = (t, s = 2.5) => { note = t; noteTo = T + s; };
function act(k) { if (demo.on) return; lastAct = T; if (k === 'built') seen.part = 9; else if (k === 'letgo') seen.drive++; else if (k === 'crash') { seen.crash++; } }
function hint() {
  if (T < noteTo) return note; const camera = track.on && track.tracks.some(Boolean), F = camera ? track.tracks.find(t => t?.focus) : null, h = hold, E = P.filter(p => p.kind === 'part' && p.st !== 'on'), go = camera ? 'Pinch' : matchMedia('(pointer: coarse)').matches ? 'Touch' : 'Press', let_ = camera ? 'Open your fingers.' : 'Let go.';
  if (track.on && !track.ready.hands) return 'Loading your hand…'; if (track.on && !camera) return 'Show your open hand to the camera.';
  if (E.length) { if (seen.part >= 9 && !seen.crash) return ''; if (h?.p?.kind === 'part') return h.p.snap ? let_ : 'Move it to the green outline.'; if (camera && !demo.on) return F ? 'Pinch.' : 'Point at a part.'; return seen.crash && loose() ? 'Pull the parts onto the truck again.' : 'Pull a part onto the truck.'; }
  if (h && !h.p) return seen.drive ? '' : demo.on ? 'Pull the truck. It follows.' : 'Move. The truck follows.'; if (!seen.drive) return `${go} the truck and pull it.`; if (h?.p?.kind === 'extra') return h.p.snap ? let_ : 'Move it to a place on the truck.'; if (!tried && P.some(p => p.kind === 'extra' && p.st === 'edge')) return 'Pull a new part onto the truck.'; if (!seen.crash && tried) return 'Throw the truck at a wall.'; return '';
}
const loose = () => P.some(p => p.kind === 'part' && p.st === 'loose');

// ---------------------------------------------------------------- nobody there: the claw shows the move by doing it
const demo = {on: false, t: 0, s: ''};
function demoStep(dt) {
  const idle = T - lastAct > (lastAct < 0 ? .5 : 9) && !hold && !(track.on && track.tracks.some(Boolean)) && host && !offerFriend(); if (!demo.on) { if (!idle) return; demo.on = true; demo.s = 'pick'; demo.t = 0; demo.x = mouse.x ?? W * .62; demo.y = mouse.y ?? H * .7; } const D = demo; D.t += dt;
  const go = (x, y, sec) => { if (!D.g) D.g = {x: D.x, y: D.y, t: 0}; D.g.t += dt; const k = ease(bound(D.g.t / sec, 0, 1)); D.x = mix(D.g.x, x, k); D.y = mix(D.g.y, y, k) - sin(k * PI) * 20; if (D.g.t >= sec) { D.g = null; return true; } return false; };
  if (D.s === 'pick') { const l = targets(), t = l.find(c => c.key !== 'car' && byId(c.key).kind === 'part') || (built() && D.laps > 1 ? l.find(c => byId(c.key)?.kind === 'extra') : null) || l.find(c => c.key === 'car'); if (!t) { mouse.show(D.x, D.y, false, 0, 1); return; } if (go(t.x, t.y, .8)) { D.s = 'pinch'; D.key = t.key; D.t = 0; } }
  else if (D.s === 'pinch') { if (D.t > .16 && !hold) { if (!take(D.key, D.x, D.y)) D.s = 'pick'; } if (D.t > .32) { D.s = D.key === 'car' ? 'drive' : 'carry'; D.t = 0; D.g = null; } }
  else if (D.s === 'carry') { const p = hold?.p; if (!p) { D.s = 'pick'; } else { const s = p.kind === 'part' ? 'home' : p.near || freeSlots()[0]; if (!s) { drop(D.x, D.y); D.s = 'rest'; D.t = 0; return; } const q = goalOf(p, D.slot ||= p.kind === 'part' ? 'home' : freeSlots()[Math.floor(Math.random() * freeSlots().length)]).pos.clone().applyMatrix4(carM()), c = toScreen(q.x, q.y, q.z); if (go(c.x, c.y, 1.1)) { drop(D.x, D.y); D.slot = null; D.s = 'rest'; D.t = 0; } } }
  else if (D.s === 'drive') { if (!hold) { D.s = 'rest'; D.t = 0; } else { const end = (D.laps || 0) % 2 && D.t > 5, a = D.t * .8 + .6, q = end ? toScreen(C.x > 0 && !D.dir || D.dir < 0 ? (D.dir = -1, -19) : (D.dir = 1, 19), 1, 0) : toScreen(cos(a) * 13, 1, sin(a) * 11), k = 1 - Math.exp(-(end ? 7 : 3) * dt); D.x = mix(D.x, q.x, k); D.y = mix(D.y, q.y, k); if (D.t > 9 || end && Math.abs(C.v) > 17 && Math.abs(C.x) > 7 && C.x * D.dir > 0) { D.dir = 0; drop(D.x, D.y); D.laps = (D.laps || 0) + 1; D.s = 'rest'; D.t = -.6; } } }
  else if (D.t > .45) { D.s = 'pick'; D.g = null; }
  if (hold && D.on) move(D.x, D.y); const f = D.s === 'pick' && D.g && D.g.t > .55; mouse.show(D.x, D.y, D.s === 'carry' || D.s === 'drive' || D.s === 'pinch' && D.t > .12, 0, .9, f, false, D.x > W / 2);
}
function user() { lastAct = T; wake(); if (!demo.on) return; demo.on = false; demo.g = null; demo.slot = null; if (hold) { const p = hold.p; hold = null; if (p) { p.by = ''; p.st = p.kind === 'part' || p.kind === 'extra' ? 'edge' : 'edge'; p.born = T; } else { C.by = ''; C.to = null; } } mouse.closed = false; }

// ---------------------------------------------------------------- the camera hands
const claw = (i, x, y, closed, tw, open, focus, wait) => { const c = claws[i]; if (closed === undefined) return c.hide(); if (wait || x != null) { c.show(x, y, closed, tw, open, focus, wait, i === 1); if (!wait) { if (demo.on) user(); lastAct = T; mouse.hide(); } } };
const track = new Track({size: () => [W, H], free: () => !hold, attract, take, move, drop, lost: () => { if (hold) drop(hold.x, hold.y); }, held: () => hold && {x: hold.x, y: hold.y}, claw, state(s, t) { $('hand').classList.toggle('on', s !== 'off'); $('handT').textContent = s === 'off' ? 'Use your hand' : 'Camera off'; $('pip').hidden = s === 'off' || s === 'ask'; tune(); flash(t, s === 'off' ? 4 : s === 'on' ? 1.2 : 60); if (s === 'on') noteTo = T; } });
$('pip').prepend(track.video); const dots = $('dots').getContext('2d');
function pip() { dots.clearRect(0, 0, 192, 144); for (const t of track.tracks) if (t && !t.absent) { dots.fillStyle = t.closed ? '#c4f46a' : '#ffd237'; for (const i of [4, 8]) { dots.beginPath(); dots.arc((1 - t.pts[i].x) * 192, t.pts[i].y * 144, 5, 0, 7); dots.fill(); } } }

// ---------------------------------------------------------------- finger and mouse
const ptr = {id: null, t: {}}; const el = $('stage');
el.addEventListener('pointerdown', e => { if (ptr.id !== null || e.button) return; user(); ptr.id = e.pointerId; try { el.setPointerCapture(e.pointerId); } catch {} ptr.t = {}; const a = attract(ptr.t, e.clientX, e.clientY, 0, 1, 16, true); if (a && take(a.key, e.clientX, e.clientY)) ptr.got = true; mouse.show(e.clientX, e.clientY, true, 0, 0, false, false, e.clientX > W / 2); });
el.addEventListener('pointermove', e => { if (ptr.id !== null && e.pointerId !== ptr.id) return; if (e.pointerType === 'touch' && ptr.id === null) return; user(); if (ptr.got) { move(e.clientX, e.clientY); mouse.show(e.clientX, e.clientY, true, 0, 0, false, false, e.clientX > W / 2); } else { const now = performance.now(), a = ptr.t.focus = attract(ptr.t, e.clientX, e.clientY, now, 1, now - (ptr.n || now - 16), false); ptr.n = now; mouse.show(a?.x ?? e.clientX, a?.y ?? e.clientY, ptr.id !== null, 0, .9, !!a, false, e.clientX > W / 2); if (e.pointerType === 'mouse' && !track.eye) { goal.x = (e.clientX / W - .5) * .5; goal.y = -(e.clientY / H - .5) * .22; } } });
const up = e => { if (e.pointerId !== ptr.id) return; ptr.id = null; if (ptr.got) { ptr.got = false; drop(e.clientX, e.clientY); } if (e.pointerType === 'touch') mouse.hide(); else mouse.show(e.clientX, e.clientY, false, 0, .9); }; el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up); el.addEventListener('contextmenu', e => e.preventDefault()); el.addEventListener('wheel', e => { if (hold?.p) { hold.lift = bound(hold.lift - Math.sign(e.deltaY) * .4, 0, 14); } }, {passive: true});
addEventListener('keydown', e => { if (e.key === 'Escape') $('panel').hidden = true; if (e.key === 'h' && !e.repeat) $('hand').click(); });
$('back').onclick = () => { location.href = 'index.html'; }; $('hand').onclick = () => { user(); track.on ? (track.stop(), track.k.state('off', 'The camera is off.')) : track.start(); };
document.addEventListener('visibilitychange', () => { if (document.hidden && track.on) { track.stop(); track.k.state('off', 'The camera is off.'); } });

// ---------------------------------------------------------------- a friend: one of the two browsers moves the truck, the other sees it
let net = null, host = true, pin = '', peers = [], sentAt = 0, seq_ = 0, box_ = [], heardN = {}, lastSnap = 0, evHit = 0, joining = false, beat = 0, heardBeat = -1;
const say = m => { box_.push({...m, n: ++seq_}); box_ = box_.slice(-6); send(true); };
const pack = () => ({k: ++beat, c: C.id, p: [C.x, C.y, C.z, C.yaw, C.pitch, C.v].map(v => +v.toFixed(2)), h: C.hit, by: C.by, d: +drove.toFixed(1), t: tried, l: P.filter(p => p.kind !== 'car').map(p => [p.id, p.st, p.by, p.slot || '', ...[p.pos.x, p.pos.y, p.pos.z, p.yaw].map(v => +v.toFixed(2))])});
function send(now) { if (!net) return; const n = performance.now(); if (!now && n - sentAt < 60) return; sentAt = n; const c = claws.find(c => c.on && !c.wait) || (mouse.on ? mouse : null); let q = null; if (c) { const f = floorAt(c.x, c.y, hold?.level || 1.5); q = [+f.x.toFixed(2), +f.y.toFixed(2), +f.z.toFixed(2), c.closed ? 1 : 0]; } net.set({q, g: hold?.key || '', a: hold?.p?.aim ? [hold.p.aim.x, hold.p.aim.y, hold.p.aim.z, hold.yaw].map(v => +v.toFixed(2)) : hold?.key === 'car' && C.to ? [C.to.x, 0, C.to.z, 0].map(v => +v.toFixed(2)) : 0, m: box_, ...(host ? {H: pack()} : {})}); }
function heard(l) {
  peers = l.filter(q => q.presence && typeof q.presence === 'object').slice(0, 4); const others = peers.filter(q => !q.me), order = peers.map(q => q.id).sort((a, b) => (b === hostId()) - (a === hostId()) || (a < b ? -1 : 1));
  for (const [id, c] of pals) if (!others.some(q => q.id === id)) { c.hide(); c.step(0); O.remove(c.g, c.dot, c.ring); pals.delete(id); P.forEach(p => { if (p.by === id) { p.by = ''; if (p.st === 'held') p.st = p.kind === 'part' ? 'edge' : 'loose'; } }); if (C.by === id) { C.by = ''; C.to = null; } flash('Your friend left.', 2.5); }
  for (const q of others) { let c = pals.get(q.id); if (!c) { c = new Claw(COL[1 + (order.indexOf(q.id) + 2) % 3][1]); c.name = COL.find(k => k[1] === c.color)[0]; pals.set(q.id, c); flash(`Your friend is here. Their claw is ${c.name}.`, 4); $('panel').hidden = true; } c.q = Array.isArray(q.presence.q) ? q.presence.q.map(Number) : null; c.hasIt = q.presence.g || ''; if (host) serve(q.id, q.presence); }
  if (!host) { const h = others.find(q => q.presence.H); if (h && h.presence.H.k !== heardBeat) { heardBeat = h.presence.H.k; lastSnap = T; joining = false; apply(h.presence.H, h.id); } } dirty = true;
}
const hostId = () => host ? myId : peers.find(q => q.presence?.H)?.id;
function serve(id, m) {   // the host does what a guest's claw asks
  const key = String(m.g || ''), last = heardN[id] ??= {n: 0, g: ''}; for (const a of Array.isArray(m.m) ? m.m : []) if (a.n > last.n) { last.n = a.n; const p = byId(a.id); if (a.a === 'on' && p && p.st !== 'on' && (p.kind === 'part' || freeSlots().includes(a.s))) { p.pos.copy(p.aim || p.pos); attach(p, p.kind === 'part' ? 'home' : a.s, .14); last.done = a.id; } else if (a.a === 'car' && CARS[a.id]) swapCar(a.id); }
  if (key !== last.g) { const o = last.g; last.g = key; if (o === 'car' && C.by === id) { C.by = ''; C.to = null; } const p = byId(o); if (p && p.by === id && p.st === 'held') { p.by = ''; p.st = 'fly'; p.fly = {a: p.pos.clone(), b: V3(p.pos.x, 0, p.pos.z), t: 0, d: .16, h: 0, then: 'loose'}; } if (key === 'car' && built() && !C.by) C.by = id; const k = byId(key); if (k && !k.by && ['edge', 'loose'].includes(k.st)) { if (k.st === 'edge') k.pos.set(+m.a?.[0] || 0, 3, +m.a?.[2] || 0); k.st = 'held'; k.by = id; } }
  if (key === 'car' && C.by === id && Array.isArray(m.a)) C.to = {x: bound(+m.a[0] || 0, -19, 19), z: bound(+m.a[2] || 0, -19, 19)}; const p = byId(key); if (p?.by === id && Array.isArray(m.a)) { p.aim = V3(bound(+m.a[0] || 0, -19, 19), bound(+m.a[1] || 0, 0, 20), bound(+m.a[2] || 0, -19, 19)); p.yawTo = +m.a[3] || 0; }
}
async function apply(h, id) {
  if (h.c !== C.id) { if (!CARS[h.c] || apply.busy) return; apply.busy = true; const B = await getCar(h.c); setCar(B); hold = null; apply.busy = false; } drove = +h.d || 0; tried = +h.t || 0; const [x, y, z, yaw, pitch, v] = h.p.map(Number); C.net = {x, y, z, yaw, pitch}; C.v = v; C.by = h.by; if (h.h > evHit) { if (evHit >= 0) { noise(); act('crash'); } } evHit = h.h;
  for (const [i, st, by, slot, x, y, z, yaw] of h.l) { const p = byId(i); if (!p || hold?.p === p && (by === myId || st === 'edge' || st === 'loose')) continue; if (hold?.p === p) hold = null; p.by = by; p.slot = slot; if (st === 'on' && p.st !== 'on') { if (p.st !== 'fly') { p.st = 'on'; seat(p); } } else if (p.st === 'fly' && p.fly.then === 'on' && st !== 'on' && T - (p.flyAt ||= T) < 1) { } else { p.flyAt = 0; if (p.st === 'edge' && st !== 'edge') { p.pos.set(x, y, z); } p.st = st === 'fly' ? 'loose' : st; p.aim = V3(x, y, z); p.yawTo = yaw; } }
}
async function open(p, asHost) { if (qs.get('net') !== 'bc') { const r = await timeout(roomP, 2500); if (r?.join) try { let f = () => {}, l = []; const N = new RoomNet(await r.join('ub-' + p), x => { l = x; f(x); }); N.late = g => { f = g; f(l); }; return N; } catch {} const q = await PeerNet.open(p, asHost, 'ub'); if (q) return q; } let f = () => {}, l = []; const N = new BCNet(p, x => { l = x; f(x); }, 'ub'); N.late = g => { f = g; f(l); }; return N; }
const link = () => { const u = new URL('up-back.html', location.href); u.search = ''; u.searchParams.set('join', pin); for (const n of ['net', 'peer', 'manual']) if (qs.has(n)) u.searchParams.set(n, qs.get(n)); return u.href; };
function drawQR() { const c = qrcode(0, 'M'); c.addData(link()); c.make(); const n = c.getModuleCount(); let d = ''; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (c.isDark(y, x)) d += `M${x} ${y}h1v1h-1z`; $('qr').innerHTML = `<svg viewBox="-1 -1 ${n + 2} ${n + 2}" shape-rendering="crispEdges" role="img" aria-label="Code for a friend"><path d="${d}" fill="#10191d"/></svg>`; }
$('friend').onclick = async () => { user(); $('panel').hidden = false; if (net) return drawQR(); $('qr').textContent = ''; $('qrT').textContent = 'Making the code…'; let N; for (let i = 0; i < 4; i++) { pin = String(100000 + Math.floor(Math.random() * 900000)); N = await open(pin, true); if (N !== 'taken') break; } if (!N || N === 'taken') { $('qrT').textContent = 'No connection. Try again.'; return; } net = N; host = true; (N.on ? N.on.bind(N) : N.late)(heard); send(true); $('qrT').textContent = N.kind === 'bc' ? 'Open the link in a second tab of this browser.' : 'Scan this code with a phone.'; drawQR(); };
$('close').onclick = () => { $('panel').hidden = true; }; $('panel').onclick = e => { if (e.target === $('panel')) $('panel').hidden = true; }; $('copy').onclick = async () => { try { await navigator.clipboard.writeText(link()); $('copy').textContent = 'Copied'; setTimeout(() => { $('copy').textContent = 'Copy the link'; }, 1500); } catch { $('qrT').textContent = link(); } };
async function join(p) { pin = p; joining = true; host = false; flash('Joining your friend…', 12); const N = await open(p, false); if (!N || N === 'taken') { host = true; joining = false; return flash('No connection. You play alone.', 4); } net = N; (N.on ? N.on.bind(N) : N.late)(heard); send(true); setTimeout(() => { if (joining) { joining = false; host = true; net?.leave?.(); net = null; offer(); flash('No answer. You play alone.', 4); } }, 14000); }

// ---------------------------------------------------------------- moving
function driveStep(dt) {
  const F = fx(), sitY = C.legs && !P.filter(p => p.wheel).every(p => p.st === 'on') ? 2.4 : lift; C.sit = mix(C.sit ?? sitY, sitY, 1 - Math.exp(-14 * dt)); if (!built()) { if (C.home) { const k = 1 - Math.exp(-5 * dt); C.x *= 1 - k; C.z *= 1 - k; C.yaw = wrap(C.yaw) * (1 - k); if (Math.hypot(C.x, C.z, C.yaw) < .02) C.home = false; shadowDirty = dirty = true; } C.v = 0; C.y = mix(C.y, 0, 1 - Math.exp(-9 * dt)); C.pitch = mix(C.pitch, 0, 1 - Math.exp(-9 * dt)); C.vy = 0; return; }
  const dir = F.back ? -1 : 1, moving = Math.abs(C.v) > .4 || C.y > .02 || C.to; if (C.to) { const dx = C.to.x - C.x, dz = C.to.z - C.z, d = Math.hypot(dx, dz), a = wrap(Math.atan2(-dz, dx) - C.yaw + (F.back ? PI : 0)), want = bound((d - 3.6) * 3.4, 0, F.top) * dir * (Math.abs(a) > 1.9 && d < 9 ? .45 : 1); C.v += (want - C.v) * (1 - Math.exp(-7 * dt)); C.yaw += bound(a, -1, 1) * bound(Math.abs(C.v) / 5, 0, 1) * 5.2 * dt; if (host) drove += Math.abs(C.v) > 3 ? dt : 0; if (Math.abs(C.v) > 3) offer(); } else C.v *= Math.exp(-(C.y > .3 ? .1 : 1.1) * dt);
  if (!moving) { C.v = 0; return; } if (Math.abs(C.v) > 2) C.yaw -= F.pull * .7 * dt; const vx = cos(C.yaw) * C.v, vz = -sin(C.yaw) * C.v, spd = Math.abs(C.v); C.x += vx * dt; C.z += vz * dt; const m = 14.500, ox = Math.abs(C.x) > m, oz = Math.abs(C.z) > m; if (ox || oz) { const inn = ox ? Math.abs(vx) : Math.abs(vz); C.x = bound(C.x, -m, m); C.z = bound(C.z, -m, m); if (inn > (C.to ? 21 : 11) && host) return crash(vx, vz); C.v *= Math.exp(-12 * dt); }
  const g = ground(C.x, C.z), rise = (g - C.gh) / Math.max(dt, .004); C.gh = g; C.vy -= 58 * F.glide * dt; C.y += C.vy * dt; if (C.y <= g) { if (C.air > .25) { click(.6); C.vy = 0; } C.y = g; C.vy = bound(Math.max(0, rise), 0, 19); C.air = 0; if (F.hop && spd > 5 && (C.hopT = (C.hopT || 0) + dt) > .9) { C.hopT = 0; C.vy = 19; } } else C.air = (C.air || 0) + dt;
  const nose = ground(C.x + cos(C.yaw) * 5, C.z - sin(C.yaw) * 5), tail = ground(C.x - cos(C.yaw) * 5, C.z + sin(C.yaw) * 5); C.pitch = mix(C.pitch, C.air > .05 ? bound(Math.atan2(C.vy, spd + 8), -.4, .5) * dir : Math.atan2(nose - tail, 10), 1 - Math.exp(-10 * dt)); C.wheel = (C.wheel || 0) - C.v * dt;
  if (host) for (const p of P) if (p.st === 'loose' && p.what !== 'jump') { const dx = p.pos.x - C.x, dz = p.pos.z - C.z, d = Math.hypot(dx, dz), r = P.some(q => q.what === 'plow' && q.st === 'on') ? 7 : 5; if (d < r && d > .01) { p.pos.x = bound(p.pos.x + dx / d * (r - d), -18, 18); p.pos.z = bound(p.pos.z + dz / d * (r - d), -18, 18); } } shadowDirty = dirty = true;
}
function pieces(dt) {
  layout(); const hideMine = hold?.p?.kind === 'part' && offerFriend(); for (const p of P) {
    p.gh.visible = false; if (p.st === 'wait') { place(p, null); continue; }
    if (p.st === 'edge') { place(p, O); const q = spots.get(p); if (!q) { place(p, null); p.born = T; continue; } const e = calm ? 1 : ease(bound((T - (p.born || 0)) / .45, 0, 1)), s = q.s / Math.max(p.size.x * .92 + p.size.z * .3, p.size.y * 1.1 + p.size.z * .4, 2.6), hov = [mouse, ...claws].some(c => c.on && c.focus && Math.hypot(c.x - q.x, c.y - q.y) < q.s * .6); p.big = mix(p.big || 1, hov ? 1.16 : 1, 1 - Math.exp(-16 * dt)); p.g.position.set(mix(q.x + (q.x > W / 2 ? 160 : -160) * (w < .94 ? 0 : 1), q.x, e), -q.y - (w < .94 ? (1 - e) * 200 : 0), 60); p.g.scale.setScalar(s * p.big); p.g.rotation.set(.5, -.5, 0); p.inn.position.y = 0; if (e < 1 || Math.abs(p.big - (hov ? 1.16 : 1)) > .004) dirty = true; continue; }
    if (p.st === 'on') { if (p.wheel) p.inn.rotation.z = (C.wheel || 0) / p.r; continue; }
    place(p, room); let tx = p.pos, k = 1; p.g.rotation.set(0, 0, 0);
    if (p.st === 'held') { p.k = mix(p.k, 1, 1 - Math.exp(-16 * dt)); let a = p.aim || p.pos, yaw = p.by === myId ? hold?.yaw || 0 : p.yawTo || 0; if (p.snap && p.by === myId) { const g = goalOf(p, p.snap); a = g.pos.clone().add(V3(0, .5, 0)).applyMatrix4(carM()); a.y -= p.size.y / 2; yaw = C.yaw + g.yaw; } else if (p.kind === 'part') yaw = C.yaw; p.pos.lerp(a, 1 - Math.exp(-(p.by === myId ? 34 : 16) * dt)); p.yaw += wrap(yaw - p.yaw) * (1 - Math.exp(-18 * dt)); dirty = shadowDirty = true;
      const gs = p.kind === 'part' ? 'home' : p.near && p.kind === 'extra' ? p.near : ''; if (gs) { let see = !hideMine || p.by !== myId; if (p.by === myId && hideMine) { const c = goalOf(p, gs).pos.clone().applyMatrix4(carM()); see = T - p.at > 5 || [...pals.values()].some(q => q.q && Math.hypot(q.q[0] - c.x, q.q[2] - c.z) < 4); p.blind = !see; } if (see) { const g = goalOf(p, gs); if (p.gh.parent !== car) car.add(p.gh); p.gh.position.copy(g.pos); p.gh.rotation.y = g.yaw; p.gh.visible = true; } } }
    else if (p.st === 'fly') { const f = p.fly; f.t += dt; const u = bound(f.t / f.d, 0, 1), e = f.h ? u : ease(u); let b = f.b, yaw = f.y1 ?? p.yaw; if (f.then === 'on') { const g = goalOf(p, p.slot); b = g.pos.clone().applyMatrix4(carM()); b.y -= p.size.y / 2; yaw = C.yaw + g.yaw; } p.pos.lerpVectors(f.a, b, e); p.pos.y += f.h * 4 * u * (1 - u); if (f.y0 != null) p.yaw = f.y0 + wrap(yaw - f.y0) * e; if (f.spin) p.g.rotation.x = f.spin * u; p.k = mix(p.k, 1, 1 - Math.exp(-16 * dt)); if (u >= 1) { if (f.then === 'on') { seat(p); continue; } p.st = f.then; if (f.h) click(.8 + Math.random() * .4, 'snap'); } dirty = shadowDirty = true; }
    else if (!host && p.aim) { p.pos.lerp(p.aim, 1 - Math.exp(-14 * dt)); p.yaw += wrap((p.yawTo || 0) - p.yaw) * (1 - Math.exp(-14 * dt)); if (p.pos.distanceTo(p.aim) > .02) dirty = shadowDirty = true; p.k = 1; }
    p.g.position.set(p.pos.x, p.pos.y + p.size.y / 2 * p.k, p.pos.z); p.g.rotation.y = p.yaw; p.g.scale.setScalar(p.k);
  }
}
function step(dt) {
  T += dt; track.step(); demoStep(dt); if (hold && !hold.p) move(hold.x, hold.y);
  if (host) driveStep(dt); else { driveStep.call(null, 0); if (C.net) { const k = 1 - Math.exp(-14 * dt), d = Math.hypot(C.net.x - C.x, C.net.z - C.z); C.x = mix(C.x, C.net.x, k); C.y = mix(C.y, C.net.y, k); C.z = mix(C.z, C.net.z, k); C.yaw += wrap(C.net.yaw - C.yaw) * k; C.pitch = mix(C.pitch, C.net.pitch, k); C.wheel = (C.wheel || 0) - Math.sign(C.v) * d * k; if (d > .01) dirty = shadowDirty = true; } if (T - lastSnap > 6 && !joining && lastSnap) { host = true; const n = net; net = null; n?.leave?.(); peers = []; heard([]); offer(); flash('Your friend left. The truck stays.', 3); } }
  car.position.set(C.x, C.y + (C.sit ?? lift), C.z); car.rotation.set(0, C.yaw, C.pitch, 'YXZ'); car.updateMatrixWorld(true); if (stand) { const on = C.legs && !P.filter(p => p.wheel).every(p => p.st === 'on'); if (stand.visible !== on) { stand.visible = on; shadowDirty = true; } stand.position.set(C.x, 0, C.z); stand.rotation.y = C.yaw; }
  // the eye: your head if the camera sees it, else a little with the mouse
  if (track.eye) Object.assign(goal, track.eye); else if (track.on) { goal.x *= .95; goal.y *= .95; goal.z = mix(goal.z, 2.4, .05); } for (const a of ['x', 'y', 'z']) { const v = hold && !track.eye ? eye[a] : fil[a].step(goal[a], T + 1); if (Math.abs(v - eye[a]) > .0004) { eye[a] = v; dirty = true; } }
  { const B = built(), far = P.reduce((m, p) => p.kind === 'part' && (p.st === 'loose' || p.st === 'fly' && p.fly.h > 5) ? Math.max(m, Math.abs((p.fly?.b || p.pos).x - C.x), Math.abs((p.fly?.b || p.pos).z - C.z) * 1.15) : m, 0), s = B ? w < .94 ? 34 : 40 : Math.max(w < .94 ? 21 : 25, far > 7 ? Math.min(far * 2 + 7, 38) : 0), k = view.ready ? 1 - Math.exp(-2.6 * dt) : 1, tx = B ? C.x * .25 : C.x, tz = B ? C.z * .12 + 1 : C.z + .5, ty = B ? 1 : 2; if (Math.abs(view.span - s) + Math.abs(view.x - tx) + Math.abs(view.z - tz) > .01) dirty = true; view.span = mix(view.span, s, k); view.x = mix(view.x, tx, k); view.z = mix(view.z, tz, k); view.y = mix(view.y, ty, k); view.ready = true; } look();
  pieces(dt); for (const c of pals.values()) { if (c.q) { const q = toScreen(c.q[0], c.q[1], c.q[2]), k = c.on ? 1 - Math.exp(-18 * dt) : 1; c.show(mix(c.x ?? q.x, q.x, k), mix(c.y ?? q.y, q.y, k), !!c.q[3], 0, .9, false, false, q.x > W / 2); } else c.hide(); c.step(dt); } for (const c of [...claws, mouse]) c.step(dt);
  for (const v of bursts) if (v.visible) { v.userData.t += dt; const u = bound(v.userData.t / .24, 0, 1); v.scale.setScalar(4 + v.userData.reach * (1 - (1 - u) ** 2)); v.material.opacity = (1 - u) ** 2; if (u >= 1) v.visible = false; dirty = true; }
  let h = hint(); if (T > noteTo && offerFriend()) { const pal = [...pals.values()][0], q = P.find(p => p.st === 'held' && p.by && p.by !== myId && p.kind === 'part'); if (hold?.p?.blind) h = 'Your friend sees the place. Wait for their claw.'; else if (q) h = `Show the green place to the ${pals.get(q.by)?.name || pal.name} claw.`; } if (h !== shown) { shown = h; $('hint').textContent = h || shownLast; $('hint').classList.toggle('off', !h); if (h) shownLast = h; }
  if (track.on) pip(); send();
}
let shownLast = '';
function draw() { R.shadowMap.needsUpdate = shadowDirty; shadowDirty = false; dirty = false; R.clear(); R.render(S, cam); R.clearDepth(); R.render(O, glass); }

// ---------------------------------------------------------------- start
addEventListener('resize', size); size(); look();
const [B0, X] = await Promise.all([getCar(CARS[qs.get('id')] ? qs.get('id') : 'runner'), kitParts('upback')]).catch(e => { $('hint').textContent = 'The bricks did not load. Load the page again.'; throw e; });
{ const L = Object.fromEntries(X.info.links.map((n, i) => [n, X.linkParts[i]])), st = weld(L.stand); stand = st.G; stand.children.forEach(m => m.geometry.translate(0, st.size.y / 2, 0)); const sg = new THREE.Group(); sg.add(stand); stand = sg; room.add(stand);
  for (const [id, what] of [['jet1', 'jet'], ['jet2', 'jet'], ['wing', 'wing'], ['plow', 'plow'], ['lamp', 'lamp']]) { const wd = weld(L[what]); P.push(piece(id, 'extra', wd, {what, off: wd.c.x})); } for (const id of ['jump1', 'jump2']) P.push(piece(id, 'toy', weld(L.jump), {what: 'jump'})); }
setCar(B0); nextCar(); const jn = qs.get('join'); if (/^\d{6}$/.test(jn || '')) join(jn); else if (qs.has('hand')) track.start(); el.classList.add('live');
window.GAME = {step(dt, d = true) { step(dt); if (d) draw(); }, get P() { return P; }, C, track, targets, spots, toScreen, get hold() { return hold; }, take, move, drop, built, hint, demo, get net() { return net; }, get host() { return host; }, link, user, R, get T() { return T; }, get peers() { return peers; }, goalOf, carM, claws, mouse, pals, view, eye, get dpr() { return dpr; }, seen, id: myId, get drove() { return drove; }, freeSlots};
let last = performance.now(), slow = .016, frames = 0; window.FPS = () => frames;
if (!MANUAL) (function loop(now) {
  requestAnimationFrame(loop); let d = (now - last) / 1000; last = now; if (document.hidden || !(d > 0)) return; slow = slow * .95 + Math.min(d, .2) * .05; if (slow > .034 && T > 3 && slowK > .5) { slowK *= .85; slow = .02; tune(); R.setSize(W, H, false); }   // before drawing, so the picture never goes blank
  for (d = Math.min(d, .25); d > 0; d -= 1 / 30) step(Math.min(d, 1 / 30)); if (dirty) { draw(); frames++; }
})(last);
