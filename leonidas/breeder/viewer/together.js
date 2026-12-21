// together.js: Build Together (shared build, split into bags and sub-assemblies) and the builders' game
// (Wittgenstein, Philosophical Investigations §2), for 1 to 4 builders.
// Transport, in order: the Claude artifact "room" (everyone who has the page open in the Claude app),
// else BroadcastChannel (tabs in this browser only), or one device passed round.
// Everything shared is ABSOLUTE state in each builder's presence; nothing depends on message history.
import {THREE, loadKit, pages, stateAt, arrange, asmBox, modelBox, Stage, animateIn, partThumb, partName, callWord, inventory, asmOf, esc} from './kit.js';

const $ = id => document.getElementById(id);
const SEATS = [{c: '#e3000b', n: 'Red'}, {c: '#0a5cd6', n: 'Blue'}, {c: '#ffcf00', n: 'Yellow'}, {c: '#13a05a', n: 'Green'}];
const WORDS = ['BRICK', 'PLATE', 'TILE', 'SLOPE', 'AXLE', 'GEAR', 'BEAM', 'PIN', 'WHEEL', 'MOTOR', 'HUB', 'PART'];
const myId = Math.random().toString(36).slice(2, 10);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const str = (s, n) => typeof s === 'string' ? s.replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u2028-\u202e\u2060-\u206f\ufeff]/g, '').trim().slice(0, n) : '';
const int = (v, lo, hi) => Number.isInteger(v) && v >= lo && v <= hi ? v : null;
const initials = n => (n || '?').trim().split(/\s+/).map(w => w[0]).join('').slice(0, 2).toUpperCase() || '?';
function ava(seat, name, cls = '') {
  const el = document.createElement('div'); el.className = 'ava ' + cls; el.style.color = SEATS[seat]?.c || '#888';
  const sp = document.createElement('span'); sp.textContent = initials(name); el.append(sp); el.title = name || ''; return el;
}

let NET = null, PIN = '', LOCAL = null;   // LOCAL: {n, P:[presence per seat]}

// ---------------------------------------------------------------- the list of builds
let BUILDS = [];
const buildsReady = fetch('data/builds.json').then(r => r.json()).then(b => {
  BUILDS = b;
  for (const sel of [$('buildSel'), $('buildSel2')]) sel.innerHTML = b.map(d => `<option value="${esc(d.id)}">${esc(d.title)} (${esc(d.pieces)} pieces)</option>`).join('');
  const want = location.hash.slice(1);
  if (BUILDS.some(d => d.id === want)) $('buildSel').value = $('buildSel2').value = want;
  return b;
}).catch(() => []);

// ---------------------------------------------------------------- transports
// The room capability may resolve late or to null: never block on it.
let roomNS = null;
const roomP = (async () => { try { return window.claude?.use ? await window.claude.use('room') : null; } catch { return null; } })();
roomP.then(r => { roomNS = r; netNotes(); });
const timeout = (p, ms) => Promise.race([p, new Promise(ok => setTimeout(() => ok(null), ms))]);
function netNotes() {
  const t = roomNS ? 'Everyone who has this page open in the Claude app can join with the PIN, on any device.'
    : 'On this site, Build together links tabs in this browser only. In the Claude app, everyone who opens the page can join. To play with people in the room, use “Play on this device” and pass it round.';
  $('netNote').textContent = t;
  if (NET) $('netNote2').textContent = NET.kind === 'room' ? 'Connected through the Claude app: other devices can join with this PIN.' : 'This PIN works in other tabs of this browser only (no server here). For several people, use one device and pass it round, or open the page in the Claude app.';
}
netNotes();

class RoomNet {
  constructor(nr, onPeers) {
    this.kind = 'room'; this.nr = nr;
    this.off = nr.onPeers(ch => onPeers(ch.peers.filter(p => p.kind !== 'agent').map(p => ({id: p.peer, me: p.isMe && p.sameTab, presence: p.presence}))), () => {});
  }
  set(obj) { this.nr.presence(obj).catch(() => {}); }
  leave() { try { this.off(); this.nr.leave(); } catch {} }
}
class BCNet {
  constructor(pin, onPeers) {
    this.kind = 'bc'; this.cb = onPeers; this.peers = new Map(); this.mine = {};
    this.ch = new BroadcastChannel('bt-' + pin);
    this.ch.onmessage = e => {
      const m = e.data; if (!m || typeof m.id !== 'string' || m.id === myId) return;
      const known = this.peers.has(m.id);
      if (m.bye) this.peers.delete(m.id); else this.peers.set(m.id, {p: m.p, t: Date.now()});
      if (!known && !m.bye) this.post();   // a newcomer: tell them who we are now
      this.emit();
    };
    this.iv = setInterval(() => {
      this.post(); let gone = false;
      for (const [id, v] of this.peers) if (Date.now() - v.t > 6000) { this.peers.delete(id); gone = true; }
      if (gone) this.emit();
    }, 2000);
    this.bye = () => this.ch.postMessage({id: myId, bye: 1});
    addEventListener('pagehide', this.bye);
  }
  set(obj) { this.mine = obj; this.post(); this.emit(); }
  post() { this.ch.postMessage({id: myId, p: this.mine}); }
  emit() { this.cb([{id: myId, me: true, presence: this.mine}, ...[...this.peers].map(([id, v]) => ({id, me: false, presence: v.p}))]); }
  leave() { this.bye(); clearInterval(this.iv); removeEventListener('pagehide', this.bye); this.ch.close(); }
}

// ---------------------------------------------------------------- shared state
let mine = {};                            // my presence (network play)
let PEERS = [];                           // [{id, me, presence}]
let G = null;                             // derived shared state
let actor = null;                         // the seat at this screen
let K = null, P = [];
let joinedAt = 0;

