// room.js: the Hand Butter room for cerebro.js. The grid, the still window with a moving eye, the claw and its clicks.
// From Watson Hartsoe's Hand Butter and Head Butter (tractor-dce-gyo), the same as in butter.js (Up Back).
// One unit = one stud. The floor is y = 0. V holds the numbers that change.
import {THREE, loadKit} from './kit.js';
import {OneEuro, bound} from './track.js';
export {THREE, bound};
export const $ = id => document.getElementById(id), qs = new URLSearchParams(location.search), V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), PI = Math.PI, mix = (a, b, k) => a + (b - a) * k, wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), sin = Math.sin, cos = Math.cos, ease = t => t < .5 ? 4 * t * t * t : 1 - (2 - 2 * t) ** 3 / 2;
export const MANUAL = qs.has('manual'), HALF = 20, WALL = 20, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, INK = {idle: 0xffc81f, grab: 0xa8e03c, lost: 0x7f9094, dot: 0xf4f7f5, line: 0xc4f46a, no: 0xff6a5a};
export const COL = [['yellow', 0xffc81f], ['blue', 0x3d8bff], ['red', 0xff4a4a], ['white', 0xf2f5f4]];
export const V = {W: 1, H: 1, w: 1, dpr: 0, slowK: 1, dirty: true, shadow: true, busy: false};

