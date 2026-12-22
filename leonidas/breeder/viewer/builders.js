// builders.js: The Builders. The real machine is built in 3D, part by part, as the language-game of
// Wittgenstein's Philosophical Investigations: a builder A and a helper B.
//   §6-7  teaching: the builder POINTS at a stone and says its word.
//   §2    use: the builder only calls the word ("SLAB!"); the helper brings that stone.
//   §8    the language grows: number words, a colour sample, and two words that only work with a
//         pointing gesture. At "THERE" the builder points to a place on the site; at "THIS" the builder
//         points at a stone. "THIS - THERE" has no names in it at all, only pointing (§9: here the
//         pointing is part of the use of the words, not just of learning them).
// So the builder has an arm, and you watch it point. No menus: the page opens playing. A robot helper
// fetches; tap a stone (and then the place) and YOU are the helper; stop and the robot carries on.
// One device owns everything; nothing is stored or sent.
import {THREE, loadKit, pages, stateAt, arrange, asmOf, asmBox, modelBox, Stage, animateIn, partThumb, callWord, inventory, showWhole, pose} from './kit.js';
import {smallFace, setMouth} from './face.js';

const $ = id => document.getElementById(id);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const el = (tag, txt, cls) => { const e = document.createElement(tag); if (txt != null) e.textContent = txt; if (cls) e.className = cls; return e; };
const qs = new URLSearchParams(location.search);
const FAST = qs.has('fast');                       // tests: no waiting
const BEAT = FAST ? 40 : 850, BEAT2 = FAST ? 30 : 750, TEACH = FAST ? 30 : 1500, IDLE = FAST ? 400 : 6500;
const CAP = ['§2 · the builder calls, the helper brings', '§8 · now with number words', '§8 · a colour sample, and “there” with a pointing hand', '§8 · “this — there”: no names, only pointing'];
const CAP_TEACH = '§6 · teaching: point at it and say its word';
const NUMW = ['', 'one', 'two', 'three', 'four', 'five'];

// ---------------------------------------------------------------- sound
let muted = false; try { muted = localStorage.getItem('bg-mute') === '1'; } catch {}
let AC = null;
function tone(f, d, type = 'sine', when = 0, vol = .1) {
  if (muted) return; try { AC ||= new (window.AudioContext || window.webkitAudioContext)(); if (AC.state !== 'running') return; const o = AC.createOscillator(), g = AC.createGain(); o.type = type; o.frequency.value = f;
    const t = AC.currentTime + when; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g).connect(AC.destination); o.start(t); o.stop(t + d); } catch {}
}
const click = k => tone(190 + (k % 5) * 22, .09, 'triangle', 0, .16);
const sndOk = () => { tone(523, .1, 'sine', .05); tone(784, .16, 'sine', .14); };
const sndNo = () => tone(130, .22, 'sawtooth', 0, .06);
let spoke = false;
function speak(text) { if (muted || !spoke || !('speechSynthesis' in window)) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text.toLowerCase()); u.rate = 1; u.pitch = 1.1; speechSynthesis.speak(u); } catch {} }
const setMute = () => { $('mute').textContent = muted ? '🔇' : '🔊'; };
setMute(); $('mute').onclick = () => { muted = !muted; setMute(); try { localStorage.setItem('bg-mute', muted ? '1' : '0'); } catch {} };
addEventListener('pointerdown', () => { spoke = true; try { AC ||= new (window.AudioContext || window.webkitAudioContext)(); AC.resume(); } catch {} }, {capture: true});

// ---------------------------------------------------------------- the machine and its list of calls
const stage = new Stage($('stage'));
if (stage.oc && !reduce && !FAST) { stage.oc.autoRotate = true; stage.oc.autoRotateSpeed = .7; }   // a slow turn, so you see every side
const viewDir = new THREE.Vector3(.85, .75, 1.1).normalize();
const face = smallFace($('face'), .08);
const BUILDS = await fetch('data/builds.json').then(r => r.json()).catch(() => []);
const order = [...BUILDS].sort((a, b) => (a.pieces || 0) - (b.pieces || 0)).filter(b => (b.pieces || 0) > 20).map(b => b.id);
const want = qs.get('id');
const ID = BUILDS.some(b => b.id === want) ? want : (BUILDS.some(b => b.id === 'refwheel') ? 'refwheel' : order[0]);
const INFO = BUILDS.find(b => b.id === ID) || {};