function clean(p) {
  if (!p || typeof p !== 'object' || p.v !== 1 || p.pin !== PIN) return null;
  const seat = int(p.seat, 0, 3); if (seat === null) return null;
  const o = {seat, name: str(p.name, 16) || `Builder ${seat + 1}`, host: p.host === true && seat === 0, done: {}, at: null, fetch: null};
  // on the wire: done = [bag numbers], plan = [[bag, seat]...] (presence keys stay plain identifiers)
  if (Array.isArray(p.done)) for (const n of p.done.slice(0, 200)) if (int(n, 1, 999) !== null) o.done[n] = true;
  if (p.at && typeof p.at === 'object' && int(p.at.bag, 1, 999) !== null) o.at = {bag: p.at.bag, k: int(p.at.k, 0, 999) ?? 0, of: int(p.at.of, 1, 999) ?? 1};
  if (p.fetch && typeof p.fetch === 'object' && int(p.fetch.seq, 1, 1e6) !== null) o.fetch = {seq: p.fetch.seq, part: str(p.fetch.part, 80)};
  if (o.host) {
    o.build = typeof p.build === 'string' && /^[a-z0-9-]{1,40}$/.test(p.build) ? p.build : null;
    o.mode = p.mode === 'game' ? 'game' : 'together';
    o.started = p.started === true;
    o.plan = {}; if (Array.isArray(p.plan)) for (const e of p.plan.slice(0, 200)) if (Array.isArray(e) && int(e[0], 1, 999) !== null && int(e[1], 0, 3) !== null) o.plan[e[0]] = e[1];
    o.ord = Array.isArray(p.ord) ? p.ord.filter(n => int(n, 1, 999) !== null).slice(0, 200) : [];
    o.crew = Array.isArray(p.crew) ? p.crew.filter(s => int(s, 0, 3) !== null).slice(0, 4) : [];
    const g = p.game && typeof p.game === 'object' ? p.game : null;
    if (g) {
      o.game = {gi: int(g.gi, 0, 9999) ?? 0, placed: Array.isArray(g.placed) ? g.placed.filter(x => int(x, 0, 99) !== null).slice(0, 99) : [],
        calls: int(g.calls, 0, 1e6) ?? 0, wrong: int(g.wrong, 0, 1e6) ?? 0, done: g.done === true, fresh: int(g.fresh, 0, 99), call: null, res: null};
      const c = g.call;
      if (c && typeof c === 'object' && int(c.seq, 1, 1e6) !== null && (WORDS.includes(c.word))) o.game.call = {seq: c.seq, word: c.word, to: int(c.to, 1, 3), hint: str(c.hint, 80) || null, there: c.there === true};
      const r = g.res;
      if (r && typeof r === 'object' && int(r.seq, 1, 1e6) !== null) o.game.res = {seq: r.seq, ok: r.ok === true, part: str(r.part, 80), by: int(r.by, 0, 3)};
    }
  }
  return o;
}

function derive() {
  const list = [];
  if (LOCAL) LOCAL.P.forEach((p, s) => list.push({id: 's' + s, me: s === actor, p: clean(p)}));
  else for (const x of PEERS) list.push({id: x.id, me: x.me, p: clean(x.presence)});
  const roster = {}, bySeat = {};   // seat -> {name, id, me, p}; two claim a seat: the smaller id keeps it
  let clash = false;
  for (const x of list) if (x.p) (bySeat[x.p.seat] ||= []).push(x);
  for (const [s, xs] of Object.entries(bySeat)) {
    xs.sort((a, b) => a.id < b.id ? -1 : 1); const w = xs[0];
    roster[s] = {name: w.p.name, id: w.id, me: w.me, p: w.p};
    if (!LOCAL && xs.slice(1).some(x => x.me)) clash = true;
  }
  const hostE = roster[0] && roster[0].p.host ? roster[0].p : null;
  const done = {};
  for (const r of Object.values(roster)) Object.assign(done, r.p.done);
  G = {clash, roster, host: hostE, build: hostE?.build || null, mode: hostE?.mode || 'together', started: !!hostE?.started,
    plan: hostE?.plan || {}, ord: hostE?.ord || [], crew: hostE?.crew || [], game: hostE?.game || null, done};
  // drop anything that does not name this build's bags
  if (K && K.id === G.build) {
    const ok = new Set(K.steps.bags.map(b => b.n));
    for (const n of Object.keys(G.done)) if (!ok.has(+n)) delete G.done[n];
    G.ord = G.ord.filter(n => ok.has(n));
  }
  return G;
}
function pres(seat) { return LOCAL ? LOCAL.P[seat] : mine; }
let rq = 0;
function commit() {
  if (NET) NET.set({...mine});
  schedule();
}
// a background tab gets no animation frames, but a host's tab must still answer: fall back to a timer
function schedule() { if (rq) return; const go = () => { rq = 0; render(); }; rq = document.hidden ? setTimeout(go, 30) : requestAnimationFrame(go); }
function onPeers(list) { PEERS = list; schedule(); }

