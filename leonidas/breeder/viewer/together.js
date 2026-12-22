import qrcode from './lib/qrcode/qrcode.mjs';
import {faceMarkup, setMouth, smallFace, brickSmile, BRICK_CSS} from './face.js';
// together.js: Build Together (shared build, split into bags and sub-assemblies) and the builders' game
// (Wittgenstein, Philosophical Investigations §2), for 1 to 4 builders.
// Transport, in order: the Claude artifact "room" (everyone who has the page open in the Claude app),
// else PeerJS (any phones: the free PeerJS server introduces them, then WebRTC phone to phone),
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
  const want = location.hash.slice(1);
  PICK.build = BUILDS.some(d => d.id === want) ? want : (b[0] && b[0].id);
  drawCarousel();
  return b;
}).catch(() => []);

// ---------------------------------------------------------------- transports
// The room capability may resolve late or to null: never block on it.
let roomNS = null;
const roomP = (async () => { try { return window.claude?.use ? await window.claude.use('room') : null; } catch { return null; } })();
roomP.then(r => { roomNS = r; if (r && !$('join').hidden) listParties(); });
const timeout = (p, ms) => Promise.race([p, new Promise(ok => setTimeout(() => ok(null), ms))]);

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


// PeerJS: phones find each other through the free PeerJS server, then talk directly (WebRTC). The host's
// browser is the hub: it relays everyone's presence. ?peer=host:port points at another PeerJS server (tests).
let peerLib = null;
function loadPeer() {
  if (window.Peer) return Promise.resolve(true);
  return peerLib ||= new Promise(ok => { const s = document.createElement('script'); s.src = 'lib/peerjs/peerjs.min.js'; s.onload = () => ok(!!window.Peer); s.onerror = () => ok(false); document.head.append(s); });
}
function peerOpts() { const q = new URLSearchParams(location.search).get('peer'); if (q) { const [h, p] = q.split(':'); return {host: h, port: +p || 9000, path: '/', secure: false, debug: 0}; } return {debug: 0}; }
const HUB = pin => 'gumball-bt-' + pin;
class PeerNet {
  static async open(pin, host) {
    if (!await loadPeer()) return null;
    return new Promise(ok => {
      let done = false; const fin = v => { if (!done) { done = true; ok(v); } };
      let pe; try { pe = host ? new Peer(HUB(pin), peerOpts()) : new Peer(peerOpts()); } catch { return fin(null); }
      const t = setTimeout(() => { try { pe.destroy(); } catch {} fin(null); }, 8000);
      pe.on('open', () => { clearTimeout(t); fin(new PeerNet(pe, pin, host)); });
      pe.on('error', e => { if (!done) { clearTimeout(t); try { pe.destroy(); } catch {} fin(e && e.type === 'unavailable-id' ? 'taken' : null); } });
    });
  }
  constructor(pe, pin, host) {
    this.kind = 'peer'; this.pe = pe; this.host = host; this.mine = {}; this.peers = new Map(); this.conns = new Set(); this.cb = null; this.list = [];
    if (host) {
      pe.on('connection', c => {
        c.on('open', () => { this.conns.add(c); this.push(); });
        c.on('data', m => { if (m && typeof m.id === 'string' && m.id.length < 40 && m.p && typeof m.p === 'object') { this.peers.set(m.id, {p: m.p, c}); this.push(); } });
        c.on('close', () => { this.conns.delete(c); for (const [id, v] of this.peers) if (v.c === c) this.peers.delete(id); this.push(); });
      });
      this.iv = setInterval(() => this.push(), 2500);
    } else {
      this.pin = pin; this.dial();
      pe.on('error', e => { if (e && e.type === 'peer-unavailable') { this.nohost = !this.everHost; this.emit(); } });
      // keep trying: the host may be reloading, or a phone may have slept
      this.iv = setInterval(() => { if (this.c && this.c.open) this.send(); else if (Date.now() - this.dialed > 4000) this.dial(); }, 3000);
    }
    pe.on('disconnected', () => { if (!this.gone) try { pe.reconnect(); } catch {} });
  }
  dial() {
    if (this.pe.disconnected) { try { this.pe.reconnect(); } catch {} }
    this.dialed = Date.now();
    try { if (this.c) this.c.close(); } catch {}
    const c = this.c = this.pe.connect(HUB(this.pin), {reliable: true});
    c.on('open', () => { this.everHost = true; this.nohost = false; this.send(); });
    c.on('data', m => { if (c === this.c && m && Array.isArray(m.list)) { this.list = m.list.slice(0, 8); this.emit(); } });
    c.on('close', () => { if (c === this.c) { this.list = []; this.emit(); } });
  }
  on(cb) { this.cb = cb; }
  set(obj) { this.mine = obj; if (this.host) this.push(); else { this.send(); this.emit(); } }
  send() { if (this.c && this.c.open) this.c.send({id: myId, p: this.mine}); }
  push() { const list = [{id: myId, p: this.mine}, ...[...this.peers].map(([id, v]) => ({id, p: v.p}))]; for (const c of this.conns) if (c.open) c.send({list}); this.list = list; this.emit(); }
  emit() { if (!this.cb) return; this.cb([{id: myId, me: true, presence: this.mine}, ...this.list.filter(x => x && x.id !== myId).map(x => ({id: String(x.id), me: false, presence: x.p}))]); }
  leave() { this.gone = true; clearInterval(this.iv); try { this.pe.destroy(); } catch {} }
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
const SAVE = 'bt-session';
function save() { try { if (!LOCAL && PIN && mine.seat != null) localStorage.setItem(SAVE, JSON.stringify({t: Date.now(), mine})); } catch {} }
function saved() { try { const x = JSON.parse(localStorage.getItem(SAVE) || 'null'); return x && Date.now() - x.t < 3 * 3600e3 && x.mine && /^\d{6}$/.test(x.mine.pin) ? x : null; } catch { return null; } }
function forget() { try { localStorage.removeItem(SAVE); } catch {} }
function commit() {
  save();
  if (NET) NET.set({...mine});
  schedule();
}
// a background tab gets no animation frames, but a host's tab must still answer: fall back to a timer
function schedule() { if (rq) return; const go = () => { rq = 0; render(); }; rq = document.hidden ? setTimeout(go, 30) : requestAnimationFrame(go); }
function onPeers(list) { PEERS = list; schedule(); }

// ---------------------------------------------------------------- lobby: one screen at a time, no scrolling, big buttons
const FUN = ['Rocket', 'Whale', 'Bee', 'Frog'];
const funName = s => `${SEATS[s].n} ${FUN[s]}`;
const PICK = {build: null, mode: 'together', n: 3, local: false};
const SCREENS = ['intro', 'pick', 'join', 'party', 'play'];
function screen(id) { for (const s of SCREENS) $(s).hidden = s !== id; }
function newPin() { const a = new Uint32Array(1); crypto.getRandomValues(a); return String(100000 + a[0] % 900000); }
const joinLink = pin => location.origin + location.pathname + '#join/' + pin;

async function connect(pin, host) {
  PIN = pin; NET = null;
  const r = roomNS || await timeout(roomP, 2500);
  if (r && r.join) { try { const nr = await r.join('bt-' + pin); NET = new RoomNet(nr, onPeers); } catch { NET = null; } }
  if (!NET) { const p = await PeerNet.open(pin, host); if (p === 'taken') return 'taken'; if (p) { NET = p; p.on(onPeers); } }
  if (!NET) NET = new BCNet(pin, onPeers);
  return NET.kind;
}
function netNotes() {
  if (!NET || LOCAL) { $('netNote2').textContent = ''; return; }
  $('netNote2').textContent = NET.kind === 'room' ? 'Connected in the Claude app: friends who open this page can tap Join and pick your party.'
    : NET.kind === 'peer' ? 'Friends can join from any phone: scan the code or send the link. (Phones find each other through the free PeerJS service; the building itself goes phone to phone.)'
    : 'No connection helper reached, so only other tabs in this browser can join. For friends in the room, go back and choose “One phone? Take turns”.';
}

// ---- intro
$('goStart').onclick = () => { PICK.local = false; openPick(); };
$('goJoin').onclick = () => { screen('join'); typed = ''; drawDigits(); $('joinErr').textContent = ''; listParties(); };
$('goLocal').onclick = () => { PICK.local = true; openPick(); };
document.querySelectorAll('[data-back]').forEach(b => b.onclick = () => screen('intro'));

// ---- pick a machine
function openPick() {
  screen('pick');
  $('countRow').hidden = !PICK.local;
  $('makeParty').querySelector('b').textContent = PICK.local ? 'Start building' : 'Make the party';
  const sel = $('carousel').querySelector('[aria-selected=true]'); if (sel) sel.scrollIntoView({inline: 'center', block: 'nearest'});
}
function drawCarousel() {
  const c = $('carousel'); c.innerHTML = '';
  for (const d of BUILDS) {
    const b = document.createElement('button'); b.setAttribute('role', 'option'); b.dataset.id = d.id;
    const im = document.createElement('img'); im.alt = ''; if (d.thumb) im.src = d.thumb;
    b.append(im, el('b', d.title), el('small', `${d.pieces} pieces · ${d.steps} steps`));
    b.onclick = () => { PICK.build = d.id; markPick(); preload(d.id); };
    c.append(b);
  }
  markPick();
}
function markPick() { for (const b of $('carousel').children) b.setAttribute('aria-selected', b.dataset.id === PICK.build); }
document.querySelectorAll('[data-m]').forEach(b => b.onclick = () => { PICK.mode = b.dataset.m; document.querySelectorAll('[data-m]').forEach(x => x.setAttribute('aria-pressed', x === b)); });
document.querySelectorAll('[data-n]').forEach(b => b.onclick = () => { PICK.n = +b.dataset.n; document.querySelectorAll('[data-n]').forEach(x => x.setAttribute('aria-pressed', x === b)); });
$('makeParty').onclick = async () => {
  const mk = $('makeParty'); mk.disabled = true;
  try {
    if (PICK.local) {   // one phone: straight into the build
      PIN = 'local'; LOCAL = {n: PICK.n, P: []};
      for (let s = 0; s < PICK.n; s++) LOCAL.P.push({v: 1, pin: PIN, seat: s, name: funName(s), host: s === 0, done: [], ...(s === 0 ? {build: PICK.build, mode: PICK.mode, started: false} : {})});
      actor = 0; screen('party'); renderParty(); await start(); return;
    }
    mk.querySelector('b').textContent = 'Making your party…';
    let k = 'taken';
    for (let i = 0; i < 4 && k === 'taken'; i++) k = await connect(newPin(), true);
    mine = {v: 1, pin: PIN, seat: 0, name: funName(0), host: true, build: PICK.build, mode: PICK.mode, started: false, done: []};
    if (NET.kind === 'room') try { roomNS.presence({party: {pin: PIN, name: mine.name, build: PICK.build}}); } catch {}
    joinedAt = Date.now(); screen('party'); netNotes(); drawShare(); commit(); preload(PICK.build);
  } finally { mk.disabled = false; mk.querySelector('b').textContent = PICK.local ? 'Start building' : 'Make the party'; }
};

// ---- join: big number pad, or tap a party nearby (Claude app), or open a shared link
let typed = '';
function drawDigits() { [...$('digits').children].forEach((d, i) => { d.textContent = typed[i] || ''; d.classList.toggle('on', i === typed.length - 1); }); }
function key(k) {
  $('joinErr').textContent = '';
  if (k === 'del') typed = typed.slice(0, -1); else if (/^\d$/.test(k) && typed.length < 6) typed += k;
  drawDigits();
  if (typed.length === 6) setTimeout(() => doJoin(typed), 250);
}
$('keys').onclick = async e => {
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.k === 'paste') { try { const t = (await navigator.clipboard.readText()).match(/\d{6}/); if (t) { typed = ''; for (const c of t[0]) key(c); } else $('joinErr').textContent = 'No code on the clipboard.'; } catch { $('joinErr').textContent = 'Paste is not allowed here: type the code.'; } return; }
  key(b.dataset.k || b.textContent);
};
addEventListener('keydown', e => { if ($('join').hidden) return; if (/^\d$/.test(e.key)) key(e.key); if (e.key === 'Backspace') key('del'); });
let partyWatch = null;
function listParties() {
  const box = $('near'); box.innerHTML = '';
  if (!roomNS || partyWatch) return;
  try {
    partyWatch = roomNS.onPeers(ch => {
      box.innerHTML = '';
      for (const p of ch.peers || []) {
        const pt = p.presence && p.presence.party; if (!pt || p.isMe || !/^\d{6}$/.test(String(pt.pin))) continue;
        const b = document.createElement('button'); b.append(ava(0, str(pt.name, 16)), el('span', `Join ${str(pt.name, 16) || 'the'} party`));
        b.onclick = () => doJoin(String(pt.pin)); box.append(b);
      }
      $('joinLead').textContent = box.children.length ? 'Tap a party, or type its code' : 'Type the party code';
    }, () => {});
  } catch {}
}
async function doJoin(pin) {
  if (!$('party').hidden) return;
  screen('party'); $('shareBox').hidden = true; $('goBtn').hidden = true; $('partyT').textContent = 'Joining…';
  $('partyMsg').textContent = 'Looking for the party'; $('partyMsg').className = 'lead dots';
  await connect(pin, false);
  mine = {v: 1, pin, seat: null, name: '', host: false, done: []};
  joinedAt = Date.now(); netNotes(); commit();
  setTimeout(pickSeat, 1500);
}
function pickSeat() {
  derive();
  if (mine.seat != null) return;
  const taken = new Set(Object.entries(G.roster).filter(([, r]) => !r.me).map(([s]) => +s));
  // after the start, first fill the place of a builder who dropped out (their finished bags are kept by the host)
  const s = (G.started ? G.crew.filter(x => x > 0) : []).concat([1, 2, 3]).find(x => !taken.has(x));
  if (s === undefined) { $('partyMsg').textContent = 'This party is full (4 builders).'; $('partyMsg').className = 'lead'; return; }
  mine.seat = s; if (!mine.name) mine.name = funName(s);
  commit();
}
async function resume(x) {
  screen('party'); $('shareBox').hidden = true; $('goBtn').hidden = true; $('partyT').textContent = 'Back to your party…';
  $('partyMsg').textContent = 'Finding your friends'; $('partyMsg').className = 'lead dots';
  let k = await connect(x.mine.pin, !!x.mine.host);
  for (let i = 0; k === 'taken' && i < 8; i++) { await new Promise(r => setTimeout(r, 2500)); k = await connect(x.mine.pin, true); }   // the server may still hold the old tab's id
  mine = x.mine; joinedAt = Date.now(); netNotes(); if (mine.host) drawShare(); commit();
}
{ const m = location.hash.match(/^#join\/(\d{6})$/), x = saved();
  if (x && (!m || m[1] === x.mine.pin) && m) resume(x);
  else if (m) doJoin(m[1]);
  else if (x) { const b = $('goBack'); b.hidden = false; b.querySelector('small').textContent = `Party ${x.mine.pin} · you are ${x.mine.name}`; b.onclick = () => resume(x); }
}

// ---- the party screen
function drawShare() {
  const showQR = NET && NET.kind !== 'room';
  $('shareBox').hidden = false;
  $('pinShow').innerHTML = ''; for (const c of PIN) $('pinShow').append(el('i', c));
  const q = $('qr'); q.innerHTML = '';
  $('shareBtn').hidden = !showQR;
  if (!showQR) return;
  const qr = qrcode(0, 'M'); qr.addData(joinLink(PIN)); qr.make();
  const n = qr.getModuleCount(); let d = '';
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (qr.isDark(r, c)) d += `M${c} ${r}h1v1h-1z`;
  q.innerHTML = `<svg viewBox="-2 -2 ${n + 4} ${n + 4}" shape-rendering="crispEdges" role="img" aria-label="QR code that opens the join link"><path d="${d}" fill="#141a26"/></svg>`;
}
$('shareBtn').onclick = async () => {
  const url = joinLink(PIN), b = BUILDS.find(x => x.id === G?.build);
  try { if (navigator.share) { await navigator.share({title: 'Build together', text: `Come build the ${b ? b.title : 'machine'} with me! Code ${PIN}`, url}); return; } } catch { return; }
  try { await navigator.clipboard.writeText(url); $('shareBtn').textContent = 'Link copied!'; setTimeout(() => $('shareBtn').textContent = 'Send the link', 1800); } catch { $('shareBtn').textContent = url; }
};
$('leaveBtn').onclick = () => { forget(); if (NET) NET.leave(); if (roomNS) try { roomNS.presence({party: null}); } catch {} location.hash = ''; location.reload(); };
const seenSeats = new Set();
function renderParty() {
  const amHost = LOCAL ? true : mine.host;
  const b = BUILDS.find(d => d.id === G.build);
  $('partyT').textContent = b ? b.title : (amHost ? 'Your party' : 'Joining…');
  const seats = $('seats'); seats.innerHTML = '';
  const n = LOCAL ? LOCAL.n : 4;
  seats.style.gridTemplateColumns = `repeat(${n},1fr)`;
  for (let s = 0; s < n; s++) {
    const r = G.roster[s]; const d = document.createElement('div'); d.className = 'seat' + (r ? '' : ' empty') + (r && !seenSeats.has(s) ? ' new' : '') + (r && r.me ? ' me' : '');
    if (r) seenSeats.add(s); else seenSeats.delete(s);
    const a = ava(s, r ? r.name : '?'); if (r && r.me && !amHost) a.classList.add('bounce'); d.append(a);
    const nm = el('div', r ? r.name : 'Free', 'nm');
    if (r && (r.me || LOCAL)) { nm.title = 'Tap to change your name'; nm.style.cursor = 'pointer'; nm.textContent += ' ✏️'; nm.onclick = () => rename(s, nm); }
    d.append(nm, el('div', G.mode === 'game' ? (s === 0 ? 'builder' : 'fetcher') : (s === 0 ? 'host' : r && r.me ? 'you' : ''), 'role'));
    seats.append(d);
  }
  $('goBtn').hidden = !amHost || LOCAL;
  const crewN = Object.keys(G.roster).length;
  const msg = $('partyMsg');
  if (G.started) { msg.textContent = 'Loading the build'; msg.className = 'lead dots'; }
  else if (amHost) { msg.textContent = crewN < 2 ? 'Waiting for friends to join' : `${crewN} builders ready!`; msg.className = crewN < 2 ? 'lead dots' : 'lead'; }
  else if (NET && NET.nohost) { msg.textContent = 'No party with that code. Check it and try again.'; msg.className = 'lead'; }
  else if (!G.host) { const late = Date.now() - joinedAt > 7000; msg.textContent = late ? (NET?.kind === 'bc' ? 'Party not found. Only tabs in this browser can join here.' : 'Party not found. Check the code.') : 'Looking for the party'; msg.className = late ? 'lead' : 'lead dots'; if (!late) setTimeout(schedule, 1000); }
  else { msg.textContent = `Waiting for ${G.host.name} to start`; msg.className = 'lead dots'; if ($('shareBox').hidden) { $('shareBox').hidden = false; $('pinShow').innerHTML = ''; for (const c of PIN) $('pinShow').append(el('i', c)); $('qr').innerHTML = ''; $('shareBtn').hidden = true; } }
}
function rename(s, nm) {
  const inp = document.createElement('input'); inp.maxLength = 16; inp.value = (LOCAL ? LOCAL.P[s].name : mine.name) || ''; inp.setAttribute('aria-label', 'Your name');
  nm.replaceWith(inp); inp.focus(); inp.select();
  const done = () => { const v = str(inp.value, 16); if (v) { if (LOCAL) LOCAL.P[s].name = v; else mine.name = v; } commit(); };
  inp.onblur = done; inp.onkeydown = e => { if (e.key === 'Enter') inp.blur(); };
}
async function start() {
  derive(); const h = pres(0); if (!h.host) return;
  const crew = Object.keys(G.roster).map(Number).sort();
  if (h.mode === 'game' && crew.length < 2) { $('goErr').textContent = 'The builders’ game needs a builder and at least one fetcher.'; return; }
  $('goErr').textContent = ''; $('goBtn').disabled = true;
  await preload(h.build);
  const {plan, ord} = makePlan(K, crew);
  Object.assign(h, {started: true, plan: Object.entries(plan).map(([n, s]) => [+n, s]), ord, crew});
  if (h.mode === 'game') h.game = {gi: firstStepPage(-1), placed: [], calls: 0, wrong: 0, done: false, call: null, res: null};
  commit();
}
$('goBtn').onclick = start;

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
// the team's smile: it grows as everyone's bags get built
let teamSvg = null, lastFrac = -1;
function teamSmile(frac) {
  const c = $('teamFace').querySelector('.cartoon');
  if (!teamSvg) teamSvg = smallFace(c, .1);
  setMouth(teamSvg, .08 + .92 * frac, false);
  c.style.background = `hsl(${60 + frac * 45} ${50 + frac * 30}% ${72 - frac * 8}%)`;
  $('teamPct').textContent = frac >= 1 ? 'Our smile is built!' : `Our smile ${Math.round(frac * 100)}%`;
  if (lastFrac >= 0 && Math.floor(frac * 20) > Math.floor(lastFrac * 20) && !reduce) { c.classList.add('pop'); setTimeout(() => c.classList.remove('pop'), 300); }
  lastFrac = frac;
}
function progress() {
  const pr = $('prog'); pr.innerHTML = '';
  if (G.mode === 'game') {
    const steps = P.filter(p => p.kind !== 'done').length, at = G.game?.done ? steps : (G.game?.gi ?? 0);
    const i = el('i'); i.style.flex = '1'; const b = el('b'); b.style.width = `${at / steps * 100}%`; b.style.background = SEATS[0].c; i.append(b); pr.append(i);
    pr.setAttribute('aria-label', `Step ${at} of ${steps}`); teamSmile(steps ? at / steps : 0); return;
  }
  let doneN = 0, got = 0, all = 0;
  for (const n of G.ord) {
    const s = G.plan[n], i = el('i'); i.style.flex = String(Math.max(1, bagParts(bagOf(n)))); i.title = `${bagLabel(n)} · ${nameOf(s)}`;
    const bg = el('s'); bg.style.background = SEATS[s].c; i.append(bg);
    const b = el('b'); b.style.background = SEATS[s].c;
    const at = G.roster[s]?.p.at; const f = G.done[n] ? 1 : at && at.bag === n ? (at.k + 1) / (at.of + 1) : 0;
    b.style.width = `${f * 100}%`; i.append(b); pr.append(i); if (G.done[n]) doneN++;
    const w = Math.max(1, bagParts(bagOf(n))); all += w; got += w * f;
  }
  teamSmile(all ? got / all : 0);
  pr.setAttribute('aria-label', `${doneN} of ${G.ord.length} bags done`);
}

function render() {
  renders++;
  derive();
  // my seat clashed with an earlier builder: take another
  if (!LOCAL && mine.seat != null && !mine.host && G.clash && !G.started) { mine.seat = null; commit(); setTimeout(pickSeat, 300 + Math.random() * 700); }
  // the host keeps every finished bag in its own presence, so a builder who drops out loses nobody's work
  if (!LOCAL && mine.host && G.started) { const all = Object.keys(G.done).map(Number), have = new Set(mine.done || []); if (all.some(n => !have.has(n))) { mine.done = [...new Set([...(mine.done || []), ...all])]; commit(); } }
  if ($('party').hidden && $('play').hidden) return;
  if (G.build && (!K || K.id !== G.build)) preload(G.build);
  if (!G.started || !K || K.id !== G.build) { $('party').hidden = false; $('play').hidden = true; renderParty(); return; }
  $('party').hidden = true; $('play').hidden = false; $('load').hidden = true;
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
    const fs = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); fs.setAttribute('viewBox', '0 -10 240 190'); fs.setAttribute('class', 'bsmile finface'); fs.setAttribute('aria-hidden', 'true');
    b.append(fs); brickSmile(fs, {loop: false});
    b.append(el('h2', 'You built a smile together!'));
    const row = el('div'); row.style.cssText = 'display:flex;gap:8px;justify-content:center';
    for (const s of G.crew) row.append(ava(s, nameOf(s), 'sm'));
    b.append(row);
    if (G.mode === 'game') b.append(el('p', `${G.game.calls} calls, ${G.game.wrong} wrong fetches.`, 'note'));
    else b.append(el('p', `${K.steps.parts_total + (K.info.custom || []).length} pieces in ${G.ord.length} bags.`, 'note'));
    const team = G.crew.map(s => nameOf(s)).join(', ');
    const run = BUILDS.find(d => d.id === K.id)?.run, canSmile = !K.info.static && run && run.kind !== 'rig';
    const go = el('a', canSmile ? '😀 Smile at it for a gumball' : K.info.static ? 'See it in 3D' : 'Watch it run (simulation)', 'btn primary');
    go.href = canSmile ? `smile.html?id=${encodeURIComponent(K.id)}&team=${encodeURIComponent(team)}` : K.info.static ? `index.html#build/${K.id}` : `index.html#test/${K.id}`;
    const close = btn('Look at it', '', () => { closed.fin = true; card(null); });
    b.append(go, close);
    if (canSmile) b.append(el('p', 'The machine runs as its physics simulation did; it has not been built for real.', 'note'));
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
{ const st = document.createElement('style'); st.textContent = BRICK_CSS; document.head.append(st); brickSmile($('heroSmile')); }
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
