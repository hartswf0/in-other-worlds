// builders.js: The Builders, a language game for 2 to 4 players, after Wittgenstein's Philosophical
// Investigations §2 (the builder calls "Slab!", the helper brings the stone) and its extensions:
// §6 teaching the words by pointing, §8 number words, colour samples, "this" and "there", §21 reports.
// The builder's device never shows the helper what the plan needs: only the call gets across.
// One device owns the game state (the host, or the single phone in pass-round play); everyone else
// sends small "acts" through their presence and draws what the host shares. Transports: see net.js.
import qrcode from './lib/qrcode/qrcode.mjs';
import {smallFace, setMouth} from './face.js';
import {myId, timeout, roomP, RoomNet, BCNet, PeerNet} from './net.js';

const $ = id => document.getElementById(id);
const NS = 'bg';
const SEATS = ['#e3000b', '#0a5cd6', '#ffcf00', '#13a05a'];
const FUN = ['Red Rocket', 'Blue Whale', 'Yellow Bee', 'Green Frog'];
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const el = (tag, txt, cls) => { const e = document.createElement(tag); if (txt != null) e.textContent = txt; if (cls) e.className = cls; return e; };
const btn = (txt, cls, fn) => { const b = el('button', txt, cls); b.onclick = fn; return b; };
const int = (v, lo, hi) => Number.isInteger(v) && v >= lo && v <= hi ? v : null;
const clean = (s, n) => typeof s === 'string' ? s.replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u2028-\u202e\u2060-\u206f\ufeff]/g, '').trim().slice(0, n) : '';
const initials = n => (n || '?').trim().split(/\s+/).map(w => w[0]).join('').slice(0, 2).toUpperCase() || '?';
function ava(seat, name, cls = '') { const a = el('div', null, 'ava ' + cls); a.style.color = SEATS[seat] || '#888'; a.append(el('span', initials(name))); a.title = name || ''; return a; }

// ---------------------------------------------------------------- the stones and the plan
// Top view, in studs. block: a cube; pillar: a round column; slab: wide and flat; beam: long and thin.
const KINDS = [{w: 2, h: 2, t: 5}, {w: 2, h: 2, t: 6, round: 1}, {w: 4, h: 2, t: 2}, {w: 6, h: 1, t: 3}];
const CLASSIC = ['BLOCK', 'PILLAR', 'SLAB', 'BEAM'];
const TRIBE = ['DAX', 'WUG', 'BLICK', 'TOMA', 'ZIB', 'FEP', 'MODI', 'KIKI', 'BOUBA', 'GORP', 'NIM', 'LUP'];
const COL = {S: ['#efe2bb', '#b49c66'], R: ['#e3000b', '#9c0008'], B: ['#0a5cd6', '#073c8e'], Y: ['#ffcf00', '#bd9200']};
const COLS = ['R', 'B', 'Y'];
const NUMW = ['', 'one', 'two', 'three', 'four', 'five'];
function stoneG(k, c, x, y, cls = '', style = '') {
  const K = KINDS[k], [top, side] = COL[c] || COL.S, X = x * 10, Y = y * 10, W = K.w * 10, H = K.h * 10, t = K.t;
  let s = `<g class="st ${cls}" style="${style}">`;
  if (K.round) {
    s += `<circle cx="${X + W / 2}" cy="${Y + H / 2 + t}" r="${W / 2 - .5}" fill="${side}"/><circle cx="${X + W / 2}" cy="${Y + H / 2}" r="${W / 2 - .5}" fill="${top}"/>` +
      `<circle cx="${X + W / 2}" cy="${Y + H / 2}" r="${W / 2 - 3.6}" fill="none" stroke="${side}" stroke-width="1.3"/><circle cx="${X + W / 2}" cy="${Y + H / 2}" r="2.6" fill="${side}" opacity=".6"/>`;
  } else {
    s += `<rect x="${X + .5}" y="${Y + .5 + t}" width="${W - 1}" height="${H - 1}" rx="1.8" fill="${side}"/><rect x="${X + .5}" y="${Y + .5}" width="${W - 1}" height="${H - 1}" rx="1.8" fill="${top}"/>`;
    for (let i = 0; i < K.w; i++) for (let j = 0; j < K.h; j++) s += `<circle cx="${X + i * 10 + 5}" cy="${Y + j * 10 + 5}" r="2.9" fill="${top}" stroke="${side}" stroke-width=".9"/>`;
  }
  return s + '</g>';
}
function icon(k, c = 'S') {   // all icons share one scale, so a beam looks long and a block small
  const K = KINDS[k]; return `<svg viewBox="0 0 64 28" aria-hidden="true">${stoneG(k, c, (6.4 - K.w) / 2, (2.8 - K.h - K.t / 10) / 2)}</svg>`;
}
const S = (k, x, y, c = 'S') => ({k, x, y, c});
const LEVELS = [
  {id: 'words', sec: '§2', name: 'Four words', how: 'The builder calls a word. The helper brings that stone. That is the whole language.',
    thought: 'Was “SLAB!” one word, or a whole sentence: “Bring me a slab”? (§19)',
    calls: [[S(1, 5, 7)], [S(1, 13, 7)], [S(0, 9, 10)], [S(0, 2, 12)], [S(2, 4, 14)], [S(3, 7, 16)], [S(2, 12, 14)], [S(0, 16, 12)]]},
  {id: 'numbers', sec: '§8', name: 'Number words', how: 'Now the builder calls a number too. Bring exactly that many.',
    thought: 'Wittgenstein’s builders used a, b, c, d as number words. Nobody explained “three” to you: you just fetched three. (§8, §9)',
    calls: [[S(2, 4, 4), S(2, 12, 4)], [S(1, 0, 8), S(1, 18, 8)], [S(3, 1, 2), S(3, 7, 2), S(3, 13, 2)], [S(0, 5, 19), S(0, 8, 19), S(0, 11, 19), S(0, 14, 19)]]},
  {id: 'colours', sec: '§8', name: 'Colour samples', how: 'No colour words! The builder shows a colour sample with the call.',
    thought: 'A sample is not a word, yet it does a word’s work. Wittgenstein counts samples among the tools of the language. (§16)',
    calls: [[S(0, 3, 0, 'R')], [S(1, 6, 0, 'Y')], [S(0, 9, 0, 'B')], [S(1, 12, 0, 'Y')], [S(0, 15, 0, 'R')]]},
  {id: 'point', sec: '§8', name: 'This and there', how: 'No names at all. The builder only points: THIS stone goes THERE.',
    thought: 'With “this” and “there”, pointing is part of using the word, not only of learning it. (§9)',
    calls: [[S(0, 3, 10, 'R')], [S(1, 18, 11, 'B')], [S(0, 15, 10, 'R')], [S(1, 0, 11, 'B')]]},
  {id: 'report', sec: '§21', name: 'How many?', how: 'A new game: the builder asks, the helper counts the stones in the face and reports.',
    thought: '“Five slabs” can be an order or a report. Same words, a different game. (§21)',
    asks: [2, 3, 1]}
];
const nOf = L => (L.calls || L.asks).length;
const TOTAL = LEVELS.reduce((n, L) => n + nOf(L), 0);
const ALL = LEVELS.flatMap(L => (L.calls || []).flat());
const countKind = k => ALL.filter(s => s.k === k).length;
function builtAt(g) { const out = []; LEVELS.forEach((L, li) => (L.calls || []).forEach((c, ci) => { if (li < g.lvl || (li === g.lvl && ci < g.i) || g.stage === 'done') out.push(...c.map((s, j) => ({...s, id: `${li}.${ci}.${j}`}))); })); return out; }
const doneCalls = g => LEVELS.slice(0, g.lvl).reduce((n, L) => n + nOf(L), 0) + (g.stage === 'done' ? 0 : g.stage === 'end' ? nOf(LEVELS[g.lvl]) : g.i);

