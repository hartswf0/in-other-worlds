// world.js: the world as a LEGO brick sees it, for builders.html. One unit = one stud (8 mm).
// A sky that goes from dawn to night as the machine rises, a table top, somebody's giant hand, a cat,
// and the eyes of every brick already in the wall. Everything here is drawn from simple shapes in code.
import {THREE} from './kit.js';
const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const std = (color, rough = .7, extra = {}) => new THREE.MeshStandardMaterial({color, roughness: rough, ...extra});
const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); return o; };
const capsule = (r, len) => new THREE.CapsuleGeometry(r, len, 8, 20);

// ---------------------------------------------------------------- sky: dawn, noon, sunset, night
const SKY = [   // [at, top, horizon, light colour, light power, ambient]
  [0, 0x5b6bc4, 0xffb59a, 0xffc9a0, 2.2, 1.5], [.28, 0x2f8cf0, 0xbfe6ff, 0xfff4e0, 3.0, 1.9], [.6, 0x3a7be0, 0xffe2b0, 0xffe6b8, 2.9, 1.8],
  [.84, 0x4a2f8f, 0xff7a45, 0xff9a5a, 2.6, 1.35], [1, 0x101648, 0x5157b8, 0xd6dcff, 2.3, 1.6]
].map(r => [r[0], new THREE.Color(r[1]), new THREE.Color(r[2]), new THREE.Color(r[3]), r[4], r[5]]);
export function makeSky(S, shadows) {
  const U = {top: {value: new THREE.Color()}, hor: {value: new THREE.Color()}, night: {value: 0}, sun: {value: V3(.5, .4, -.7).normalize()}, glow: {value: new THREE.Color()}, t: {value: 0}};
  const dome = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 20), new THREE.ShaderMaterial({uniforms: U, side: THREE.BackSide, depthWrite: false, fog: false,
    vertexShader: 'varying vec3 d; void main(){ d=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `varying vec3 d; uniform vec3 top,hor,glow,sun; uniform float night,t;
      float h(vec3 p){ return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453); }
      void main(){ vec3 n=normalize(d); float y=max(0.,n.y); vec3 c=mix(hor,top,pow(y,.55)); float s=max(0.,dot(n,sun));
        c+=glow*(pow(s,6.)*.28+pow(s,90.)*.5+step(.9965,s)*.7);
        float band=sin(n.x*7.+n.y*22.+sin(n.z*5.+t*.03)*2.)*sin(n.z*9.-n.y*31.); c=mix(c,mix(hor,vec3(1.),.55),smoothstep(.55,1.,band)*(1.-night)*.35*smoothstep(.02,.2,n.y)*(1.-smoothstep(.45,.8,n.y)));
        vec3 g=floor(n*90.); float st=step(.9935,h(g)); vec3 f=fract(n*90.)-.5; c+=st*night*smoothstep(.32,.0,length(f))*(.6+.4*sin(t*3.+h(g.yzx)*40.));
        gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
      }`}));
  dome.renderOrder = -10; dome.frustumCulled = false; S.add(dome);
  const amb = new THREE.HemisphereLight(0xffffff, 0xb98d63, 1.6), sun = new THREE.DirectionalLight(0xffffff, 2.6), rim = new THREE.DirectionalLight(0xcfdcff, .9);
  rim.position.set(-30, 25, 40); const low = new THREE.DirectionalLight(0xffe9d0, 1.7); low.position.set(8, -40, 22); S.add(amb, sun, sun.target, rim, low);   // light bounced up off the table: you see bricks from below a lot
  if (shadows) { sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.near = 1; c.far = 160; sun.shadow.bias = -.0006; sun.shadow.normalBias = .05; }
  S.fog = new THREE.Fog(0xffffff, 60, 230);
  const a = new THREE.Color(), b = new THREE.Color();
  return {dome, set(p, now, eye) {
    let i = 0; while (i < SKY.length - 2 && p > SKY[i + 1][0]) i++;
    const A = SKY[i], B = SKY[i + 1], u = Math.min(1, Math.max(0, (p - A[0]) / (B[0] - A[0])));
    U.top.value.copy(A[1]).lerp(B[1], u); U.hor.value.copy(A[2]).lerp(B[2], u); U.glow.value.copy(A[3]).lerp(B[3], u); U.night.value = Math.max(0, (p - .86) / .14); U.t.value = now;
    const az = -.9 + p * 1.9, el = .25 + Math.sin(Math.min(1, p) * Math.PI) * .75; U.sun.value.set(Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el));
    sun.color.copy(a.copy(A[3]).lerp(b.copy(B[3]), u)); sun.intensity = A[4] + (B[4] - A[4]) * u; amb.intensity = A[5] + (B[5] - A[5]) * u; amb.color.copy(U.hor.value).lerp(b.set(0xffffff), .6);
    sun.position.set(-18 + p * 30, 48, 26); S.fog.color.copy(U.hor.value); dome.position.copy(eye);
  }};
}

// ---------------------------------------------------------------- the table, and what lies about on it
function woodTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d'); let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let p = 0; p < 4; p++) { const y0 = p * 256; x.fillStyle = ['#d59a62', '#cd9058', '#dba36c', '#c98a52'][p]; x.fillRect(0, y0, 1024, 256);
    for (let k = 0; k < 46; k++) { x.strokeStyle = `rgba(${r() < .5 ? '120,66,24' : '244,200,146'},${.05 + r() * .13})`; x.lineWidth = 1 + r() * 4; const y = y0 + r() * 256, a = 4 + r() * 12, f = 1 + Math.floor(r() * 2), ph = r() * 6; x.beginPath(); for (let i = 0; i <= 1024; i += 16) x.lineTo(i, y + Math.sin(i / 1024 * 6.2832 * f + ph) * a); x.stroke(); }
    x.fillStyle = 'rgba(70,34,10,.55)'; x.fillRect(0, y0, 1024, 4); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(7, 7); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
export function makeTable(S, y, radius) {
  const G = new THREE.Group(); S.add(G);
  const top = mesh(new THREE.CircleGeometry(210, 72), new THREE.MeshStandardMaterial({map: woodTexture(), roughness: .62})); top.rotation.x = -Math.PI / 2; top.position.y = y; top.receiveShadow = true; G.add(top);
  // a mug, a pencil, books: real sizes, seen from down here
  const mug = new THREE.Group(), red = std(0xe8463a, .3); mug.add(mesh(new THREE.CylinderGeometry(5.4, 5, 12, 40, 1, true), std(0xe8463a, .3, {side: THREE.DoubleSide}), 0, 6, 0), mesh(new THREE.TorusGeometry(5.4, .35, 10, 48), red, 0, 12, 0), mesh(new THREE.TorusGeometry(3.2, .8, 12, 30), red, 6.4, 6.4, 0), mesh(new THREE.CircleGeometry(5.2, 36), std(0x3b2014, .2), 0, 10.4, 0));
  mug.children[1].rotation.x = mug.children[3].rotation.x = -Math.PI / 2; mug.position.set(-radius - 22, y, -radius - 16); G.add(mug);
  const pen = new THREE.Group(); pen.add(mesh(new THREE.CylinderGeometry(.95, .95, 24, 6), std(0xffc21a, .4)), mesh(new THREE.ConeGeometry(.95, 3, 6), std(0xf0cfa0), 0, 13.5, 0), mesh(new THREE.ConeGeometry(.3, .95, 6), std(0x222222), 0, 14.6, 0), mesh(new THREE.CylinderGeometry(.97, .97, 1.8, 14), std(0xff8fa8), 0, -12.8, 0));
  pen.rotation.set(0, .5, Math.PI / 2); pen.position.set(radius + 20, y + .9, -radius - 6); G.add(pen);
  [[0x2f6fd6, 34, 4, 24], [0x2aa36a, 30, 5, 22], [0xf4f1e6, 26, 3.4, 20]].reduce((h, [c, w, t, d], i) => { const b = mesh(new THREE.BoxGeometry(w, t, d), std(c, .6), radius + 34, y + h + t / 2, -radius - 44); b.rotation.y = .3 + i * .22; G.add(b); return h + t; }, 0);
  G.traverse(o => { if (o.isMesh && o !== top) { o.castShadow = false; } });
  return G;
}

// ---------------------------------------------------------------- the hand. Fingertip at the origin, pointing along +Z.
export function makeHand() {
  const G = new THREE.Group(), skin = std(0xffcf3a, .45), dark = std(0xf2b81f, .5), cuff = std(0xff6a00, .7), white = std(0xffffff, .6);
  const add = (g, m, x, y, z, rx = 0, ry = 0, rz = 0, s = null) => { const o = mesh(g, m, x, y, z); o.rotation.set(rx, ry, rz); if (s) o.scale.set(...s); G.add(o); return o; };
  const H = Math.PI / 2;
  add(capsule(1.0, 6.4), skin, 0, 0, -4.2, H);                                   // the pointing finger
  add(new THREE.TorusGeometry(.98, .07, 6, 24), dark, 0, 0, -4.2); add(new THREE.SphereGeometry(.72, 16, 12), white, 0, .62, -.85, 0, 0, 0, [.8, .5, 1]);   // knuckle line and nail
  add(new THREE.SphereGeometry(3.3, 28, 20), skin, -1.7, -.6, -10.2, 0, 0, 0, [1.08, .86, 1.12]);
  for (let i = 0; i < 3; i++) { add(capsule(.98, 1.9), skin, -1.7 - i * 1.55, -1.15 - i * .15, -7.8 - i * .35, H); add(capsule(.9, 1.5), dark, -1.7 - i * 1.55, -2.75, -9 - i * .3, H); }   // curled fingers
  add(capsule(1.02, 2.7), skin, 1.75, -1.6, -8.3, H - .25, .45);                 // the thumb
  add(new THREE.CylinderGeometry(2.4, 2.55, 5, 24), skin, -1.5, -.5, -14.4, H);
  add(new THREE.CylinderGeometry(3.7, 3.5, 3, 28), cuff, -1.5, -.5, -17.6, H); add(new THREE.CylinderGeometry(3.4, 6.5, 90, 28), cuff, -1.5, -.5, -63, H);
  G.traverse(o => { if (o.isMesh) o.castShadow = true; });
  const tip = V3(0, 90, -40), dir = V3(0, -1, 0), T = {tip: tip.clone(), dir: dir.clone(), k: 6}; const look = V3();
  G.visible = false; let wob = 0;
  return {G, tip, dir, to(t, d, k = 7) { T.tip.copy(t); T.dir.copy(d).normalize(); T.k = k; }, snap(t, d) { tip.copy(t); dir.copy(d).normalize(); this.to(t, d); },
    away(eye) { T.tip.copy(eye).add(V3(26, 60, -30)); T.dir.set(-.3, -1, .2).normalize(); T.k = 2.6; },
    step(dt, now) { const e = 1 - Math.exp(-T.k * dt); tip.lerp(T.tip, e); dir.lerp(T.dir, e).normalize(); wob = Math.sin(now * 7) * .22; G.position.copy(tip).addScaledVector(dir, wob); G.lookAt(look.copy(G.position).add(dir)); G.visible = true; }};
}

// ---------------------------------------------------------------- the cat
export function makeCat(S, y, dist) {
  const G = new THREE.Group(), fur = std(0xf08a2c, .9), dark = std(0xc9651a, .9), cream = std(0xffe6c4, .9), pink = std(0xff8f9e, .6), black = std(0x151018, .4);
  const eyeM = new THREE.MeshStandardMaterial({color: 0xb8f03a, emissive: 0x7fd010, emissiveIntensity: .5, roughness: .25});
  const head = new THREE.Group(); G.add(head);
  const a = (g, m, x, yy, z, s, r) => { const o = mesh(g, m, x, yy, z); if (s) o.scale.set(...s); if (r) o.rotation.set(...r); head.add(o); return o; };
  a(new THREE.SphereGeometry(13, 36, 26), fur, 0, 0, 0, [1.12, .92, .9]);
  for (const s of [-1, 1]) { a(new THREE.ConeGeometry(4.6, 9.5, 20), fur, s * 8.6, 11.6, -1, [1, 1, .55], [0, 0, -s * .3]); a(new THREE.ConeGeometry(2.9, 6.6, 20), pink, s * 8.4, 11, .9, [1, 1, .4], [0, 0, -s * .3]); }
  for (const [x, h] of [[0, 5], [-3, 4], [3, 4]]) a(capsule(.62, h), dark, x, 9.4 - Math.abs(x) * .22, 6.6 - Math.abs(x) * .1, null, [-.75, 0, x * .05]);
  const eyes = [-1, 1].map(s => { const g = new THREE.Group(); g.position.set(s * 5.2, 1.9, 9.6); g.add(mesh(new THREE.SphereGeometry(2.9, 24, 18), eyeM)); const p = mesh(new THREE.SphereGeometry(1.15, 18, 14), black, 0, 0, 2.1); p.scale.set(.55, 1.75, 1); g.add(p, mesh(new THREE.SphereGeometry(.42, 10, 8), new THREE.MeshBasicMaterial({color: 0xffffff}), .7, 1, 2.75)); g.userData.pupil = p; head.add(g); return g; });
  const lids = [-1, 1].map(s => { const o = a(new THREE.SphereGeometry(3.15, 22, 12, 0, 6.2832, 0, Math.PI / 2), fur, s * 5.2, 1.9, 9.6); return o; });
  for (const s of [-1, 1]) a(new THREE.SphereGeometry(3, 20, 16), cream, s * 2.3, -3.7, 10.2, [1.05, .8, .8]);
  a(new THREE.SphereGeometry(1.25, 16, 12), pink, 0, -1.7, 12.6, [1.25, .8, .7]);
  const smile = a(new THREE.TorusGeometry(3.4, .34, 8, 26, Math.PI), black, 0, -4.6, 11.6, [1, 1, 1], [0, 0, Math.PI]); smile.scale.set(.01, .01, .01);
  const wl = new THREE.LineBasicMaterial({color: 0xffffff}); for (const s of [-1, 1]) for (let i = 0; i < 3; i++) head.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([V3(s * 4.5, -3.4 - i * .7, 11.6), V3(s * 17, -1.6 - i * 2.6, 9)]), wl));
  G.add(mesh(new THREE.SphereGeometry(17, 26, 20), fur, 0, -21, -9)); G.position.set(0, y, -dist); S.add(G);
  // the paw, on its own: comes in along +X with its pads down
  const paw = new THREE.Group(); paw.add(mesh(new THREE.SphereGeometry(3.4, 24, 18), cream, 0, 0, 0)); paw.children[0].scale.set(1.15, .72, 1.05);
  const arm = mesh(capsule(2.7, 60), fur, -33, .6, 0); arm.rotation.z = Math.PI / 2; paw.add(arm);
  for (let i = -1.5; i <= 1.5; i++) { paw.add(mesh(new THREE.SphereGeometry(1.15, 16, 12), cream, 2.9 - Math.abs(i) * .35, -.1, i * 1.45)); const claw = mesh(new THREE.ConeGeometry(.26, 1.7, 10), std(0xffffff, .3), 4.3 - Math.abs(i) * .35, -.5, i * 1.45); claw.rotation.z = -Math.PI / 2 - .4; paw.add(claw); }
  paw.add(mesh(new THREE.SphereGeometry(1.5, 16, 12), pink, .2, -1.7, 0)); for (let i = -1; i <= 1; i++) paw.add(mesh(new THREE.SphereGeometry(.62, 12, 10), pink, 2.7, -1, i * 1.5));
  paw.traverse(o => { if (o.isMesh) o.castShadow = true; }); paw.visible = false; S.add(paw);
  const st = {rise: -40, want: -40, lid: 1, happy: 0, x: 0}, tq = new THREE.Quaternion(), m = new THREE.Matrix4(), hp = V3();
  return {G, paw, st, step(dt, now, target, happy) {
    st.rise += (st.want - st.rise) * (1 - Math.exp(-1.7 * dt)); st.happy += ((happy ? 1 : 0) - st.happy) * (1 - Math.exp(-2.5 * dt));
    G.position.y = y + st.rise + Math.sin(now * .9) * .5; head.getWorldPosition(hp); m.lookAt(target, hp, THREE.Object3D.DEFAULT_UP); tq.setFromRotationMatrix(m); head.quaternion.slerp(tq, 1 - Math.exp(-3 * dt));
    const blink = Math.sin(now * .73) > .985 ? 1 : 0, open = st.happy > .5 ? .95 : blink ? 1 : .28; lids.forEach((l, i) => { l.rotation.x = -.95 + open * 1.45; l.rotation.z = 0; });
    const k = Math.max(.01, st.happy); smile.scale.set(k, k, k);
  }};
}

// ---------------------------------------------------------------- eyes on every placed brick. They watch you come down.
export class Eyes {
  constructor(S, max = 40) {
    this.max = max; this.list = [];
    this.w = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 18, 14), std(0xffffff, .25), max * 2); this.p = new THREE.InstancedMesh(new THREE.SphereGeometry(.56, 14, 10), std(0x10131c, .2), max * 2);
    for (const m of [this.w, this.p]) { m.frustumCulled = false; m.count = 0; S.add(m); }
    this.wh = new THREE.Color(0xffffff); for (let i = 0; i < max * 2; i++) this.w.setColorAt(i, this.wh);
    this.d = new THREE.Object3D(); this.v = V3(); this.u = V3();
  }
  add(box, tag, fwd) {   // two eyes on top of a part, side by side
    const s = box.getSize(V3()), c = box.getCenter(V3()), alongX = s.x >= s.z, short = Math.min(s.x, s.z), r = Math.min(.46, Math.max(.2, short * .3)), gap = Math.min(Math.max(s.x, s.z) * .27, r * 1.15);
    const e = {tag, r, a: V3(c.x - (alongX ? gap : 0), box.max.y + r * .25, c.z - (alongX ? 0 : gap)), b: V3(c.x + (alongX ? gap : 0), box.max.y + r * .25, c.z + (alongX ? 0 : gap)), blink: Math.random() * 6, pop: 0, off: V3()};
    this.list.push(e); while (this.list.length > this.max) this.list.shift(); return e;
  }
  cover(box, tag) { const n = this.list.length; this.list = this.list.filter(e => e.keep || e.tag !== tag || !(box.min.y < e.a.y + .8 && box.max.y > e.a.y - .1 && [e.a, e.b].some(p => p.x > box.min.x && p.x < box.max.x && p.z > box.min.z && p.z < box.max.z))); return n - this.list.length; }
  drop(tag) { this.list = this.list.filter(e => e.tag !== tag); }
  step(dt, now, target, hide) {
    let n = 0; const {d, v, u} = this;
    for (const e of this.list) {
      if (e === hide || (this.only && e.tag !== this.only)) continue; e.pop = Math.min(1, e.pop + dt * 5); const tg = e.look || target; const shut = ((now + e.blink) % 4.3) < .12, r = e.r * (e.pop < 1 ? 1.25 * Math.sin(e.pop * 1.9) : 1);
      for (const q of [e.a, e.b]) {
        v.copy(q).add(e.off); u.copy(tg).sub(v).normalize(); if (u.y < .15) { u.y = .15; u.normalize(); }
        d.position.copy(v); d.rotation.set(0, 0, 0); d.scale.set(r, shut ? r * .15 : r * .92, r); d.updateMatrix(); this.w.setMatrixAt(n, d.matrix); this.w.setColorAt(n, e.col || this.wh);
        d.position.addScaledVector(u, r * .58); d.scale.set(r, shut ? 0.001 : r, r); d.updateMatrix(); this.p.setMatrixAt(n, d.matrix); n++;
      }
    }
    this.w.count = this.p.count = n; this.w.instanceColor.needsUpdate = this.w.instanceMatrix.needsUpdate = this.p.instanceMatrix.needsUpdate = true;
  }
}

// ---------------------------------------------------------------- sparks, studs and speed
export class Sparks {
  constructor(S, n = 260) {
    this.n = n; this.P = Array.from({length: n}, () => ({l: 0, p: V3(), v: V3(), s: 1, r: 0})); this.i = 0; this.d = new THREE.Object3D(); this.c = new THREE.Color();
    this.m = new THREE.InstancedMesh(new THREE.CylinderGeometry(.3, .3, .2, 12), std(0xffffff, .4), n); this.m.frustumCulled = false; for (let k = 0; k < n; k++) this.m.setColorAt(k, this.c.set(0xffffff)); S.add(this.m);
  }
  burst(at, k, power, cols, up = 1) { for (let j = 0; j < k; j++) { const i = this.i = (this.i + 1) % this.n, q = this.P[i], a = Math.random() * 6.283, h = Math.random(); q.l = .7 + Math.random() * .7; q.p.copy(at); q.v.set(Math.cos(a) * (.4 + h), up * (.5 + Math.random()), Math.sin(a) * (.4 + h)).multiplyScalar(power); q.s = .5 + Math.random(); q.r = Math.random() * 6; this.m.setColorAt(i, this.c.set(cols[j % cols.length])); } this.m.instanceColor.needsUpdate = true; }
  step(dt) { this.P.forEach((q, i) => { const d = this.d; if (q.l > 0) { q.l -= dt; q.v.y -= 26 * dt; q.p.addScaledVector(q.v, dt); q.r += dt * 9; d.position.copy(q.p); d.rotation.set(q.r, q.r * .7, 0); d.scale.setScalar(Math.max(.001, Math.min(1, q.l * 2.5)) * q.s); } else d.scale.setScalar(0); d.updateMatrix(); this.m.setMatrixAt(i, d.matrix); }); this.m.instanceMatrix.needsUpdate = true; }
}

// ---------------------------------------------------------------- sound: a band that joins in as the machine rises
export class Band {
  constructor() { this.muted = false; try { this.muted = localStorage.getItem('bg-mute') === '1'; } catch {} this.layer = 0; this.on = true; this.step = 0; }
  wake() { try { if (!this.c) this.init(new (window.AudioContext || window.webkitAudioContext)()); this.c.resume(); } catch {} }
  init(c, live = true) {
    this.c = c; const n = c.createBuffer(1, c.sampleRate, c.sampleRate), d = n.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; this.noise = n;
    this.lp = c.createBiquadFilter(); this.lp.type = 'lowpass'; this.lp.frequency.value = 18000; this.music = c.createGain(); this.music.gain.value = .5; this.out = c.createGain(); this.out.gain.value = this.muted ? 0 : .8;
    const cp = c.createDynamicsCompressor(); this.music.connect(this.lp).connect(this.out); this.out.connect(cp).connect(c.destination);
    this.next = c.currentTime + .05; if (live) setInterval(() => this.pump(), 60);
  }
  mute(m) { this.muted = m; if (this.out) this.out.gain.setTargetAtTime(m ? 0 : .8, this.c.currentTime, .05); try { localStorage.setItem('bg-mute', m ? '1' : '0'); } catch {} }
  osc(type, f, t, dur, vol, to = this.out, f2 = null) { const o = this.c.createOscillator(), g = this.c.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur); g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(vol, t + .006); g.gain.exponentialRampToValueAtTime(.0008, t + dur); o.connect(g).connect(to); o.start(t); o.stop(t + dur + .02); }
  hiss(t, dur, vol, freq, q = 1, to = this.out, f2 = null) { const s = this.c.createBufferSource(), b = this.c.createBiquadFilter(), g = this.c.createGain(); s.buffer = this.noise; s.loop = true; b.type = 'bandpass'; b.frequency.setValueAtTime(freq, t); if (f2) b.frequency.exponentialRampToValueAtTime(f2, t + dur); b.Q.value = q; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0008, t + dur); s.connect(b).connect(g).connect(to); s.start(t, Math.random() * .5); s.stop(t + dur + .02); }
  static CH = [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]];
  hz(s, oct = 0) { return 220 * Math.pow(2, (s + 3) / 12 + oct); }   // C-based
  chord() { return Band.CH[Math.floor(this.step / 16) % 4]; }
  pump(until = this.at() + .18) {
    if (this.next < this.at() - .4) this.next = this.at() + .05;
    const sp = 60 / 116 / 4, m = this.music;
    while (this.next < until) {
      const t = this.next, s = this.step % 16, ch = this.chord(), L = this.on ? this.layer : 0;
      if (L >= 1 && s % 4 === 0) this.osc('sine', 130, t, .22, .8, m, 42);
      if (L >= 2 && (s === 0 || s === 6 || s === 10)) this.osc('triangle', this.hz(ch[0], -2), t, .3, .55, m);
      if (L >= 3 && s % 2 === 0) this.hiss(t, s % 4 === 2 ? .09 : .035, .22, 9000, .8, m);
      if (L >= 3 && s % 8 === 4) { this.hiss(t, .16, .5, 1900, .7, m); this.osc('triangle', 210, t, .1, .3, m, 120); }
      if (L >= 1 && s === 0) ch.slice(0, 3).forEach(n => this.osc('sawtooth', this.hz(n, 0) * 1.002, t, 1.9, .035, m));
      if (L >= 4) this.osc('square', this.hz(ch[[0, 2, 1, 3, 2, 1, 3, 2][s % 8]], 1), t, .11, .05, m);
      if (L >= 5 && s % 4 === 2) this.osc('sawtooth', this.hz(ch[(s >> 2) % 4], 0), t, .18, .09, m);
      this.next += sp; this.step++;
    }
  }
  has() { return this.c && this.c.state !== 'closed'; }
  slow(on) { if (this.has() && on !== this.isSlow) { this.isSlow = on; this.lp.frequency.setTargetAtTime(on ? 520 : 18000, this.at(), on ? .05 : .12); } }
  at() { return this.c.currentTime; }
  click(streak, perfect) { if (!this.has()) return; const t = this.at(), ch = this.chord(), n = ch[streak % 4] + 12 * Math.min(1, Math.floor(streak / 4) % 2); this.hiss(t, .05, 1, 3200, .8); this.osc('triangle', 95, t, .2, 1, this.out, 40); this.osc('triangle', this.hz(n, 1), t, .5, .3); this.osc('sine', this.hz(n, 2), t, .35, .12); if (perfect) ch.forEach((q, i) => this.osc('triangle', this.hz(q, 2), t + .06 + i * .045, .5, .13)); }
  tick(i) { if (this.has()) this.osc('sine', this.hz([0, 2, 4, 7, 9, 12, 14, 16, 19, 21][i % 10], 1), this.at(), .16, .22); }
  tap(k) { if (this.has()) { const t = this.at() + k; this.hiss(t, .03, .5, 2600, 1); this.osc('triangle', 160, t, .06, .35, this.out, 80); } }
  boom() { if (this.has()) { const t = this.at(); this.osc('sine', 78, t, .7, .9, this.out, 34); this.hiss(t, .4, .3, 180, .6); } }
  whoosh(d = .6, up = true) { if (this.has()) this.hiss(this.at(), d, .5, up ? 300 : 1500, .9, this.out, up ? 1800 : 260); }
  bonk() { if (this.has()) { const t = this.at(); this.osc('square', 180, t, .16, .22, this.out, 70); this.osc('square', 120, t + .1, .2, .2, this.out, 50); } }
  meow(cross) { if (this.has()) { const t = this.at(); this.osc('sawtooth', cross ? 300 : 520, t, .5, .16, this.lp, cross ? 170 : 760); this.osc('triangle', cross ? 310 : 540, t + .02, .55, .2, this.lp, cross ? 160 : 520); } }
}

// ---------------------------------------------------------------- the giant hand with real fingers in it: 21 joints, any pose
// Same frame as makeHand: what it points at (or holds) is at the origin, fingers along +Z, back of the hand up.
const PTS = a => a.flat();
export const POSE = {
  point: PTS([[-1.3, -.3, -14.4], [.6, -.9, -12.6], [1.9, -1.5, -10.6], [1.7, -2.5, -8.2], [0, -3, -6.3], [0, 0, -7.4], [0, .1, -4.6], [0, .05, -2.6], [0, 0, -.9], [-1.9, .15, -7.9], [-1.9, -.1, -4.9], [-1.9, -2.2, -5], [-1.9, -2.7, -7.1], [-3.7, 0, -8.5], [-3.7, -.3, -5.7], [-3.7, -2.3, -5.8], [-3.6, -2.7, -7.8], [-5.3, -.3, -9.3], [-5.3, -.6, -7], [-5.2, -2.3, -7], [-5.1, -2.7, -8.6]]),
  pinch: PTS([[-1.9, 1.6, -13.4], [.2, .6, -11.8], [1.7, -.4, -9.4], [1.8, -1.4, -5.2], [.75, -.9, -1.1], [-.4, 2.2, -6.6], [-.2, 2.9, -3.7], [-.1, 1.9, -1.5], [-.5, .5, -.1], [-2.4, 2.4, -7], [-2.5, 2.8, -3.8], [-2.6, 1.6, -1.8], [-2.6, .2, -.9], [-4.2, 2.1, -7.6], [-4.4, 2.5, -4.6], [-4.5, 1.4, -2.7], [-4.6, .1, -1.8], [-5.8, 1.6, -8.5], [-6.1, 1.8, -6.3], [-6.2, 1, -4.8], [-6.3, .1, -3.9]])};
const FINGER = [[0, 5, 1.5], [5, 9, 1.35], [9, 13, 1.35], [13, 17, 1.25], [0, 17, 1.4], [0, 9, 1.6], [0, 13, 1.5], [0, 1, 1.35], [1, 2, 1.25], [2, 3, 1.08], [3, 4, 1], [5, 6, 1.08], [6, 7, 1], [7, 8, .95], [9, 10, 1.1], [10, 11, 1.02], [11, 12, .96], [13, 14, 1.06], [14, 15, .98], [15, 16, .92], [17, 18, .96], [18, 19, .88], [19, 20, .82]];
export function makePuppet(S, skinColor = 0xffcf3a, cuffColor = 0xff6a00) {
  const G = new THREE.Group(), skin = std(skinColor, .45), white = std(0xffffff, .6), cuff = std(cuffColor, .7), tube = new THREE.CylinderGeometry(1, 1, 1, 18, 1, true), ball = new THREE.SphereGeometry(1, 20, 14); G.visible = false; S.add(G);
  const tubes = FINGER.map(() => { const m = mesh(tube, skin); G.add(m); return m; }), balls = Array.from({length: 21}, () => { const m = mesh(ball, skin); G.add(m); return m; }), nail = mesh(new THREE.SphereGeometry(.72, 16, 12), white); nail.scale.set(.8, .4, 1); G.add(nail);
  const rad = Array(21).fill(1.1); FINGER.forEach(([a, b, r]) => { rad[b] = r; rad[a] = Math.max(a === 0 ? 1.6 : 0, a % 4 === 1 && a > 1 ? 1.35 : r); });
  const wrist = mesh(new THREE.CylinderGeometry(2.3, 2.4, 1, 24), skin), band = mesh(new THREE.CylinderGeometry(3.4, 3.4, 3, 28), cuff), arm = mesh(new THREE.CylinderGeometry(3.2, 6.5, 90, 28), cuff); G.add(wrist, band, arm);
  const P = Array.from({length: 21}, (_, i) => V3(...POSE.point.slice(i * 3, i * 3 + 3))), Q = P.map(p => p.clone()), pos = V3(0, 90, -40), dir = V3(0, -1, -.2), T = {pos: pos.clone(), dir: dir.clone(), roll: 0, k: 14}; let roll = 0; const a = V3(), b = V3(), up = V3(0, 1, 0);
  const span = (m, p, q, r) => { a.copy(q).sub(p); const l = a.length() || .001; m.position.copy(p).addScaledVector(a, .5); m.quaternion.setFromUnitVectors(up, a.divideScalar(l)); m.scale.set(r, l, r); };
  G.traverse(o => { if (o.isMesh) o.castShadow = true; });
  return {G, pos, dir, P, own(on) { arm.visible = !on; band.scale.set(on ? .8 : 1, on ? .6 : 1, on ? .8 : 1); }, set(pts) { for (let i = 0; i < 21; i++) Q[i].set(pts[i * 3], pts[i * 3 + 1], pts[i * 3 + 2]); }, blend(u) { for (let i = 0; i < 21; i++) Q[i].set(...[0, 1, 2].map(k => POSE.point[i * 3 + k] * (1 - u) + POSE.pinch[i * 3 + k] * u)); },
    to(p, d, r = 0, k = 14) { T.pos.copy(p); T.dir.copy(d).normalize(); T.roll = r; T.k = k; }, snap() { pos.copy(T.pos); dir.copy(T.dir); },
    pack: () => Q.flatMap(p => [p.x, p.y, p.z].map(x => Math.round(x * 10))),
    step(dt) { const e = 1 - Math.exp(-T.k * dt), f = 1 - Math.exp(-18 * dt); pos.lerp(T.pos, e); dir.lerp(T.dir, e).normalize(); roll += (T.roll - roll) * e; P.forEach((p, i) => p.lerp(Q[i], f)); if (!G.visible) return;
      G.position.copy(pos); G.lookAt(a.copy(pos).add(dir)); G.rotateZ(roll); FINGER.forEach(([i, j, r], k) => span(tubes[k], P[i], P[j], r)); balls.forEach((m, i) => { m.position.copy(P[i]); m.scale.setScalar(rad[i]); });
      a.copy(P[8]).sub(P[7]).normalize(); nail.position.copy(P[8]).addScaledVector(a, .2); nail.position.y += .62; nail.quaternion.setFromUnitVectors(b.set(0, 0, 1), a);
      a.copy(P[0]).sub(P[9]).normalize(); const w0 = b.copy(P[0]).addScaledVector(a, 3.2); span(wrist, P[0], w0.clone(), 1); const q = wrist.quaternion; wrist.quaternion.copy(q); band.quaternion.copy(q); arm.quaternion.setFromUnitVectors(up, a.clone().negate()); a.copy(P[0]).sub(P[9]).normalize(); band.position.copy(P[0]).addScaledVector(a, 4.4); arm.position.copy(P[0]).addScaledVector(a, 49.5); }};
}
