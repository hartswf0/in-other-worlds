// handbutter.js: your own hand, through the front camera, as a giant hand in the sky.
//
// Adapted from Watson Hartsoe's Hand Butter (tractor-dce-gyo/WAG-HAND-BUTTER.HTML) and the way The Bucket Bet
// in the Mega F.A.R.E. Lab handles stale movement (up-back-cerebro/motion-reliability.md). Kept from there: one frame in
// flight and none queued; a frame older than AGE says nothing; a pinch only counts after the hand has been
// seen open twice; a lost hand lets go; close and open have different thresholds.
// The pictures go to a worker in this page and nowhere else. What comes out is 21 points.
const AGE = 260, GAP = 380, STALL = 6000, SIZE = 320;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
class Euro {   // the One Euro filter: steady when you hold still, quick when you move
  constructor(cut = 1.7, beta = .62) { this.cut = cut; this.beta = beta; }
  step(v, t) { if (this.t == null) { this.t = t; this.dx = 0; this.p = this.v = v; return v; } const dt = clamp(t - this.t, .001, .1), a = f => 1 / (1 + 1 / (6.2832 * f * dt)); this.dx += a(1) * ((v - this.p) / dt - this.dx); this.t = t; this.p = v; return this.v += a(this.cut + this.beta * Math.abs(this.dx)) * (v - this.v); }
}
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], len = a => Math.hypot(...a) || 1e-6, unit = a => { const l = len(a); return a.map(x => x / l); }, cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];

// 21 camera points -> the same hand lying along +Z with its back up, fingertip (or pinch) at the origin.
// Units: the palm is 6.6 long, which is how big the giant hand is in studs.
export function canon(w, side, pinch, prevSide = 1) {
  const P = w.map(q => [-q.x, -q.y, q.z]);   // seen by you, not by the camera: your right is right, up is up, and towards the screen is away from you
  const f = unit(sub([0, 1, 2].map(i => (P[5][i] + P[9][i]) / 2), P[0])), acr = sub(P[17], P[5]); let n = unit(cross(f, acr));
  let curl = 0; for (const [a, b] of [[5, 8], [9, 12], [13, 16], [17, 20]]) curl += dot(sub(P[b], P[a]), n); curl += dot(sub(P[4], P[2]), n);   // fingers fold towards the palm, so the back is on the other side
  const palm = len(sub(P[9], P[0])), s = Math.abs(curl) > palm * .7 ? -Math.sign(curl) : prevSide || 1; n = n.map(x => x * s);
  const x = cross(n, f), k = 6.6 / palm, o = pinch ? [0, 1, 2].map(i => (P[4][i] + P[8][i]) / 2) : P[8], out = [];
  for (const q of P) { const d = sub(q, o); out.push(dot(d, x) * k, dot(d, n) * k, dot(d, f) * k - (pinch ? 0 : .9)); }
  return {pts: out, side: s, roll: Math.atan2(f[0], Math.max(.2, f[1]))};
}