// ---------------------------------------------------------------- sound
let muted = false; try { muted = localStorage.getItem('bg-mute') === '1'; } catch {}
let AC = null;
function tone(f, d, type = 'sine', when = 0, vol = .12) {
  if (muted) return; try { AC ||= new (window.AudioContext || window.webkitAudioContext)(); const o = AC.createOscillator(), g = AC.createGain(); o.type = type; o.frequency.value = f;
    const t = AC.currentTime + when; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g).connect(AC.destination); o.start(t); o.stop(t + d); } catch {}
}
const sndOk = () => { tone(180, .12, 'triangle', 0, .2); tone(523, .12, 'sine', .08); tone(784, .2, 'sine', .18); };
const sndNo = () => { tone(140, .25, 'sawtooth', 0, .08); };
function speak(text) { if (muted || !('speechSynthesis' in window)) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text.toLowerCase()); u.rate = .9; u.pitch = 1.1; speechSynthesis.speak(u); } catch {} }
$('mute').textContent = muted ? '🔇' : '🔊';
$('mute').onclick = () => { muted = !muted; $('mute').textContent = muted ? '🔇' : '🔊'; try { localStorage.setItem('bg-mute', muted ? '1' : '0'); } catch {} };

// ---------------------------------------------------------------- shared state
let NET = null, PIN = '', LOCAL = null;   // LOCAL: {n} one phone passed round
let mine = {};                            // my presence (network play)
let PEERS = [];
let GS = null;                            // the game state (owned by the host / the one phone)
let actor = 0;                            // LOCAL: the seat holding the phone
let WORDS = 'classic';
const seen = new Map();                   // host: last act id handled, per peer
let actId = 0, hostGone = false, nohost = false;

function roster() {   // {seat: {name, me}}
  const R = {};
  if (LOCAL) { for (let s = 0; s < LOCAL.n; s++) R[s] = {name: FUN[s], me: s === actor}; return R; }
  for (const p of PEERS) { const s = int(p.presence?.seat, 0, 3); if (s != null && !R[s]) R[s] = {name: clean(p.presence.name, 24) || FUN[s], me: p.me, id: p.id}; }
  return R;
}
const crewSeats = () => Object.keys(roster()).map(Number).sort();
const helpers = g => crewSeats().filter(s => s !== g.builder);
const nameOf = s => roster()[s]?.name || FUN[s] || '?';
const amHost = () => LOCAL || mine.host;

function newGame() {
  const words = WORDS === 'tribe' ? [...TRIBE].sort(() => Math.random() - .5).slice(0, 4) : CLASSIC;
  return {v: 1, words, stage: 'teach', lvl: 0, i: 0, builder: crewSeats()[0] ?? 0, taught: [], teach: null, call: null, res: null, seq: 0, wrong: 0, helps: 0, stars: [], calls: 0};
}
const pending = g => !!g.call && (LEVELS[g.lvl].id !== 'point' || (g.call.th && g.call.tr != null));

