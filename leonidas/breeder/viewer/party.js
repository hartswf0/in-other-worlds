// party.js: The Builders with other people in it.
//
// One of you is THE HAND. Everybody else is A BRICK. The bricks fall together, in waves, into the same machine.
// The Hand sees where each brick belongs but can't fly; the bricks can fly but don't know where they belong.
// All that passes between you is a finger: THERE. (Philosophical Investigations §2-§9, with real people in it.)
// The Hand can point, pinch a falling brick out of the air and carry it, and shoo the cat.
// It is moved by your own hand through the camera (handbutter.js), or by a finger or a mouse.
// Nobody in a role? The game plays that role. So one person alone, or nobody at all, still gets the whole thing.
//
// Who decides what: the first player's page ("host") deals out each wave. Every page flies its own brick and says
// where it is. The Hand's page says who has been told and who is being held. Nothing is stored anywhere.
import {THREE} from './kit.js';
import {myId, timeout, roomP, RoomNet, BCNet, PeerNet} from './net.js';
import {makePuppet} from './world.js';
import {HandButter, BONES} from './handbutter.js';
import qrcode from './lib/qrcode/qrcode.mjs';

const $ = id => document.getElementById(id), V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const TEAM = [['RED', '#ff3b4e'], ['BLUE', '#2f8dff'], ['GREEN', '#26c95f'], ['PINK', '#ff6fc8'], ['ORANGE', '#ff8a1a'], ['AQUA', '#1fd6d6'], ['PURPLE', '#a25bff'], ['LIME', '#b8e62a']];
const num = (x, l = 400) => Number.isFinite(x) && Math.abs(x) < l, vec = (a, n = 3, l) => Array.isArray(a) && a.length === n && a.every(x => num(x, l)), r2 = x => Math.round(x * 100) / 100, arr = v => [r2(v.x), r2(v.y), r2(v.z)];
const MIN = 3, FADE = 3.2;   // never fewer than three bricks in the air