let K = await loadKit(ID, {motion: false, progress: s => $('hint').textContent = s + '…'});
stage.S.add(K.root);
const P = pages(K);
const keyOf = o => `${(o.name || '').toLowerCase()}|${o.userData.colorCode}`;
const INV = inventory(K), DESC = new Map(INV.map(q => [`${String(q.id).toLowerCase()}|${q.color}`, q]));
const wordOf = key => callWord(DESC.get(key)?.desc || '');
const cssCache = new Map();
function cssOf(o) {   // the part's own colour, for the colour sample
  const k = keyOf(o); if (cssCache.has(k)) return cssCache.get(k);
  let c = null; o.traverse(m => { if (!c && m.isMesh) { const mm = Array.isArray(m.material) ? m.material[0] : m.material; if (mm && mm.color) c = '#' + mm.color.getHexString(); } });
  cssCache.set(k, c || '#888'); return c || '#888';
}
const N = P.reduce((n, p) => n + (p.kind === 'step' ? p.s.count : 0), 0);
const stageOf = f => f < .15 ? 0 : f < .32 ? 1 : f < .62 ? 2 : 3;
const CALLS = [];
{ let done = 0;
  P.forEach((p, pi) => {
    if (p.kind === 'merge' || p.kind === 'custom') return CALLS.push({pi, kind: p.kind});
    if (p.kind !== 'step') return;
    const kids = K.linkParts[asmOf(K, p.asm).link], objs = kids.slice(p.s.start, p.s.start + p.s.count);
    for (let i = 0; i < objs.length;) {
      const st = stageOf(done / N), key = keyOf(objs[i]); let n = 1;
      if (st > 0) while (i + n < objs.length && n < 5 && keyOf(objs[i + n]) === key) n++;   // number words: "3 · PLATE!"
      CALLS.push({pi, kind: 'part', objs: objs.slice(i, i + n), key, n, st, word: wordOf(key), css: cssOf(objs[i])});
      i += n; done += n;
    }
  });
}
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function options(c, ci) {   // the right part among others the call can tell it from
  const r = rng(ci * 7919 + 13), nOpt = innerWidth < 560 ? 4 : 6;
  const sameCol = q => String(q.color) === c.key.split('|')[1];
  let pool = INV.filter(q => `${String(q.id).toLowerCase()}|${q.color}` !== c.key);
  if (c.st <= 1) pool = pool.filter(q => callWord(q.desc) !== c.word);                       // words only: the word must settle it
  else if (c.st === 2) pool = pool.filter(q => !(callWord(q.desc) === c.word && sameCol(q)));   // word + colour sample must settle it
  // 'this': anything goes, even the same word in the same colour; only the pointing settles it
  const score = q => (callWord(q.desc) === c.word ? 2 : 0) + (sameCol(q) ? 1 : 0) + r();       // near misses first
  pool = pool.map(q => [score(q), q]).sort((a, b) => b[0] - a[0]).slice(0, nOpt - 1).map(x => x[1]);
  const out = [...pool, DESC.get(c.key)].filter(Boolean);
  for (let i = out.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [out[i], out[j]] = [out[j], out[i]]; }
  return out;
}

// ---------------------------------------------------------------- parts dropping in
const hl = new Map();
function glow(obj, on) {
  obj.traverse(o => {
    if (!o.isMesh || !o.material) return;
    if (on) { if (o.userData.matB) return; o.userData.matB = o.material; const ms = Array.isArray(o.material) ? o.material : [o.material];
      const hm = ms.map(m => { if (!hl.has(m)) { const x = m.clone(); if (x.emissive) { x.emissive.set(0xffd400); x.emissiveIntensity = .4; } hl.set(m, x); } return hl.get(m); });
      o.material = Array.isArray(o.material) ? hm : hm[0]; }
    else if (o.userData.matB) { o.material = o.userData.matB; delete o.userData.matB; }
  });
}
const up = new THREE.Vector3(0, 1, 0);
function drop(o, k) {
  const home = o.userData.home; if (!home) { o.visible = true; return; }
  if (reduce || FAST) { o.position.copy(home); o.visible = true; return; }
  o.position.copy(home); o.parent.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(o.parent.matrixWorld).invert(), endW = o.getWorldPosition(new THREE.Vector3());
  const off = endW.clone().addScaledVector(up, .055).applyMatrix4(inv).sub(endW.clone().applyMatrix4(inv));
  stage.tween(430, u => { if (!o.visible) { o.visible = true; glow(o, true); click(k); } const e = 1 - Math.pow(1 - u, 3); o.position.copy(home).addScaledVector(off, 1 - e); if (u >= 1) setTimeout(() => glow(o, false), 380); }, k * 120);
}