// ---------------------------------------------------------------- the rules (run only where the state lives)
function fail(g, why, by, keep) { g.wrong++; g.res = {id: ++g.seq, ok: false, why, by}; if (!keep) g.call = null; return true; }
function pass(g, by) {
  g.res = {id: ++g.seq, ok: true, by}; g.i++; g.call = null;
  if (g.i >= nOf(LEVELS[g.lvl])) { g.stars[g.lvl] = g.wrong + g.helps === 0 ? 3 : g.wrong + g.helps <= 2 ? 2 : 1; g.stage = 'end'; }
  return true;
}
function apply(seat, a) {
  const g = GS; if (!g || !a || typeof a !== 'object') return false;
  const L = LEVELS[g.lvl], isB = seat === g.builder, hs = helpers(g), play = g.stage === 'play';
  const nextHelper = () => hs[g.calls % hs.length];
  switch (a.t) {
    case 'teach': if (g.stage === 'teach' && isB && int(a.k, 0, 3) != null) { g.teach = {id: ++g.seq, k: a.k}; return true; } break;
    case 'echo': if (g.stage === 'teach' && !isB && g.teach && a.k === g.teach.k) { if (!g.taught.includes(a.k)) g.taught.push(a.k); g.teach = {...g.teach, ok: true}; return true; } break;
    case 'begin': if (g.stage === 'teach' && isB) { g.stage = 'intro'; g.teach = null; return true; } break;
    case 'go': if (g.stage === 'intro' && isB && hs.length) { g.stage = 'play'; g.i = 0; g.wrong = 0; g.helps = 0; g.call = null; g.res = null; return true; } break;
    case 'call': if (play && isB && !g.call && L.calls && L.id !== 'point' && hs.length) {
      const k = int(a.k, 0, 3), n = L.id === 'numbers' ? int(a.n, 1, 5) : 1, c = L.id === 'colours' ? (COLS.includes(a.c) ? a.c : null) : 'S';
      if (k == null || n == null || c == null) break;
      g.call = {id: ++g.seq, to: nextHelper(), k, n, c}; g.calls++; g.res = null; return true; } break;
    case 'ask': if (play && isB && !g.call && L.asks && hs.length && int(a.k, 0, 3) != null) { g.call = {id: ++g.seq, to: nextHelper(), ask: a.k}; g.calls++; g.res = null; return true; } break;
    case 'this': case 'there': if (play && isB && L.id === 'point' && hs.length) {
      if (!g.call) { g.call = {id: ++g.seq, to: nextHelper(), th: null, tr: null}; g.calls++; g.res = null; }
      if (a.t === 'this') { const k = int(a.k, 0, 3); if (k == null || !COLS.includes(a.c)) break; g.call.th = {k, c: a.c}; }
      else { const sl = int(a.slot, 0, L.calls.length - 1); if (sl == null || sl < g.i) break; g.call.tr = sl; }
      return true; } break;
    case 'point': if (play && g.call && !g.call.hint && L.calls && L.id !== 'point' && (isB || seat === g.call.to)) { g.call.hint = true; g.helps++; return true; } break;
    case 'bring': if (play && g.call && seat === g.call.to && L.calls && L.id !== 'point') {
      const need = L.calls[g.i], P = {k: need[0].k, c: need[0].c, n: need.length}, C = g.call;
      const k = int(a.k, 0, 3), n = int(a.n, 1, 9) ?? 1, c = a.c in COL ? a.c : 'S'; if (k == null) break;
      if (k === P.k && c === P.c && n === P.n) return pass(g, seat);
      if (k === C.k && c === C.c && n === C.n) return fail(g, 'builder', seat, false);   // the helper did as told: the call was wrong
      return fail(g, k !== C.k ? 'stone' : c !== C.c ? 'colour' : 'count', seat, true); } break;
    case 'place': if (play && pending(g) && seat === g.call.to && L.id === 'point') {
      const P = L.calls[g.i][0], C = g.call, k = int(a.k, 0, 3), sl = int(a.slot, 0, L.calls.length - 1); if (k == null || sl == null) break;
      if (k === P.k && a.c === P.c && sl === g.i) return pass(g, seat);
      if (k === C.th.k && a.c === C.th.c && sl === C.tr) return fail(g, 'builder', seat, false);
      return fail(g, k !== C.th.k || a.c !== C.th.c ? 'stone' : 'spot', seat, true); } break;
    case 'report': if (play && g.call && seat === g.call.to && L.asks) {
      const n = int(a.n, 0, 99); if (n == null) break;
      if (g.call.ask === L.asks[g.i] && n === countKind(g.call.ask)) return pass(g, seat);
      if (n === countKind(g.call.ask)) return fail(g, 'builder', seat, false);
      return fail(g, 'report', seat, true); } break;
    case 'next': if (g.stage === 'end') {
      g.lvl++; g.i = 0; g.call = null; g.res = null;
      if (g.lvl >= LEVELS.length) { g.lvl = LEVELS.length - 1; g.stage = 'done'; }
      else { const cs = crewSeats(); g.builder = cs[(cs.indexOf(g.builder) + 1) % cs.length]; g.stage = 'intro'; }
      return true; } break;
    case 'again': if (g.stage === 'done') { const b = g.builder; GS = newGame(); const cs = crewSeats(); GS.builder = cs[(cs.indexOf(b) + 1) % cs.length]; return true; } break;
  }
  return false;
}
function send(a, as) {   // as: the seat acting (LOCAL only)
  if (amHost()) { if (apply(LOCAL ? (as ?? actor) : mine.seat, a)) share(); }
  else { mine.act = {...a, id: ++actId}; NET.set({...mine}); }
}
function share() { if (!LOCAL && NET) { mine.g = GS; NET.set({...mine}); } render(); }

function onPeers(list) {
  PEERS = list;
  if (NET && NET.kind === 'peer') nohost = !!NET.nohost;
  const R = roster();
  if (mine.host) {
    let ch = false;
    for (const p of list) { if (p.me) continue; const a = p.presence?.act, s = int(p.presence?.seat, 0, 3); if (a && s != null && Number.isInteger(a.id) && a.id > (seen.get(p.id) || 0)) { seen.set(p.id, a.id); if (apply(s, a)) ch = true; } }
    if (GS) {   // keep the game playable when someone leaves
      if (!R[GS.builder]) { GS.builder = mine.seat; GS.call = null; ch = true; }
      if (GS.call && !R[GS.call.to]) { GS.call = null; ch = true; }
    }
    if (ch) return share();
  } else {
    const h = list.find(p => p.presence?.host); hostGone = !h;
    if (h && h.presence.g && typeof h.presence.g === 'object') GS = h.presence.g; else if (h) GS = null;
    // take a seat; give way if someone older holds the same one
    const taken = new Set(list.filter(p => !p.me).map(p => p.presence?.seat));
    const clash = mine.seat != null && list.some(p => !p.me && p.presence?.seat === mine.seat && (p.presence.host || p.id < myId));
    if (h && (mine.seat == null || clash)) { const s = [1, 2, 3].find(x => !taken.has(x)); if (s !== mine.seat) { mine.seat = s ?? null; mine.name = s != null ? FUN[s] : ''; NET.set({...mine}); } }
  }
  render();
}

