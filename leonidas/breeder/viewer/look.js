// look.js: live previews. Every picture of a build is the model itself: drag turns it, two fingers or the wheel zoom, a tap opens it over the whole screen.
// data/shapes.bin has each part shape once, data/looks.bin has the place of each part (previews.py makes both). One renderer draws all of them.
import * as THREE from 'three';

const url = f => new URL(f, import.meta.url), PI = Math.PI, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, lim = (v, a, b) => Math.max(a, Math.min(b, v));
async function unpack(f) {
  const r = await fetch(url(f)); if (!r.ok) throw Error(f + ' ' + r.status); let b = new Uint8Array(await r.arrayBuffer());
  if (b[0] === 31 && b[1] === 139) b = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  const n = new DataView(b.buffer).getUint32(0, true); return [JSON.parse(new TextDecoder().decode(b.subarray(4, 4 + n))), b.buffer, 4 + n];
}

// ---------------------------------------------------------------- the shapes, the builds
let ready = null, R = null, env = null; const mats = {}, made = new Map(), DIM = 2400000;
function start() {
  return ready ||= Promise.all([unpack('data/shapes.bin'), unpack('data/looks.bin')]).then(([[H, buf, at], [L, lb, la]]) => {
    const shapes = H.shapes.map(subs => subs.map(([c, nv, ni]) => {
      const p = new Int16Array(buf, at, nv * 3), n = new Int8Array(buf, at + nv * 6, nv * 3); let o = nv * 9; o += o % 2; const ix = new Uint16Array(buf, at + o, ni); o += ni * 2; at += o + (4 - o % 4) % 4;
      const f = new Float32Array(nv * 3); for (let i = 0; i < f.length; i++) f[i] = p[i] / 40;
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(f, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3, true)); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingBox(); return {c, g};
    }));
    R = new THREE.WebGLRenderer({antialias: true, alpha: true, powerPreference: 'high-performance'}); R.setClearColor(0, 0); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.12;
    const sky = new THREE.Scene(); sky.add(new THREE.Mesh(new THREE.SphereGeometry(20, 32, 24), new THREE.ShaderMaterial({side: THREE.BackSide, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
      fragmentShader: 'varying vec3 d;void main(){vec3 n=normalize(d);vec3 c=mix(vec3(.50,.48,.46),vec3(.92,.95,1.),smoothstep(-.3,.5,n.y));c+=vec3(5.)*smoothstep(.80,.95,dot(n,normalize(vec3(-.6,.62,.55))));gl_FragColor=vec4(c,1.);}'}))); env = new THREE.PMREMGenerator(R).fromScene(sky, .03).texture;
    R.domElement.addEventListener('webglcontextrestored', () => { for (const v of views) v.dirty = true; wake(); });
    return {shapes, pal: H.colours, looks: L, m: new Float32Array(lb, la)};
  });
}
const mat = (K, c) => mats[c] ||= (() => { const [v, a] = K.pal[c] || ['#888888', 1]; return new THREE.MeshStandardMaterial({color: v, roughness: .36, envMap: env, envMapIntensity: .8, side: THREE.DoubleSide, transparent: a < 1, opacity: a, depthWrite: a === 1}); })();
function model(K, id) {
  if (made.has(id)) { const m = made.get(id); made.delete(id); made.set(id, m); return m; }
  const S = new THREE.Scene(), G = new THREE.Group(), box = new THREE.Box3(), b = new THREE.Box3(), M = new THREE.Matrix4(), T = new THREE.Matrix4(), own = []; let o = K.looks[id].o, far = 0; const pts = [];
  for (const [r, c, n] of K.looks[id].g) {
    const X = []; for (let i = 0; i < n; i++, o++) { const a = K.m, k = o * 12; X.push(new THREE.Matrix4().set(a[k + 3], a[k + 4], a[k + 5], a[k], -a[k + 6], -a[k + 7], -a[k + 8], -a[k + 1], -a[k + 9], -a[k + 10], -a[k + 11], -a[k + 2], 0, 0, 0, 1)); }
    for (const s of K.shapes[r]) { const m = new THREE.InstancedMesh(s.g, mat(K, s.c === 16 ? c : s.c), n); X.forEach((x, i) => { m.setMatrixAt(i, x); b.copy(s.g.boundingBox).applyMatrix4(x); box.union(b); pts.push(b.min.clone(), b.max.clone()); }); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; G.add(m); own.push(m); }
  }
  const mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3()); G.position.copy(mid).negate(); S.add(G);
  for (const p of pts) far = Math.max(far, Math.hypot(p.x - mid.x, p.z - mid.z)); const r = Math.hypot(far, size.y / 2);
  S.add(new THREE.HemisphereLight(0xffffff, 0x9aa3b0, .55)); const sun = new THREE.DirectionalLight(0xfff6e8, 2.1); sun.position.set(-.5, 1.7, .62).normalize().multiplyScalar(r * 2.6); sun.castShadow = true; Object.assign(sun.shadow.camera, {left: -r, right: r, top: r, bottom: -r, near: r * .5, far: r * 5}); sun.shadow.mapSize.set(1024, 1024); sun.shadow.normalBias = 1.2; sun.shadow.radius = 3; sun.shadow.bias = -.0004; sun.shadow.autoUpdate = false; sun.shadow.needsUpdate = true; S.add(sun);
  const back = new THREE.DirectionalLight(0xdfeaff, .7); back.position.set(.6, .5, -1); S.add(back);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(r * 6, r * 6), new THREE.ShadowMaterial({opacity: .15, depthWrite: false})); floor.rotation.x = -PI / 2; floor.position.y = -size.y / 2 - .5; floor.receiveShadow = true; S.add(floor); own.push(floor);
  const prof = []; for (const p of pts) { const k = Math.min(23, Math.floor((p.y - box.min.y) / size.y * 24)); (prof[k] ||= [0, 0, 0]); const q = Math.hypot(p.x - mid.x, p.z - mid.z), y = p.y - mid.y; if (q >= prof[k][0]) prof[k] = [q, y]; } prof.push([0, size.y / 2], [0, -size.y / 2]);
  const m = {S, prof: prof.filter(Boolean), r, end() { own.forEach(q => { q.dispose?.(); }); floor.geometry.dispose(); floor.material.dispose(); sun.dispose(); }}; made.set(id, m);
  for (const [k, q] of made) { if (made.size <= 10) break; if (![...views].some(v => v.id === k && v.seen)) { q.end(); made.delete(k); } }
  return m;
}

