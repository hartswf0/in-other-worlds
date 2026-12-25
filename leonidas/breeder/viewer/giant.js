// giant.js: the big sculptures of gifts.html. giant_chip.py, giant_garden.py and giant_bake.py make them from LDraw parts.
// One mesh for each step of the build. The soft shadow between the parts is already in the colour.
// Here too: the evening sky they stand under, and how they live when they are finished.
import {THREE, V3, PI, R, S, faces, room, view, bound, mix, $} from './room.js';

const sky = new THREE.Scene();
{ const m = new THREE.Mesh(new THREE.SphereGeometry(20, 32, 24), new THREE.ShaderMaterial({side: THREE.BackSide, vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 d;
  void main(){vec3 n=normalize(d);float h=n.y;vec3 c=mix(vec3(.10,.055,.035),vec3(.95,.50,.20),smoothstep(-.35,.02,h));c=mix(c,vec3(.80,.62,.52),smoothstep(.02,.5,h));c=mix(c,vec3(.42,.42,.55),smoothstep(.45,1.,h));
  c+=vec3(9.,5.,2.2)*pow(max(dot(n,normalize(vec3(.86,.26,-.35))),0.),40.);c+=vec3(3.2,3.,2.8)*smoothstep(.80,.92,dot(n,normalize(vec3(-.6,.62,.55))));gl_FragColor=vec4(c,1.);}`})); sky.add(m); }
const gen = new THREE.PMREMGenerator(R), env = gen.fromScene(sky, .02).texture;
const gloss = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .3, envMap: env, envMapIntensity: .75});
export async function loadGiant(id) {
  const at = f => new URL(`data/${id}.${f}`, import.meta.url), [info, buf] = await Promise.all([fetch(at('json')).then(r => r.json()), fetch(at('bin.gz')).then(async r => { if (!r.ok) throw Error(r.status); const b = new Uint8Array(await r.arrayBuffer()); return b[0] === 31 && b[1] === 139 ? new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : b.buffer; })]);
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
// the water of the garden: small round plates that fall from the fingers
const N = 26, water = new THREE.InstancedMesh(new THREE.CylinderGeometry(.3, .3, .34, 12), new THREE.MeshStandardMaterial({color: 0x9fdcf0, roughness: .12, envMap: env, envMapIntensity: 1.1, transparent: true, opacity: .85}), N), drops = Array.from({length: N}, (_, i) => ({u: i / N, x: Math.sin(i * 7.1), z: Math.sin(i * 3.7 + 1)})); water.visible = false; water.frustumCulled = false; room.add(water);
export function evening(on) {
  document.body.classList.toggle('evening', on === true); document.body.classList.toggle('morning', on === 'morning'); water.visible = false; const day = on === 'morning'; on = !!on; ground.material.uniforms.c.value.set(...(day ? [.03, .10, .07] : [.05, .022, .012])); faces.visible = !on; for (const l of lines) l.visible = !on; ground.visible = on;
  const set = day ? [[1.5, 0xe8f2ea], [2.9, 0xfff0d2], [1.1, 0xbfe0ff]] : on ? [[1.05, 0xf3e6e0], [2.9, 0xffdcb8], [1.7, 0xffa860]] : was; lights.forEach((l, i) => { l.intensity = set[i][0]; l.color.setHex(set[i][1]); }); if (on) sun.position.set(-20, 34, 30); else sun.position.copy(pos);
  lights[2].position.set(...(on ? [22, 12, -14] : [2, 5, -6])); const c = sun.shadow.camera, r = on ? 34 : 29; Object.assign(c, {top: r, bottom: -r, left: -r, right: r}); c.updateProjectionMatrix(); view.tilt = on ? .17 : 0; view.yaw = 0; view.turn = 0; R.toneMapping = THREE.NoToneMapping;
}
export const tone = on => { R.toneMapping = on ? THREE.ACESFilmicToneMapping : THREE.NoToneMapping; R.toneMappingExposure = 1.05; };
// the camera goes slowly from side to side. A drag on the sky turns it
export function orbit(dt, T, own, still) { const w = own ?? Math.sin(T * .16 - .55) * .5; const v = mix(view.yaw || 0, w, 1 - Math.exp(-(own != null ? 10 : 1.1) * dt)); if (still || Math.abs(v - (view.yaw || 0)) < .0002) return false; view.yaw = v; const st = $('stage'); st.style.setProperty('--x', `${(50 + v * 38).toFixed(2)}%`); return true; }

// ---------------------------------------------------------------- alive
const A = new THREE.Matrix4(), B = new THREE.Matrix4(), X = V3(1, 0, 0), Y = V3(0, 1, 0), Z = V3(0, 0, 1);
const about = (M, p, axis, a) => M.premultiply(A.makeTranslation(-p.x, -p.y, -p.z)).premultiply(B.makeRotationAxis(axis, a)).premultiply(A.makeTranslation(p.x, p.y, p.z)), grow = (M, p, k) => M.premultiply(A.makeTranslation(-p.x, -p.y, -p.z)).premultiply(B.makeScale(k, k, k)).premultiply(A.makeTranslation(p.x, p.y, p.z));
const up = u => u > 0 && u < 1 ? Math.sin(u * PI) : 0, soft = u => u * u * (3 - 2 * u);
export const LIVE = {
  'giant-garden'(all, t, w, gaze, base, put, END, dt) {
    const go = t > 0 && t < END, H = k => all.find(p => p.id === k), f = H('face').s, neck = V3(f.home.x, f.home.y, f.home.z), nod = go ? up(bound(t / 2.6, 0, 1)) : 0;
    for (const p of all) {
      const M = new THREE.Matrix4(), k = p.id, h = /^hair (\d)$/.exec(k);
      if (h) { const n = +h[1], top = V3(p.s.home.x, p.s.home.y + p.size.y, p.s.home.z); about(M, top, Z, Math.sin(w * .8 - n * .7) * .006); if (go) { const u = up(bound((t - n * .22) / 1.1, 0, 1)); grow(M, V3(neck.x, p.s.home.y, neck.z), 1 + u * .035); } }
      if (/^(face|blossom)$/.test(k)) { about(M, neck, Y, gaze * .10); about(M, neck, X, -nod * .035 + Math.sin(w * .9) * .003); }
      if (k === 'arm' || k === 'hand') M.makeTranslation(0, 0, 0);
      put(p, M);
    }
    const s = H('stream'); water.visible = s.st === 'on'; if (!water.visible) return; const x = s.s.home.x, z = s.s.home.z, y0 = s.s.home.y, hgt = s.size.y; drops.forEach((d, i) => { d.u += dt * (go ? 1.5 : .8) * (.8 + .2 * d.x); if (d.u > 1) d.u -= 1; const u = d.u, wide = go ? 1.9 : 1; B.makeTranslation(x + d.x * (.9 + u * .8) * wide, y0 + hgt * (1 - u * u) + (go ? up(u * 1.4) * 2 : 0), z + d.z * (1.7 + u * .4) * wide); water.setMatrixAt(i, B); }); water.instanceMatrix.needsUpdate = true;
  },
  // t: seconds since the touch, 0 or END when still. w: the wind, seconds that go on. gaze: the look to your claw
  'giant-chip'(all, t, w, gaze, base, put, END) {
    const go = t > 0 && t < END, H = k => all.find(p => p.id === k), neck = H('head').s.home, mouth = H('smoke 1').s, hatP = H('hat').s.home, chin = H('moustache').s.home;
    for (const p of all) {
      const M = new THREE.Matrix4(), k = p.id; if (/^(pot|soil|earth|roots|shirt|collar)$/.test(k)) { if (/shirt|collar/.test(k)) M.makeTranslation(0, Math.sin(w * 1.3) * .05, 0); put(p, M); continue; }
      const b = /^beard (\d)$/.exec(k); if (b) { const n = 4 - +b[1]; about(M, V3(0, chin.y, chin.z), X, Math.sin(w * 1.1 - (3 - n) * .5) * .012 * n - (go ? up(bound(t / 1.2, 0, 1)) * .05 : 0)); }
      if (/^(hat|crown|sprout)$/.test(k)) { const u = up(bound((t - .3) / 2, 0, 1)); about(M, V3(-8, hatP.y, hatP.z), Z, u * .2); M.premultiply(A.makeTranslation(0, u * 2.6, 0)); }
      const s = /^smoke (\d)$/.exec(k); if (s) { const n = +s[1], q = V3(mouth.home.x, mouth.home.y + 2, mouth.home.z); if (go) { const v = soft(bound((t - .5 - n * .5) / 1.1, 0, 1)); grow(M, q, Math.max(.001, t < .45 ? 1 - soft(bound(t / .45, 0, 1)) : v)); } about(M, q, Z, Math.sin(w * .7 - n * .6) * .03 * n); about(M, q, Y, Math.sin(w * .5 - n * .4) * .05 * n); }
      about(M, V3(0, neck.y, neck.z), X, Math.sin(w * 1.3 - .4) * .006 + (go ? up(bound((t - .2) / 1.5, 0, 1)) * .1 : 0)); about(M, V3(0, neck.y, neck.z), Y, gaze * .5 * (b ? .55 : 1)); put(p, M);
    }
  },
};