// ---------------------------------------------------------------- lobby
function newPin() { const a = new Uint32Array(1); crypto.getRandomValues(a); return String(100000 + a[0] % 900000); }
async function connect(pin) {
  PIN = pin;
  const r = roomNS || await timeout(roomP, 4000);
  if (r && r.join) {
    try { const nr = await r.join('bt-' + pin); NET = new RoomNet(nr, onPeers); } catch { NET = null; }
  }
  if (!NET) NET = new BCNet(pin, onPeers);
  netNotes();
}
$('startBtn').onclick = async () => {
  $('startBtn').disabled = true;
  await connect(newPin());
  mine = {v: 1, pin: PIN, seat: 0, name: str($('nameIn').value, 16) || 'Builder 1', host: true, build: $('buildSel').value, mode: 'together', started: false, done: []};
  $('buildSel2').value = mine.build;
  joinedAt = Date.now(); showParty(); commit(); preload(mine.build);
};
$('joinBtn').onclick = async () => {
  const pin = $('pinIn').value.replace(/\D/g, '');
  if (pin.length !== 6) { $('joinErr').textContent = 'A PIN has 6 digits.'; return; }
  $('joinErr').textContent = ''; $('joinBtn').disabled = true;
  await connect(pin);
  mine = {v: 1, pin, seat: null, name: str($('nameIn2').value, 16), host: false, done: []};
  joinedAt = Date.now(); showParty();
  // listen a moment, then take the lowest free seat
  setTimeout(pickSeat, 1500);
};
function pickSeat() {
  derive();
  const taken = new Set(Object.entries(G.roster).filter(([, r]) => !r.me).map(([s]) => +s));
  const s = [1, 2, 3].find(x => !taken.has(x));
  if (s === undefined) { $('guestH').textContent = 'This party is full (4 builders).'; $('guestCard').hidden = false; return; }
  mine.seat = s; if (!mine.name) mine.name = `Builder ${s + 1}`;
  commit();
}
$('localBtn').onclick = async () => {
  const n = +$('localN').value; PIN = 'local';
  LOCAL = {n, P: []};
  for (let s = 0; s < n; s++) LOCAL.P.push({v: 1, pin: PIN, seat: s, name: `Builder ${s + 1}`, host: s === 0, done: [], ...(s === 0 ? {build: $('buildSel').value, mode: 'together', started: false} : {})});
  actor = 0; $('buildSel2').value = $('buildSel').value;
  showParty(); preload(LOCAL.P[0].build); schedule();
};
$('pinIn').addEventListener('keydown', e => { if (e.key === 'Enter') $('joinBtn').click(); });
// a shared link: together.html#join/123456
{ const m = location.hash.match(/^#join\/(\d{6})$/); if (m) { $('pinIn').value = m[1]; $('nameIn2').focus(); } }
$('leaveBtn').onclick = () => { if (NET) NET.leave(); location.hash = ''; location.reload(); };
function showParty() { $('lobby').hidden = true; $('party').hidden = false; $('pinShow').textContent = LOCAL ? 'This device' : PIN; netNotes(); if (LOCAL) $('netNote2').textContent = 'Everyone plays on this screen. Type your names below.'; }
document.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { const h = pres(0); if (!h.host) return; h.mode = b.dataset.mode; commit(); });
$('buildSel2').onchange = () => { const h = pres(0); if (!h.host) return; h.build = $('buildSel2').value; preload(h.build); commit(); };
$('goBtn').onclick = async () => {
  derive(); const h = pres(0); if (!h.host) return;
  const crew = Object.keys(G.roster).map(Number).sort();
  if (h.mode === 'game' && crew.length < 2) { $('goErr').textContent = 'The builders’ game needs a builder and at least one assistant.'; return; }
  $('goErr').textContent = ''; $('goBtn').disabled = true;
  await preload(h.build);
  const {plan, ord} = makePlan(K, crew);
  Object.assign(h, {started: true, plan: Object.entries(plan).map(([n, s]) => [+n, s]), ord, crew});
  if (h.mode === 'game') h.game = {gi: firstStepPage(-1), placed: [], calls: 0, wrong: 0, done: false, call: null, res: null};
  commit();
};

function renderParty() {
  const amHost = LOCAL ? true : mine.host;
  const seats = $('seats'); seats.innerHTML = '';
  const n = LOCAL ? LOCAL.n : 4;
  for (let s = 0; s < n; s++) {
    const r = G.roster[s]; const d = document.createElement('div'); d.className = 'seat' + (r ? '' : ' empty');
    d.append(ava(s, r ? r.name : '', ''));
    let nm;
    if (LOCAL && r) { nm = document.createElement('input'); nm.value = r.name; nm.maxLength = 16; nm.setAttribute('aria-label', `Name of builder ${s + 1}`); nm.style.cssText = 'width:100%;text-align:center;font-weight:700'; nm.onchange = () => { LOCAL.P[s].name = str(nm.value, 16) || `Builder ${s + 1}`; schedule(); }; }
    else { nm = document.createElement('div'); nm.className = 'nm'; nm.textContent = r ? r.name : 'Free seat'; }
    d.append(nm);
    const role = document.createElement('div'); role.className = 'note';
    role.textContent = (G.mode === 'game' ? (s === 0 ? 'Builder' : 'Assistant') : SEATS[s].n) + (s === 0 && !LOCAL ? ' · host' : '');
    d.append(role);
    if (r && r.me && !LOCAL) { const y = document.createElement('span'); y.className = 'you'; y.textContent = 'you'; d.append(y); }
    seats.append(d);
  }
  $('hostCard').hidden = !amHost; $('guestCard').hidden = amHost;
  document.querySelectorAll('[data-mode]').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === G.mode));
  if (G.build && $('buildSel2').value !== G.build) $('buildSel2').value = G.build;
  $('modeNote').textContent = G.mode === 'game'
    ? 'Builders’ game: the builder sees the instructions and can only call words (BRICK! PLATE!) and point (THIS, THERE). The assistants see only the calls and a tray of parts, and fetch.'
    : 'Build together: the bags and sub-assemblies are shared out so you build at the same time, then hand over.';
  if (!amHost) {
    const b = BUILDS.find(d => d.id === G.build);
    if (mine.seat == null && Date.now() - joinedAt < 2500) $('guestH').textContent = 'Looking for the party…';
    else if (!G.host) $('guestH').textContent = Date.now() - joinedAt > 6000 ? 'No party found with that PIN.' : 'Looking for the party…';
    else $('guestH').textContent = `Waiting for ${G.host.name} to start`;
    $('guestP').textContent = G.host ? `${b ? b.title : G.build || ''} · ${G.mode === 'game' ? 'Builders’ game' : 'Build together'}` : (NET?.kind === 'bc' ? 'On this site only tabs in this browser can join. Check the PIN, or ask the host to open the page in the Claude app.' : '');
    if (!G.host && Date.now() - joinedAt < 7000) setTimeout(schedule, 1000);
  }
}

