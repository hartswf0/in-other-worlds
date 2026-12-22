// track.js: Hand Butter and Head Butter for this page. Two hands and a head from one camera.
//
// Ported from Watson Hartsoe's Brain Butter · Head Butter (tractor-dce-gyo/head-butter/index.html), with its thresholds:
//  - one model job in flight; between its answers every camera frame moves the hand by matching small patches (transport)
//  - only a measured thumb-to-index distance may start or end a pinch; an opening needs a second look
//  - the aim is held from the moment the fingers begin to close (pinchTarget)
//  - a hand that drops out keeps its brick for 920 ms and takes it back when it returns
//  - the free hand lifts (open palm up or down) and turns (pinch and sweep)
//  - the head moves the eye behind the glass (measure, estimate)
// Pictures stay in this page's memory.
const PI = Math.PI, C = {z0: 2.4, min: .55, max: 7, hfov: 58};
export const bound = (a, b, c) => Math.min(Math.max(a, b), c);
export class OneEuro {
  constructor(cut = 1.7, beta = .62) { this.cut = cut; this.beta = beta; }
  step(v, t) { if (this.t == null) { this.t = t; this.dx = 0; this.prev = this.val = v; return v; } const dt = bound(t - this.t, .001, .1), al = f => 1 / (1 + 1 / (2 * PI * f * dt)); this.dx += al(1) * ((v - this.prev) / dt - this.dx); this.t = t; this.prev = v; return this.val += al(this.cut + this.beta * Math.abs(this.dx)) * (v - this.val); }
}

// ---- the picture as three small grey ones, and where a patch of it went in the next picture
function pyramid({width: w, height: h, data}) {
  const first = new Uint8Array(w * h); for (let i = 0, k = 0; i < first.length; i++, k += 4) first[i] = (data[k] + data[k + 1] * 2 + data[k + 2]) >> 2;
  const L = [{w, h, a: first}];
  for (let k = 1; k <= 2; k++) { const q = L[k - 1], w = q.w >> 1, h = q.h >> 1, a = new Uint8Array(w * h), p = q.a; for (let y = 0, i = 0; y < h; y++) for (let x = 0, j = 2 * y * q.w; x < w; x++, j += 2) a[i++] = (p[j] + p[j + 1] + p[j + q.w] + p[j + q.w + 1]) >> 2; L.push({w, h, a}); }
  return L;
}
function movement(prev, next, p) {
  let dx = 0, dy = 0;
  for (let k = 2; k >= 0; k--) {
    const {w, h, a} = prev[k], b = next[k].a, x = Math.round(p.x * w), y = Math.round(p.y * h), rad = k === 2 ? 3 : 4, range = k === 2 ? 7 : 2; if (x <= rad || x >= w - rad || y <= rad || y >= h - rad) return null;
    const at = y * w + x; let best = Infinity, ix = 0, iy = 0, lo = 255, hi = 0;
    for (let j = -rad; j <= rad; j += 2) for (let i = -rad; i <= rad; i += 2) { const v = a[at + j * w + i]; lo = Math.min(v, lo); hi = Math.max(v, hi); } if (hi - lo < 12) return null;
    const x1 = Math.max(2 * dx - range, rad - x), x2 = Math.min(2 * dx + range, w - rad - 1 - x), y1 = Math.max(2 * dy - range, rad - y), y2 = Math.min(2 * dy + range, h - rad - 1 - y);
    for (let v = y1; v <= y2; v++) for (let u = x1; u <= x2; u++) { let err = Math.abs(u) * .75 + Math.abs(v) * .75; const st = v * w + u; for (let j = -rad; j <= rad && err < best; j++) { const off = at + j * w; for (let i = off - rad; i <= off + rad; i++) err += Math.abs(a[i] - b[i + st]); } if (err < best) { best = err; ix = u; iy = v; } }
    if (best > 34 * (2 * rad + 1) ** 2) return null; dx = ix; dy = iy;
  }
  return {x: dx / prev[0].w, y: dy / prev[0].h};
}
const shift = (p, d) => ({...p, x: bound(p.x + d.x, 0, 1), y: bound(p.y + d.y, 0, 1)});
function median(ds) { const P = ds.filter(Boolean), n = k => P.map(p => p[k]).sort((a, b) => a - b)[P.length >> 1] || 0; return {x: n('x'), y: n('y')}; }
function transport(prev, next, base) {
  if (!prev || !next || prev === next || prev[0].w !== next[0].w || prev[0].h !== next[0].h) return base; let head = base.head;
  if (head) { const l = movement(prev, next, head.l), r = movement(prev, next, head.r), nose = movement(prev, next, {x: (head.l.x + head.r.x) / 2, y: (head.l.y + head.r.y) / 2 + .037}), mid = median([l, r, nose]), ok = d => d && Math.hypot(d.x - mid.x, d.y - mid.y) < .015 ? d : mid; head = {l: shift(head.l, ok(l)), r: shift(head.r, ok(r))}; }
  const hands = (base.hands || []).map(f => { const o = {}; for (const i of [0, 4, 5, 8, 9, 12, 17]) o[i] = movement(prev, next, f[i]); const mid = median(Object.values(o)), m = f.map((p, i) => shift(p, o[i] && Math.hypot(o[i].x - mid.x, o[i].y - mid.y) < .046 ? o[i] : mid)); m.pinch = f.pinch; m.side = f.side; return m; });
  return {head, hands};
}

