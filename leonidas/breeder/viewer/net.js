// net.js: how the phones of one party reach each other. Shared by together.js and party.js.
// In order: the Claude artifact "room", else PeerJS (the free PeerJS server introduces the phones, then
// WebRTC phone to phone, the host relaying), else BroadcastChannel (tabs of this browser only).
// Each transport only carries one small "presence" object per player; nothing is stored anywhere.
export const myId = Math.random().toString(36).slice(2, 10);
// The room capability may resolve late or to null: never block on it.
export const roomP = (async () => { try { return window.claude?.use ? await window.claude.use('room') : null; } catch { return null; } })();
export const timeout = (p, ms) => Promise.race([p, new Promise(ok => setTimeout(() => ok(null), ms))]);

export class RoomNet {
  constructor(nr, onPeers) {
    this.kind = 'room'; this.nr = nr;
    this.off = nr.onPeers(ch => onPeers(ch.peers.filter(p => p.kind !== 'agent').map(p => ({id: p.peer, me: p.isMe && p.sameTab, presence: p.presence}))), () => {});
  }
  set(obj) { this.nr.presence(obj).catch(() => {}); }
  leave() { try { this.off(); this.nr.leave(); } catch {} }
}
export class BCNet {
  constructor(pin, onPeers, ns = 'bt') {
    this.kind = 'bc'; this.cb = onPeers; this.peers = new Map(); this.mine = {};
    this.ch = new BroadcastChannel(ns + '-' + pin);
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
const HUB = (pin, ns) => 'gumball-' + ns + '-' + pin;
export class PeerNet {
  static async open(pin, host, ns = 'bt') {
    if (!await loadPeer()) return null;
    return new Promise(ok => {
      let done = false; const fin = v => { if (!done) { done = true; ok(v); } };
      let pe; try { pe = host ? new Peer(HUB(pin, ns), peerOpts()) : new Peer(peerOpts()); } catch { return fin(null); }
      const t = setTimeout(() => { try { pe.destroy(); } catch {} fin(null); }, 8000);
      pe.on('open', () => { clearTimeout(t); fin(new PeerNet(pe, pin, host, ns)); });
      pe.on('error', e => { if (!done) { clearTimeout(t); try { pe.destroy(); } catch {} fin(e && e.type === 'unavailable-id' ? 'taken' : null); } });
    });
  }
  constructor(pe, pin, host, ns) {
    this.kind = 'peer'; this.ns = ns; this.pe = pe; this.host = host; this.mine = {}; this.peers = new Map(); this.conns = new Set(); this.cb = null; this.list = [];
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
    const c = this.c = this.pe.connect(HUB(this.pin, this.ns), {reliable: true});
    c.on('open', () => { this.everHost = true; this.nohost = false; this.send(); });
    c.on('data', m => { if (c === this.c && m && Array.isArray(m.list)) { this.list = m.list.slice(0, 8); this.emit(); } });
    c.on('close', () => { if (c === this.c) { this.list = []; this.emit(); } });
  }
  on(cb) { this.cb = cb; }
  set(obj) { this.mine = obj; if (this.host) this.push(); else { this.send(); this.emit(); } }
  send() { if (this.c && this.c.open) this.c.send({id: myId, p: this.mine}); }
  // many small updates a second (a falling brick, a moving hand) go out together, at most ~16 times a second
  push() { const now = Date.now(); clearTimeout(this.pt); if (now - (this.pushed || 0) < 60) { this.pt = setTimeout(() => this.push(), 62 - (now - this.pushed)); return; } this.pushed = now; this.flush(); }
  flush() { const list = [{id: myId, p: this.mine}, ...[...this.peers].map(([id, v]) => ({id, p: v.p}))]; for (const c of this.conns) if (c.open) c.send({list}); this.list = list; this.emit(); }
  emit() { if (!this.cb) return; this.cb([{id: myId, me: true, presence: this.mine}, ...this.list.filter(x => x && x.id !== myId).map(x => ({id: String(x.id), me: false, presence: x.p}))]); }
  leave() { this.gone = true; clearInterval(this.iv); clearTimeout(this.pt); try { this.pe.destroy(); } catch {} }
}