// ---------------------------------------------------------------- the plan: share the bags out
const bagOf = n => K.steps.bags.find(b => b.n === n);
function bagParts(b) {
  const a = asmOf(K, b.assembly); let n = 0;
  for (const s of a.steps) if (s.n >= b.from_step && s.n <= b.to_step) n += s.count + (s.custom ? s.custom.length : 0);
  return n;
}
// A main-build bag waits for the bag before it. A sub-assembly it joins in is needed only at the join
// step, so its holder can build up to there while someone else builds the sub-assembly.
const chainDeps = n => bagOf(n).after.filter(d => bagOf(d).assembly === 'a0');
const subBagOf = asm => K.steps.bags.find(b => b.assembly === asm)?.n;
const less = (a, b) => { for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] < b[i]; return false; };
function makePlan(K, seats) {
  const bags = K.steps.bags, dur = {}, free = {}, fin = {}, start = {}, plan = {};
  bags.forEach(b => dur[b.n] = 1 + bagParts(b)); seats.forEach(s => free[s] = 0);
  const left = new Set(bags.map(b => b.n)); let lastMain = null;
  while (left.size) {
    let best = null;
    for (const n of left) {
      const b = bagOf(n), deps = chainDeps(n); if (!deps.every(d => fin[d] != null)) continue;
      const ready = Math.max(0, ...deps.map(d => fin[d]));
      for (const s of seats) {
        const st = Math.max(free[s], ready), main = b.assembly === 'a0';
        const pref = main ? (lastMain === null || lastMain === s ? 0 : 2) : 1;   // the main build stays in one pair of hands if it can
        const key = [st, pref, s, n];
        if (!best || less(key, best.key)) best = {key, n, s, st};
      }
    }
    if (!best) break;   // a cycle cannot happen with steps.py's bags, but never loop forever
    plan[best.n] = best.s; start[best.n] = best.st; fin[best.n] = best.st + dur[best.n]; free[best.s] = fin[best.n]; left.delete(best.n);
    if (bagOf(best.n).assembly === 'a0') lastMain = best.s;
  }
  const ord = bags.map(b => b.n).sort((a, b) => start[a] - start[b] || a - b);
  return {plan, ord};
}
function bagPages(n) {
  const b = bagOf(n); const out = [];
  P.forEach((p, i) => {
    if ((p.kind === 'step' || p.kind === 'custom') && p.asm === b.assembly && p.step >= b.from_step && p.step <= b.to_step) out.push(i);
    else if (p.kind === 'merge' && b.assembly === 'a0' && asmOf(K, p.asm).merge?.bag === n) out.push(i);
  });
  return out;
}
const bagLabel = n => { const b = bagOf(n), a = asmOf(K, b.assembly); return a.kind === 'sub' ? `Bag ${n}: ${a.name}` : `Bag ${n}: main build`; };
const nameOf = s => G.roster[s]?.name || `Builder ${s + 1}`;

// ---------------------------------------------------------------- loading the build
let preloading = null;
function preload(id) {
  if (K && K.id === id) return Promise.resolve(K);
  if (preloading && preloading.id === id) return preloading.p;
  const p = loadKit(id, {motion: false, progress: s => { $('load').textContent = s; }}).then(k => {
    if (preloading?.id !== id) return k;
    K = k; P = pages(K);
    stage.S.children.filter(o => o.userData.kitRoot).forEach(o => stage.S.remove(o));
    K.root.userData.kitRoot = true; stage.S.add(K.root); lastAsm = null; shownKey = '';
    schedule(); return k;
  });
  preloading = {id, p}; return p;
}

// ---------------------------------------------------------------- play screen
const stage = new Stage($('stage'));
const closed = {};
let renders = 0;
let lastAsm = null, shownKey = '', kAt = {}, ack = {}, handoff = null, passTo = null, celebrated = false, target = null, blinkUntil = 0;
const viewDir = new THREE.Vector3(.85, .75, 1.1).normalize();

function showPage(gi, {animate = true, partial = null} = {}) {
  const p = P[gi]; const st = stateAt(K, P, gi);
  const added = arrange(K, p, st);
  const focus = p.kind === 'done' ? 'all' : p.kind === 'merge' ? 'a0' : p.asm;
  if (focus !== lastAsm) { stage.fit(focus === 'all' ? modelBox(K) : asmBox(K, focus), {dir: lastAsm ? null : viewDir, animate: !!lastAsm}); lastAsm = focus; }
  const a = p.asm ? asmOf(K, p.asm) : null; const isolate = a && a.kind === 'sub' && p.kind !== 'merge';
  $('frame').hidden = !isolate; $('frameL').textContent = isolate ? `${a.name}: build it on its own` : '';
  let anim = added;
  if (partial) {   // builders' game: only the parts fetched so far
    added.forEach((o, k) => o.visible = partial.placed.includes(k));
    anim = partial.fresh != null && added[partial.fresh] ? [added[partial.fresh]] : [];
  }
  animateIn(stage, K, animate ? anim : [], {merge: p.kind === 'merge'});
  return added;
}
function callout(p, holderOf) {
  const c = $('callout'); $('snote').textContent = '';
  if (!p || p.kind === 'done') { c.innerHTML = ''; return; }
  const a = asmOf(K, p.asm);
  if (p.kind === 'merge') {
    c.innerHTML = '';
    const sub = K.steps.bags.find(b => b.assembly === p.asm); const from = sub ? holderOf(sub.n) : null;
    $('snote').textContent = from != null && from !== actor ? `Join the ${a.name.toLowerCase()} from ${nameOf(from)} to the main build.` : `Join the ${a.name.toLowerCase()} to the main build.`;
    return;
  }
  if (p.kind === 'custom') { c.innerHTML = p.s.custom.map(n => `<div class="p"><b>1x</b><div class="ph"></div>${esc(n)}</div>`).join(''); $('snote').textContent = 'Magenta: a custom part, not a LEGO part.'; return; }
  c.innerHTML = p.s.parts.map(q => { const src = partThumb(K, q.id, q.color); return `<div class="p"><b>${q.qty}x</b>${src ? `<img src="${src}" alt="">` : '<div class="ph"></div>'}${esc(partName(q.desc, q.id))}${q.color_name ? `<br>${esc(q.color_name)}` : ''}</div>`; }).join('');
  if (p.s.sub?.length) $('snote').textContent = 'Place the finished sub-model.';
}
// Re-rendering happens whenever anyone's state arrives, so only swap DOM that actually changed:
// a button that is replaced under a finger loses the tap.
function swap(target, fill) {
  const tmp = document.createElement('div'); fill(tmp);
  if (tmp.innerHTML === target.innerHTML && target.childNodes.length) return false;
  target.replaceChildren(...tmp.childNodes); return true;
}
function card(build) {   // build(box) fills the overlay card; null hides it
  if (!build) { $('over').hidden = true; $('overBox').replaceChildren(); return; }
  swap($('overBox'), build); $('over').hidden = false;
}
const el = (tag, txt, cls) => { const e = document.createElement(tag); if (txt != null) e.textContent = txt; if (cls) e.className = cls; return e; };
const btn = (txt, cls, fn) => { const b = el('button', txt, cls); b.onclick = fn; return b; };