// ---------------------------------------------------------------- pointing: the builder's arm, and places on the site
const canvasRect = () => $('stage').getBoundingClientRect();
function locOf(c) {   // the middle of where this call's parts go, in their sub-assembly's own frame
  if (c.loc) return c;
  const par = c.objs[0].parent, b = new THREE.Box3(); par.updateMatrixWorld(true);
  c.objs.forEach(o => { const p = o.position.clone(); if (o.userData.home) o.position.copy(o.userData.home); o.updateMatrixWorld(true); b.expandByObject(o); o.position.copy(p); o.updateMatrixWorld(true); });
  c.par = par; c.loc = par.worldToLocal(b.getCenter(new THREE.Vector3())); return c;
}
const V = new THREE.Vector3();
function scr(c) { locOf(c); c.par.updateWorldMatrix(true, false); V.copy(c.loc).applyMatrix4(c.par.matrixWorld).project(stage.cam); const r = canvasRect(); return {x: r.left + (V.x + 1) / 2 * r.width, y: r.top + (1 - V.y) / 2 * r.height}; }
const stonePt = k => () => { const b = btns[k]; if (!b || !b.isConnected) return null; const r = b.getBoundingClientRect(); return {x: r.left + r.width / 2, y: r.top + r.height * .3}; };
const placePt = c => () => scr(c);
const arm = {tip: null, get: null};
const point = get => { arm.get = get; };
stage.ticks.push(() => {
  const br = $('builder').getBoundingClientRect(), o = {x: br.left + br.width * .5, y: br.top + br.height * .92};
  const t = arm.get ? arm.get() : null, g = t || o; arm.tip ||= {x: o.x, y: o.y};
  const k = reduce || FAST ? 1 : .17; arm.tip.x += (g.x - arm.tip.x) * k; arm.tip.y += (g.y - arm.tip.y) * k;
  const dx = arm.tip.x - o.x, dy = arm.tip.y - o.y, d = Math.hypot(dx, dy);
  if (!t && d < 46) { $('arm').style.display = 'none'; return; }
  $('arm').style.display = '';
  const a = Math.atan2(dy, dx), wx = arm.tip.x - Math.cos(a) * 46, wy = arm.tip.y - Math.sin(a) * 46;
  const path = `M${o.x.toFixed(1)} ${o.y.toFixed(1)}Q${((o.x + wx) / 2 - Math.sin(a) * d * .1).toFixed(1)} ${((o.y + wy) / 2 + Math.cos(a) * d * .1).toFixed(1)} ${wx.toFixed(1)} ${wy.toFixed(1)}`;
  $('armA').setAttribute('d', path); $('armB').setAttribute('d', path);
  $('hand').setAttribute('transform', `translate(${arm.tip.x.toFixed(1)} ${arm.tip.y.toFixed(1)}) rotate(${(a * 180 / Math.PI).toFixed(1)})`);
  for (const m of marks) { const p = scr(m.c); m.el.style.transform = `translate(${(p.x - 24).toFixed(1)}px,${(p.y - 24).toFixed(1)}px)`; }
  if (stage.oc) stage.oc.autoRotate = !reduce && !FAST && !human && !paused && phase !== 'there';
});
let marks = [];
function clearPlaces() { marks.forEach(m => m.el.remove()); marks = []; }
function showPlaces(c) {   // the place the builder means, among other real places that parts will go later
  clearPlaces(); locOf(c); const cand = [{c, t: true, p: scr(c)}];
  for (let j = ci + 1; j < CALLS.length && cand.length < 3; j++) {
    const d = CALLS[j]; if (d.kind !== 'part' || d.objs[0].parent !== c.par) continue;
    const p = scr(d); if (cand.every(q => Math.hypot(q.p.x - p.x, q.p.y - p.y) >= 62)) cand.push({c: d, t: false, p});
  }
  marks = cand.map(m => { const b = el('button', null, 'place'); b.setAttribute('aria-label', m.t ? 'The place the builder points at' : 'Another place on the site'); b.onclick = () => putAt(m); $('places').append(b); m.el = b; return m; });
}