export class HandButter {
  constructor({onhand = () => {}, onlost = () => {}, onstate = () => {}} = {}) { Object.assign(this, {onhand, onlost, onstate}); this.video = document.createElement('video'); this.video.muted = this.video.playsInline = true; this.video.setAttribute('playsinline', ''); this.stats = {sent: 0, used: 0, late: 0, bad: 0, ms: 0}; this.id = 0; }
  get on() { return !!this.stream; }
  async start(stream = null) {
    this.stop(); const id = ++this.id; const fail = t => { if (id === this.id) { this.stop(); this.onstate('off', t); } return false; };
    if (!stream && !navigator.mediaDevices?.getUserMedia) return fail('No camera here. Use your finger or mouse.');
    this.onstate('asking', 'Allow the camera');
    try { stream ||= await navigator.mediaDevices.getUserMedia({audio: false, video: {facingMode: 'user', width: {ideal: 640}, height: {ideal: 480}, frameRate: {ideal: 30}}}); } catch (e) { return fail(e?.name === 'NotAllowedError' ? 'No camera, no problem. Use your finger or mouse.' : 'No camera found. Use your finger or mouse.'); }
    if (id !== this.id) { stream.getTracks().forEach(t => t.stop()); return false; }
    this.stream = stream; this.video.srcObject = stream; try { await this.video.play(); } catch {}
    this.onstate('loading', 'Loading the hand tracker…');
    try { this.worker = new Worker(new URL('./handworker.js', import.meta.url)); } catch { return fail('Hand tracking can’t start here. Use your finger or mouse.'); }
    this.worker.onerror = () => fail('Hand tracking can’t start here. Use your finger or mouse.');
    this.worker.onmessage = ({data}) => { if (id === this.id) this.recv(data, fail); };
    this.worker.postMessage({load: 1, base: new URL('./lib/mediapipe/', import.meta.url).href});
    this.wd = setTimeout(() => !this.ready && fail('Hand tracking took too long. Use your finger or mouse.'), 45000);
    return true;
  }
  stop() { this.id++; clearTimeout(this.wd); clearInterval(this.iv); this.stream?.getTracks().forEach(t => t.stop()); this.worker?.terminate(); this.stream = this.worker = null; this.video.srcObject = null; this.ready = false; this.busy = 0; this.reset(); }
  reset() { this.f = Array.from({length: 2}, () => new Euro(2.4, 9)); this.wf = null; this.open = 0; this.armed = false; this.pinch = false; this.seen = 0; this.wrist = null; this.side = 0; this.lead = null; }
  recv(m, fail) {
    if (m.error) return fail('Hand tracking can’t start here. Use your finger or mouse.');
    if (m.ready) { this.ready = true; this.at = performance.now(); this.onstate('on', 'Show your hand to the camera'); this.iv = setInterval(() => this.tick(), 8); return; }
    if (m.seq !== this.busy) return; this.busy = 0; const now = performance.now(), age = now - m.time; this.stats.ms += (age - this.stats.ms) * .1; this.at = now;
    if (age > AGE * (this.slowOK || 1)) { this.stats.late++; return; }
    const good = m.hands.filter(h => h.p?.length === 21 && h.w?.length === 21 && h.p.every(q => Number.isFinite(q.x + q.y + q.z) && Math.abs(q.x) < 2 && Math.abs(q.y) < 2)); if (!good.length) { this.stats.bad++; return; }
    const W = this.wrist, h = good.sort((a, b) => W ? Math.hypot(a.p[0].x - W.x, a.p[0].y - W.y) - Math.hypot(b.p[0].x - W.x, b.p[0].y - W.y) : size(b.p) - size(a.p))[0]; this.wrist = {x: h.p[0].x, y: h.p[0].y}; this.stats.used++; this.use(h, m.time);
  }
  use(h, ms) {
    const t = ms / 1000, D = (a, b) => { const p = h.w[a], q = h.w[b]; return Math.hypot(p.x - q.x, p.y - q.y, p.z - q.z); }, span = Math.max(.02, D(5, 17), D(0, 9) * .8), ratio = D(4, 8) / span; this.seen = performance.now(); this.ratio = ratio;
    if (ratio > .62) { this.open++; if (this.open >= 2) { this.armed = true; this.pinch = false; } } else { this.open = 0; if (this.armed && ratio < .44) this.pinch = true; }
    const tip = this.pinch ? {x: (h.p[4].x + h.p[8].x) / 2, y: (h.p[4].y + h.p[8].y) / 2} : h.p[8], reach = v => clamp(.08 + .84 * v, .004, .996);   // you never have to reach the very edge of the picture
    const u = this.f[0].step(reach((.85 - tip.x) / .7), t), v = this.f[1].step(reach((tip.y - .12) / .66), t);
    this.wf ||= h.w.map(() => [new Euro(3, 9), new Euro(3, 9), new Euro(2, 6)]); const w = h.w.map((q, i) => ({x: this.wf[i][0].step(q.x, t), y: this.wf[i][1].step(q.y, t), z: this.wf[i][2].step(q.z, t)}));
    const c = canon(w, h.side, this.pinch, this.side || (h.side === 'Left' ? 1 : -1)); this.side = c.side; const L = this.lead; if (L && t > L.t) { const k = clamp((t - L.t) / .05); L.du += k * ((u - L.u) / (t - L.t) - L.du); L.dv += k * ((v - L.v) / (t - L.t) - L.dv); L.u = u; L.v = v; L.t = t; } else this.lead = {u, v, du: 0, dv: 0, t};
    this.onhand({u, v, pinch: this.pinch, armed: this.armed, pts: c.pts, roll: c.roll, raw: h.p});
  }
  // where your hand is NOW: the last picture is already some milliseconds old, so carry on along its path that far
  now(ahead = 1) { const L = this.lead; if (!L) return null; const d = clamp(performance.now() / 1000 - L.t, 0, .11) * ahead, sp = Math.hypot(L.du, L.dv), k = clamp((sp - .12) / .3); return {u: clamp(L.u + L.du * d * k), v: clamp(L.v + L.dv * d * k), pinch: this.pinch, armed: this.armed}; }
  tick() {
    const v = this.video, now = performance.now(); if (this.seen && now - this.seen > GAP * (this.slowOK || 1)) { this.reset(); this.onlost(); }
    if (this.busy) { if (now - this.at > STALL * (this.slowOK || 1)) { this.stop(); this.onstate('off', 'The camera stopped. Use your finger or mouse.'); } return; }
    if (!this.ready || document.hidden || v.readyState < 2 || v.currentTime === this.last) return; this.last = v.currentTime; const id = this.id, s = Math.min(1, SIZE / Math.max(v.videoWidth, v.videoHeight)); this.busy = ++this.stats.sent;
    createImageBitmap(v, {resizeWidth: Math.round(v.videoWidth * s), resizeHeight: Math.round(v.videoHeight * s)}).then(frame => { if (id !== this.id) return frame.close(); this.worker.postMessage({seq: this.busy, time: Math.max(now, (this.lt || 0) + 1), frame}, [frame]); this.lt = now; }).catch(() => { this.busy = 0; });
  }
}
const size = p => Math.hypot(p[0].x - p[9].x, p[0].y - p[9].y);
export const BONES = [[0, 1], [1, 2], [2, 3], [3, 4], [0, 5], [5, 6], [6, 7], [7, 8], [5, 9], [9, 10], [10, 11], [11, 12], [9, 13], [13, 14], [14, 15], [15, 16], [13, 17], [0, 17], [17, 18], [18, 19], [19, 20]];