function crew() {
  const c = $('crew'); c.innerHTML = '';
  for (const s of (G.crew.length ? G.crew : Object.keys(G.roster).map(Number))) { const a = ava(s, nameOf(s), 'sm' + (G.roster[s] ? ' on' : '')); a.title = nameOf(s) + (G.roster[s] ? '' : ' (not here)'); c.append(a); }
}
function progress() {
  const pr = $('prog'); pr.innerHTML = '';
  if (G.mode === 'game') {
    const steps = P.filter(p => p.kind !== 'done').length, at = G.game?.done ? steps : (G.game?.gi ?? 0);
    const i = el('i'); i.style.flex = '1'; const b = el('b'); b.style.width = `${at / steps * 100}%`; b.style.background = SEATS[0].c; i.append(b); pr.append(i);
    pr.setAttribute('aria-label', `Step ${at} of ${steps}`); return;
  }
  let doneN = 0;
  for (const n of G.ord) {
    const s = G.plan[n], i = el('i'); i.style.flex = String(Math.max(1, bagParts(bagOf(n)))); i.title = `${bagLabel(n)} · ${nameOf(s)}`;
    const bg = el('s'); bg.style.background = SEATS[s].c; i.append(bg);
    const b = el('b'); b.style.background = SEATS[s].c;
    const at = G.roster[s]?.p.at; const f = G.done[n] ? 1 : at && at.bag === n ? (at.k + 1) / (at.of + 1) : 0;
    b.style.width = `${f * 100}%`; i.append(b); pr.append(i); if (G.done[n]) doneN++;
  }
  pr.setAttribute('aria-label', `${doneN} of ${G.ord.length} bags done`);
}

function render() {
  renders++;
  derive();
  // my seat clashed with an earlier builder: take another
  if (!LOCAL && mine.seat != null && !mine.host && G.clash && !G.started) { mine.seat = null; commit(); setTimeout(pickSeat, 300 + Math.random() * 700); }
  if ($('party').hidden && $('play').hidden) return;
  if (G.build && (!K || K.id !== G.build)) preload(G.build);
  if (!G.started || !K || K.id !== G.build) { $('party').hidden = false; $('play').hidden = true; $('foot').hidden = false; renderParty(); if (G.started) $('guestH').textContent = 'Loading the build…'; return; }
  $('party').hidden = true; $('play').hidden = false; $('foot').hidden = true; $('load').hidden = true;
  stage.size();
  const me = LOCAL ? actor : mine.seat;
  if (!LOCAL && (me == null || !G.crew.includes(me))) { watch(); return; }
  $('ttl').textContent = K.info.title || K.id; crew(); progress();
  if (G.mode === 'game') return game();
  together();
}