// ---------------------------------------------------------------- one view: a canvas, the turn, the zoom
const views = new Set(), cam = new THREE.PerspectiveCamera(24, 1, 1, 9e4), aim = new THREE.Vector3(), rt = new THREE.Vector3(), upv = new THREE.Vector3(); let K = null, raf = 0, last = 0;
const homeOf = dish => dish ? {yaw: -.6, pitch: .32} : {yaw: .66, pitch: .46};
class View {
  constructor(cv, id, dish, full) { Object.assign(this, {cv, id, full, x: cv.getContext('2d'), z: 1, px: 0, py: 0, vy: 0, vp: 0, seen: false, dirty: true, own: false, drawn: false, home: homeOf(dish)}); this.yaw = this.home.yaw; this.pitch = this.home.pitch; views.add(this); hands(this); }
  reset() { this.want = {...this.home, yaw: this.home.yaw + 2 * PI * Math.round((this.yaw - this.home.yaw) / 2 / PI), z: 1, px: 0, py: 0}; this.vy = this.vp = 0; wake(); }
  zoom(k, x = .5, y = .5) { const z = lim(this.z * k, .6, 9), q = z / this.z, u = x - .5, w = y - .5; if (this.full) { this.px = (this.px + u) * q - u; this.py = (this.py + w) * q - w; } this.z = z; this.want = null; this.touch(); }
  touch() { this.own = this.dirty = true; wake(); }
  step(dt, auto) {
    if (this.want) { const k = 1 - Math.exp(-9 * dt); let d = 0; const z0 = this.z; for (const a in this.want) { const e = this.want[a] - this[a]; this[a] += e * k; d = Math.max(d, Math.abs(e)); } if (!('px' in this.want)) { this.px *= this.z / z0; this.py *= this.z / z0; } this.dirty = true; if (d < .002) this.want = null; return true; }
    if (Math.abs(this.vy) + Math.abs(this.vp) > .02 && !this.held) { this.yaw += this.vy * dt; this.pitch = lim(this.pitch + this.vp * dt, -1.35, 1.45); const f = Math.exp(-3.6 * dt); this.vy *= f; this.vp *= f; this.dirty = true; return true; }
    if (auto) { this.yaw += dt * .32; this.dirty = true; return true; } return false;
  }
  draw() {
    const b = this.cv.getBoundingClientRect(); if (!b.width || !b.height) return; const m = model(K, this.id), d = Math.min(devicePixelRatio || 1, 2, Math.sqrt(DIM / (b.width * b.height))), w = Math.round(b.width * d), h = Math.round(b.height * d);
    if (this.cv.width !== w || this.cv.height !== h) { this.cv.width = w; this.cv.height = h; }
    const c = R.domElement; if (c.width < w || c.height < h) R.setSize(Math.max(c.width, w), Math.max(c.height, h), false); R.setViewport(0, 0, w, h); R.setScissor(0, 0, w, h); R.setScissorTest(true);
    const t = Math.tan(cam.fov * PI / 360), as = w / h, cp = Math.cos(this.pitch), sp = Math.sin(this.pitch), D = m.prof.reduce((D, [q, y]) => Math.max(D, Math.abs(y * cp + q * sp) / t + y * sp - q * cp, Math.abs(y * cp - q * sp) / t + y * sp + q * cp, q / t / as + y * sp), 0) * (this.full ? 1.16 : 1.08) / this.z;
    cam.aspect = as; cam.near = Math.max(1, D - m.r * 1.5); cam.far = D + m.r * 8; cam.updateProjectionMatrix(); const vh = 2 * t * D; rt.set(Math.cos(this.yaw), 0, -Math.sin(this.yaw)); upv.set(-Math.sin(this.yaw) * sp, cp, -Math.cos(this.yaw) * sp); aim.set(0, 0, 0).addScaledVector(rt, this.px * vh * as).addScaledVector(upv, -this.py * vh);
    cam.position.set(Math.sin(this.yaw) * cp, sp, Math.cos(this.yaw) * cp).multiplyScalar(D).add(aim); cam.lookAt(aim); R.render(m.S, cam);
    this.x.globalCompositeOperation = 'copy'; this.x.drawImage(c, 0, c.height - h, w, h, 0, 0, w, h); this.dirty = false; if (!this.drawn) { this.drawn = true; this.cv.classList.add('on'); this.on?.(); }
  }
}
const wake = () => { if (!raf) raf = requestAnimationFrame(frame); };
function frame(now) {
  raf = 0; if (!K || document.hidden) return; const dt = Math.min(.05, (now - last) / 1000 || .016); last = now; let go = false, auto = null, best = 1e9; const on = [...views].filter(v => v.seen && (v.full || !shown));
  if (!calm) if (shown) { if (!shown.v.own) auto = shown.v; } else for (const v of on) if (!v.own) { const b = v.cv.getBoundingClientRect(), d = Math.abs(b.top + b.height / 2 - innerHeight / 2) + Math.abs(b.left + b.width / 2 - innerWidth / 2) * .3; if (d < best) { best = d; auto = v; } }
  let fresh = 0; for (const v of on) { if (v.step(dt, v === auto)) go = true; if (v.dirty) { if (!v.drawn && fresh++) { go = true; continue; } v.draw(); } }      // a new model takes time: one in each frame
  if (go) wake();
}
document.addEventListener('visibilitychange', wake); addEventListener('resize', () => { for (const v of views) v.dirty = true; wake(); });

