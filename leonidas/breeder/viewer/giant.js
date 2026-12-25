// giant.js: the builds of gifts.html that come from one box. bonsai.py keeps the designs, giant_bake.py makes these files.
// One mesh for each stage of the build. The soft shadow between the parts is already in the colour.
// Here too: the evening sky they stand under, and how they live when they are finished.
import {THREE, V3, PI, R, S, faces, room, view, bound, mix, $} from './room.js';

const sky = new THREE.Scene();
{ const m = new THREE.Mesh(new THREE.SphereGeometry(20, 32, 24), new THREE.ShaderMaterial({side: THREE.BackSide, vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 d;
  void main(){vec3 n=normalize(d);float h=n.y;vec3 c=mix(vec3(.10,.055,.035),vec3(.95,.50,.20),smoothstep(-.35,.02,h));c=mix(c,vec3(.80,.62,.52),smoothstep(.02,.5,h));c=mix(c,vec3(.42,.42,.55),smoothstep(.45,1.,h));
  c+=vec3(9.,5.,2.2)*pow(max(dot(n,normalize(vec3(.86,.26,-.35))),0.),40.);c+=vec3(3.2,3.,2.8)*smoothstep(.80,.92,dot(n,normalize(vec3(-.6,.62,.55))));gl_FragColor=vec4(c,1.);}`})); sky.add(m); }
const gen = new THREE.PMREMGenerator(R), env = gen.fromScene(sky, .02).texture;
const gloss = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .3, envMap: env, envMapIntensity: .75});
export async function loadGiant(id) {
  const at = f => new URL(`data/${id}.${f}`, import.meta.url), [info, buf] = await Promise.all([fetch(at('json')).then(r => r.json()), fetch(at('bin')).then(async r => { if (!r.ok) throw Error(r.status); const b = new Uint8Array(await r.arrayBuffer()); return b[0] === 31 && b[1] === 139 ? new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : b.buffer; })]);
  let o = 0; const out = new Map(), box = new THREE.Box3(), Q = 20;   // for each corner: place 3 x 16 bit, 2 empty, normal 3 x 8 bit, 1 empty, colour 3 x 16 bit, 2 empty
  for (const s of info.steps) {
    const i16 = new Int16Array(buf, o, s.v * Q / 2), i8 = new Int8Array(buf, o, s.v * Q), p = new Float32Array(s.v * 3); for (let i = 0; i < s.v; i++) for (let k = 0; k < 3; k++) p[i * 3 + k] = i16[i * Q / 2 + k] / 32767 * s.h[k];
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(i8, Q), 3, 8, true)); g.setAttribute('color', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new Uint16Array(buf, o, s.v * Q / 2), Q / 2), 3, 6, true)); o += s.v * Q; g.setIndex(new THREE.BufferAttribute(new Uint32Array(buf, o, s.i), 1)); o += s.i * 4;
    const m = new THREE.Mesh(g, gloss), G = new THREE.Group(), c = V3(...s.c), h = V3(...s.h); m.castShadow = m.receiveShadow = true; G.add(m); out.set(s.key, {wd: {G, c, size: h.clone().multiplyScalar(2)}, step: s}); box.union(new THREE.Box3(c.clone().sub(h), c.clone().add(h)));
  }
  return {info, box, steps: out};
}

// ---------------------------------------------------------------- the evening
const lights = room.children.filter(l => l.isLight), was = lights.map(l => [l.intensity, l.color.getHex()]), lines = room.children.filter(o => o.isLineSegments), sun = lights[1], pos = sun.position.clone();
const ground = new THREE.Mesh(new THREE.PlaneGeometry(90, 90), new THREE.ShaderMaterial({uniforms: {c: {value: new THREE.Vector3()}}, transparent: true, depthWrite: false, vertexShader: 'varying vec2 v;void main(){v=uv-.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 c;varying vec2 v;void main(){vec2 q=abs(v*90.)-vec2(19.,12.);float d=length(max(q,0.));gl_FragColor=vec4(c,.72*exp(-d*.16));}'})); ground.rotation.x = -PI / 2; ground.position.y = -.05; ground.visible = false; room.add(ground);
export function evening(on) {
  document.body.classList.toggle('evening', on === true); document.body.classList.toggle('morning', on === 'morning'); const day = on === 'morning'; on = !!on; ground.material.uniforms.c.value.set(...(day ? [.03, .10, .07] : [.05, .022, .012])); faces.visible = !on; for (const l of lines) l.visible = !on; ground.visible = on;
  const set = day ? [[1.5, 0xe8f2ea], [2.9, 0xfff0d2], [1.1, 0xbfe0ff]] : on ? [[1.05, 0xf3e6e0], [2.9, 0xffdcb8], [1.7, 0xffa860]] : was; lights.forEach((l, i) => { l.intensity = set[i][0]; l.color.setHex(set[i][1]); }); if (on) sun.position.set(-20, 34, 30); else sun.position.copy(pos);
  lights[2].position.set(...(on ? [22, 12, -14] : [2, 5, -6])); const c = sun.shadow.camera, r = on ? 34 : 29; Object.assign(c, {top: r, bottom: -r, left: -r, right: r}); c.updateProjectionMatrix(); view.tilt = on ? .17 : 0; view.yaw = 0; view.turn = 0; R.toneMapping = THREE.NoToneMapping;
}
export const tone = on => { R.toneMapping = on ? THREE.ACESFilmicToneMapping : THREE.NoToneMapping; R.toneMappingExposure = 1.05; };
// the camera goes slowly from side to side. A drag on the sky turns it
export function orbit(dt, T, own, still) { const w = own ?? Math.sin(T * .16 - .55) * .5; const v = mix(view.yaw || 0, w, 1 - Math.exp(-(own != null ? 10 : 1.1) * dt)); if (still || Math.abs(v - (view.yaw || 0)) < .0002) return false; view.yaw = v; const st = $('stage'); st.style.setProperty('--x', `${(50 + v * 38).toFixed(2)}%`); return true; }

// ---------------------------------------------------------------- alive
const A = new THREE.Matrix4(), B = new THREE.Matrix4(), X = V3(1, 0, 0), Y = V3(0, 1, 0), Z = V3(0, 0, 1);
const about = (M, p, axis, a) => M.premultiply(A.makeTranslation(-p.x, -p.y, -p.z)).premultiply(B.makeRotationAxis(axis, a)).premultiply(A.makeTranslation(p.x, p.y, p.z)), grow = (M, p, k) => M.premultiply(A.makeTranslation(-p.x, -p.y, -p.z)).premultiply(B.makeScale(k, k, k)).premultiply(A.makeTranslation(p.x, p.y, p.z));
const soft = u => u * u * (3 - 2 * u);
// t: seconds since the touch, 0 or END when still. w: the wind, seconds that go on. gaze: the look to your claw
// A finished build turns to your claw. Touch it: it opens, and you see each sub-assembly. Then it closes again, the first stage first
export const spread = {up: 0, out: 0};   // how far it is open now: the camera goes back
export function alive(all, t, w, gaze, base, put, END) {
  const go = t > 0 && t < END, on = [base, ...all], by = [...on].sort((a, b) => a.s.home.y + a.size.y / 2 - b.s.home.y - b.size.y / 2), n = by.length, gap = Math.min(1.5, 13 / n); let up = 0;
  for (const p of on) {
    const M = new THREE.Matrix4(), i = by.indexOf(p), u = i / n, e = go ? soft(bound(t * 2.4 - u * .5, 0, 1)) * (1 - soft(bound((t - 2 - u * .7) * 2, 0, 1))) : 0, h = p.s.home, r = Math.hypot(h.x, h.z);
    up = Math.max(up, i * gap * e); if (e) M.makeTranslation(h.x * .35 * e + (r < .5 ? 0 : h.x / r * e), i * gap * e, h.z * .35 * e + (r < .5 ? 0 : h.z / r * e));
    about(M, V3(0, 0, 0), Y, gaze * .35 + (go ? e * .25 : 0)); put(p, M);
  }
  spread.up = up; spread.out = up ? .35 * up / (n * gap) : 0;
}