// ---------- build together
function holderOf(n) { return G.plan[n]; }
// a builder's current bag: the first of theirs that can go on; if one is stuck at a join step and they
// also hold the sub-assembly it waits for (or any other ready bag), they work on that meanwhile
function curBag(s) {
  const todo = G.ord.filter(n => G.plan[n] === s && !G.done[n]);
  return todo.find(n => chainDeps(n).every(d => G.done[d]) && joinWait(n) == null) ?? todo[0];
}
function joinWait(n) {   // the sub-assembly a bag is waiting for at its current page, if any
  const pg = bagPages(n), p = P[pg[Math.min(kAt[n] || 0, pg.length - 1)]];
  if (p && p.kind === 'merge') { const sb = subBagOf(p.asm); if (sb != null && !G.done[sb]) return sb; }
  return null;
}
const canGo = s => { const n = curBag(s); return n != null && chainDeps(n).every(d => G.done[d]) && joinWait(n) == null; };
function localTurn() {   // keep the device with whoever can carry on, else the next builder who can
  if (canGo(actor)) return actor;
  const ready = G.crew.filter(canGo).sort((a, b) => G.ord.indexOf(curBag(a)) - G.ord.indexOf(curBag(b)));
  return ready.length ? ready[0] : actor;
}
function together() {
  $('gameSide').hidden = true; $('assist').hidden = true; $('stage').hidden = false; $('side').hidden = false;
  const all = G.ord.length && G.ord.every(n => G.done[n]);
  if (LOCAL && !all && !handoff) {   // whose turn on the one device?
    const s = localTurn();
    if (s !== actor && passTo !== s) passTo = s;
    if (passTo != null) {
      const who = passTo, n = curBag(who);
      $('sub').textContent = `Next: ${nameOf(who)}`;
      return card(b => { b.append(ava(who, nameOf(who)), el('h2', `Pass to ${nameOf(who)}`), el('p', `${bagLabel(n)} is theirs.`, 'note'), btn(`I'm ${nameOf(who)}`, 'primary', () => { actor = who; passTo = null; shownKey = ''; schedule(); })); });
    }
  }
  const s = LOCAL ? actor : mine.seat;
  $('sub').textContent = `${nameOf(s)} · ${SEATS[s].n}`;
  if (all) return finish();
  if (handoff) {   // just finished a sub-assembly: give it to whoever joins it in
    const a = asmOf(K, bagOf(handoff).assembly); const to = holderOf(a.merge?.bag);
    return card(b => {
      if (to != null && to !== s) b.append(ava(to, nameOf(to)), el('h2', `Give your ${a.name.toLowerCase()} to ${nameOf(to)}`), el('p', `${nameOf(to)} joins it into the main build in Bag ${a.merge.bag}.`, 'note'));
      else b.append(ava(s, nameOf(s)), el('h2', `Keep your ${a.name.toLowerCase()}`), el('p', `You join it into the main build yourself${a.merge?.bag ? ` in Bag ${a.merge.bag}` : ''}.`, 'note'));
      b.append(btn(to != null && to !== s ? 'Handed over' : 'OK', 'primary', () => { handoff = null; shownKey = ''; schedule(); }));
    });
  }
  const mineB = G.ord.filter(n => G.plan[n] === s), todo = mineB.filter(n => !G.done[n]);
  if (!todo.length) {
    stage.clearTweens(); showPage(P.length - 1, {animate: false}); shownKey = '';
    return card(b => {
      if (mineB.length) b.append(ava(s, nameOf(s)), el('h2', 'Your bags are done'), el('p', 'Still building:', 'note'));
      else b.append(ava(s, nameOf(s)), el('h2', 'No bag for you this time'), el('p', `This build only splits into ${G.ord.length} bags, and most follow one another. Be the parts finder: help the others find their pieces.`, 'note'), el('p', 'Still building:', 'note'));
      for (const n of G.ord.filter(n => !G.done[n])) b.append(waitRow(n));
    });
  }
  const n = curBag(s), bag = bagOf(n);
  const blocked = chainDeps(n).filter(d => !G.done[d]);
  if (blocked.length) {
    const d = blocked[0], who = G.plan[d];
    setAt(null);
    return card(b => { b.append(ava(who, nameOf(who)), el('h2', `Waiting for ${nameOf(who)} to finish Bag ${d}`), el('p', `Your next bag, ${bagLabel(n)}, needs it first.`, 'note'), waitRow(d)); });
  }
  // the main build was last in someone else's hands
  const prevMain = bag.assembly === 'a0' ? G.ord.filter(m => bagOf(m).assembly === 'a0' && m < n).pop() : null;
  if (prevMain != null && G.plan[prevMain] !== s && !ack[n]) {
    const from = G.plan[prevMain];
    return card(b => { b.append(ava(from, nameOf(from)), el('h2', `Get the main build from ${nameOf(from)}`), el('p', `You carry on with ${bagLabel(n)}.`, 'note'), btn('Got it', 'primary', () => { ack[n] = true; shownKey = ''; schedule(); })); });
  }
  const pg = bagPages(n); let k = Math.min(kAt[n] || 0, pg.length - 1);
  const jw = joinWait(n);
  if (jw != null) {   // at the join step: the sub-assembly is not finished yet
    const who = G.plan[jw], a = asmOf(K, bagOf(jw).assembly);
    setAt({bag: n, k, of: pg.length - 1});
    return card(b => { b.append(ava(who, nameOf(who)), el('h2', `Waiting for ${nameOf(who)}'s ${a.name.toLowerCase()}`), el('p', `You join it into the main build at this step.`, 'note'), waitRow(jw), btn('Back a step', '', () => { kAt[n] = Math.max(0, k - 1); schedule(); })); });
  }
  card(null);
  const key = `t${n}:${k}`;
  setAt({bag: n, k, of: pg.length - 1});
  const a = asmOf(K, bag.assembly);
  $('bag').innerHTML = ''; $('bag').append(ava(s, nameOf(s), 'sm'), el('span', `Bag ${n}${a.kind === 'sub' ? ` · ${a.name}` : ''} · ${k + 1} of ${pg.length}`));
  $('stepno').innerHTML = `${P[pg[k]].n}<small>${P[pg[k]].kind === 'merge' ? 'join' : `of ${P.length - 1}`}</small>`;
  $('prev').hidden = false; $('next').hidden = false; $('prev').disabled = k === 0; $('next').disabled = false;
  $('next').setAttribute('aria-label', k === pg.length - 1 ? 'Finish this bag' : 'Next step');
  callout(P[pg[k]], holderOf);
  if (key !== shownKey) { const fwd = shownKey.startsWith(`t${n}:`) && +shownKey.split(':')[1] < k; showPage(pg[k], {animate: fwd || !shownKey.startsWith(`t${n}:`)}); shownKey = key; }
  $('next').onclick = () => {
    if (k < pg.length - 1) { kAt[n] = k + 1; schedule(); return; }
    pres(s).done = [...new Set([...(pres(s).done || []), n])]; kAt[n] = 0;
    if (a.kind === 'sub') handoff = n;
    setAt(null); shownKey = ''; commit();
  };
  $('prev').onclick = () => { if (k > 0) { kAt[n] = k - 1; schedule(); } };
}
function setAt(at) {
  const s = LOCAL ? actor : mine.seat; const p = pres(s); if (!p) return;
  const same = JSON.stringify(p.at || null) === JSON.stringify(at);
  if (!same) { p.at = at; if (NET) NET.set({...mine}); }
}
function waitRow(n) {
  const who = G.plan[n], at = G.roster[who]?.p.at;
  const row = el('div'); row.style.cssText = 'display:flex;gap:10px;align-items:center;width:100%;text-align:left';
  const t = el('div'); t.style.flex = '1';
  t.append(el('div', `${nameOf(who)}: ${bagLabel(n)}`));
  const mini = el('div', null, 'mini'); const i = el('i'); i.style.background = SEATS[who].c;
  i.style.width = `${at && at.bag === n ? (at.k + 1) / (at.of + 1) * 100 : 0}%`; mini.append(i); t.append(mini);
  row.append(ava(who, nameOf(who), 'sm'), t); return row;
}
function finish() {
  stage.clearTweens(); if (shownKey !== 'done') { lastAsm = null; showPage(P.length - 1, {animate: false}); shownKey = 'done'; }
  $('stepno').innerHTML = ''; $('prev').hidden = true; $('next').hidden = true; $('frame').hidden = true;
  $('callout').innerHTML = ''; $('bag').innerHTML = ''; $('snote').textContent = '';
  $('sub').textContent = 'Finished';
  if (!celebrated) { celebrated = true; confetti(); }
  if (closed.fin) return card(null);
  card(b => {
    b.append(el('h2', 'Built together!'));
    const row = el('div'); row.style.cssText = 'display:flex;gap:8px;justify-content:center';
    for (const s of G.crew) row.append(ava(s, nameOf(s), 'sm'));
    b.append(row);
    if (G.mode === 'game') b.append(el('p', `${G.game.calls} calls, ${G.game.wrong} wrong fetches.`, 'note'));
    else b.append(el('p', `${K.steps.parts_total + (K.info.custom || []).length} pieces in ${G.ord.length} bags.`, 'note'));
    const a = el('a', K.info.static ? 'See it in 3D' : 'Watch it run (simulation)', 'btn primary'); a.href = K.info.static ? `index.html#build/${K.id}` : `index.html#test/${K.id}`;
    const close = btn('Look at it', '', () => { closed.fin = true; card(null); });
    b.append(a, close);
  });
}
function watch() {   // joined after the start: follow along
  $('ttl').textContent = K.info.title || K.id; crew(); progress();
  $('sub').textContent = 'Watching (joined after the start)';
  $('side').hidden = true; $('prev').hidden = $('next').hidden = true;
  if (shownKey !== 'watch') { showPage(P.length - 1, {animate: false}); shownKey = 'watch'; }
  if (closed.watch) return card(null);
  card(b => { b.append(el('h2', 'This party has started'), el('p', 'You can watch the shared progress. Join the next one from the start to get a seat.', 'note'), btn('Close', '', () => { closed.watch = true; card(null); })); });
}