// ---------------------------------------------------------------- start screens
const screen = id => { for (const s of ['intro', 'join', 'party', 'play']) $(s).hidden = s !== id; };
const newPin = () => String(100000 + Math.floor(Math.random() * 900000));
const joinLink = pin => location.origin + location.pathname + location.search + '#join/' + pin;
async function connect(pin, host) {
  PIN = pin; NET = null;
  const r = await timeout(roomP, 2500);
  if (r && r.join) { try { NET = new RoomNet(await r.join(NS + '-' + pin), onPeers); } catch { NET = null; } }
  if (!NET) { const p = await PeerNet.open(pin, host, NS); if (p === 'taken') return 'taken'; if (p) { NET = p; p.on(onPeers); } }
  if (!NET) NET = new BCNet(pin, onPeers, NS);
  return NET.kind;
}
$('goStart').onclick = async () => {
  screen('party'); $('partyMsg').textContent = 'Making your game…'; $('goBtn').hidden = true; $('shareBox').hidden = true; $('wordsSeg').hidden = true;
  let pin = newPin(), k = await connect(pin, true);
  for (let i = 0; k === 'taken' && i < 4; i++) { pin = newPin(); k = await connect(pin, true); }
  mine = {seat: 0, name: FUN[0], host: true}; NET.set({...mine});
  history.replaceState(null, '', '#join/' + pin); drawShare(); render();
};
$('goLocal').onclick = () => { LOCAL = {n: 2}; actor = 0; screen('party'); render(); };
$('goJoin').onclick = () => { screen('join'); drawDigits(); };
document.querySelectorAll('[data-back]').forEach(b => b.onclick = () => screen('intro'));
$('leaveBtn').onclick = () => { if (NET) NET.leave(); location.hash = ''; location.reload(); };
$('countRow').querySelectorAll('button').forEach(b => b.onclick = () => { LOCAL.n = +b.dataset.n; render(); });
$('wordsSeg').querySelectorAll('button').forEach(b => b.onclick = () => { WORDS = b.dataset.w; render(); });
$('goBtn').onclick = () => { if (crewSeats().length < 2) return; GS = newGame(); actor = GS.builder; share(); };

let typed = '';
function drawDigits() { [...$('digits').children].forEach((d, i) => { d.textContent = typed[i] || ''; d.classList.toggle('on', i < typed.length); }); }
function key(k) {
  $('joinErr').textContent = '';
  if (k === '⌫') typed = typed.slice(0, -1); else if (/^\d$/.test(k) && typed.length < 6) typed += k;
  drawDigits(); if (typed.length === 6) doJoin(typed);
}
for (const k of ['1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', '⌫']) { const b = btn(k, '', () => key(k)); if (!k) b.style.visibility = 'hidden'; if (k === '⌫') b.setAttribute('aria-label', 'Delete'); $('keys').append(b); }
addEventListener('keydown', e => { if ($('join').hidden) return; if (/^\d$/.test(e.key)) key(e.key); if (e.key === 'Backspace') key('⌫'); });
async function doJoin(pin) {
  screen('party'); $('shareBox').hidden = true; $('goBtn').hidden = true; $('wordsSeg').hidden = true; $('partyMsg').textContent = 'Looking for the game…';
  await connect(pin, false); mine = {seat: null, name: '', host: false}; NET.set({...mine}); history.replaceState(null, '', '#join/' + pin); render();
}
function drawShare() {
  $('pinShow').replaceChildren(...PIN.split('').map(d => el('i', d)));
  if (NET.kind === 'room') { $('qr').innerHTML = ''; return; }
  const q = qrcode(0, 'M'); q.addData(joinLink(PIN)); q.make(); const n = q.getModuleCount(); let d = '';
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) d += `M${c} ${r}h1v1h-1z`;
  $('qr').innerHTML = `<svg viewBox="-2 -2 ${n + 4} ${n + 4}" shape-rendering="crispEdges" role="img" aria-label="QR code to join"><path d="${d}" fill="#111"/></svg>`;
}
$('shareBtn').onclick = async () => {
  const url = joinLink(PIN), text = `Play The Builders with me! Code ${PIN}`;
  try { if (navigator.share) await navigator.share({title: 'The Builders', text, url}); else { await navigator.clipboard.writeText(url); $('shareBtn').textContent = 'Link copied!'; setTimeout(() => $('shareBtn').textContent = 'Send the link', 1800); } } catch {}
};
const shownSeats = new Set();
function renderParty() {
  if ($('party').hidden) return;
  const R = roster(), n = Object.keys(R).length, host = amHost();
  $('countRow').hidden = !LOCAL; $('shareBox').hidden = !!LOCAL || !mine.host || !NET; $('wordsSeg').hidden = !host;
  $('countRow').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', LOCAL && +b.dataset.n === LOCAL.n));
  $('wordsSeg').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.w === WORDS));
  $('seats').replaceChildren(...[0, 1, 2, 3].map(s => {
    const d = el('div', null, 'seat' + (R[s] ? '' : ' empty') + (R[s] && !shownSeats.has(s) ? ' new' : ''));
    d.append(ava(s, R[s]?.name || '?'), el('div', R[s] ? R[s].name : 'Free', 'nm'), el('div', R[s] ? (s === (crewSeats()[0] ?? 0) ? 'first builder' : R[s].me && !LOCAL ? 'you' : 'helper') : '', 'role'));
    if (R[s]) shownSeats.add(s); else shownSeats.delete(s); return d;
  }));
  $('goBtn').hidden = !host; $('goBtn').disabled = n < 2;
  $('partyMsg').textContent = LOCAL ? 'You will pass this phone between you.' : !NET ? '' : host ? (n < 2 ? 'Waiting for a friend to join…' : `${n} players ready!`)
    : nohost ? 'No game with that code. Check the code and try again.' : hostGone ? 'Looking for the game…' : mine.seat == null ? 'This game is full. You can watch.' : `You are ${nameOf(mine.seat)}. Waiting for ${nameOf(0)} to start…`;
  $('netNote').textContent = LOCAL || !NET ? '' : NET.kind === 'bc' ? 'No connection helper reached, so only other tabs in this browser can join. With friends in the room, go back and choose “One phone”.'
    : NET.kind === 'peer' ? 'Phones find each other through the free PeerJS service; the game itself goes phone to phone.' : 'Connected in the Claude app.';
}