// ---------------------------------------------------------------- fingers, mouse, keys
function hands(v) {
  const c = v.cv, P = new Map(); let sum = 0, t0 = 0, two = null, pan = false, near = false;
  const span = () => { const [a, b] = [...P.values()]; return {d: Math.hypot(a.x - b.x, a.y - b.y) || 1, x: (a.x + b.x) / 2, y: (a.y + b.y) / 2}; };
  c.addEventListener('pointerdown', e => { if (e.button > 2) return; P.set(e.pointerId, {x: e.clientX, y: e.clientY, t: e.timeStamp}); try { c.setPointerCapture(e.pointerId); } catch {} if (P.size === 1) { sum = 0; t0 = e.timeStamp; pan = v.full && (e.button > 0 || e.shiftKey); } if (P.size === 2) { two = span(); sum = 99; } v.held = near = true; v.vy = v.vp = 0; v.want = null; });
  c.addEventListener('pointermove', e => {
    const p = P.get(e.pointerId); if (!p) return; const dx = e.clientX - p.x, dy = e.clientY - p.y, dt = Math.max(1, e.timeStamp - p.t) / 1000, b = c.getBoundingClientRect(); Object.assign(p, {x: e.clientX, y: e.clientY, t: e.timeStamp}); sum += Math.hypot(dx, dy);
    if (P.size === 2) { const q = span(); if (v.full) { v.px -= (q.x - two.x) / b.width; v.py -= (q.y - two.y) / b.height; } v.zoom(q.d / two.d, (q.x - b.left) / b.width, (q.y - b.top) / b.height); two = q; return; }
    if (P.size > 2 || sum < 5) return; if (pan) { v.px -= dx / b.width; v.py -= dy / b.height; v.touch(); return; }
    const k = 4.6 / Math.min(b.width, b.height * 1.4); v.yaw -= dx * k; v.pitch = lim(v.pitch + dy * k, -1.35, 1.45); const f = Math.min(1, dt * 18); v.vy += (lim(-dx * k / dt, -9, 9) - v.vy) * f; v.vp += (lim(dy * k / dt, -6, 6) - v.vp) * f; p.m = e.timeStamp; v.touch();
  });
  const up = e => { const p = P.get(e.pointerId); if (!p) return; P.delete(e.pointerId); if (P.size) { two = null; return; } v.held = false; if (e.timeStamp - (p.m || 0) > 90) v.vy = v.vp = 0; if (e.type === 'pointerup' && sum < 7 && e.timeStamp - t0 < 500 && !e.button) v.tap?.(e); wake(); };
  c.addEventListener('pointerup', up); c.addEventListener('pointercancel', up); c.addEventListener('pointerleave', () => { near = P.size > 0; }); c.addEventListener('contextmenu', e => { if (v.full) e.preventDefault(); });
  // the wheel moves the page until you touch this model. Two fingers on a touchpad always zoom
  c.addEventListener('wheel', e => { if (!v.full && !near && !e.ctrlKey) return; e.preventDefault(); const b = c.getBoundingClientRect(); v.zoom(Math.exp(-lim(e.deltaY * (e.deltaMode ? 16 : 1), -160, 160) * (e.ctrlKey ? .01 : .0018)), (e.clientX - b.left) / b.width, (e.clientY - b.top) / b.height); }, {passive: false});
  c.addEventListener('keydown', e => { const a = {ArrowLeft: [-.2, 0], ArrowRight: [.2, 0], ArrowUp: [0, .15], ArrowDown: [0, -.15]}[e.key]; if (a) { v.yaw += a[0]; v.pitch = lim(v.pitch + a[1], -1.35, 1.45); v.touch(); } else if (e.key === '+' || e.key === '=') v.zoom(1.2); else if (e.key === '-') v.zoom(1 / 1.2); else if (e.key === '0') { v.own = true; v.reset(); } else if (e.key === 'Enter' && v.tap) v.tap(e); else return; e.preventDefault(); });
}

