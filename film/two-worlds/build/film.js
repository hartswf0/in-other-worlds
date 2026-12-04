/* TWO WORLDS MAKE A THIRD — the whole film as one function of time.
   draw(ctx, t, img) paints second t on a 960 x 960 canvas.  Nothing is random and
   nothing depends on the previous frame, so any frame can be rendered alone.
   Typed entities (the graph): O, G, P1, P2, P3, SQ, D1, D2, D3 are discs with
   position, radii, fill, fill alpha, stroke alpha.  Rules are keyframes on them. */
(function (root) {
  var A = (typeof module !== 'undefined' && module.exports) ? require('../assets/assets.js') : root.IOW_FILM_ASSETS;
  var F = 960, FPS = 24;
  var PAPER = [250, 242, 231], BLACK = [29, 28, 26], OCHRE = [196, 145, 51], GREEN = [30, 74, 65], NIGHT = [5, 6, 11], RED = [235, 61, 46];
  var clamp = function (v) { return v < 0 ? 0 : v > 1 ? 1 : v; };
  var ease = function (u) { u = clamp(u); return u * u * u * (u * (u * 6 - 15) + 10); };
  var lerp = function (a, b, u) { return a + (b - a) * u; };
  var ramp = function (t, a, b) { return ease((t - a) / (b - a)); };
  var rgb = function (c, a) { return 'rgba(' + Math.round(c[0]) + ',' + Math.round(c[1]) + ',' + Math.round(c[2]) + ',' + (a === undefined ? 1 : a) + ')'; };

  /* ---------- poses measured on the cards (card pixels -> frame pixels) ---------- */
  function P(k, x, y, r, ry) { var c = A.cards[k]; return { x: x * c.s, y: (y - c.top) * c.s, rx: r * c.s, ry: (ry || r) * c.s }; }
  var POSE = {
    c01: { O: P('c01', 340, 341, 198), G: P('c01', 552, 346, 174, 196) },
    c02: { O: P('c02', 289, 347, 192), G: P('c02', 510, 347, 192) },
    c03: { G: P('c03', 393, 357, 216), P1: P('c03', 393, 387, 186), O: P('c03', 395, 450, 122), P2: P('c03', 395, 482, 90) },
    c05: { G: P('c05', 243, 334, 183), P1: P('c05', 339, 334, 175), P3: P('c05', 434, 334, 159), P2: P('c05', 523, 336, 137), O: P('c05', 575, 330, 101) },
    c06: { G: P('c06', 233, 1199, 128), O: P('c06', 614, 1193, 111) },
    c07: { O: P('c07', 406, 1221, 172), G: P('c07', 379, 1195, 206), P1: P('c07', 489, 1240, 162) },
    c08: { SQ: P('c08', 398, 1204, 204), G: P('c08', 398, 1204, 200), O: P('c08', 494, 1131, 33) },
    c10: { G: P('c10', 374, 1171, 189), O: P('c10', 500, 1031, 55), D1: P('c10', 191, 1136, 25), D2: P('c10', 235, 1297, 15), D3: P('c10', 516, 1292, 31) }
  };

  /* ---------- schedule (seconds) ---------- */
  var S = {
    seed: { in0: 0.3, in1: 1.5, zoom0: 2.8, out0: 4.5, end: 5.5 },
    c01: { m0: 6.6, m1: 9.2 }, c02: { m0: 13.4, m1: 16.0 }, earth: { in0: 20.2, in1: 21.4 },
    c03: { m0: 22.6, m1: 25.6 }, c05: { m0: 29.8, m1: 32.8 }, c06: { m0: 37.0, m1: 39.6 }, c07: { m0: 43.8, m1: 46.4 }, c08: { m0: 50.6, m1: 53.2 },
    worlds: { zoom0: 57.4, zoom1: 59.9, t0: 59.6, span: 12, exit0: 71.1, exit1: 74.1 },
    c10: { m0: 71.1, m1: 74.1, a0: 74.9 },
    hex: { m0: 79.1, m1: 82.0, in0: 81.0, quote0: 82.6, quote1: 83.5, out0: 87, out1: 87.9 },
    title: { m0: 87.2, m1: 89.4, in0: 87.5, in1: 88.6, red1: 90.2, show1: 91.2, out0: 94.5, out1: 95.5 },
    end: 96
  };
  var ORDER = ['c01', 'c02', 'c03', 'c05', 'c06', 'c07', 'c08', 'c10'];
  ORDER.forEach(function (k) { var c = S[k]; if (c.a0 === undefined) c.a0 = c.m1; c.h1 = c.a0 + 3.6; });

  /* ---------- tracks: one list of [t, value] per actor field ---------- */
  var TR = {};
  function set(a, t, o) { for (var f in o) { var k = a + '.' + f; (TR[k] = TR[k] || []).push([t, o[f]]); } }
  function hold(a, t, fields) { (fields || ['x', 'y', 'rx', 'ry', 'c', 'fa', 'sa', 'sw']).forEach(function (f) { var tr = TR[a + '.' + f]; if (tr) tr.push([t, tr[tr.length - 1][1]]); }); }
  function val(k, t) {
    var tr = TR[k]; if (!tr) return 0; if (t <= tr[0][0]) return tr[0][1];
    for (var i = 1; i < tr.length; i++) if (t < tr[i][0]) {
      var a = tr[i - 1], b = tr[i], u = ease((t - a[0]) / (b[0] - a[0]));
      return (a[1] instanceof Array) ? [lerp(a[1][0], b[1][0], u), lerp(a[1][1], b[1][1], u), lerp(a[1][2], b[1][2], u)] : lerp(a[1], b[1], u);
    }
    return tr[tr.length - 1][1];
  }
  function st(a, t) { return { x: val(a + '.x', t), y: val(a + '.y', t), rx: val(a + '.rx', t), ry: val(a + '.ry', t), c: val(a + '.c', t), fa: val(a + '.fa', t), sa: val(a + '.sa', t), sw: val(a + '.sw', t) }; }
  var ALL = ['SQ', 'G', 'P1', 'P3', 'P2', 'O', 'D1', 'D2', 'D3'];
  var Z = [[0, ['SQ', 'O', 'G', 'P1', 'P3', 'P2']]];
  var holdAll = function (t) { ALL.forEach(function (a) { hold(a, t); }); hold('fx', t, ['lens', 'earth', 'p2earth', 'neck', 'hexm']); };

  var T = A.title, H = A.hex, HX = (F - H.w) / 2, HY = 30, TY = 330, WC = { x: 480, y: 480 };
  (function score() {
    var p, c, Q = 0.45;   // colours change quickly at the start of a rule, not as a long wash
    var xy = function (q) { return { x: q.x, y: q.y, rx: q.rx, ry: q.ry }; };
    /* SEED -> 01 THE THRESHOLD.  rule SPLIT: an opening starts inside the black disc and grows past its edge */
    p = POSE.c01;
    set('O', S.seed.end - 0.3, { x: p.O.x, y: p.O.y, rx: p.O.rx, ry: p.O.ry, c: BLACK, fa: 0, sa: 0, sw: 0 }); set('O', S.seed.end - 0.1, { fa: 1 });
    set('G', S.seed.end, { x: p.O.x + 40, y: p.O.y, rx: 0, ry: 0, c: PAPER, fa: 1, sa: 1, sw: 6 });
    ['P1', 'P2', 'P3', 'SQ', 'D1', 'D2', 'D3'].forEach(function (a) { set(a, 0, { x: 0, y: 0, rx: 0, ry: 0, c: PAPER, fa: 0, sa: 0, sw: 6 }); });
    set('fx', 0, { lens: 1, earth: 0, p2earth: 0, neck: 0, hexm: 0 });
    holdAll(S.c01.m0); set('G', S.c01.m1, p.G);
    /* 02 THE ENCOUNTER.  rule MEET: both take a colour, the overlap stays paper */
    c = S.c02; holdAll(c.m0); p = POSE.c02; set('O', c.m0 + Q, { c: OCHRE }); set('G', c.m0 + Q, { c: GREEN, sa: 0 });
    set('O', c.m1, xy(p.O)); set('G', c.m1, xy(p.G));
    hold('fx', S.earth.in0, ['earth']); set('fx', S.earth.in1, { earth: 1 });
    /* 03 THE NESTED WORLD.  rule NEST: the overlap opens into the inside of the other world; the third world is kept in it */
    c = S.c03; holdAll(c.m0); Z.push([c.m0, ['SQ', 'G', 'P1', 'P3', 'O', 'P2']]); p = POSE.c03;
    set('fx', c.m0 + 0.5, { lens: 0, earth: 0 });
    var lx = (POSE.c02.O.x + POSE.c02.G.x) / 2, ly = POSE.c02.O.y;
    set('P2', c.m0, { x: lx, y: ly, rx: 94, ry: 170, c: PAPER, fa: 1, sa: 0 }); set('P2', c.m1, p.P2);
    set('fx', c.m0, { p2earth: 1 });
    set('P1', c.m0, { x: lx, y: ly, rx: 94, ry: 170, c: PAPER, fa: 1, sa: 0 }); set('P1', c.m1, p.P1);
    set('G', c.m0 + Q, { c: BLACK }); set('G', c.m1, xy(p.G)); set('O', c.m1, p.O);
    /* 05 THE VARIATION.  rule ECHO: the inner world shuts; the discs fan out as outlines of one world */
    c = S.c05; holdAll(c.m0); p = POSE.c05;
    set('P2', c.m0 + 0.9, { rx: 0, ry: 0 }); Z.push([c.m0 + 0.9, ['SQ', 'G', 'P1', 'P3', 'P2', 'O']]);
    set('fx', c.m0 + 0.9, { p2earth: 1 }); set('fx', c.m0 + 0.95, { p2earth: 0 });
    set('P2', c.m0 + 0.9, { sa: 1 }); set('P2', c.m1, p.P2);
    set('P3', c.m0, { x: POSE.c03.P1.x, y: POSE.c03.P1.y, rx: POSE.c03.P1.rx, ry: POSE.c03.P1.ry, c: PAPER, fa: 1, sa: 0 }); set('P3', c.m0 + Q, { sa: 1 }); set('P3', c.m1, xy(p.P3));
    set('G', c.m0 + Q, { c: PAPER, sa: 1 }); set('G', c.m1, xy(p.G)); set('P1', c.m0 + Q, { sa: 1 }); set('P1', c.m1, xy(p.P1)); set('O', c.m1, p.O);
    /* 06 THE BRIDGE.  rule JOIN: the outlines close into one, a neck holds the two */
    c = S.c06; holdAll(c.m0); p = POSE.c06;
    set('G', c.m1 - 0.9, { c: PAPER, sa: 1 }); set('G', c.m1 - 0.9 + Q, { c: GREEN, sa: 0 }); set('G', c.m1, xy(p.G)); set('O', c.m1, p.O);
    ['P1', 'P2', 'P3'].forEach(function (a) { set(a, c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry }); hold(a, c.m1 - 0.9, ['sa', 'fa']); set(a, c.m1 - 0.9 + Q, { sa: 0, fa: 0 }); });
    hold('fx', c.m1 - 0.8, ['neck']); set('fx', c.m1, { neck: 1 });
    /* 07 THE PALIMPSEST.  rule TRACE: the other world thins to the lines it left */
    c = S.c07; holdAll(c.m0); Z.push([c.m0, ['SQ', 'P3', 'O', 'G', 'P1', 'P2']]); p = POSE.c07;
    set('fx', c.m0 + 0.7, { neck: 0 });
    set('O', c.m1, p.O); set('G', c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, fa: 0, sa: 1, sw: 6.5 });
    set('P1', c.m1, { x: p.P1.x, y: p.P1.y, rx: p.P1.rx, ry: p.P1.ry, sa: 1, sw: 6.5 });
    /* 08 THE ELSEWHERE.  rule HOLE: a ground grows out from behind; the lines give way to a round opening in it */
    c = S.c08; holdAll(c.m0); p = POSE.c08;
    set('SQ', c.m0, { x: p.SQ.x, y: p.SQ.y, rx: 0, ry: 0, c: GREEN, fa: 1 }); set('SQ', c.m1, xy(p.SQ));
    set('P3', c.m0, { x: POSE.c07.G.x, y: POSE.c07.G.y, rx: 0, ry: 0, c: PAPER, fa: 1, sa: 0 }); set('P3', c.m1, xy(p.G));
    set('G', c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, sa: 0 }); set('P1', c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, sa: 0 }); set('O', c.m1, p.O);
    /* WORLDS.  rule ENTER: the opening darkens and is gone through; rule ORBIT: ten worlds in 3 : 2 */
    c = S.worlds; holdAll(c.zoom0 - 0.2); var k = 800 / POSE.c08.G.rx;
    set('P3', c.zoom0 + 0.05, { c: NIGHT }); hold('P3', c.zoom0, ['rx', 'ry']); hold('SQ', c.zoom0, ['rx', 'ry']); hold('O', c.zoom0);
    set('P3', c.zoom1, { rx: 800, ry: 800 }); set('SQ', c.zoom1, { rx: POSE.c08.SQ.rx * k, ry: POSE.c08.SQ.ry * k }); hold('SQ', c.zoom1, ['fa']); set('SQ', c.zoom1 + 0.2, { fa: 0 });
    set('O', c.zoom1, { x: WC.x, y: WC.y, rx: 40, ry: 40 });
    /* 10 THE CONSTELLATION.  rule RELATE: every world goes out to one line and gathers into four */
    holdAll(c.exit0); p = POSE.c10;
    set('P3', c.exit1, xy(p.G)); hold('P3', c.exit1, ['fa']); set('P3', S.c10.a0, { fa: 0 });
    set('G', c.exit0, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, fa: 0, sa: 0, sw: 4.6 }); hold('G', c.exit1, ['sa']); set('G', S.c10.a0, { sa: 1 });
    set('O', c.exit0 + 1.6, p.O);
    [['D1', BLACK], ['D2', OCHRE], ['D3', GREEN]].forEach(function (d) { var q = p[d[0]]; set(d[0], c.exit1 - 0.01, { x: q.x, y: q.y, rx: q.rx, ry: q.ry, c: d[1], fa: 0 }); set(d[0], c.exit1, { fa: 1 }); });
    Z.push([c.exit1 - 0.01, ['SQ', 'P3', 'G', 'D1', 'D2', 'D3', 'O']]);
    /* HEXAGON.  rule FACET: the line takes six sides; the world sits in the side left open */
    c = S.hex; holdAll(c.m0);
    ['D1', 'D2', 'D3'].forEach(function (a) { set(a, c.m0 + 0.9, { rx: 0, ry: 0 }); });
    set('G', c.in0 - 0.5, { x: HX + H.cx, y: HY + H.cy, rx: H.R * 1.035, ry: H.R }); hold('fx', c.in0 - 0.6, ['hexm']); set('fx', c.in0 + 0.2, { hexm: 1 });
    hold('G', c.in0 + 0.3, ['sa']); set('G', c.m1, { sa: 0 });
    hold('O', c.in0 - 0.3); set('O', c.m1, { x: HX + H.fx, y: HY + H.fy, rx: 36, ry: 36 });
    /* TITLE.  rule NAME: the world goes to the word and becomes its O */
    c = S.title; holdAll(c.m0); set('O', c.m1, { x: T.x0 + T.ox, y: TY + T.oy, rx: T.r, ry: T.r }); hold('O', c.m1, ['c']); set('O', c.red1, { c: RED }); hold('O', c.red1, ['fa']); set('O', c.show1, { fa: 0 });
  })();

  /* ---------- the ten worlds ---------- */
  var WORLDS = A.worlds.map(function (w, i) { return { name: w.name, ring: i < 4 ? 0 : 1, i: i < 4 ? i : i - 4, order: i }; });
  var W_IN = Math.PI / 4, W_OUT = Math.PI / 6, PH_OUT = 0.3, PH_IN = 0.3 - Math.PI / 12;   // 3 : 2, first alignment 1 s in
  var R_IN = 190, R_OUT = 365, KY = 0.62, SZ_IN = 46, SZ_OUT = 58;
  function theta(w, tau) { return w.ring === 0 ? PH_IN + w.i * Math.PI / 2 + W_IN * tau : PH_OUT + w.i * Math.PI / 3 + W_OUT * tau; }
  /* turning coasts to a stop over about 0.6 s once the settling starts */
  function coast(tau) { var te = S.worlds.exit0 - S.worlds.t0; return tau < te ? tau : te + 0.6 * (1 - Math.exp(-(tau - te) / 0.6)); }
  /* RELATE: each world gathers into the nearest of the four places on the line (the disc's own place included);
     every place first takes the world nearest to it, so no place is filled from nothing */
  var TARGETS = (function () {
    var ring = POSE.c10.G, tg = [['O', OCHRE], ['D1', BLACK], ['D2', OCHRE], ['D3', GREEN]].map(function (d) { var q = POSE.c10[d[0]]; return { name: d[0], col: d[1], q: q, ang: Math.atan2(q.y - ring.y, q.x - ring.x) }; });
    var te = S.worlds.exit0 - S.worlds.t0 + 0.6, dist = function (a, b) { return Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b))); }, out = {}, free = WORLDS.slice();
    tg.forEach(function (g) { free.sort(function (a, b) { return dist(theta(a, te), g.ang) - dist(theta(b, te), g.ang); }); out[free.shift().name] = g; });
    free.forEach(function (w) { out[w.name] = tg.slice().sort(function (a, b) { return dist(theta(w, te), a.ang) - dist(theta(w, te), b.ang); })[0]; });
    return out;
  })();
  function worldState(w, t) {
    var c = S.worlds, tau = t - c.t0, e = clamp((t - c.exit0) / (c.exit1 - c.exit0)), e1 = ease(e / 0.5), e2 = ease((e - 0.42) / 0.58), g = ease((tau + 0.4 - 0.2 * w.order) / 1.3);
    var tg = TARGETS[w.name], th0 = theta(w, coast(tau)), th = th0 + Math.atan2(Math.sin(tg.ang - th0), Math.cos(tg.ang - th0)) * e2;
    var d = Math.sin(th0), ky = lerp(KY, 1, e1), ring = POSE.c10.G;
    var cx = lerp(WC.x, ring.x, e1), cy = lerp(WC.y, ring.y, e1), R = lerp(w.ring === 0 ? R_IN : R_OUT, ring.rx, e1) * g;
    var cam = 12 * Math.sin(2 * Math.PI * tau / c.span) * (1 - e1);
    var x = cx + R * Math.cos(th) + cam * (1 + 0.6 * d), y = cy + R * ky * Math.sin(th);
    var r = lerp((w.ring === 0 ? SZ_IN : SZ_OUT) * (1 + 0.12 * d * (1 - e1)) * g, tg.q.rx, e2);
    return { x: x, y: y, r: r, d: tg.name === 'O' && e2 > 0.3 ? -1 : d, th: th0, flat: ease((e2 - 0.25) / 0.6), col: tg.col, g: g, e: e, target: tg.name };
  }

  /* ---------- drawing ---------- */
  function ell(ctx, s) { ctx.beginPath(); ctx.ellipse(s.x, s.y, Math.max(0, s.rx), Math.max(0, s.ry), 0, 0, 6.2832); }
  function actor(ctx, n, s) {
    if (s.rx <= 0.3) return;
    if (n === 'SQ') { if (s.fa > 0.003) { ctx.fillStyle = rgb(s.c, s.fa); ctx.fillRect(s.x - s.rx, s.y - s.ry, s.rx * 2, s.ry * 2); } return; }
    if (n === 'G' && s.hexm > 0.001) {   // the line takes six sides: radius eased from the circle to the hexagon with a vertex at the top
      ctx.beginPath(); for (var i = 0; i <= 180; i++) { var th = -Math.PI / 2 + i * Math.PI / 90, loc = ((i * 2) % 60) * Math.PI / 180 - Math.PI / 6, rr = lerp(s.rx, s.rx * Math.cos(Math.PI / 6) / Math.cos(loc), s.hexm); ctx[i ? 'lineTo' : 'moveTo'](s.x + rr * Math.cos(th), s.y + rr * s.ry / s.rx * Math.sin(th)); }
    } else ell(ctx, s);
    if (s.fa > 0.003) { ctx.fillStyle = rgb(s.c, s.fa); ctx.fill(); }
    if (s.sa > 0.003 && s.sw > 0) { ctx.lineWidth = s.sw; ctx.strokeStyle = rgb(BLACK, s.sa); ctx.stroke(); }
  }
  function cover(ctx, im, x, y, w, h, a) {
    var k = Math.max(w / im.width, h / im.height), iw = im.width * k, ih = im.height * k;
    ctx.globalAlpha = a; ctx.drawImage(im, x + (w - iw) / 2, y + (h - ih) / 2, iw, ih); ctx.globalAlpha = 1;
  }
  function band(ctx, im, b, a) { if (a <= 0.003) return; ctx.globalAlpha = a; ctx.drawImage(im, 0, b[0], F, b[1] - b[0], 0, b[0], F, b[1] - b[0]); ctx.globalAlpha = 1; }

  function cardAlphas(k, t) {
    var c = S[k], out = 1 - ramp(t, c.h1, c.h1 + 0.4);
    return { head: ramp(t, c.a0 - 1.3, c.a0 - 0.5) * out, art: ramp(t, c.a0, c.a0 + 0.45) * out, title: ramp(t, c.a0 + 0.3, c.a0 + 1.1) * out, tag: ramp(t, c.a0 + 1.1, c.a0 + 1.9) * out };
  }
  function paperAt(t) {
    var a = ramp(t, S.seed.end - 0.1, S.seed.end + 0.5), c = [lerp(A.seed.paper[0], PAPER[0], a), lerp(A.seed.paper[1], PAPER[1], a), lerp(A.seed.paper[2], PAPER[2], a)];
    var h = ramp(t, S.hex.in0 - 0.4, S.hex.m1) * (1 - ramp(t, S.hex.out0, S.hex.out1)), tt = ramp(t, S.title.in0 - 0.3, S.title.in1);
    for (var i = 0; i < 3; i++) c[i] = lerp(c[i], T.paper[i], tt);
    return c;
  }

  function draw(ctx, t, img) {
    var i, k, s, paper = paperAt(t);
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = rgb(paper); ctx.fillRect(0, 0, F, F);

    /* the seed drawing, pushed into until its seed is the first disc */
    if (t < S.seed.end + 0.5) {
      var sd = A.seed, e = ramp(t, S.seed.zoom0, S.seed.end), p0 = { x: sd.x * sd.s, y: sd.y * sd.s }, p1 = POSE.c01.O;
      var z = lerp(1, p1.rx / (sd.ry * sd.s) * 0.97, e), px = lerp(p0.x, p1.x, e), py = lerp(p0.y, p1.y, e);
      ctx.save(); ctx.translate(px, py); ctx.scale(z, z); ctx.translate(-p0.x, -p0.y);
      ctx.globalAlpha = ramp(t, S.seed.in0, S.seed.in1) * (1 - ramp(t, S.seed.end - 0.1, S.seed.end + 0.5)); ctx.drawImage(img.seed, 0, 0, F, F); ctx.restore(); ctx.globalAlpha = 1;
    }

    /* hexagon and title plates sit under the discs */
    var ha = ramp(t, S.hex.in0, S.hex.m1) * (1 - ramp(t, S.hex.out0, S.hex.out1)), qa = ramp(t, S.hex.quote0, S.hex.quote1) * (1 - ramp(t, S.hex.out0, S.hex.out1));
    if (ha > 0.003) { ctx.globalAlpha = ha; ctx.drawImage(img.hex, 0, 0, H.w, H.split, HX, HY, H.w, H.split); ctx.globalAlpha = 1; }
    if (qa > 0.003) { ctx.globalAlpha = qa; ctx.drawImage(img.hex, 0, H.split, H.w, H.h - H.split, HX, HY + H.split, H.w, H.h - H.split); ctx.globalAlpha = 1; }
    var ta = ramp(t, S.title.in0, S.title.in1) * (1 - ramp(t, S.title.out0, S.title.out1));
    if (ta > 0.003) { ctx.globalAlpha = ta; ctx.drawImage(img.title, T.x0, TY); ctx.globalAlpha = 1; }

    /* actors in z order; the worlds are drawn round O by depth */
    var order = Z[0][1]; for (i = 0; i < Z.length; i++) if (t >= Z[i][0]) order = Z[i][1];
    var inWorlds = t > S.worlds.t0 - 0.5 && t < S.worlds.exit1 - 0.01, ws = [];
    if (inWorlds) ws = WORLDS.map(function (w) { var q = worldState(w, t); q.w = w; return q; }).sort(function (a, b) { return a.d - b.d; });
    var O = st('O', t), G = st('G', t); G.hexm = val('fx.hexm', t);
    function worlds(front) {
      ws.forEach(function (q) {
        if ((q.d >= 0) !== front || q.r < 0.5) return;
        ctx.globalAlpha = 1 - q.flat; ctx.drawImage(img['w_' + q.w.name], q.x - q.r, q.y - q.r, q.r * 2, q.r * 2); ctx.globalAlpha = 1;
        if (q.flat > 0.003) { ctx.beginPath(); ctx.arc(q.x, q.y, q.r, 0, 6.2832); ctx.fillStyle = rgb(q.col, q.flat); ctx.fill(); }
      });
    }
    function earthIn(s) { var pe = val('fx.p2earth', t); if (pe > 0.003 && s.rx > 1) { ctx.save(); ell(ctx, s); ctx.clip(); cover(ctx, img.earth, s.x - s.rx, s.y - s.ry, s.rx * 2, s.ry * 2, pe); ctx.restore(); } }
    for (i = 0; i < order.length; i++) {
      var n = order[i]; s = n === 'O' ? O : n === 'G' ? G : st(n, t);
      if (n === 'O' && inWorlds) {
        var c = S.worlds, tau = t - c.t0, ex = ramp(t, c.exit0, c.exit0 + 1.2), ga = ease((tau + 0.2) / 1.5) * (1 - ex), gr = ease((tau + 0.4) / 1.6);
        ctx.lineWidth = 1.3; ctx.strokeStyle = 'rgba(255,255,255,' + 0.28 * ga + ')';
        [R_IN, R_OUT].forEach(function (R) { ctx.beginPath(); ctx.ellipse(WC.x, WC.y, R * gr, R * KY * gr, 0, 0, 6.2832); ctx.stroke(); });
        /* where an inner and an outer world line up, the line through them and their rims light */
        ws.forEach(function (a) { if (a.w.ring !== 0) return; ws.forEach(function (b) { if (b.w.ring !== 1) return;
          var df = Math.atan2(Math.sin(a.th - b.th), Math.cos(a.th - b.th)), f = Math.exp(-(df * df) / 0.006) * ga * a.g * b.g;
          if (f > 0.01) { ctx.lineCap = 'round'; ctx.strokeStyle = 'rgba(255,214,130,' + 0.28 * f + ')'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(O.x, O.y); ctx.lineTo(b.x, b.y); ctx.stroke();
            ctx.strokeStyle = 'rgba(255,240,205,' + f + ')'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(O.x, O.y); ctx.lineTo(b.x, b.y); ctx.stroke();
            [a, b].forEach(function (q) { ctx.beginPath(); ctx.arc(q.x, q.y, q.r + 7, 0, 6.2832); ctx.lineWidth = 4; ctx.stroke(); }); } }); });
        worlds(false); actor(ctx, n, s); worlds(true); continue;
      }
      actor(ctx, n, s);
      if (n === 'P2') earthIn(s);
    }
    /* the overlap of O and G: paper, then the third world */
    var L = val('fx.lens', t), E = val('fx.earth', t);
    L *= G.fa; if (L > 0.003 && t >= S.seed.end) {
      ctx.save(); ell(ctx, O); ctx.clip(); ell(ctx, G); ctx.clip(); ctx.fillStyle = rgb(PAPER, L); ctx.fillRect(0, 0, F, F);
      if (E > 0.003) cover(ctx, img.earth, (O.x + G.x) / 2 - 150, O.y - O.ry, 300, O.ry * 2, E * L);
      ctx.restore();
    }
    /* the neck of the bridge */
    var N = val('fx.neck', t);
    if (N > 0.003) {
      var a = 0.5236, b = 0.47, x1 = G.x + G.rx * Math.cos(a), x2 = O.x - O.rx * Math.cos(b), my = (G.y + O.y) / 2, mx = (x1 + x2) / 2 - 8;
      var y1a = G.y - G.ry * Math.sin(a), y1b = G.y + G.ry * Math.sin(a), y2a = O.y - O.ry * Math.sin(b), y2b = O.y + O.ry * Math.sin(b), pin = 15;
      ctx.globalAlpha = N; ctx.beginPath(); ctx.moveTo(x1, y1a); ctx.quadraticCurveTo(mx, my - pin + 34, x2, y2a); ctx.lineTo(x2, y2b); ctx.quadraticCurveTo(mx, my + pin - 34, x1, y1b); ctx.closePath();
      ctx.fillStyle = rgb([252, 246, 237]); ctx.fill();
      ctx.lineWidth = 4.5; ctx.strokeStyle = rgb(BLACK);
      ctx.beginPath(); ctx.moveTo(x1, y1a); ctx.quadraticCurveTo(mx, my - pin + 34, x2, y2a); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x1, y1b); ctx.quadraticCurveTo(mx, my + pin - 34, x2, y2b); ctx.stroke(); ctx.globalAlpha = 1;
    }

    /* the cards themselves: heading, the printed figure (in register), the two lines */
    for (i = 0; i < ORDER.length; i++) {
      k = ORDER[i]; var cs = S[k]; if (t < cs.a0 - 1.4 || t > cs.h1 + 0.7) continue;
      var al = cardAlphas(k, t), cd = A.cards[k];
      band(ctx, img[k], cd.art, al.art); band(ctx, img[k], cd.head, al.head); band(ctx, img[k], cd.title, al.title); band(ctx, img[k], cd.tag, al.tag);
    }
    if (t > S.c03.a0 - 0.1 && t < S.c05.m0 + 1) earthIn(st('P2', t));
    var fo = ramp(t, S.title.out1, S.end - 0.2); if (fo > 0) { ctx.fillStyle = rgb(paper, fo); ctx.fillRect(0, 0, F, F); }
  }

  /* ---------- the score other tools read (sound, tests, the page) ---------- */
  function events() {
    var ev = [], c = S.worlds, i;
    ev.push({ t: S.seed.in0, k: 'seed' }, { t: S.c01.m0, k: 'rule', name: 'SPLIT', card: 'c01' });
    [['c02', 'MEET'], ['c03', 'NEST'], ['c05', 'ECHO'], ['c06', 'JOIN'], ['c07', 'TRACE'], ['c08', 'HOLE']].forEach(function (r) { ev.push({ t: S[r[0]].m0, k: 'rule', name: r[1], card: r[0] }); });
    ORDER.forEach(function (k) { ev.push({ t: S[k].a0, k: 'land', card: k }, { t: S[k].a0 + 1.1, k: 'line', card: k }); });
    ev.push({ t: S.earth.in0, k: 'third' }, { t: c.zoom0, k: 'rule', name: 'ENTER' }, { t: c.exit0, k: 'rule', name: 'RELATE', card: 'c10' });
    WORLDS.forEach(function (w) { ev.push({ t: c.t0 - 0.4 + 0.2 * w.order, k: 'bloom', world: w.name, ring: w.ring, i: w.i }); });
    for (i = 0; i < 6; i++) ev.push({ t: c.t0 + 1 + 2 * i, k: 'align', n: i });
    ev.push({ t: S.hex.m0, k: 'rule', name: 'FACET' }, { t: S.hex.m1, k: 'hex' }, { t: S.hex.quote0, k: 'quote' }, { t: S.title.m0, k: 'rule', name: 'NAME' }, { t: S.title.m1, k: 'title' }, { t: S.title.out0, k: 'out' });
    return ev.sort(function (a, b) { return a.t - b.t; });
  }
  var api = { F: F, FPS: FPS, DUR: S.end, S: S, ORDER: ORDER, POSE: POSE, WORLDS: WORLDS, draw: draw, state: st, val: val, worldState: worldState, theta: theta, events: events, rates: { inner: W_IN, outer: W_OUT } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.IOW_FILM = api;
})(typeof window !== 'undefined' ? window : globalThis);