// ---------------------------------------------------------------- drawing the site
const BASE = `<rect x="-4" y="-6" width="208" height="226" rx="8" fill="#7fb98a"/><defs><pattern id="studs" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.6" fill="#8cc496" stroke="#6da878" stroke-width=".7"/></pattern></defs><rect x="0" y="0" width="200" height="214" fill="url(#studs)"/>`;
const drawn = new Set(); let siteKey = '';
function outline(s, cls) { const K = KINDS[s.k]; return K.round ? `<circle class="${cls}" cx="${s.x * 10 + 10}" cy="${s.y * 10 + 10}" r="9.5"/>` : `<rect class="${cls}" x="${s.x * 10 + .5}" y="${s.y * 10 + .5}" width="${K.w * 10 - 1}" height="${K.h * 10 - 1}" rx="1.8"/>`; }
function drawSite(g, view) {   // view: 'builder' | 'helper'
  const L = LEVELS[g.lvl], C = g.call, key = [g.stage, g.lvl, g.i, view, C && [C.id, C.tr, C.th && C.th.k + C.th.c].join()].join('|');
  if (key === siteKey) return; siteKey = key;
  const stones = builtAt(g).sort((a, b) => a.y - b.y || a.x - b.x);
  let s = BASE + stones.map(o => stoneG(o.k, o.c, o.x, o.y, drawn.has(o.id) || reduce ? '' : 'in')).join('');
  stones.forEach(o => drawn.add(o.id));
  if (g.stage === 'play' && L.calls) {
    if (L.id === 'point') {   // the spots that are still empty: the builder points at one, the helper taps one
      L.calls.forEach((c, i) => { if (i < g.i) return; const o = c[0];
        if (view === 'builder' && i === g.i) s += outline(o, 'ghost');
        s += `<circle class="slot${C && C.tr === i ? ' aim' : ''}" data-slot="${i}" cx="${o.x * 10 + 10}" cy="${o.y * 10 + 10}" r="9" tabindex="0" role="button" aria-label="Spot ${i + 1}"/>`; });
    } else if (view === 'builder') s += L.calls[g.i].map(o => outline(o, 'ghost')).join('');
  }
  $('site').innerHTML = s;
  $('site').querySelectorAll('.slot').forEach(c => c.onclick = () => tapSlot(+c.dataset.slot));
}

// ---------------------------------------------------------------- the game screen
let picked = null, hod = null, numSel = 1, colSel = null, lastRes = 0, lastCall = 0, lastTeach = 0, faceSvg = null, lastProg = -1;
const swap = (node, fill) => { const f = document.createDocumentFragment(); fill(f); node.replaceChildren(f); };
function card(fill) { if (!fill) { $('over').hidden = true; return; } swap($('overBox'), fill); $('over').hidden = false; }
let cardKey = '';
function cardOnce(key, fill) { if (key === cardKey && !$('over').hidden) return; cardKey = key; card(fill); }
function callText(g, C) {
  const W = g.words; if (!C) return '';
  if (C.ask != null) return `HOW MANY ${W[C.ask]}?`;
  if (C.th !== undefined) return [C.th ? 'THIS!' : '', C.tr != null ? 'THERE!' : ''].filter(Boolean).join('  ') || '…';
  return (C.n > 1 || LEVELS[g.lvl].id === 'numbers' ? C.n + ' · ' : '') + W[C.k] + '!';
}
function sayCall(g, C) { if (!C) return; if (C.ask != null) speak('how many ' + g.words[C.ask]); else if (C.th !== undefined) speak(C.tr != null && C.th ? 'this, there' : C.th ? 'this' : 'there'); else speak((LEVELS[g.lvl].id === 'numbers' ? NUMW[C.n] + ' ' : '') + g.words[C.k]); }
const WHY = {stone: 'Not that stone. Try again!', colour: 'Right stone, wrong colour. Look at the sample!', count: 'Right stone, wrong number. Count again!', spot: 'Right stone, wrong spot. Watch where the builder points!', report: 'Not that many. Count again!',
  builder: 'That is just what was called, but the plan needs something else. Builder, call again!'};