// ---------------------------------------------------------------- the cards of a page
const css = `.look{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .25s;touch-action:pan-y;cursor:grab;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;outline-offset:-4px}.look.on{opacity:1}.look:active{cursor:grabbing}.look:focus-visible{outline:3px solid #0a5cd6}
.art.live img{opacity:0}.art .big{position:absolute;right:8px;top:8px;width:44px;height:44px;min-height:0;padding:0;border-radius:12px;background:var(--bg,#fff);color:inherit;display:grid;place-items:center;border:0;cursor:pointer}.art .big svg,#look svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#look{position:fixed;inset:0;z-index:50;background:radial-gradient(ellipse at 50% 42%,var(--stageA,#fff),var(--stageB,#e9edf4));color:var(--ink,#141a26);overscroll-behavior:none}#look .look{touch-action:none}
#look h2{position:absolute;left:18px;top:max(16px,env(safe-area-inset-top));right:84px;margin:0;font:900 clamp(20px,4.4vw,34px)/1.05 "Red Hat Display",system-ui,sans-serif;pointer-events:none}#look h2 small{display:block;font:500 14px/1.4 "Red Hat Text",system-ui,sans-serif;color:var(--mute,#5a6478);margin-top:4px}
#look .ib{position:absolute;right:14px;width:48px;height:48px;padding:0;border:0;border-radius:14px;background:var(--bg,#fff);color:inherit;display:grid;place-items:center;cursor:pointer;box-shadow:0 1px 6px #0002}#look .x{top:max(12px,env(safe-area-inset-top))}
#look .zs{position:absolute;right:14px;top:50%;transform:translateY(-50%);display:grid;gap:8px}#look .zs .ib{position:static}
#look .go{position:absolute;left:0;right:0;bottom:max(16px,env(safe-area-inset-bottom));display:flex;gap:10px;justify-content:center;padding:0 14px}#look .go a{min-width:92px;box-shadow:0 1px 6px #0002}#look .go a:not(.primary){background:var(--bg,#fff)}
#look .say{position:absolute;left:0;right:0;bottom:calc(max(16px,env(safe-area-inset-bottom)) + 58px);text-align:center;margin:0;font:500 15px/1.3 "Red Hat Text",system-ui,sans-serif;color:var(--mute,#5a6478);pointer-events:none;transition:opacity .4s}#look .say.off{opacity:0}`;
const svg = d => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
let io = null, info = {};
function style() { if (document.getElementById('lookcss')) return; const s = document.createElement('style'); s.id = 'lookcss'; s.textContent = css; document.head.append(s); }
// cards: [{el, id, title, pieces, dish}]. el holds an <img>. It stays until the model is drawn
export function cards(list) {
  style(); io ||= new IntersectionObserver(es => { for (const e of es) { const v = e.target.lookView; v.seen = e.isIntersecting; if (v.seen) { v.dirty = true; start().then(k => { K = k; wake(); }).catch(fail); } } }, {rootMargin: '120px'});
  for (const d of list) {
    info[d.id] = d; const c = document.createElement('canvas'); c.className = 'look'; c.tabIndex = 0; c.setAttribute('role', 'img'); c.setAttribute('aria-label', `${d.title}, 3D model. Arrow keys turn it. Plus and minus zoom. Enter opens it.`); d.el.append(c);
    const v = new View(c, d.id, d.dish, false); c.lookView = v; v.on = () => d.el.classList.add('live'); v.tap = () => { location.hash = 'look/' + d.id; };
    const b = document.createElement('button'); b.className = 'big'; b.title = 'Full screen'; b.setAttribute('aria-label', `${d.title}, full screen`); b.innerHTML = svg('M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5'); b.onclick = v.tap; d.el.append(b); io.observe(c);
  }
  route();
}
function fail(e) { console.warn('previews', e); for (const v of views) v.cv.style.display = 'none'; }