export const solid = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .56}), clear = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .12, transparent: true, opacity: .26, depthWrite: false}), ghostMat = new THREE.MeshBasicMaterial({color: INK.line, transparent: true, opacity: .3, depthWrite: false});
export function weld(objs) {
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
export async function kitParts(id) { const K = await loadKit(id, {motion: false}), W = new THREE.Group(); W.scale.setScalar(125); W.add(K.root); K.linkParts.flat().forEach(o => { o.visible = true; }); W.updateMatrixWorld(true); return K; }

// ---------------------------------------------------------------- the room (Hand Butter's 40 x 40 studs, its colours and its grid)
export const R = new THREE.WebGLRenderer({antialias: true, alpha: true, powerPreference: 'high-performance', preserveDrawingBuffer: MANUAL}); R.setClearColor(0, 0); R.autoClear = false; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.shadowMap.autoUpdate = false; $('stage').append(R.domElement);
export const S = new THREE.Scene(), O = new THREE.Scene(), cam = new THREE.PerspectiveCamera(), glass = new THREE.OrthographicCamera(0, 1, 0, 1, .1, 4000), room = new THREE.Group(); glass.position.z = 1800; S.add(room); 
for (const [w, top] of [[room, 0], [O, 1]]) { w.add(new THREE.HemisphereLight(0xe5f2ff, 0xb9c4bd, top ? 2 : 1.7)); const s = new THREE.DirectionalLight(0xfff4dc, 2.2); s.position.set(-16, 37, 23); w.add(s, s.target); const r = new THREE.DirectionalLight(0xe0faff, .9); r.position.set(2, 5, -6); w.add(r, r.target); if (!top) { s.castShadow = true; s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, {near: 5, far: 95, top: 29, bottom: -29, left: -29, right: 29}); s.shadow.bias = -.0006; s.shadow.normalBias = .02; } }
export const faces = new THREE.Group(); room.add(faces);
// small squares: one big triangle that starts behind the eye loses its depth in some browsers and covers the bricks
{ const face = (w, h, kind, x, y, z, rx, ry) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h, 10, 10), new THREE.ShaderMaterial({side: THREE.DoubleSide, uniforms: {span: {value: new THREE.Vector2(w, h)}, plane: {value: kind}}, vertexShader: 'varying vec2 v; void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 v; uniform vec2 span; uniform int plane;
  float grid(vec2 p,float w){vec2 r=abs(fract(p+.5)-.5)/max(vec2(.0001),fwidth(p));return 1.-smoothstep(.0,w,min(r.x,r.y));}
  void main(){vec2 u=v*span;float thin=grid(u,.92)*(1.-smoothstep(.25,.6,max(fwidth(u.x),fwidth(u.y)))),heavy=grid(u/5.,.94),edge=clamp(1.-2.2*length((v-.5)*vec2(.63,.75)),0.,1.);vec3 c;
   if(plane==0){c=mix(vec3(.545,.638,.649),vec3(.755,.82,.81),edge*.77+v.y*.15);c-=vec3(.074,.063,.063)*thin+vec3(.085,.08,.075)*heavy;c-=.073*smoothstep(.90,1.,v.y);c-=.067*smoothstep(.40,.50,abs(v.x-.5));}
   else{float rear=plane==2?1.:0.;c=mix(vec3(.065,.12,.14),vec3(.113,.19,.206),.28+edge*.55-v.y*.16);c+=vec3(.16,.213,.225)*(thin*.64+heavy*.38)*(1.-.64*rear);c+=vec3(.055,.08,.072)*pow(1.-v.y,3.);}
   gl_FragColor=vec4(c,1.);}`})); m.position.set(x, y, z); m.rotation.set(rx, ry, 0); faces.add(m); };
  face(40, 40, 0, 0, -.012, 0, -PI / 2, 0); face(40, WALL, 1, -HALF, WALL / 2, 0, 0, PI / 2); face(40, WALL, 1, HALF, WALL / 2, 0, 0, -PI / 2); face(40, WALL, 2, 0, WALL / 2, -HALF, 0, 0);
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(39.98, 39.98, 10, 10), new THREE.ShadowMaterial({color: 0x0c252b, opacity: .34, transparent: true, depthWrite: false})); sh.rotation.x = -PI / 2; sh.position.y = .004; sh.receiveShadow = true; room.add(sh);
  const L = []; for (const a of [-HALF, HALF]) { L.push(a, 0, -HALF, a, WALL, -HALF, a, 0, HALF, a, 0, -HALF); } L.push(-HALF, 0, -HALF, HALF, 0, -HALF, -HALF, 0, HALF, HALF, 0, HALF); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(L, 3)); room.add(new THREE.LineSegments(g, new THREE.LineBasicMaterial({color: 0x8faeb8, transparent: true, opacity: .6}))); }

// ---------------------------------------------------------------- the view: a window that stays still while the eye moves (Head Butter)
// ---------------------------------------------------------------- the view: a window that stays still while the eye moves (Head Butter)
export const eye = {x: 0, y: 0, z: 2.4}, goal = {x: 0, y: 0, z: 2.4}, view = {span: 24, x: 0, z: 0, y: 2, ready: false, tilt: 0, yaw: 0, zoom: 1, px: 0, py: 0, lift: 0}, fil = {x: new OneEuro(), y: new OneEuro(), z: new OneEuro(1.02, .27)};
const _i = new THREE.Matrix4(), caster = new THREE.Raycaster(), _v2 = new THREE.Vector2(), _v = V3(), X1 = V3(1, 0, 0), Y1 = V3(0, 1, 0); export const ray = new THREE.Ray();
export function look() {
  const {w} = V, d = .1 / eye.z; cam.position.set(eye.x, eye.y, eye.z); cam.quaternion.identity(); cam.updateMatrixWorld(true); const {zoom: q, px, py} = view; cam.projectionMatrix.makePerspective((px - w / q - eye.x) * d, (px + w / q - eye.x) * d, (py + 1 / q - eye.y) * d, (py - 1 / q - eye.y) * d, .1, 60); cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  const s = Math.min(2 * w * .92, 2.35) * 1.3 / view.span, th = (view.tilt || (w < .94 ? .5 : .44)) + view.lift, dz = -.6; room.scale.setScalar(s); room.rotation.set(th, view.yaw, 0); _v.set(view.x, view.y, view.z).multiplyScalar(s).applyAxisAngle(Y1, view.yaw).applyAxisAngle(X1, th); room.position.set(-_v.x, -.02 - _v.y, dz - _v.z); room.updateMatrixWorld(true);
}
// zoom: a smaller part of the same window. The place under your finger stays there
export function zoomAt(k, x, y) { const z = bound(view.zoom * k, 1, 6), a = 1 / view.zoom - 1 / z, m = 1 - 1 / z; view.px = bound(view.px + (2 * x / V.W - 1) * V.w * a, -V.w * m, V.w * m); view.py = bound(view.py + (1 - 2 * y / V.H) * a, -m, m); view.zoom = z; V.dirty = true; }
export function size() { V.W = innerWidth; V.H = innerHeight; V.w = V.W / V.H; tune(); R.setSize(V.W, V.H, false); glass.right = V.W; glass.bottom = -V.H; glass.updateProjectionMatrix(); V.dirty = V.shadow = true; }
export function tune() { const k = MANUAL ? 1 : Math.min(devicePixelRatio || 1, 1.75, Math.sqrt((V.busy ? 1250000 : 2000000) / (V.W * V.H))) * V.slowK; if (k !== V.dpr) { V.dpr = k; R.setPixelRatio(k); V.dirty = V.shadow = true; } }
export const toScreen = (x, y, z) => { _v.set(x, y, z).applyMatrix4(room.matrixWorld).project(cam); return {x: (_v.x + 1) * V.W / 2, y: (1 - _v.y) * V.H / 2}; };
export function aimRay(x, y) { caster.setFromCamera(_v2.set(2 * x / V.W - 1, 1 - 2 * y / V.H), cam); return ray.copy(caster.ray).applyMatrix4(_i.copy(room.matrixWorld).invert()); }
export function floorAt(x, y, level = 0) { aimRay(x, y); const t = (level - ray.origin.y) / ray.direction.y; if (!(t > 0)) return V3(bound((x / V.W - .5) * 60, -18, 18), level, -18); const q = ray.at(t, V3()); q.x = bound(q.x, -19, 19); q.z = bound(q.z, -19, 19); return q; }

// ---------------------------------------------------------------- the claw (Head Butter's grip: a socket with two jaws and a leading point)
const jawG = new THREE.TorusGeometry(13, 3.85, 10, 21, PI * .82), tipG = new THREE.SphereGeometry(3.86, 12, 8), ringG = new THREE.RingGeometry(.88, 1, 40);
const halo = (c, a) => { const r = new THREE.Mesh(ringG, new THREE.MeshBasicMaterial({color: c, transparent: true, opacity: a, depthWrite: false, depthTest: false})); r.renderOrder = 10; r.visible = false; O.add(r); return r; };
export const bursts = Array.from({length: 5}, () => halo(INK.line, .9)); let bi = 0;
export function pulse(x, y, c = INK.line, reach = 38) { if (calm) return; const v = bursts[bi++ % bursts.length]; v.position.set(x, -y, 232); v.userData = {t: 0, reach}; v.material.color.setHex(c); v.visible = V.dirty = true; }
export class Claw {
  constructor(color = INK.idle) {
    this.color = color; this.mat = new THREE.MeshStandardMaterial({color, roughness: .35}); const g = this.g = new THREE.Group(), wr = this.wr = new THREE.Group(), M = (geo, y) => { const m = new THREE.Mesh(geo, this.mat); m.position.y = y; wr.add(m); return m; }; M(new THREE.CylinderGeometry(5.7, 4.9, 13, 20), -18); M(new THREE.CylinderGeometry(6.4, 6.4, 3.6, 20), -15); M(new THREE.SphereGeometry(6.3, 14, 8), -12).scale.set(1.19, .67, .65);
    this.f = [-1, 1].map(s => { const m = new THREE.Group(), a = new THREE.Mesh(jawG, this.mat), t = new THREE.Mesh(tipG, this.mat), th = PI * .82; a.position.y = 13; a.rotation.z = -PI / 2; t.position.set(13 * sin(th), 13 - 13 * cos(th), 0); m.position.y = -13; m.scale.x = s; m.add(a, t); wr.add(m); return m; });
    this.dotM = new THREE.MeshBasicMaterial({color: INK.dot}); this.dot = new THREE.Mesh(new THREE.SphereGeometry(2.9, 10, 8), this.dotM); this.ring = halo(0xc2fa68, .9); g.add(wr); g.visible = this.dot.visible = false; O.add(g, this.dot); this.open = this.aim = .8; this.kick = 0; this.s = 1.6;
  }
  show(x, y, closed, twist = 0, open = 1, focus = false, wait = false, right = false) { if (x != null) { this.x = x; this.y = y; } if (closed && !this.closed) this.kick = 1; Object.assign(this, {closed, focus, wait, on: true}); this.aim = closed ? .03 : bound(open, 0, 1); this.rot = (right ? -.4 : .4) + bound(twist, -.9, .9); V.dirty = true; }
  hide() { if (this.on) { this.on = false; V.dirty = true; } }
  step(dt) {
    this.g.visible = this.dot.visible = !!this.on; this.ring.visible = !!this.on && this.focus && !this.closed; if (!this.on) return; const s = (Math.min(V.W, V.H) < 600 ? 1.35 : 1.75) * (1 - this.kick * .16); if (this.kick || Math.abs(this.aim - this.open) > .002) { this.kick = this.kick < .01 ? 0 : this.kick * Math.exp(-dt * 22); this.open += (this.aim - this.open) * (1 - Math.exp(-dt * 48)); V.dirty = true; }
    this.mat.color.setHex(this.wait ? INK.lost : this.closed ? this.color === INK.idle ? INK.grab : this.color : this.color); this.dotM.color.setHex(this.focus || this.closed ? INK.line : INK.dot); this.g.position.set(this.x, -this.y, 199); this.g.rotation.z = this.rot; this.g.scale.setScalar(s); this.dot.position.set(this.x, -this.y, 221); this.ring.position.set(this.x, -this.y, 199); this.ring.scale.setScalar((6 + this.open * 6) * 1.5); this.wr.position.y = -(this.closed ? 9 : 11.5); this.wr.rotation.x = -.23; this.f.forEach((j, n) => { j.rotation.z = (n ? 1 : -1) * (.215 - this.open * .39); });
  }
}
export const claws = [new Claw(), new Claw()], mouse = new Claw(), pals = new Map();

// ---------------------------------------------------------------- sound: small clicks, and a crash
let AC = null, lastTick = 0; export const wake = () => { try { AC ||= new (window.AudioContext || window.webkitAudioContext)(); if (AC.state !== 'running') AC.resume(); } catch {} }, buzz = n => { try { if (navigator.userActivation?.hasBeenActive) navigator.vibrate?.(n); } catch {} };
const tick = (dl, f, end, gain, len, type = 'triangle') => { const o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime + dl; o.type = type; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(end, t + len * .72); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(gain, t + .001); g.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(g); g.connect(AC.destination); o.start(t); o.stop(t + len + .01); };
export function click(r = 1, mode = 'seat') { const n = performance.now(); if (AC?.state !== 'running') return; if (mode !== 'seat' && mode !== 'grab') { if (n - lastTick < 90) return; lastTick = n; return tick(0, 1450 * r, 620 * r, mode === 'hover' ? .025 : .055, .025); } const c = mode === 'grab'; tick(0, (c ? 2750 : 1840) * r, 660 * r, .12, .021); tick(c ? .009 : .015, (c ? 1040 : 670) * r, (c ? 380 : 190) * r, .15, .052); tick(.014, 428 * r, 176 * r, .045, .06); }
export function noise() { if (AC?.state !== 'running') return; for (let i = 0; i < 16; i++) tick(i * .035 + Math.random() * .03, 900 + Math.random() * 1500, 200 + Math.random() * 300, .09, .04); tick(0, 150, 45, .3, .25, 'sine'); }