// ---------------------------------------------------------------- the game
let ci = -1, phase = 'load', t0 = 0, tries = 0, human = false, mine = false, lastTouch = 0, paused = false, curPage = -1, pageAdded = [], lastFocus = null, picked = -1;
let placed = 0; const score = {you: 0, robot: 0}, taught = new Set();
let opts = [], btns = [];
const hint = (t, cls = '') => { $('hint').textContent = t; $('hint').className = cls; };
function say(html, cap) {
  const b = $('bubble'); $('word').replaceChildren(...html); $('cap').textContent = cap || ''; b.classList.toggle('long', $('word').textContent.length > 11);
  b.classList.remove('pop'); $('builder').classList.remove('talk'); void b.offsetWidth; b.classList.add('pop'); $('builder').classList.add('talk');
}
function hud() {
  $('count').textContent = `🧱 ${placed} / ${N}`;
  const f = N ? placed / N : 0; setMouth(face, .08 + .92 * f, false); $('face').style.background = `hsl(${60 + f * 45} ${50 + f * 30}% ${72 - f * 8}%)`;
}
function focusOn(p) {
  const f = p.kind === 'merge' || p.kind === 'done' ? 'a0' : p.asm; if (f === lastFocus) return;
  stage.fit(p.kind === 'done' ? modelBox(K) : asmBox(K, f), {dir: lastFocus ? null : viewDir, animate: !!lastFocus && !FAST, pad: 1.12}); lastFocus = f;
}
const enter = ph => { phase = ph; t0 = performance.now(); };
function begin(i) {
  ci = i; point(null); clearPlaces(); picked = -1; mine = false; if (i >= CALLS.length) return built();
  const c = CALLS[i], p = P[c.pi];
  if (c.pi !== curPage) {   // a new step: show the model as it stands, keep this step's parts back until they are brought
    curPage = c.pi; stage.clearTweens(); pageAdded = arrange(K, p, stateAt(K, P, c.pi));
    if (p.kind === 'step') pageAdded.forEach(o => o.visible = false);
    focusOn(p);
  }
  tries = 0;
  if (c.kind !== 'part') {
    const a = asmOf(K, p.asm), box = asmBox(K, 'a0').getCenter(new THREE.Vector3());
    say([c.kind === 'merge' ? 'JOIN — THERE!' : 'SPECIAL PART!'], c.kind === 'merge' ? `The ${a.name.toLowerCase()} joins the main build` : 'A part made for this machine');
    $('tray').replaceChildren(); opts = []; btns = []; hint('');
    if (c.kind === 'merge') point(() => { V.copy(box).project(stage.cam); const r = canvasRect(); return {x: r.left + (V.x + 1) / 2 * r.width, y: r.top + (1 - V.y) / 2 * r.height}; });
    animateIn(stage, K, FAST ? [] : pageAdded, {merge: c.kind === 'merge'}); sndOk();
    enter('placing'); return setTimeout(() => begin(i + 1), FAST ? 10 : c.kind === 'merge' ? 1700 : 900);
  }
  opts = options(c, ci); btns = opts.map((q, k) => {
    const b = el('button'); const src = partThumb(K, q.id, q.color); if (src) { const im = el('img'); im.src = src; im.alt = ''; b.append(im); }
    b.setAttribute('aria-label', `Stone ${k + 1} of ${opts.length}`); b.onclick = () => tap(k); return b;
  });
  $('tray').replaceChildren(...btns);
  if (c.st < 3 && !taught.has(c.word)) {   // §6: the first time a word comes up, the builder points at the stone and names it
    taught.add(c.word); enter('teach'); say([c.word], CAP_TEACH); point(stonePt(rightIdx(c)));
    hint('👉 This one is called “' + c.word.toLowerCase() + '”'); speak(c.word);
  } else call(c);
}
function callParts(c, there) {
  const parts = [];
  if (c.st === 2) { const sw = el('span', null, 'sw'); sw.style.background = c.css; sw.title = 'The colour sample'; parts.push(sw); }
  const num = c.n > 1 ? c.n + ' · ' : '';
  parts.push(c.st === 3 ? num + (there ? 'THIS — THERE!' : 'THIS —') : c.st === 2 ? `${num}${c.word} — THERE!` : `${num}${c.word}!`);
  return parts;
}
function call(c) {
  enter('call'); say(callParts(c, false), CAP[c.st]);
  point(c.st === 3 ? stonePt(rightIdx(c)) : c.st === 2 ? placePt(c) : null);   // "this": at a stone. "there": at a place. A bare word: no pointing at all.
  if (c.st >= 2) showPlaces(c);
  hint(human ? (c.st === 3 ? 'Bring the one the builder points at' : 'Your turn: bring it!') : '🤖 Robot is fetching · tap a stone to play');
  speak((c.n > 1 ? NUMW[c.n] + ' ' : '') + (c.st === 3 ? 'this' : c.word));
}
const rightIdx = c => opts.findIndex(q => `${String(q.id).toLowerCase()}|${q.color}` === c.key);
function tap(k) {   // you bring a stone
  if (phase !== 'call' && phase !== 'teach') return; const c = CALLS[ci]; human = true; lastTouch = performance.now();
  if (k === rightIdx(c)) { mine = true; return pick(c, k); }
  tries++; sndNo(); btns[k].classList.add('bad'); btns[k].disabled = true;
  hint('Not that one. Look where the builder points!', 'no');
  point(stonePt(rightIdx(c)));                         // the call did not work, so the builder teaches again: by pointing
  if (tries >= 2) btns[rightIdx(c)]?.classList.add('glow');
}
function pick(c, k) {   // the right stone is in hand
  picked = k; btns[k]?.classList.add('press'); btns.forEach((b, j) => { if (j !== k) b.style.opacity = .35; });
  if (c.st < 2) return place(c);
  if (!marks.length) showPlaces(c);                    // (taken during the naming, before the call put the places up)
  if (c.st === 2) say(callParts(c, true), CAP[2]);
  enter('there'); marks.forEach(m => m.el.classList.add('on'));
  if (c.st === 3) { say(callParts(c, true), CAP[3]); speak('there'); }
  point(placePt(c)); sndOk();
  hint(human ? 'Now put it where the builder points' : '🤖 Robot carries it there');
}
function putAt(m) {   // you carry it to a place
  if (phase === 'call' || phase === 'teach') return hint('First the stone, then the place.');
  if (phase !== 'there') return; human = true; lastTouch = performance.now();
  if (m.t) { mine = true; return place(CALLS[ci]); }
  sndNo(); m.el.classList.remove('on'); m.el.classList.add('bad'); m.el.disabled = true; hint('Not there. Look where the builder points!', 'no');
}
function place(c) {
  enter('placing'); score[mine ? 'you' : 'robot'] += c.n;
  const land = () => {
    clearPlaces(); c.objs.forEach((o, j) => drop(o, j)); placed += c.n; hud(); sndOk();
    hint(mine ? (c.n > 1 ? `Right! ${c.n} of them.` : 'Right!') : $('hint').textContent, mine ? 'ok' : '');
    if (!reduce) { $('face').classList.add('pop'); setTimeout(() => $('face').classList.remove('pop'), 250); }
    setTimeout(() => begin(ci + 1), FAST ? 5 : 420 + c.n * 120);
  };
  const b = btns[picked], im = b && b.querySelector('img');
  if (FAST || reduce || !im) return land();
  const r = im.getBoundingClientRect(), to = scr(c), f = im.cloneNode(); f.className = 'fly';   // the helper carries the stone across to its place
  Object.assign(f.style, {left: r.left + 'px', top: r.top + 'px', width: r.width + 'px', height: r.height + 'px'}); document.body.append(f); im.style.visibility = 'hidden';
  requestAnimationFrame(() => requestAnimationFrame(() => { f.style.transform = `translate(${to.x - r.left - r.width / 2}px,${to.y - r.top - r.height / 2}px) scale(.45)`; }));
  setTimeout(() => { f.remove(); land(); }, 400);
}
stage.ticks.push(now => {   // the robot helper: fetches and carries when nobody is playing
  if (paused && phase !== 'teach') return; const c = CALLS[ci]; if (!c || c.kind !== 'part') return;
  if (phase === 'teach') { if (now - t0 > TEACH) call(c); return; }
  if (phase !== 'call' && phase !== 'there') return;
  const wait = human ? IDLE : phase === 'call' ? BEAT : BEAT2; if (now - Math.max(t0, human ? lastTouch : 0) < wait) return;
  human = false; mine = false;
  if (phase === 'call') pick(c, rightIdx(c)); else place(c);
});
$('pause').onclick = () => { paused = !paused; $('pause').textContent = paused ? '▶' : '⏸'; $('pause').setAttribute('aria-label', paused ? 'Let the robot helper carry on' : 'Pause the robot helper'); if (paused && (phase === 'call' || phase === 'there')) hint('The robot waits. You bring the stones!'); t0 = performance.now(); };