// ---------- the builders' game (Wittgenstein, Philosophical Investigations §2)
function firstStepPage(after) { for (let i = after + 1; i < P.length; i++) if (P[i].kind !== 'done') return i; return P.length - 1; }
const keyOf = o => `${(o.name || '').toLowerCase()}|${o.userData.colorCode}`;
const descOf = new Map();
function descFor(key) {
  if (!descOf.size) for (const q of inventory(K)) descOf.set(`${String(q.id).toLowerCase()}|${q.color}`, q);
  return descOf.get(key) || null;
}
function stepObjs(gi) { const p = P[gi]; if (!p || p.kind !== 'step') return []; const kids = K.linkParts[asmOf(K, p.asm).link]; return kids.slice(p.s.start, p.s.start + p.s.count); }
function judge() {   // run by the builder's device only
  const h = pres(0), g = h.game; if (!g || !g.call || (g.res && g.res.seq === g.call.seq)) return false;
  const f = G.roster[g.call.to]?.p.fetch; if (!f || f.seq !== g.call.seq) return false;
  const objs = stepObjs(g.gi); const left = objs.map((o, k) => k).filter(k => !g.placed.includes(k));
  const tgt = left[0]; const want = left.filter(k => keyOf(objs[k]) === f.part).sort((a, b) => (a === tgt ? -1 : 0) - (b === tgt ? -1 : 0));
  const ok = want.length > 0;
  g.res = {seq: g.call.seq, ok, part: f.part, by: g.call.to};
  if (ok) { g.placed = [...g.placed, want[0]]; g.fresh = want[0]; } else g.wrong++;
  return true;
}
const glog = [];
function logLine(t) { glog.push(t); const l = $('gamelog'); l.innerHTML = ''; for (const x of glog.slice(-8)) l.append(el('li', x)); l.scrollTop = l.scrollHeight; }
let lastRes = 0;
function game() {
  const g = G.game; if (!g) return;
  const me = LOCAL ? actor : mine.seat;
  // the builder's device judges fetches and owns the game state
  if ((LOCAL || mine.host) && judge()) { commit(); return; }
  if (g.res && g.res.seq !== lastRes) {
    lastRes = g.res.seq; const q = descFor(g.res.part);
    logLine(`${nameOf(g.res.by)} brought ${q ? partName(q.desc, q.id) : 'a part'}: ${g.res.ok ? 'right' : 'not that one'}`);
  }
  $('sCalls').textContent = g.calls; $('sWrong').textContent = g.wrong;
  $('sPlaced').textContent = P.slice(0, g.gi).reduce((n, p) => n + (p.kind === 'step' ? p.s.count : 0), 0) + g.placed.length;
  if (g.done) return finish();
  // one device: hand it over to whoever must act now
  if (LOCAL) {
    const want = g.call && !(g.res && g.res.seq === g.call.seq) ? g.call.to : 0;
    if (want !== actor && passTo !== want) passTo = want;
    if (passTo != null) {
      const who = passTo;
      $('sub').textContent = `Next: ${nameOf(who)}`;
      $('assist').hidden = true; $('stage').hidden = false; $('side').hidden = false;
      return card(b => { b.append(ava(who, nameOf(who)), el('h2', `Pass to ${nameOf(who)}`), el('p', who === 0 ? 'The builder looks at the instructions.' : 'Assistants: no peeking at the builder’s screen.', 'note'), btn(`I'm ${nameOf(who)}`, 'primary', () => { actor = who; passTo = null; shownKey = ''; schedule(); })); });
    }
  }
  card(null);
  if (me === 0) return gameBuilder(g); else return gameAssistant(g, me);
}
function gameBuilder(g) {
  $('assist').hidden = true; $('stage').hidden = false; $('side').hidden = false; $('gameSide').hidden = false;
  $('sub').textContent = `${nameOf(0)} · builder`;
  const p = P[g.gi]; const objs = stepObjs(g.gi);
  const left = objs.map((o, k) => k).filter(k => !g.placed.includes(k));
  const stepDone = p.kind !== 'step' || !left.length;
  $('bag').innerHTML = ''; $('bag').append(ava(0, nameOf(0), 'sm'), el('span', p.kind === 'step' ? `Step ${p.n}: ${g.placed.length} of ${objs.length} placed` : p.kind === 'merge' ? `Step ${p.n}: join` : `Step ${p.n}`));
  $('stepno').innerHTML = `${p.n}<small>of ${P.length - 1}</small>`;
  callout(p, holderOf);
  const key = `g${g.gi}:${g.placed.join(',')}`;
  if (key !== shownKey) {
    const fresh = shownKey.startsWith(`g${g.gi}:`) ? g.fresh : null;
    const added = showPage(g.gi, {animate: !shownKey.startsWith(`g${g.gi}:`) ? p.kind === 'merge' : true, partial: p.kind === 'step' ? {placed: g.placed, fresh} : null});
    shownKey = key; target = p.kind === 'step' && left.length ? added[left[0]] : null;
  }
  // the call pad: the words of the whole build, so the builder has to choose
  const words = WORDS.filter(w => inventory(K).some(q => callWord(q.desc) === w));
  const pending = g.call && !(g.res && g.res.seq === g.call.seq);
  swap($('pad'), pad => {
    for (const w of words) pad.append(btn(w, '', () => call(w)));
    const tThis = btn('THIS', 'deixis', () => point('this')), tThere = btn('THERE', 'deixis', () => point('there'));
    tThis.title = 'Point at the part you mean: the assistant sees its outline'; tThere.title = 'Point at where it goes on the model';
    pad.append(tThis, tThere);
    [...pad.children].forEach(b => b.disabled = stepDone || pending && !b.classList.contains('deixis'));
    tThis.disabled = tThere.disabled = !g.call || stepDone;
  });
  const assistants = G.crew.filter(s => s !== 0);
  $('gcue').textContent = stepDone ? (g.gi >= firstStepPage(g.gi) && firstStepPage(g.gi) === P.length - 1 && p.kind !== 'merge' ? 'Last step done: tap › to finish.' : 'Step done. Tap › for the next one.')
    : pending ? `${nameOf(g.call.to)} is fetching: “${g.call.word}!”` : `Call out a word for the blinking part. ${assistants.length > 1 ? `${nameOf(assistants[g.calls % assistants.length])} fetches next.` : ''}`;
  $('prev').hidden = true; $('next').hidden = false; $('next').disabled = !stepDone;
  $('next').onclick = () => {
    const h = pres(0), gg = h.game; const nx = firstStepPage(gg.gi);
    if (nx >= P.length - 1 || P[nx].kind === 'done') gg.done = true; else { gg.gi = nx; gg.placed = []; gg.call = null; gg.res = null; gg.fresh = null; }
    shownKey = ''; commit();
  };
}
function call(word) {
  const h = pres(0), g = h.game; const assistants = G.crew.filter(s => s !== 0); if (!assistants.length) return;
  const to = assistants[g.calls % assistants.length];
  g.calls++; g.call = {seq: (g.call?.seq || 0) + 1, word, to, hint: null, there: false};
  logLine(`${nameOf(0)}: “${word}!” (to ${nameOf(to)})`);
  commit();
}
function point(which) {
  const h = pres(0), g = h.game; if (!g.call || !target) return;
  if (which === 'this') { g.calls++; g.call = {...g.call, seq: g.call.seq + 1, hint: keyOf(target)}; logLine(`${nameOf(0)}: “THIS!” (points at the part)`); }
  else { g.call = {...g.call, there: true}; blinkUntil = performance.now() + 1600; logLine(`${nameOf(0)}: “THERE!” (points at the model)`); }
  commit();
}
stage.ticks.push(now => {   // the part the builder means blinks; THERE makes it blink fast
  if (!target || G?.mode !== 'game' || $('play').hidden) return;
  const fast = now < blinkUntil; target.visible = Math.floor(now / (fast ? 140 : 480)) % 2 === 0;
});
function gameAssistant(g, me) {
  $('stage').hidden = true; $('side').hidden = true; $('assist').hidden = false;
  $('sub').textContent = `${nameOf(me)} · assistant`;
  const box = $('assist'); const sc = box.scrollTop; swap(box, box => {
  const mineCall = g.call && g.call.to === me;
  const answered = g.res && g.call && g.res.seq === g.call.seq;
  const myF = G.roster[me]?.p.fetch;
  const head = el('div', null, 'head');
  head.append(ava(0, nameOf(0)), el('div', g.call ? `${nameOf(0)} calls${mineCall ? ' you' : ` ${nameOf(g.call.to)}`}:` : `${nameOf(0)} is looking at the instructions…`, 'note'));
  const heard = el('div', g.call ? g.call.word + '!' : '…'); heard.id = 'heard'; if (!mineCall) heard.style.opacity = '.35'; head.append(heard);
  if (g.call?.hint && mineCall) { const q = descFor(g.call.hint); const src = q && partThumb(K, q.id, q.color); if (src) { const i = el('img', null, 'sil'); i.src = src; i.alt = 'The shape the builder points at'; head.append(el('div', '“THIS”: the builder points at this shape', 'note'), i); } }
  if (g.call?.there && mineCall) head.append(el('div', '“THERE!”: the builder points at the model', 'note'));
  if (answered && g.res.by === me) head.append(el('div', g.res.ok ? 'Right! It went in.' : 'Not that one. Wait for the next call.', 'note'));
  else if (mineCall && myF && myF.seq === g.call.seq) head.append(el('div', 'Brought. The builder is checking…', 'note'));
  else if (mineCall) head.append(el('div', 'Fetch it from the tray.', 'note'));
  box.append(head);
  const tray = el('div'); tray.id = 'tray';
  const canPick = mineCall && !answered && !(myF && myF.seq === g.call.seq);
  for (const q of inventory(K)) {
    const src = partThumb(K, q.id, q.color);
    const b = btn('', '', () => { const p = pres(me); p.fetch = {seq: g.call.seq, part: `${String(q.id).toLowerCase()}|${q.color}`}; commit(); });
    if (src) { const i = el('img'); i.src = src; i.alt = ''; b.append(i); } else b.append(el('div', null, 'ph'));
    b.append(el('span', partName(q.desc, q.id) + (q.color_name ? ` · ${q.color_name}` : '')));
    b.disabled = !canPick; tray.append(b);
  }
  box.append(tray); });
  box.scrollTop = sc;
}