function render() {
  const g = GS;
  if (!g) { if (!$('play').hidden) screen('party'); return renderParty(); }
  if ($('play').hidden) { screen('play'); siteKey = ''; }
  const L = LEVELS[g.lvl], R = roster(), me = LOCAL ? actor : mine.seat, iB = LOCAL ? true : me === g.builder;
  // top bar
  $('ttl').textContent = `${L.sec} · ${L.name}`;
  { const t = g.stars.reduce((a, n) => a + (n || 0), 0); $('stars').textContent = t ? '★ ' + t : ''; }
  $('crew').replaceChildren(...crewSeats().map(s => ava(s, nameOf(s), 'sm' + (s === g.builder ? ' on' : ''))));
  if (!faceSvg) faceSvg = smallFace($('teamFace'), .1);
  const prog = g.stage === 'done' ? 1 : doneCalls(g) / TOTAL; setMouth(faceSvg, .08 + .92 * prog, false); $('teamFace').style.background = `hsl(${60 + prog * 45} ${50 + prog * 30}% ${72 - prog * 8}%)`;
  if (prog > lastProg && lastProg >= 0 && !reduce) { $('teamFace').classList.add('pop'); setTimeout(() => $('teamFace').classList.remove('pop'), 300); } lastProg = prog;
  // feedback for a new result, on every device
  if (g.res && g.res.id !== lastRes) { lastRes = g.res.id; if (g.res.ok) sndOk(); else { sndNo(); $('panel').classList.remove('shake'); void $('panel').offsetWidth; $('panel').classList.add('shake'); } }
  if (g.call && g.call.id !== lastCall) { lastCall = g.call.id; picked = null; hod = null; $('heard').classList.remove('pop'); void $('heard').offsetWidth; $('heard').classList.add('pop'); }

  if (g.stage === 'teach') return teach(g, iB, me);
  if (g.stage === 'intro') {
    drawSite(g, 'helper'); panelIdle(g, '');
    return cardOnce('intro' + g.lvl, b => {
      b.append(el('div', `${L.sec} · Round ${g.lvl + 1} of ${LEVELS.length}`, 'sec'), el('h2', L.name), el('p', L.how));
      const row = el('div', null, 'rowb'); row.append(ava(g.builder, nameOf(g.builder)), el('b', `${nameOf(g.builder)} is the builder`)); b.append(row);
      if (LOCAL) b.append(el('p', `Give the phone to ${nameOf(g.builder)}. Helpers, no peeking at the plan!`, 'note'));
      if (iB) b.append(btn(LOCAL ? `I'm ${nameOf(g.builder)}. Go!` : 'Go!', 'primary wide', () => { actor = g.builder; send({t: 'go'}, g.builder); }));
      else b.append(el('p', `Waiting for ${nameOf(g.builder)}…`, 'note'));
    });
  }
  if (g.stage === 'end') {
    drawSite(g, 'helper'); panelIdle(g, '');
    return cardOnce('end' + g.lvl, b => {
      const st = g.stars[g.lvl] || 1;
      b.append(el('div', `${L.sec} · ${L.name}`, 'sec'), el('div', '★'.repeat(st) + '☆'.repeat(3 - st), 'starsBig'), el('h2', st === 3 ? 'Perfect!' : st === 2 ? 'Well built!' : 'Built!'));
      b.append(el('p', g.wrong + g.helps === 0 ? 'Not one wrong stone.' : `${g.wrong} wrong ${g.wrong === 1 ? 'try' : 'tries'}${g.helps ? `, ${g.helps} ${g.helps === 1 ? 'hint' : 'hints'}` : ''}.`, 'note'), el('p', L.thought, 'thought'));
      const last = g.lvl === LEVELS.length - 1, cs = crewSeats(), nb = cs[(cs.indexOf(g.builder) + 1) % cs.length];
      b.append(btn(last ? 'See what we built' : `Next round: ${nameOf(nb)} builds`, 'primary wide', () => send({t: 'next'}, g.builder)));
      if (!reduce && st === 3) confetti();
    });
  }
  if (g.stage === 'done') return finish(g);

  // ---- playing
  if (LOCAL) {   // one phone: who should be holding it?
    const want = pending(g) ? g.call.to : g.builder;
    if (want !== actor) {
      drawSite(g, 'helper'); panelIdle(g, '');
      return cardOnce(`pass${g.seq}:${want}`, b => {
        if (g.res) b.append(el('h2', g.res.ok ? 'Right! It went in.' : 'Oops!'), g.res.ok ? el('span') : el('p', WHY[g.res.why] || '', 'note'));
        b.append(ava(want, nameOf(want)), el('h2', `Pass to ${nameOf(want)}`), el('p', want === g.builder ? 'The builder looks at the plan.' : 'The builder has called. Helper: no peeking before you take the phone!', 'note'));
        b.append(btn(`I'm ${nameOf(want)}`, 'primary wide', () => { actor = want; siteKey = ''; if (want !== g.builder) sayCall(g, g.call); render(); }));
      });
    }
  }
  card(null);
  const builderView = me === g.builder;
  $('sub').textContent = LOCAL ? `${nameOf(me)} · ${builderView ? 'builder' : 'helper'}` : builderView ? 'You are the builder' : me == null ? 'Watching' : 'You are a helper';
  drawSite(g, builderView ? 'builder' : 'helper');
  if (builderView) builderPanel(g, L); else helperPanel(g, L, me);
}
function panelIdle(g, t) { $('needCard').hidden = true; $('who').replaceChildren(); $('heard').textContent = t; $('msg').textContent = ''; $('mods').replaceChildren(); $('grid').replaceChildren(); $('grid').className = 'grid'; $('acts').replaceChildren(); $('sub').textContent = ''; }
function setMsg(g, mineToo) {
  const m = $('msg'); m.className = '';
  if (!g.res) { m.textContent = ''; return; }
  m.textContent = g.res.ok ? `Right! ${nameOf(g.res.by)} brought it.` : WHY[g.res.why] || ''; m.className = g.res.ok ? 'ok' : 'no';
}
function wordBtn(g, k, c, fn, cls = '') { const b = btn('', cls, fn); b.innerHTML = icon(k, c); b.append(el('span', g.words[k])); return b; }
function stoneBtn(k, c, fn, label) { const b = btn('', '', fn); b.innerHTML = icon(k, c); b.setAttribute('aria-label', label); return b; }