// ---------------------------------------------------------------- built: watch it work, then on to the next machine
async function built() {
  phase = 'done'; point(null); clearPlaces(); stage.clearTweens(); arrange(K, P[P.length - 1], stateAt(K, P, P.length - 1)); showWhole(K); lastFocus = null; focusOn({kind: 'done'});
  placed = N; hud(); confetti();
  say(['BUILT! 🎉'], `${N} parts, every one called or pointed at, and brought${score.you ? ` · you brought ${score.you}` : ''}`);
  const next = order[(order.indexOf(ID) + 1) % order.length];
  const pill = (txt, href, cls = '') => { const a = el('a', txt, 'pill ' + cls); a.href = href; return a; };
  const canRun = !K.info.static && INFO.run && INFO.run.kind !== 'rig';
  $('tray').replaceChildren(pill('↻ Again', `builders.html?id=${ID}`), ...(canRun ? [pill('😀 Smile at it', `smile.html?id=${ID}`, 'primary')] : []), pill('Next machine ›', `builders.html?id=${next}`));
  hint('');
  if (FAST) return;
  let goNext = setTimeout(() => location.assign(`builders.html?id=${next}`), 45000);   // keep playing through, machine after machine
  addEventListener('pointerdown', () => clearTimeout(goNext), {once: true});
  if (K.info.static) return;
  try {
    hint('Loading its test run…'); K = await loadKit(ID, {motion: true}); if (!K.mot) return hint('');
    hint('Now it runs. This is its physics simulation, not a machine built for real.');
    let t = K.t0, last = performance.now();
    stage.ticks.push(now => { const dt = Math.min(.1, (now - last) / 1000); last = now; t += dt; if (t > K.dur) t = K.t0; pose(K, t); });
  } catch { hint(''); }
}
function confetti() {
  if (reduce || FAST) return; const c = $('confetti'); c.hidden = false; const x = c.getContext('2d'); c.width = innerWidth; c.height = innerHeight;
  const col = ['#e3000b', '#0a5cd6', '#ffcf00', '#13a05a'], Q = Array.from({length: 90}, (_, i) => ({x: Math.random() * c.width, y: -20 - Math.random() * c.height * .5, vx: (Math.random() - .5) * 3, vy: 2 + Math.random() * 3, r: Math.random() * 6, c: col[i % 4], w: 6 + Math.random() * 8}));
  let n = 0; (function step() { x.clearRect(0, 0, c.width, c.height); for (const p of Q) { p.x += p.vx; p.y += p.vy; p.r += .1; x.save(); x.translate(p.x, p.y); x.rotate(p.r); x.fillStyle = p.c; x.fillRect(-p.w / 2, -3, p.w, 6); x.restore(); } if (++n < 170) requestAnimationFrame(step); else c.hidden = true; })();
}

// ---------------------------------------------------------------- go: no menu, straight into the build
hud();
window.BUILDERS = {CALLS, get ci() { return ci; }, get phase() { return phase; }, get placed() { return placed; }, N, score, rightIdx: () => rightIdx(CALLS[ci]), tap,
  get marks() { return marks.map(m => m.t); }, get pointing() { return !!arm.get && arm.get(); }};
arrange(K, P[0], stateAt(K, P, 0)); if (P[0].kind === 'step') K.linkParts.forEach(kids => kids.forEach(o => o.visible = false));
focusOn(P[0]);
let start = 0; { const at = +qs.get('at') || 0;   // ?at=0.6 starts part-way in (at the top of a step), for looking at the later language
  if (at > 0) { let i = Math.floor(at * CALLS.length); while (i < CALLS.length && (CALLS[i].kind !== 'part' || CALLS[i].pi === CALLS[i - 1]?.pi)) i++; if (i < CALLS.length) { start = i; placed = CALLS.slice(0, i).reduce((n, c) => n + (c.n || 0), 0); hud(); } } }
setTimeout(() => begin(start), FAST ? 0 : 900);