// hooks: size() -> [W, H]; free() -> may a hand take something now; attract(t, x, y, now, ratio, dt, fresh) -> {key, x, y} or null;
// take(key, x, y) -> bool; move(x, y, lift, turn); drop(x, y); lost(); held() -> {x, y}; claw(i, x, y, closed, twist, open, focus, waiting) / claw(i) hides it
export class Track {
  constructor(hooks) { this.k = hooks; this.video = Object.assign(document.createElement('video'), {muted: true, playsInline: true}); this.video.setAttribute('playsinline', ''); this.cv = document.createElement('canvas'); this.cx = this.cv.getContext('2d', {alpha: false, willReadFrequently: true}); this.n = 0; this.stats = {jobs: 0, flow: 0, ms: 0, late: 0}; this.clear(); }
  clear() { this.tracks = [null, null]; this.lead = null; this.pose = this.cur = this.anchor = null; this.staged = this.busy = false; this.lastAnchor = -1; this.lastMotion = this.sendAt = 0; this.lastTime = -1; this.base = this.meas = null; this.eye = null; this.lat = 0; this.ready = {}; }
  get on() { return !!this.stream; }
  async start(stream = null) {
    this.stop(); const id = ++this.n, fail = t => { if (id === this.n) { this.stop(); this.k.state('off', t); } return false; };
    if (!stream && !navigator.mediaDevices?.getUserMedia) return fail('This browser gives no camera. Drag still works.');
    this.k.state('ask', 'Allow the camera. The pictures stay on this device.');
    try { stream ||= await navigator.mediaDevices.getUserMedia({audio: false, video: {width: {ideal: 640}, height: {ideal: 480}, frameRate: {ideal: 30, max: 30}, facingMode: 'user'}}); } catch (e) { return fail(e?.name === 'NotAllowedError' ? 'The camera is off. Drag still works.' : 'No camera found. Drag still works.'); }
    if (id !== this.n) { stream.getTracks().forEach(t => t.stop()); return false; }
    this.stream = stream; this.video.srcObject = stream; stream.getVideoTracks()[0].onended = () => fail('The camera stopped. Drag still works.'); try { await this.video.play(); } catch {} if (id !== this.n) return false;
    this.k.state('load', 'Loading your hand…');
    try { this.w = new Worker(new URL('./trackworker.js', import.meta.url)); } catch { return fail('Hand tracking does not start here. Drag still works.'); }
    const base = new URL('./lib/mediapipe/', import.meta.url).href; this.w.onerror = () => fail('Hand tracking does not start here. Drag still works.'); this.w.onmessage = e => id === this.n && this.recv(e.data, fail, base); this.w.postMessage({load: 'hands', base});
    this.wd = setTimeout(() => !this.ready.hands && fail('Hand tracking took too long. Drag still works.'), 50000); return true;
  }
  stop() { this.n++; clearTimeout(this.wd); this.stream?.getTracks().forEach(t => t.stop()); this.w?.terminate(); this.stream = this.w = null; this.video.srcObject = null; if (this.lead !== null) this.k.lost(); this.k.claw(0); this.k.claw(1); this.clear(); }
  recv(m, fail, base) {
    const now = performance.now();
    if (m.ready) { this.ready[m.k] = true; if (m.k === 'hands') { clearTimeout(this.wd); this.t0 = now; this.k.state('on', 'Show your open hand to the camera.'); this.w.postMessage({load: 'head', base}); } return; }
    if (m.k) return m.k === 'hands' ? fail('Hand tracking does not start here. Drag still works.') : null;
    this.busy = false; if (m.error) return fail('Hand tracking stopped. Drag still works.');
    this.stats.jobs++; this.lat = this.lat * .72 + Math.min(now - m.time, 350) * .28; this.stats.ms = this.lat; if (now - m.time > 450 * (this.slowOK || 1)) { this.stats.late++; this.anchor = null; return; }
    m.hands = m.hands.filter(h => h?.length === 21 && h.every(q => Number.isFinite(q.x + q.y))); m.hands.forEach((f, i) => { f.pinch = this.ratio(f); f.side = m.sides[i]; });
    this.pose = transport(this.anchor, this.cur, m); this.anchor = null; this.lastAnchor = now; this.staged = true;
  }
  ratio(f) { const v = this.video, as = (v.videoHeight || 480) / (v.videoWidth || 640), l = (a, b) => Math.hypot(a.x - b.x, (a.y - b.y) * as); return l(f[8], f[4]) / Math.max(.03, l(f[5], f[17]), l(f[0], f[9]) * .8); }
  // call once per drawn frame
  step() {
    const v = this.video, now = performance.now(), slow = this.slowOK || 1; if (!this.w || !this.stream) return;
    if (this.ready.hands && v.readyState >= 2) {
      if (this.lastTime === v.currentTime) { if (this.staged && this.pose) { this.paint(this.pose, now, true); this.staged = false; } }
      else {
        this.lastTime = v.currentTime; const r = v.videoHeight / v.videoWidth, w = 4 * Math.round(352 / Math.max(1, r) / 4), h = 4 * Math.round(w * r / 4); if (this.cv.width !== w || this.cv.height !== h) { this.cv.width = w; this.cv.height = h; this.cur = null; }
        this.cx.drawImage(v, 0, 0, w, h); const img = this.cx.getImageData(0, 0, w, h), next = pyramid(img);
        if (this.pose && now - this.lastAnchor < 420 * slow && now - this.lastMotion < 235 * slow) { this.pose = transport(this.cur, next, this.pose); this.paint(this.pose, now, this.staged); this.stats.flow++; } else if (this.staged && this.pose) this.paint(this.pose, now, true);
        this.staged = false; this.cur = next; this.lastMotion = now;
        if (!this.busy && now >= this.sendAt) { this.anchor = next; this.busy = true; this.sentAt = now; this.sendAt = now + (this.lead !== null || this.tracks.some(t => t?.focus || t?.aim) ? 40 : 80); this.w.postMessage({time: now, head: this.ready.head && (this.headTurn = !this.headTurn), width: w, height: h, pixels: img.data.buffer}, [img.data.buffer]); }
      }
    }
    const stale = this.lastAnchor > 0 && now - this.lastAnchor > 500 * slow;
    if (this.busy && now - this.sentAt > 6000 * slow) { this.stop(); this.k.state('off', 'Hand tracking stopped. Drag still works.'); return; }
    for (let i = 0; i < 2; i++) { const t = this.tracks[i]; if (t && (stale || t.absent) && now - t.last > (i === this.lead ? 920 : 305) * slow) { if (this.lead === i) { this.lead = null; this.k.lost(); } this.tracks[i] = null; this.k.claw(i); } }
    if (this.faceAt && now - this.faceAt > 900 * slow) this.eye = null;
  }
  paint(p, now, sure) {
    if (p.head) { const {l, r} = p.head, as = this.video.videoWidth / this.video.videoHeight, span = Math.hypot(l.x - r.x, (l.y - r.y) / as); if (span > .012 && span < .85) { const m = {u: 1 - (l.x + r.x) / 2, v: (l.y + r.y) / 2, span}, b = this.base ||= m, z = bound(C.z0 * b.span / m.span, C.min, C.max), k = 2 * z * Math.tan(PI * C.hfov / 360) * 1.12; this.eye = {x: bound((m.u - b.u) * k, -1.3, 1.3), y: bound((b.v - m.v) * k / as, -.8, .95), z: bound(z, 1.2, 4.5)}; this.faceAt = now; } }
    this.hands(p.hands || [], now, sure);
  }
  pinchTarget(t, hit, ratio, now) {   // hold the aim from the start of closing until the pinch is certain
    const near = (a, b, r) => a && b && Math.hypot(a.x - b.x, a.y - b.y) <= r; if (t.aimSeen != null && now - t.aimSeen > 180) t.aim = t.pinchAim = null; t.aimSeen = now;
    if (ratio > .5 && !t.closed) { t.pinchAim = null; if (hit) t.aim = {id: hit, time: now, point: {...t.point}, palm: {...t.palm}}; else if (t.aim && (now - t.aim.time > 160 || !near(t.point, t.aim.point, .045))) t.aim = null; return hit; }
    if (!t.pinchAim && t.aim && now - t.aim.time < 200 && near(t.point, t.aim.point, .08)) t.pinchAim = {...t.aim, started: now}; const L = t.pinchAim;
    if (L && (now - L.started > 500 || !near(t.palm, L.palm, .07) || !near(t.point, L.point, .14))) { t.pinchAim = t.aim = null; return null; } return L?.id || hit;
  }
  hands(list, now, sure) {
    const [W, H] = this.k.size(), v = this.video, as = (v.videoHeight || 480) / (v.videoWidth || 640), len = (a, b) => Math.hypot(a.x - b.x, (a.y - b.y) * as), T = this.tracks, free = new Set([0, 1]), got = [], slow = this.slowOK || 1;
    const cost = (i, f) => { const t = T[i]; if (!t) return .24 + Math.abs((1 - f[0].x) - i) * .09; const a = bound(now - t.last, 0, 85), w = {x: t.pts[0].x + (t.wx || 0) * a, y: t.pts[0].y + (t.wy || 0) * a}; return len(w, f[0]) * .68 + len(t.pts[9], f[9]) * .32 + (t.side && f.side && f.side !== t.side ? .13 : 0); };
    const pair = list.length === 2 ? (cost(0, list[0]) + cost(1, list[1]) <= cost(0, list[1]) + cost(1, list[0]) ? [0, 1] : [1, 0]) : null;
    list.forEach((f, j) => {
      const i = pair ? pair[j] : [...free].sort((a, b) => cost(a, f) - cost(b, f))[0]; if (i == null) return; const old = T[i];
      if (i === this.lead && old) { if (len(f[0], old.pts[0]) > bound(.125 + (now - old.last) * .0013, .17, .33)) return; if (old.absent && old.side && f.side && old.side !== f.side && len(f[0], old.pts[0]) > .075) return; }
      free.delete(i); const t = T[i] ??= {closed: false}, el = now - (t.last ?? now - 33), back = t.absent || el > 250 * slow, inst = this.ratio(f), r = sure ? f.pinch ?? inst : inst; if (!sure && (t.closed ? inst > .54 : inst < .56)) this.sendAt = 0;
      const tip = {x: .08 + .84 * ((.85 - f[8].x) / .7), y: .08 + .84 * ((f[8].y - .12) / .76)}, e = t.point && !back ? bound(1 - Math.exp(-el / (t.closed ? 16 : 11)), t.closed ? .58 : .72, .97) : 1;
      const x = bound((t.point?.x || 0) * (1 - e) + e * tip.x, .004, .996), y = bound((t.point?.y || 0) * (1 - e) + e * tip.y, .004, .996);
      if (t.pts && !back && el > 5) { t.wx = bound(.5 * (t.wx || 0) + .5 * (f[0].x - t.pts[0].x) / el, -.0014, .0014); t.wy = bound(.5 * (t.wy || 0) + .5 * (f[0].y - t.pts[0].y) / el, -.0014, .0014); } else t.wx = t.wy = 0;
      t.point = {x, y}; t.palm = {x: 1 - f[9].x, y: f[9].y}; t.last = now; t.pts = f; t.absent = false; if (sure && f.side) t.side = f.side;
      const held = this.lead === i && this.k.held(); if (back) { t.aim = t.pinchAim = t.focus = null; if (held) { t.rejoin = true; t.aux = null; t.openCand = t.openFlow = false; t.off = {x: held.x - x * W, y: held.y - y * H, fx: x * W, fy: y * H}; } }
      const was = t.focus; t.focus = this.lead !== null || !this.k.free() ? null : this.k.attract(t, x * W, y * H, now, inst, el, back); const hit = t.focus?.key || null, key = this.lead !== null ? null : this.pinchTarget(t, hit, r < .61 ? .49 : r, now); if (key && key !== hit && was?.key === key) t.focus = was;
      let closed = t.closed; if (sure) { if (t.closed) { if (r >= .66) { if (t.openCand || !t.rejoin && t.openFlow && r > .8) closed = false; else { t.openCand = true; this.sendAt = 0; } } else t.openCand = t.rejoin = false; } else closed = r < (key ? .455 : .32); if (!closed && r > .59) t.opened = true; }
      t.openFlow = !sure && inst > .6 && closed; const start = closed && !t.closed, end = !closed && t.closed; if (start) t.openCand = t.rejoin = false; t.closed = closed;
      let u = x * W, w = y * H; if (t.focus && this.lead === null) { u = t.focus.x; w = t.focus.y; } if (start) t.off = {x: u - x * W, y: w - y * H, fx: x * W, fy: y * H};
      if (i === this.lead && t.off && closed) { const o = t.off, k = bound(1 - Math.hypot(u - o.fx, w - o.fy) / Math.max(90, Math.hypot(o.x, o.y) * 2.5), 0, o.k ?? 1); o.k = k; u += o.x * k; w += o.y * k; }
      got.push({i, t, key, start, end, u, w, inst}); const tw = bound(Math.atan2(f[9].x - f[0].x, (f[0].y - f[9].y) * as), -.85, .85); this.k.claw(i, u, w, closed, tw * .77, bound((inst - .3) / .71, .02, 1), !!t.focus);
    });
    for (const i of free) if (T[i]) { const t = T[i]; if (!t.absent) { t.openCand = t.openFlow = false; t.focus = null; t.absent = true; this.k.claw(i, null, null, t.closed, 0, 0, false, true); } }
    for (const {i, t, key, start, end, u, w, inst} of got) {
      if (start && t.opened && this.lead === null && this.k.free() && key && this.k.take(key, u, w)) { this.lead = i; t.aux = null; t.focus = null; t.lift = 0; t.turn = 0; t.dx = u; t.dy = w; }
      if (this.lead !== i) continue; if (end) { this.lead = null; this.k.drop(t.dx, t.dy); t.aim = t.pinchAim = null; continue; } if (t.openCand || !sure && inst > .54) continue;
      const s = T[1 - i]; if (s && !s.absent) { if (!t.aux || t.aux.closed !== s.closed) t.aux = {...s.palm, closed: s.closed, lift: t.lift}; if (!s.closed) t.lift = bound(t.aux.lift + (t.aux.y - s.palm.y) * 30, 0, 14); else if (Math.abs(s.palm.x - t.aux.x) > .095) { t.turn += s.palm.x > t.aux.x ? 1 : -1; t.aux.x = s.palm.x; } } else t.aux = null;
      t.dx = u; t.dy = w; this.k.move(u, w, t.lift, t.turn);
    }
  }
}