// ---------------------------------------------------------------- confetti
function confetti() {
  if (reduce) return;
  const c = $('confetti'); c.hidden = false; const x = c.getContext('2d');
  const W = c.width = innerWidth * devicePixelRatio, H = c.height = innerHeight * devicePixelRatio;
  const cols = SEATS.map(s => s.c).concat(['#ffffff']);
  const ps = Array.from({length: 160}, () => ({x: Math.random() * W, y: -Math.random() * H * .5, vx: (Math.random() - .5) * 4, vy: 3 + Math.random() * 5, r: Math.random() * 6, w: 6 + Math.random() * 8, c: cols[Math.floor(Math.random() * cols.length)]}));
  const t0 = performance.now();
  const f = now => {
    x.clearRect(0, 0, W, H);
    for (const p of ps) { p.x += p.vx; p.y += p.vy * devicePixelRatio; p.r += .1; x.save(); x.translate(p.x, p.y); x.rotate(p.r); x.fillStyle = p.c; x.fillRect(-p.w / 2, -p.w / 4, p.w, p.w / 2); x.restore(); }
    if (now - t0 < 3500) requestAnimationFrame(f); else { x.clearRect(0, 0, W, H); c.hidden = true; }
  };
  requestAnimationFrame(f);
}

// ---------------------------------------------------------------- start
buildsReady.then(() => { const id = location.hash.slice(1); if (BUILDS.some(d => d.id === id)) preload(id); });
window.TOGETHER = {get G() { return G; }, get K() { return K; }, get actor() { return actor; }, get mine() { return mine; }, get NET() { return NET; }, get renders() { return renders; }};