function builderPanel(g, L) {
  const C = g.call, hs = helpers(g), to = C ? C.to : hs[g.calls % hs.length], wait = !!C && L.id !== 'point';
  // what the plan needs (only the builder sees this)
  const need = $('needCard'); need.hidden = false;
  if (L.asks) { need.innerHTML = icon(L.asks[g.i]); need.prepend(el('span', 'Ask how many')); }
  else { const P = L.calls[g.i]; need.innerHTML = icon(P[0].k, P[0].c); need.prepend(el('span', 'The plan needs')); need.append(el('b', P.length > 1 || L.id === 'numbers' ? '× ' + P.length : '')); }
  $('who').replaceChildren(ava(to, nameOf(to), 'sm'), el('span', C ? `${nameOf(to)} is fetching…` : `You call. ${nameOf(to)} fetches.`));
  const heard = $('heard'); heard.replaceChildren();
  if (C && C.c && C.c !== 'S') { const sw = el('span', null, 'sw'); sw.style.background = COL[C.c][0]; heard.append(sw); }
  heard.append(C ? callText(g, C) : L.id === 'point' ? 'Point!' : L.asks ? 'Ask!' : 'Call!');
  setMsg(g);
  // modifiers: a number, or a colour sample
  swap($('mods'), m => {
    if (L.id === 'numbers') for (let n = 1; n <= 5; n++) { const b = btn(String(n), 'chip', () => { numSel = n; render(); }); b.setAttribute('aria-pressed', numSel === n); b.disabled = wait; m.append(b); }
    if (L.id === 'colours') for (const c of COLS) { const b = btn('', 'chip', () => { colSel = c; render(); }); b.style.background = COL[c][0]; b.setAttribute('aria-pressed', colSel === c); b.setAttribute('aria-label', 'Colour sample'); b.disabled = wait; m.append(b); }
  });
  const grid = $('grid');
  if (L.id === 'point') {   // the builder's own view of the yard: tap a stone to point at it ("this")
    grid.className = 'grid g4';
    swap(grid, f => { for (const c of COLS) for (let k = 0; k < 4; k++) { const b = stoneBtn(k, c, () => { speak('this'); send({t: 'this', k, c}); }, 'Point at this stone'); if (C && C.th && C.th.k === k && C.th.c === c) b.classList.add('glow'); f.append(b); } });
    swap($('acts'), a => a.append(el('p', C && C.th && C.tr != null ? `You pointed. ${nameOf(to)} is fetching…` : 'Tap a stone (THIS), then tap its spot on the site (THERE).', 'note')));
    return;
  }
  grid.className = 'grid g2';
  swap(grid, f => { for (let k = 0; k < 4; k++) { const b = wordBtn(g, k, 'S', () => {
    if (L.asks) { speak('how many ' + g.words[k]); return send({t: 'ask', k}); }
    if (L.id === 'colours' && !colSel) { $('mods').classList.remove('shake'); void $('mods').offsetWidth; $('mods').classList.add('shake'); return; }
    const a = {t: 'call', k, n: L.id === 'numbers' ? numSel : 1, c: L.id === 'colours' ? colSel : 'S'};
    speak((L.id === 'numbers' ? NUMW[a.n] + ' ' : '') + g.words[k]); send(a); numSel = 1; colSel = null;
  }); b.disabled = wait; f.append(b); } });
  swap($('acts'), a => { if (C && L.calls) { const b = btn(C.hint ? '👉 You are pointing at it' : '👉 Point at it (a hint)', '', () => send({t: 'point'})); b.disabled = !!C.hint; a.append(b); } });
}
function tapSlot(i) {
  const g = GS; if (!g || g.stage !== 'play') return; const me = LOCAL ? actor : mine.seat;
  if (me === g.builder) { speak('there'); return send({t: 'there', slot: i}); }
  if (!pending(g) || g.call.to !== me) return;
  if (!picked) { $('msg').textContent = 'First pick up the stone the builder points at.'; $('msg').className = 'no'; return; }
  send({t: 'place', k: picked.k, c: picked.c, slot: i});
}
function helperPanel(g, L, me) {
  $('needCard').hidden = true;
  const C = g.call, forMe = !!C && C.to === me, live = forMe && pending(g);
  $('who').replaceChildren(ava(g.builder, nameOf(g.builder), 'sm'), el('span', !C ? `${nameOf(g.builder)} is looking at the plan…` : forMe ? `${nameOf(g.builder)} calls you:` : `${nameOf(g.builder)} calls ${nameOf(C.to)}:`));
  const heard = $('heard'); heard.replaceChildren(); heard.style.opacity = C && !forMe ? .4 : 1;
  if (C && C.c && C.c !== 'S') { const sw = el('span', null, 'sw'); sw.style.background = COL[C.c][0]; sw.title = 'The colour sample'; heard.append(sw); }
  heard.append(C ? callText(g, C) : '…');
  setMsg(g);
  $('mods').replaceChildren();
  const grid = $('grid'), P = L.calls && L.calls[g.i];
  if (L.asks) {   // report: count the stones in the face, answer with a number
    grid.className = 'grid g4';
    swap(grid, f => { for (let n = 1; n <= 12; n++) { const b = btn(String(n), '', () => send({t: 'report', n})); b.disabled = !live; f.append(b); } });
    return swap($('acts'), a => a.append(el('p', live ? 'Count them in the face above, then tap the number.' : '', 'note')));
  }
  const coloured = L.id === 'colours' || L.id === 'point';
  grid.className = 'grid ' + (coloured ? 'g4' : 'g2');
  swap(grid, f => {
    for (const c of coloured ? COLS : ['S']) for (let k = 0; k < 4; k++) {
      const b = stoneBtn(k, c, () => {
        if (L.id === 'point') { picked = {k, c}; $('msg').textContent = 'Now tap where it goes.'; $('msg').className = ''; return render(); }
        if (L.id === 'numbers') { hod = hod && hod.k === k ? {k, n: Math.min(9, hod.n + 1)} : {k, n: 1}; tone(300 + hod.n * 60, .08, 'triangle'); return render(); }
        send({t: 'bring', k, c, n: 1});
      }, 'A stone');
      b.disabled = !live;
      if (live && ((C.hint && P && P[0].k === k && P[0].c === c) || (C.th && C.th.k === k && C.th.c === c))) b.classList.add('glow');
      if (picked && picked.k === k && picked.c === c) b.classList.add('sel');
      if (hod && hod.k === k && c === 'S') b.append(el('span', String(hod.n), 'cnt'));
      f.append(b);
    }
  });
  swap($('acts'), a => {
    if (L.id === 'numbers' && live) { const go = btn(hod ? `Carry ${hod.n} over` : 'Tap a stone once for each one', 'primary wide', () => { const h = hod; hod = null; send({t: 'bring', k: h.k, c: 'S', n: h.n}); }); go.disabled = !hod; a.append(go); if (hod) a.append(btn('Put back', '', () => { hod = null; render(); })); }
    else if (live && L.id !== 'point' && g.res && !g.res.ok && !C.hint) a.append(btn('👉 Ask the builder to point', '', () => send({t: 'point'})));
    else if (!C) a.append(el('p', 'Wait for the call.', 'note'));
  });
}