// ---------------------------------------------------------------- over the whole screen: #look/<id>
let shown = null, came = false, before = null;
function open(id) {
  if (shown?.id === id) return; close(); const d = info[id]; if (!d) return; const o = document.createElement('div'); o.id = 'look'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-label', d.title); const p = matchMedia('(pointer: coarse)').matches, h = s => String(s ?? '').replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
  o.innerHTML = `<canvas class="look" tabindex="0" role="img" aria-label="${h(d.title)}, 3D model. Arrow keys turn it. Plus and minus zoom. Zero puts it back."></canvas><h2>${h(d.title)}<small>${h(d.pieces)} parts</small></h2><button class="ib x" aria-label="Close" title="Close">${svg('M6 6l12 12M18 6L6 18')}</button>
   <div class="zs"><button class="ib" data-z="1.4" aria-label="Zoom in" title="Zoom in">${svg('M12 5v14M5 12h14')}</button><button class="ib" data-z=".714" aria-label="Zoom out" title="Zoom out">${svg('M5 12h14')}</button><button class="ib" data-z="0" aria-label="Put the view back" title="Put the view back">${svg('M4 4v5h5M4.700 9A8 8 0 1 1 4 13')}</button></div>
   <p class="say">${p ? 'Drag to turn. Use two fingers to zoom.' : 'Drag to turn. Use the wheel to zoom.'}</p><div class="go"><a class="btn primary" href="#build/${h(id)}">Build</a>${d.dish ? `<a class="btn" href="gifts.html?id=play-${h(d.dish)}">Play</a>` : ''}${d.book ? `<a class="btn" href="books/${h(id)}.pdf" target="_blank" rel="noopener">Book</a>` : ''}</div>`;
  before = document.activeElement; document.body.append(o); const v = new View(o.querySelector('canvas'), id, d.dish, true); v.seen = true; v.tap = () => {}; const small = [...views].find(w => w !== v && w.id === id); if (small?.drawn) { v.yaw = small.yaw; v.pitch = small.pitch; }
  v.cv.addEventListener('dblclick', () => { v.own = true; v.reset(); }); const quiet = () => o.querySelector('.say').classList.add('off'); v.cv.addEventListener('pointerdown', quiet); v.cv.addEventListener('wheel', quiet, {passive: true});
  o.querySelector('.x').onclick = leave; o.querySelectorAll('[data-z]').forEach(b => b.onclick = () => { v.own = true; if (+b.dataset.z) { v.want = {z: lim((v.want?.z ?? v.z) * +b.dataset.z, .6, 9)}; wake(); } else v.reset(); });
  o.addEventListener('keydown', e => { if (e.key === 'Escape') leave(); if (e.key === 'Tab') { const f = [...o.querySelectorAll('canvas,button,a')], i = f.indexOf(document.activeElement), n = i + (e.shiftKey ? -1 : 1); if (n < 0 || n >= f.length) { e.preventDefault(); f[(n + f.length) % f.length].focus(); } } });
  shown = {id, o, v}; document.documentElement.style.overflow = 'hidden'; v.cv.focus({preventScroll: true}); start().then(k => { K = k; wake(); }).catch(e => { fail(e); o.querySelector('.say').textContent = 'The model did not load.'; });
}
function close() { if (!shown) return; views.delete(shown.v); shown.o.remove(); shown = null; document.documentElement.style.overflow = ''; for (const v of views) v.dirty = true; before?.focus?.({preventScroll: true}); wake(); }
function leave() { if (came) history.back(); else { history.replaceState(null, '', location.pathname + location.search); close(); } }
function route() { const m = /^#look\/([\w.-]+)$/.exec(location.hash); if (m) open(m[1]); else close(); }
addEventListener('hashchange', e => { came = /#look\//.test(location.hash) && !/#look\//.test(e.oldURL); route(); });
window.LOOK = {views, get shown() { return shown; }};