export function makeParty(A) {
  const {S, cam, CALLS, ID} = A, puppet = makePuppet(S), q = new URLSearchParams(location.search);
  const Y = {on: false, host: false, net: null, pin: '', W: null, mates: [], me: {}, col: 0, handId: null, get iAmHand() { return this.on && this.wantHand && (this.handId === myId || !this.net); }, wantHand: false, count: {told: 0, caught: 0, shoo: 0}, get boss() { return this.host || !this.net; }};
  const told = new Map(), landed = new Map(), cols = new Map(); const beat = new Map(); let peers = [], sentT = -9, waveN = 0, lastHost = 0, turn = 0, lastTold = null, allT = 0, spread = [], shooed = false;
  const P = {x: 0, y: 0, down: false, t: -99, src: '', wasDown: false, dwell: 0, over: -1, grab: -1, grabT: 0, vel: V3(), last: V3()}, tipW = V3(), aimW = V3(), a = V3(), b = V3(), ray = new THREE.Raycaster(), seenHand = {t: -99, d: null};
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(.35, 1.1, 1, 20, 1, true).translate(0, .5, 0), new THREE.MeshBasicMaterial({color: 0xffd21a, transparent: true, opacity: .4, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false})); beam.visible = false; S.add(beam);
  const haloG = new THREE.TorusGeometry(1, .045, 8, 48).rotateX(Math.PI / 2), tailG = new THREE.CylinderGeometry(.15, 1, 1, 20, 1, true).translate(0, .5, 0), ringG = new THREE.RingGeometry(.86, 1, 48).rotateX(-Math.PI / 2);
  const css = i => TEAM[(i % TEAM.length + TEAM.length) % TEAM.length][1], name = i => TEAM[(i % TEAM.length + TEAM.length) % TEAM.length][0];

  // ---- a ring and a tail in your colour, so you can find each other in the sky
  function aura(ci) { const m = new THREE.MeshBasicMaterial({color: css(ci), fog: false}), t = new THREE.MeshBasicMaterial({color: css(ci), transparent: true, opacity: .32, depthWrite: false, side: THREE.DoubleSide, fog: false}), h = new THREE.Mesh(haloG, m), tl = new THREE.Mesh(tailG, t), el = document.createElement('div'); el.className = 'tag big who'; el.style.color = css(ci); document.body.append(el); S.add(h, tl);
    return {set(p, r, len, label, show = true) { h.visible = show; h.position.copy(p); h.scale.set(r + .7, 1.6, r + .7); tl.visible = show && len > .5; tl.position.copy(p); tl.scale.set(r * .62 + .3, len, r * .62 + .3); const s = A.toScreen(a.copy(p).add(b.set(0, 2.2 + r * .3, 0))); el.textContent = label; el.style.opacity = show && label && s.ok ? 1 : 0; el.style.transform = `translate(${s.x}px,${s.y}px) translate(-50%,-100%)`; }, free() { S.remove(h, tl); m.dispose(); t.dispose(); el.remove(); }}; }
  let mine = null; const myAura = () => mine ||= aura(Y.col);

  // ---------------------------------------------------------------- everybody else's bricks
  class Mate {
    constructor(i, pid, k) {
      const c = this.c = CALLS[i]; Object.assign(this, {i, pid, k, bot: pid.startsWith('bot'), off: V3(), want: V3(), vel: V3(), ry: k * 1.3, land: 0, lt: 0, state: 'air', done: false, col: Y.colOf(pid)});
      A.measure(c); this.S0 = Y.sky(c, k); this.off.copy(A.benchOff(c) || this.S0); this.want.copy(this.off); c.objs.forEach(o => o.visible = true); this.au = aura(this.col); this.seed = Math.sin(i * 12.9) * 9;
      const e = this.e = A.eyes.add(new THREE.Box3().setFromObject(c.objs[c.objs.length - 1]), 'mate'); e.a0 = e.a.clone(); e.b0 = e.b.clone(); e.keep = 1; e.pop = 1; e.look = V3(c.c.x, c.top, c.c.z); e.col = new THREE.Color(css(this.col)).lerp(new THREE.Color(0xffffff), .45);
      this.ghost = null; this.ring = new THREE.Mesh(ringG, new THREE.MeshBasicMaterial({color: css(this.col), transparent: true, depthTest: false, side: THREE.DoubleSide, fog: false})); this.ring.renderOrder = 9; this.ring.position.set(c.c.x, c.top, c.c.z); this.ring.visible = false; S.add(this.ring);
      if (Y.iAmHand) { const gs = c.objs.slice(0, 5).map(o => A.ghostOf(o, css(this.col))); this.ghost = gs; }
      this.place();
    }
    at() { return a.set(this.c.c.x + this.off.x, this.c.c.y + this.off.y, this.c.c.z + this.off.z).clone(); }
    place() { const M = A.about(this.c.c, this.off, 0, this.ry, 0).clone(); this.c.objs.forEach(o => A.xf(o, M)); this.e.a.copy(this.e.a0).applyMatrix4(M); this.e.b.copy(this.e.b0).applyMatrix4(M); }
    hover(dt, t) { this.off.lerp(b.copy(this.S0).add(a.set(0, Math.sin(t * 2 + this.k) * .4, 0)), 1 - Math.exp(-7 * dt)); }
    fly(dt, t) {   // the game flies this one (only the host does this)
      const h = Y.held(this.i), s = A.fallAt(); if (this.state === 'bonk') { this.lt += dt; const u = clamp(this.lt / .85), e = clamp((u - .45) / .5); this.off.set(this.b.x * (1 - e), Math.sin(Math.min(1, u / .8) * Math.PI) * 5, this.b.z * (1 - e)); if (u >= 1) this.q = 1; return; }
      if (h) { this.off.lerp(b.set(h[0] - this.c.c.x, h[1] - this.c.c.y, h[2] - this.c.c.z), 1 - Math.exp(-12 * dt)); this.vel.set(0, 0, 0); this.wasHeld = true; return; }
      if (t < s) { this.hover(dt, t); this.ry += dt * .8; return; }
      const know = told.has(this.i), u = clamp(1 - this.off.y / this.S0.y), w = Math.sin(t * 1.7 + this.seed), tx = know ? w * 2.2 * (1 - u) : this.S0.x * .55 + w * 5, tz = know ? 0 : this.S0.z * .55 + Math.cos(t * 1.3 + this.seed) * 4; const k = know ? 2.6 + u * 5 : 1.6;
      this.off.x += (tx - this.off.x) * Math.min(1, k * dt); this.off.z += (tz - this.off.z) * Math.min(1, k * dt); this.ry += (Math.round(this.ry / Math.PI) * Math.PI - this.ry) * Math.min(1, dt * 3 * u); this.off.y = Math.max(0, this.off.y - (8.5 + 5 * u + this.k * .4) * dt);
      if (this.c.cat && !this.c.hitc && A.pawHits(this.c, u, this.off)) { this.off.addScaledVector(b.set(this.c.cat, 0, 0), 5); A.oofAt(this.at(), 'SWIPED!'); }
      if (this.off.y <= 0) { const d = Math.hypot(this.off.x, this.off.z); if (d > 2.3) { this.state = 'bonk'; this.lt = 0; this.b = this.off.clone(); A.oofAt(this.at(), 'BONK'); } else this.q = d < .7 ? 2 : 1; }
    }
    step(dt, t) {
      if (this.done) return; if (!this.bot && Y.boss && !Y.pres(this.pid)) { this.bot = true; this.lost = true; } const pr = this.bot ? null : Y.pres(this.pid);
      if (this.bot && Y.boss) { this.fly(dt, t); if (this.q && !this.land) this.land = this.q; }
      else { const d = this.bot || Y.pres(Y.hostId)?.bt?.[this.i] ? Y.pres(Y.hostId)?.bt?.[this.i] : pr && pr.w === Y.W.n && pr.k === this.i ? pr.o : null;
        if (vec(d, 5)) { if (d !== this.d) { this.d = d; const n = b.set(d[0], d[1], d[2]); this.want.copy(n); this.wry = d[3]; if (d[4] && !this.land) this.land = d[4]; } this.off.lerp(this.want, 1 - Math.exp(-13 * dt)); this.ry += Math.atan2(Math.sin(this.wry - this.ry), Math.cos(this.wry - this.ry)) * (1 - Math.exp(-10 * dt)); }
        else if (t < A.fallAt()) { this.hover(dt, t); this.ry += dt * .8; } }
      if (this.c.cat && !this.land) A.paw(this.c, 1 - this.off.y / this.S0.y);
      if (this.land) { this.lt2 = (this.lt2 || 0) + dt; this.off.multiplyScalar(Math.exp(-22 * dt)); if (this.lt2 > .14) return this.home(); }
      this.place(); const p = this.at(), h = Y.held(this.i); this.au.set(p, Math.min(5, this.c.r), t > A.fallAt() && !h ? 5 : 0, this.bot ? '' : name(this.col));
      const k = told.has(this.i), pu = 1 + Math.sin(A.T * 8 + this.k) * .07; this.ring.visible = Y.iAmHand || k; this.ring.material.opacity = Y.iAmHand ? (k ? .45 : 1) : .55; this.ring.scale.setScalar((this.c.r + 1) * (k || !Y.iAmHand ? 1 : pu * 1.12)); if (this.ghost) this.ghost.forEach(g => g.g.visible = !k || Math.sin(A.T * 10) > -.3);
    }
    home() { if (this.done) return; this.done = true; this.clean(); const q2 = this.land || 1; A.mateLands(this.c, css(this.col), q2, this.bot ? '' : name(this.col));  Y.gotHome(this.i); }
    clean() { this.au.free(); S.remove(this.ring); this.ghost?.forEach(g => g.free()); A.eyes.list = A.eyes.list.filter(e => e !== this.e); }
  }

  // ---------------------------------------------------------------- waves
  Object.assign(Y, {
    colOf(pid) { return pid.startsWith('bot') ? 7 - (+pid.slice(3) || 0) : cols.get(pid) ?? 0; },
    pres(pid) { return peers.find(p => p.id === pid)?.presence || null; },
    told: i => told.has(i), name: () => name(Y.col), css: () => css(Y.col), eyeCol: () => new THREE.Color(css(Y.col)).lerp(new THREE.Color(0xffffff), .45),
    sky(c, k) { const w = this.W, m = w.h.length; return V3(w.cx + (k - (m - 1) / 2) * (m > 4 ? 6 : 8) - c.c.x, w.top + 27 + k * 1.6 - c.c.y, w.cz + 2 + (k % 2) * 2 - c.c.z); },
    held(i) { const h = this.hd(); return h && h.g === i && vec(h.gp) ? h.gp : null; },
    hd() { return this.iAmHand ? this.me.hand : this.handId ? this.pres(this.handId)?.hand : null; },
    handOn() { return this.iAmHand ? A.T - P.t < FADE : !!this.handId && A.T - seenHand.t < FADE; },
    tellerId() { return this.handId || this.hostId; }, get hostId() { return this.host || !this.net ? myId : this.hid; },
    deal() {   // host only: who falls where, this time
      const cur = CALLS.findIndex(c => !c.done), W = {n: ++waveN, a: cur, h: [], p: [], cat: -1};
      if (cur < 0) return {...W, a: CALLS.length, b: CALLS.length, end: 1};
      const team = peers.filter(p => p.id !== this.handId && p.presence?.v === 1).map(p => p.id); if (!team.length && !this.net && !this.wantHand) team.push(myId); while (team.length < MIN) team.push('bot' + (MIN - team.length - 1)); team.sort(); for (let i = 0; i < waveN % team.length; i++) team.push(team.shift());
      if (CALLS[cur].kind === 'merge') return {...W, b: cur + 1, h: [cur], p: [team.find(x => !x.startsWith('bot')) || team[0]], m: 1};
      const parts = []; let j = cur; const chunk = Math.max(team.length, Math.ceil(CALLS.filter(c => c.kind === 'part').length / 10)); while (j < CALLS.length && CALLS[j].kind !== 'merge' && (parts.length < chunk || CALLS[j].kind === 'custom')) { if (CALLS[j].kind === 'part') parts.push(j); j++; }
      W.b = j; W.h = parts.slice(-team.length); W.p = team.slice(0, W.h.length); if (waveN % 3 === 0 && W.h.length) W.cat = W.h[Math.floor(Math.random() * W.h.length)]; return W;
    },
    begin(w) {
      this.clear(); A.flush(); A.finishBefore(w.a); this.W = w; w.t0 = A.T; told.clear(); landed.clear(); spread = []; lastTold = null; shooed = false; P.grab = -1; this.me.td = []; this.me.sh = 0; this.me.ld = 0; allT = 0;
      if (w.end) { this.stopWave = true; puppet.G.visible = beam.visible = false; mine?.free(); mine = null; A.showAutoHand(true); A.finale(); return; }
      const qn = CALLS.slice(w.a, w.b).filter((c, i) => !w.h.includes(w.a + i)); CALLS.forEach(c => { c.cat = 0; }); w.h.forEach((i, k) => { const c = CALLS[i]; c.hitc = c.shoo = false; if (i === w.cat) c.cat = k % 2 ? -1 : 1; A.measure(c); });
      const cs = w.h.map(i => CALLS[i].c); w.cx = cs.length ? cs.reduce((s, c) => s + c.x, 0) / cs.length : A.mainC.x; w.cz = cs.length ? cs.reduce((s, c) => s + c.z, 0) / cs.length : A.mainC.z; w.top = Math.max(A.GROUND + 1, ...w.h.map(i => CALLS[i].top));
      const k = this.iAmHand ? -1 : w.m ? 0 : w.p.indexOf(myId), i = k < 0 ? -1 : w.h[k]; this.k = i;
      A.begin(i, qn, i < 0 ? null : this.sky(CALLS[i], k), this.iAmHand ? 'over' : 'wait');
      w.h.forEach((x, j) => { if (x !== i) this.mates.push(new Mate(x, w.p[j], j)); });
      if (w.cat >= 0) A.catComes(); if (w.m && i >= 0) A.think('All of us together this time.', 2.4);
    },
    clear() { this.mates.forEach(m => { if (!m.done) { m.done = true; m.clean(); A.settleQuiet(m.c); } }); this.mates = []; },
    gotHome(i) { if (landed.has(i)) return; landed.set(i, A.T); spread.push(A.T); if (this.W && landed.size === this.W.h.length) { allT = A.T; if (this.W.h.length > 1 && spread[spread.length - 1] - spread[0] < 1.6) A.allHere(); } },
    landedMe(q2) { this.me.ld = q2; if (this.k >= 0) this.gotHome(this.k); this.send(true); },
    tell(i) { if (told.has(i) || !this.W?.h.includes(i)) return; (this.me.td ||= []).push(i); this.hear(i); this.send(true); },
    hear(i) { if (told.has(i)) return; told.set(i, A.T); lastTold = i; const m = this.mates.find(x => x.i === i), c = CALLS[i]; A.toldTag(c, i === this.k ? css(this.col) : m ? css(m.col) : '#fff', i === this.k, told.size); },
    selfTold(i) { if (!told.has(i)) this.hear(i); },
    bumps(p, r) { for (const m of this.mates) { if (m.done || m.land) continue; const d = b.copy(p).sub(m.at()); if (Math.abs(d.y) > 2.4) continue; d.y = 0; const l = d.length(), R = Math.min(3.4, r * .7 + m.c.r * .7) + .5; if (l < R && A.T - (m.bT || -9) > .6) { m.bT = A.T; return d.multiplyScalar(1 / (l || 1)).clone(); } } return null; },

    // ---- every frame
    step(dt) {
      if (!this.on) { puppet.G.visible = beam.visible = false; return; } const W = this.W, t = W ? A.T - W.t0 : 0;
      if (this.net && !this.host) { const H = this.pres(this.hid)?.H; if (H) lastHost = A.T; else if (A.T - lastHost > 6 && !this.stopWave) { this.leave('The others have gone. I’ll finish it.'); return; } }
      if (this.net) { const l = peers.filter(p => !gone(p)); if (l.length !== peers.length) peers = l; }
      this.listen(); if (this.boss) this.hosting(t);
      const X = this.W; if (!X || this.stopWave) { this.send(); return; } this.mates.forEach(m => m.step(dt, A.T - X.t0));
      const autoTell = this.tellerId() === myId && !(this.iAmHand && A.T - P.t < 5); if (autoTell && X.h.length) { const n = Math.floor((A.T - X.t0 - A.fallAt() + .75) / .5); for (let j = 0; j <= n && j < X.h.length; j++) if (!told.has(X.h[j])) { this.tell(X.h[j]); break; } }
      if (this.iAmHand) this.handStep(dt, A.T - X.t0); this.drawHand(dt);
      if (this.k >= 0 && A.inAir()) myAura().set(A.mePos(), Math.min(5, CALLS[this.k].r), A.state === 'dive' ? 5 : 0, ''); else if (mine) mine.set(a.set(0, -99, 0), 1, 0, '', false);
      this.send();
    },
    hosting(t) {
      let ch = false; peers.forEach(p => { if (!cols.has(p.id) && p.presence?.v === 1) { const used = new Set(peers.map(x => cols.get(x.id))); cols.set(p.id, [0, 1, 2, 3, 4, 5, 6, 7].find(i => !used.has(i)) ?? 0); ch = true; if (p.id !== myId && this.on) A.joined(name(cols.get(p.id)), css(cols.get(p.id))); } });
      if (ch || !this.net) this.col = cols.get(myId) ?? 0; const wants = p => p.presence?.wh === 1; if (!this.net) this.handId = this.wantHand ? myId : null; else if (!peers.some(p => p.id === this.handId && wants(p))) this.handId = peers.find(wants)?.id || null;
      const W = this.W, over = !W || (!W.end && (W.h.length ? landed.size >= W.h.length && A.T - allT > (W.m ? 1.4 : 1.05) : t > 1.8) || t > 17); if (!this.stopWave && over) this.begin(this.deal());
    },
    listen() {   // what the others have said since last time
      const H = !this.host && this.net ? this.pres(this.hid)?.H : null;
      if (H && typeof H === 'object') {
        if (this.stopWave && H.W && !H.W.end) { location.replace(`builders.html?id=${/^[\w-]{1,40}$/.test(H.g) ? H.g : ID}&join=${this.pin}${this.wantHand ? '&hand=1' : ''}${this.extra()}`); return; }   // another round
        if (typeof H.g === 'string' && H.g !== ID && /^[\w-]{1,40}$/.test(H.g)) { location.replace(`builders.html?id=${H.g}&join=${this.pin}${this.wantHand ? '&hand=1' : ''}${this.extra()}`); return; }
        if (H.cols && typeof H.cols === 'object') for (const [k, v] of Object.entries(H.cols)) if (num(v, 8)) cols.set(k, v); const c0 = cols.get(myId) ?? this.col; if (c0 !== this.col) { this.col = c0; mine?.free(); mine = null; } this.handId = typeof H.hand === 'string' ? H.hand : null;
        const w = H.W, ok = i => Number.isInteger(i) && i >= 0 && i < CALLS.length; if (w && Number.isInteger(w.n) && (!this.W || w.n !== this.W.n) && Array.isArray(w.h) && w.h.length <= 8 && w.h.every(ok) && Array.isArray(w.p) && w.p.every(x => typeof x === 'string') && Number.isInteger(w.a) && Number.isInteger(w.b) && w.b <= CALLS.length) this.begin({n: w.n, a: w.a, b: w.b, h: w.h, p: w.p, cat: w.cat, m: w.m, end: w.end});
      }
      if (!this.W) return; const tp = this.tellerId() !== myId && this.pres(this.tellerId()); if (tp && tp.w === this.W.n) { if (Array.isArray(tp.td)) tp.td.forEach(i => this.W.h.includes(i) && this.hear(i)); if (tp.sh === this.W.n && !shooed) this.shoo(); }
      const h = !this.iAmHand && this.handId ? this.pres(this.handId)?.hand : null; if (h && h !== seenHand.d && vec(h.t) && vec(h.p, 63, 900)) { seenHand.d = h; seenHand.t = A.T; puppet.set(h.p.map(x => x / 10)); if (vec(h.b)) aimW.fromArray(h.b); const held = h.g >= 0 && vec(h.gp); b.set(-.62, -.58, .34).normalize();   // the bricks see it reach in from the far side, so it never hides where you are going
        puppet.to(held ? a.fromArray(h.gp).addScaledVector(b, -1) : a.copy(aimW).addScaledVector(b, -2.4), b, num(h.r) ? h.r : 0, 12); if (!puppet.G.visible) puppet.snap(); tipW.fromArray(h.t); }
      drawChips();
    },
    shoo() { shooed = true; const c = CALLS[this.W.cat]; if (!c || c.shoo) return; c.shoo = true; A.shooed(); },
    send(now) {
      if (!this.net) { peers = [{id: myId, me: true, presence: {v: 1, wh: this.wantHand ? 1 : 0}}]; return; } const gap = this.net.kind === 'room' ? .25 : .075; if (!now && A.T - sentT < gap) return; sentT = A.T;
      const m = {v: 1, bt_: this.bn = (this.bn || 0) + 1, wh: this.wantHand ? 1 : 0, w: this.W?.n || 0, k: this.k ?? -1, sc: A.score, td: this.me.td || [], sh: this.me.sh || 0};
      if (this.k >= 0 && this.W?.h.includes(this.k)) { const s = A.myFlight(); if (s) m.o = [r2(s.x), r2(s.y), r2(s.z), r2(s.ry), this.me.ld || 0]; if (this.W.m && s?.tg) m.tg = s.tg; }
      if (this.iAmHand && A.T - P.t < FADE) m.hand = this.me.hand;
      if (this.host) { m.H = {g: ID, hand: this.handId, cols: Object.fromEntries(cols), W: this.W && {n: this.W.n, a: this.W.a, b: this.W.b, h: this.W.h, p: this.W.p, cat: this.W.cat, m: this.W.m, end: this.W.end}}; const bt = {}; this.mates.forEach(x => { if (x.bot) bt[x.i] = [r2(x.off.x), r2(x.off.y), r2(x.off.z), r2(x.ry), x.land]; }); m.bt = bt; }
      this.net.set(m);
    },
    steerTogether(mineT) { if (!this.W?.m || !this.net) return mineT; const T = peers.filter(p => p.id !== myId && p.presence?.w === this.W.n && vec(p.presence.tg, 2, 60)).map(p => p.presence.tg); if (mineT) T.push(mineT); return T.length ? [0, 1].map(i => T.reduce((s, x) => s + x[i], 0) / T.length) : null; },

    // ---------------------------------------------------------------- being the Hand
    handStep(dt, t) {
      const W = this.W, sx = P.x, sy = P.y, near = (p, m) => { const s = A.toScreen(p); return s.ok ? Math.hypot(s.x - sx, s.y - sy) : 1e9; }, U = Math.min(innerWidth, innerHeight), air = this.mates.filter(m => !m.done && !m.land && t > A.fallAt() - .6);
      ray.setFromCamera({x: sx / innerWidth * 2 - 1, y: 1 - sy / innerHeight * 2}, cam); const o = ray.ray.origin, d = ray.ray.direction; const groundT = d.y < -.05 ? ((W.top || A.GROUND) - o.y) / d.y : 60; let T0 = clamp(groundT, 14, 62), hot = null, hd = U * .16;
      for (const m of air) { const n = near(m.at()); if (n < hd) { hd = n; hot = m; } }
      const live = A.T - P.t < 5;
      // pinch a brick out of the sky
      if (P.down && !P.wasDown && live && hot) { P.grab = hot.i; P.grabT = A.T; this.count.caught++; A.grabbed(); } if (P.grab >= 0 && (!P.down || A.T - P.grabT > 5 || !air.some(m => m.i === P.grab))) { if (air.some(m => m.i === P.grab)) A.letGo(); P.grab = -1; } P.wasDown = P.down;
      const g = P.grab >= 0 && air.find(m => m.i === P.grab); if (g) { T0 = clamp((g.c.top + 7 - o.y) / (d.y || -.01), 10, 60); if (d.y > -.12) T0 = b.copy(g.at()).sub(o).dot(d); } else if (hot && !(groundT < 60 && this.mates.some(m => near(b.set(m.c.c.x, m.c.top, m.c.c.z)) < hd))) T0 = b.copy(hot.at()).sub(o).dot(d);
      aimW.copy(o).addScaledVector(d, T0); tipW.copy(o).addScaledVector(d, T0 - (g ? 0 : 3.4)); const dir = b.copy(aimW).sub(o).normalize().addScaledVector(a.set(0, 1, 0).applyQuaternion(cam.quaternion), g ? .7 : .95).normalize();
      if (P.src !== 'cam') { P.bl = (P.bl || 0) + ((P.down ? 1 : 0) - (P.bl || 0)) * Math.min(1, dt * 16); puppet.blend(P.bl); }
      puppet.to(tipW, dir, P.roll || 0, 22); if (!puppet.G.visible) puppet.snap(); puppet.own(true);
      // THERE: hold the finger on a place for a moment
      let over = -1, od = U * .13; if (live && !g) for (const m of this.mates) { if (told.has(m.i)) continue; const n = near(a.set(m.c.c.x, m.c.top, m.c.c.z)); if (n < od) { od = n; over = m.i; } } if (over !== P.over) { P.over = over; P.dwell = 0; } if (over >= 0) { P.dwell += dt; if (P.dwell > .1) { this.tell(over); this.count.told++; A.addScore(50); } }
      if (live && g && !told.has(g.i)) this.tell(g.i);
      if (live && W.cat >= 0 && !shooed && A.pawOut()) { const s = near(A.pawPos()); if (s < U * .2) { this.me.sh = W.n; this.shoo(); this.count.shoo++; A.addScore(200); this.send(true); } }
      this.me.hand = {p: puppet.pack(), t: arr(tipW), d: arr(dir), r: r2(P.roll || 0), b: arr(aimW), g: g ? g.i : -1, ...(g ? {gp: arr(b.copy(aimW).setY(Math.max(g.c.c.y + 3.2, aimW.y)))} : {})};
    },
    drawHand(dt) {
      const vis = this.handOn(); puppet.G.visible = vis || this.iAmHand; if (!this.iAmHand) puppet.own(false); puppet.step(dt); A.showAutoHand(!puppet.G.visible); beam.visible = puppet.G.visible && !(this.hd()?.g >= 0);
      if (beam.visible) { b.copy(puppet.pos).sub(aimW); const l = b.length(); beam.position.copy(aimW); beam.quaternion.setFromUnitVectors(a.set(0, 1, 0), b.divideScalar(l || 1)); beam.scale.set(1, l, 1); beam.material.opacity = this.iAmHand ? .3 : .5; }
      if (!puppet.G.visible) { const i = this.k >= 0 && told.has(this.k) && A.T - told.get(this.k) > .5 ? this.k : lastTold; A.autoPoint(i != null ? CALLS[i] : null); }
    },
    handView() { const W = this.W || {cx: A.mainC.x, cz: A.mainC.z, top: A.GROUND + 4}, w = clamp(innerWidth / innerHeight, .5, 1.9), far = 38 + Math.max(0, 1.1 - w) * 16; return {p: a.set(W.cx, W.top + 24, W.cz + far).clone(), l: V3(W.cx, W.top + 11.5 + clamp(w - 1) * 1.5, W.cz - 3)}; },
    point(x, y, down, src) { P.x = x; P.y = y; P.down = down; P.t = A.T; P.src = src; if (src !== 'cam') P.roll = 0; },
    toggleHand() {
      if (this.wantHand) { this.wantHand = false; butter.stop(); $('camBox').hidden = true; ui(); if (!this.net) { this.leave(); return; } if (this.host) this.handId = null; this.W && (this.host ? this.begin(this.deal()) : A.seatMe()); this.send(true); return; }
      if (this.net && this.handId && this.handId !== myId) { A.hint(`${name(cols.get(this.handId) ?? 0)} is the hand`); return; }
      this.wantHand = true; if (!this.net || this.host) this.handId = myId; P.x = innerWidth / 2; P.y = innerHeight * .6; P.t = -99; P.down = false; if (!this.on) this.startOn(); else if (this.host) this.begin(this.deal()); else { this.handId = myId; this.W && this.regrip(); } ui(); this.send(true); if (!q.has('nocam')) { $('camBox').hidden = false; butter.start(window.__stream || null); }
    },
    regrip() { const w = this.W, t0 = w.t0; const keep = new Map(told); this.begin(w); w.t0 = t0; keep.forEach((v, k) => told.set(k, v)); },
    startOn() { this.on = true; this.stopWave = false; this.W = null; peers = [{id: myId, me: true, presence: {v: 1}}]; cols.clear(); if (!this.net || this.host) cols.set(myId, 0); document.body.classList.add('party'); },
    leave(msg) { this.clear(); this.on = false; this.W = null; this.k = -1; this.net?.leave?.(); this.net = null; this.host = false; this.wantHand = false; butter.stop(); $('camBox').hidden = true; $('qr').hidden = true; mine?.free(); mine = null; puppet.G.visible = beam.visible = false; A.showAutoHand(true); document.body.classList.remove('party'); $('chips').replaceChildren(); ui(); A.solo(msg); },
    extra() { return ['peer', 'net', 'manual', 'nocam'].filter(k => q.has(k)).map(k => `&${k}=${encodeURIComponent(q.get(k))}`).join(''); },

    // ---------------------------------------------------------------- finding each other
    async open(pin) {   // make a party. The game does not stop for it.
      if (this.net || this.opening) { $('qr').hidden = !$('qr').hidden; return; } this.opening = true; A.hint('opening the sky…'); let N = null;
      for (let tr = 0; tr < 14 && !N; tr++) { const p = pin || String(100000 + crypto.getRandomValues(new Uint32Array(1))[0] % 900000); N = await connect(p, true); if (N === 'taken') { N = null; if (pin) await new Promise(r => setTimeout(r, 1500)); } else this.pin = p; }
      this.opening = false; A.hint(''); if (!N) { A.hint('No connection. It plays on without friends.'); return; }
      this.net = N; this.host = true; if (N.on) N.on(heard); else if (N.late) N.late(heard); const wasOn = this.on; if (!wasOn) this.startOn(); this.on = true; cols.set(myId, 0); this.col = 0; this.send(true); $('qr').hidden = !!pin; drawQR(); ui();
    },
    async join(pin) {
      this.pin = pin; this.joining = true; A.hint('looking for your friends…'); const N = await connect(pin, false); this.joining = false; if (!N || N === 'taken') { A.solo('I can’t find the others. I’ll start.'); return; }
      this.net = N; this.host = false; if (N.on) N.on(heard); else if (N.late) N.late(heard); this.startOn(); lastHost = A.T; if (q.has('hand')) this.toggleHand(); this.send(true); ui();
    }
  });
  const gone = p => { if (p.me) return false; const n = p.presence?.bt_, e = beat.get(p.id), t = performance.now(); if (!e || e.n !== n) { beat.set(p.id, {n, t}); return false; } return t - e.t > 4500; };
  function heard(l) { peers = l.filter(p => p && typeof p.id === 'string' && (p.me || p.presence && typeof p.presence === 'object')).filter(p => !gone(p)).slice(0, 8); peers.sort((x, y) => x.id < y.id ? -1 : 1); if (!Y.host) { const h = peers.find(p => p.presence?.H); if (h) Y.hid = h.id; } }
  async function connect(pin, host) {
    if (q.get('net') !== 'bc') { const r = await timeout(roomP, 2500); if (r?.join) try { let f = () => {}, l = []; const N = new RoomNet(await r.join('bb-' + pin), x => { l = x; f(x); }); N.late = g => { f = g; f(l); }; return N; } catch {}
      const p = await PeerNet.open(pin, host, 'bb'); if (p) return p; }
    let f = () => {}, l = []; const N = new BCNet(pin, x => { l = x; f(x); }, 'bb'); N.late = g => { f = g; f(l); }; return N;
  }
  const link = () => `${location.origin}${location.pathname}?id=${ID}&join=${Y.pin}${Y.extra()}`;
  function drawQR() { const c = qrcode(0, 'M'); c.addData(link()); c.make(); const n = c.getModuleCount(); let d = ''; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (c.isDark(y, x)) d += `M${x} ${y}h1v1h-1z`; $('qrImg').innerHTML = `<svg viewBox="-2 -2 ${n + 4} ${n + 4}" shape-rendering="crispEdges" role="img" aria-label="Scan to fall in"><rect x="-2" y="-2" width="${n + 4}" height="${n + 4}" fill="#fff"/><path d="${d}" fill="#0b1020"/></svg>`; $('qrTxt').textContent = Y.net.kind === 'bc' ? 'No connection to other phones here. Other tabs of this browser can join.' : 'Scan it. You’re a brick.'; }
  let chipKey = ''; function drawChips() { const l = peers.filter(p => cols.has(p.id)).map(p => ({me: p.id === myId, c: cols.get(p.id), h: p.id === Y.handId, s: p.id === myId ? A.score : num(p.presence?.sc, 1e7) ? p.presence.sc : 0})).sort((x, y) => y.s - x.s), k = JSON.stringify(l); if (k === chipKey || !Y.net) return; chipKey = k; $('chips').replaceChildren(...l.map(p => { const n = document.createElement('span'); n.className = 'chip' + (p.me ? ' me' : ''); n.style.background = css(p.c); n.textContent = `${p.h ? 'HAND ' : ''}${p.me ? 'YOU' : name(p.c)} ${p.s.toLocaleString('en')}`; return n; })); }
  function ui() { $('bHand').classList.toggle('on', Y.wantHand); $('bHand').setAttribute('aria-pressed', Y.wantHand); $('bHand').lastElementChild.textContent = Y.wantHand ? 'be a brick' : 'be the hand'; $('bFriends').classList.toggle('on', !!Y.net); $('bFriends').hidden = !!Y.net && !Y.host; }

  // ---------------------------------------------------------------- your real hand
  const camC = $('camPic').getContext('2d'); let camMsg = '';
  const butter = new HandButter({
    onhand(h) { Y.point(h.u * innerWidth, h.v * innerHeight, h.pinch, 'cam'); P.roll = clamp(h.roll * .7, -.9, .9); puppet.set(h.pts); camMsg = h.pinch ? 'pinch!' : h.armed ? '' : 'open your hand'; drawCam(h.raw, h.pinch); },
    onlost() { P.down = false; camMsg = 'where’s your hand?'; drawCam(null); }, onstate(s, t) { camMsg = t; $('camTxt').textContent = t; if (s === 'off') { drawCam(null); $('camBox').hidden = true; if (Y.wantHand && t) A.think(t, 4); } }});
  function drawCam(p, pinch) { const c = camC.canvas, v = butter.video; camC.save(); camC.translate(c.width, 0); camC.scale(-1, 1); if (v.videoWidth) camC.drawImage(v, 0, 0, c.width, c.height); else camC.clearRect(0, 0, c.width, c.height); camC.fillStyle = '#0b102066'; camC.fillRect(0, 0, c.width, c.height); if (p) { camC.strokeStyle = pinch ? '#5dff8a' : '#ffcf00'; camC.lineWidth = 5; camC.lineCap = 'round'; for (const [i, j] of BONES) { camC.beginPath(); camC.moveTo(p[i].x * c.width, p[i].y * c.height); camC.lineTo(p[j].x * c.width, p[j].y * c.height); camC.stroke(); } } camC.restore(); $('camTxt').textContent = camMsg; }
  Y.butter = butter; Y.link = link; Object.defineProperty(Y, 'peers', {get: () => peers}); Y.puppet = puppet; Y.P = P;
  $('bHand').onclick = () => Y.toggleHand(); $('bFriends').onclick = () => Y.open();
  $('qrShare').onclick = async () => { try { if (navigator.share) await navigator.share({title: 'Be a brick', url: link()}); else { await navigator.clipboard.writeText(link()); $('qrShare').textContent = 'copied'; setTimeout(() => $('qrShare').textContent = 'send the link', 1500); } } catch {} }; $('qrX').onclick = () => { $('qr').hidden = true; }; addEventListener('pagehide', () => { butter.stop(); });
  ui(); return Y;
}