// ---- §6: the words are taught by pointing
function teach(g, iB, me) {
  drawSite(g, 'helper'); panelIdle(g, '');
  if (g.teach && g.teach.id !== lastTeach) { lastTeach = g.teach.id; if (!LOCAL && me !== g.builder) tone(660, .15); }
  const all = g.taught.length === 4;
  card(b => {
    b.append(el('div', '§6 · Before the building', 'sec'));
    if (iB) {
      b.append(el('h2', LOCAL ? 'Learn the words' : 'Teach the words'), el('p', LOCAL ? 'Tap each stone and say its word out loud together.' : `Tap a stone: you point at it and say its word. ${helpers(g).map(nameOf).join(' and ')} must tap the same stone.`));
      const grid = el('div', null, 'lesson');
      for (let k = 0; k < 4; k++) { const t = btn('', g.taught.includes(k) ? 'done' : '', () => { speak(g.words[k]); send({t: 'teach', k}, g.builder); if (LOCAL) send({t: 'echo', k}, helpers(g)[0]); }); t.innerHTML = icon(k); t.append(el('span', g.words[k])); grid.append(t); }
      b.append(grid);
      const go = btn(all ? 'Start building' : 'Start building (skip the lesson)', all ? 'primary wide' : 'wide', () => send({t: 'begin'}, g.builder)); b.append(go);
      b.append(el('p', 'The teacher points at a stone and says the word; the learner learns to bring it. (§6)', 'thought'));
    } else {
      b.append(el('h2', 'Learn the words'), el('p', `${nameOf(g.builder)} points at a stone and says its word. Tap the stone that lights up.`));
      const grid = el('div', null, 'lesson'), T = g.teach;
      for (let k = 0; k < 4; k++) { const t = btn('', g.taught.includes(k) ? 'done' : '', () => { if (T && T.k === k) { speak(g.words[k]); send({t: 'echo', k}); } }); t.innerHTML = icon(k); t.append(el('span', g.taught.includes(k) ? g.words[k] : T && T.k === k ? g.words[k] + '!' : '?')); if (T && T.k === k && !T.ok) t.style.outline = '5px solid var(--yellow)'; grid.append(t); }
      b.append(grid, el('p', all ? `You know the words. Waiting for ${nameOf(g.builder)} to start…` : `${g.taught.length} of 4 learned`, 'note'));
    }
  });
}

// ---- the end
function finish(g) {
  drawSite(g, 'helper'); panelIdle(g, ''); $('ttl').textContent = 'The Builders'; $('sub').textContent = 'Finished';
  cardOnce('done' + g.seq, b => {
    const total = g.stars.reduce((a, n) => a + (n || 0), 0);
    b.append(el('div', 'Built with words alone', 'sec'), el('h2', 'You built a smile together!'), el('div', `${total} of ${LEVELS.length * 3} ★`, 'starsBig'));
    const row = el('div', null, 'rowb'); for (const s of crewSeats()) row.append(ava(s, nameOf(s), 'sm')); b.append(row);
    b.append(el('p', `${ALL.length} stones, ${g.calls} calls. Nobody was told what the words mean: you learned them by using them.`, 'note'));
    if (amHost()) b.append(btn('Play again (next builder starts)', 'primary wide', () => { drawn.clear(); siteKey = ''; send({t: 'again'}, g.builder); }));
    const a = el('a', '🧱 Now build the real machine together', 'btn wide'); a.href = 'together.html'; b.append(a);
    b.append(btn('Look at the face', '', () => card(null)));
    if (!reduce) confetti();
  });
}

// ---------------------------------------------------------------- confetti
let confOn = false;
function confetti() {
  if (confOn) return; confOn = true;
  const c = $('confetti'); c.hidden = false; const x = c.getContext('2d'); c.width = innerWidth; c.height = innerHeight;
  const P = Array.from({length: 90}, (_, i) => ({x: Math.random() * c.width, y: -20 - Math.random() * c.height * .5, vx: (Math.random() - .5) * 3, vy: 2 + Math.random() * 3, r: Math.random() * 6, c: SEATS[i % 4], w: 6 + Math.random() * 8}));
  let n = 0; (function step() { x.clearRect(0, 0, c.width, c.height); for (const p of P) { p.x += p.vx; p.y += p.vy; p.r += .1; x.save(); x.translate(p.x, p.y); x.rotate(p.r); x.fillStyle = p.c; x.fillRect(-p.w / 2, -3, p.w, 6); x.restore(); }
    if (++n < 170) requestAnimationFrame(step); else { c.hidden = true; confOn = false; } })();
}

// ---------------------------------------------------------------- the start screen's little film: a call, a stone
{ const calls = LEVELS[0].calls.map(c => c[0]); let i = 0;
  const step = () => {
    if (i === 0) $('heroSite').innerHTML = '<rect x="0" y="55" width="200" height="125" rx="12" fill="#7fb98a"/>';
    if (i < calls.length) { const o = calls[i]; $('heroSite').insertAdjacentHTML('beforeend', stoneG(o.k, 'S', o.x, o.y - .4, reduce ? '' : 'in'));
      const s = $('heroSay'); s.textContent = CLASSIC[o.k] + '!'; s.classList.remove('pop'); void s.offsetWidth; s.classList.add('pop'); }
    else $('heroSay').textContent = '🙂';
    i = (i + 1) % (calls.length + 3);
  };
  step(); if (!reduce) setInterval(() => { if (!$('intro').hidden) step(); }, 900); else for (let k = 1; k < calls.length; k++) step();
}
{ const m = location.hash.match(/^#join\/(\d{6})$/); if (m) doJoin(m[1]); }
window.BUILDERS = {get g() { return GS; }, LEVELS, countKind};
