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
    seed: { in0: 0.05, in1: 1.5, zoom0: 1.7, out0: 4.5, end: 5.5 },
    c01: { m0: 6.6, m1: 9.2 }, c02: { m0: 13.4, m1: 16.0 }, earth: { in0: 20.2, in1: 21.4 },
    c03: { m0: 22.6, m1: 25.6 }, c05: { m0: 29.8, m1: 32.8 }, c06: { m0: 37.0, m1: 39.6 }, c07: { m0: 43.8, m1: 46.4 }, c08: { m0: 50.6, m1: 53.2 },
    worlds: { zoom0: 57.4, zoom1: 59.9, t0: 59.6, span: 12, exit0: 71.1, exit1: 74.1 },
    c10: { m0: 71.1, m1: 74.1, a0: 74.9 },
    hex: { m0: 79.1, m1: 82.0, in0: 81.0, quote0: 82.6, quote1: 83.5, out0: 86.5, out1: 87.3 },
    title: { m0: 87.2, m1: 89.4, in0: 87.6, in1: 88.7, red1: 90.2, show1: 91.2, out0: 94.5, out1: 95.5 },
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
  function colT(a, t) { var tr = TR[a + '.c'], i; if (!tr) return null; for (i = 1; i < tr.length; i++) if (t >= tr[i - 1][0] && t < tr[i][0]) { var x = tr[i - 1][1], y = tr[i][1]; if (x[0] !== y[0] || x[1] !== y[1] || x[2] !== y[2]) return { from: x, to: y, u: ease((t - tr[i - 1][0]) / (tr[i][0] - tr[i - 1][0])) }; return null; } return null; }
  function st(a, t) { return { x: val(a + '.x', t), y: val(a + '.y', t), rx: val(a + '.rx', t), ry: val(a + '.ry', t), c: val(a + '.c', t), fa: val(a + '.fa', t), sa: val(a + '.sa', t), sw: val(a + '.sw', t) }; }
  var ALL = ['SQ', 'G', 'P1', 'P3', 'P2', 'O', 'D1', 'D2', 'D3'];
  var Z = [[0, ['SQ', 'O', 'G', 'P1', 'P3', 'P2']]];
  var holdAll = function (t) { ALL.forEach(function (a) { hold(a, t); }); hold('fx', t, ['lens', 'earth', 'p2earth', 'neck', 'hexm']); hold('cam', t, ['x', 'y', 'z']); };
  /* the camera: each card's figure is framed to fill the picture (centre and zoom from the measured poses) */
  var CAMC = { x: 480, y: 462 };
  function camFor(k) {
    var x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, a, q;
    for (a in POSE[k]) { q = POSE[k][a]; x0 = Math.min(x0, q.x - q.rx); x1 = Math.max(x1, q.x + q.rx); y0 = Math.min(y0, q.y - q.ry); y1 = Math.max(y1, q.y + q.ry); }
    return { x: (x0 + x1) / 2, y: (y0 + y1) / 2, z: Math.min(760 / (x1 - x0), 610 / (y1 - y0), 1.8) };
  }
  var ID = { x: CAMC.x, y: CAMC.y, z: 1 }, SEEDZ = 0.2;

  var T = A.title, H = A.hex, HX = (F - H.w) / 2, HY = 30, TY = 330, WC = { x: 480, y: 480 }, HXC = { x: 480, y: 318, R: 262 };
  (function score() {
    var p, c, Q = 1.0;   // colours change quickly at the start of a rule, not as a long wash
    var xy = function (q) { return { x: q.x, y: q.y, rx: q.rx, ry: q.ry }; };
    /* SEED -> 01 THE THRESHOLD.  rule SPLIT: an opening starts inside the black disc and grows past its edge */
    p = POSE.c01;
    set('O', 0, { x: p.O.x, y: p.O.y, rx: p.O.rx, ry: p.O.ry, c: BLACK, fa: 0, sa: 0, sw: 0 }); set('O', S.seed.in0, { fa: 0 }); set('O', S.seed.in0 + 0.5, { fa: 1 });
    set('G', S.seed.end, { x: p.O.x + 40, y: p.O.y, rx: 0, ry: 0, c: PAPER, fa: 1, sa: 1, sw: 6 });
    ['P1', 'P2', 'P3', 'SQ', 'D1', 'D2', 'D3'].forEach(function (a) { set(a, 0, { x: 0, y: 0, rx: 0, ry: 0, c: PAPER, fa: 0, sa: 0, sw: 6 }); });
    set('fx', 0, { lens: 1, earth: 0, p2earth: 0, neck: 0, hexm: 0 }); set('cam', 0, { x: p.O.x, y: p.O.y, z: SEEDZ }); hold('cam', S.seed.zoom0, ['x', 'y', 'z']); set('cam', S.seed.end, ID);
    holdAll(S.c01.m0); set('G', S.c01.m1, p.G); set('cam', S.c01.m1, camFor('c01'));
    /* 02 THE ENCOUNTER.  rule MEET: both take a colour, the overlap stays paper */
    c = S.c02; holdAll(c.m0); p = POSE.c02; set('O', c.m0 + Q, { c: OCHRE }); set('G', c.m0 + Q, { c: GREEN, sa: 0 });
    set('O', c.m1, xy(p.O)); set('G', c.m1, xy(p.G)); set('cam', c.m1, camFor('c02'));
    hold('fx', S.earth.in0, ['earth']); set('fx', S.earth.in1, { earth: 1 });
    /* 03 THE NESTED WORLD.  rule NEST: the overlap opens into the inside of the other world; the third world is kept in it */
    c = S.c03; holdAll(c.m0); Z.push([c.m0, ['SQ', 'G', 'P1', 'P3', 'O', 'P2']]); p = POSE.c03;
    set('fx', c.m0 + 0.5, { lens: 0, earth: 0 });
    var lx = (POSE.c02.O.x + POSE.c02.G.x) / 2, ly = POSE.c02.O.y;
    set('P2', c.m0, { x: lx, y: ly, rx: 94, ry: 170, c: PAPER, fa: 1, sa: 0 }); set('P2', c.m1, p.P2);
    set('fx', c.m0, { p2earth: 1 });
    set('P1', c.m0, { x: lx, y: ly, rx: 94, ry: 170, c: PAPER, fa: 1, sa: 0 }); set('P1', c.m1, p.P1);
    set('G', c.m0 + Q, { c: BLACK }); set('G', c.m1, xy(p.G)); set('O', c.m1, p.O); set('cam', c.m1, camFor('c03'));
    /* 05 THE VARIATION.  rule ECHO: the inner world shuts; the discs fan out as outlines of one world */
    c = S.c05; holdAll(c.m0); p = POSE.c05;
    set('P2', c.m0 + 0.9, { rx: 0, ry: 0 }); Z.push([c.m0 + 0.9, ['SQ', 'G', 'P1', 'P3', 'P2', 'O']]);
    set('fx', c.m0 + 0.9, { p2earth: 1 }); set('fx', c.m0 + 0.95, { p2earth: 0 });
    set('P2', c.m0 + 0.9, { sa: 1 }); set('P2', c.m1, p.P2);
    set('P3', c.m0, { x: POSE.c03.P1.x, y: POSE.c03.P1.y, rx: POSE.c03.P1.rx, ry: POSE.c03.P1.ry, c: PAPER, fa: 1, sa: 0 }); set('P3', c.m0 + Q, { sa: 1 }); set('P3', c.m1, xy(p.P3));
    set('G', c.m0 + Q, { c: PAPER, sa: 1 }); set('G', c.m1, xy(p.G)); set('P1', c.m0 + Q, { sa: 1 }); set('P1', c.m1, xy(p.P1)); set('O', c.m1, p.O); set('cam', c.m1, camFor('c05'));
    /* 06 THE BRIDGE.  rule JOIN: the outlines close into one, a neck holds the two */
    c = S.c06; holdAll(c.m0); p = POSE.c06;
    set('G', c.m1 - 0.9, { c: PAPER, sa: 1 }); set('G', c.m1 - 0.9 + 0.45, { c: GREEN, sa: 0 }); set('G', c.m1, xy(p.G)); set('O', c.m1, p.O); set('cam', c.m1, camFor('c06'));
    ['P1', 'P2', 'P3'].forEach(function (a) { set(a, c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry }); hold(a, c.m1 - 0.9, ['sa', 'fa']); set(a, c.m1 - 0.9 + 0.45, { sa: 0, fa: 0 }); });
    hold('fx', c.m1 - 0.8, ['neck']); set('fx', c.m1, { neck: 1 });
    /* 07 THE PALIMPSEST.  rule TRACE: the other world thins to the lines it left */
    c = S.c07; holdAll(c.m0); Z.push([c.m0, ['SQ', 'P3', 'O', 'G', 'P1', 'P2']]); p = POSE.c07;
    set('fx', c.m0 + 0.7, { neck: 0 });
    set('cam', c.m1, camFor('c07'));
    set('O', c.m1, p.O); set('G', c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, fa: 0, sa: 1, sw: 6.5 });
    set('P1', c.m1, { x: p.P1.x, y: p.P1.y, rx: p.P1.rx, ry: p.P1.ry, sa: 1, sw: 6.5 });
    /* 08 THE ELSEWHERE.  rule HOLE: a ground grows out from behind; the lines give way to a round opening in it */
    c = S.c08; holdAll(c.m0); p = POSE.c08;
    set('SQ', c.m0, { x: p.SQ.x, y: p.SQ.y, rx: 0, ry: 0, c: GREEN, fa: 1 }); set('SQ', c.m1, xy(p.SQ)); set('cam', c.m1, camFor('c08'));
    set('P3', c.m0, { x: POSE.c07.G.x, y: POSE.c07.G.y, rx: 0, ry: 0, c: PAPER, fa: 1, sa: 0 }); set('P3', c.m1, xy(p.G));
    set('G', c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, sa: 0 }); set('P1', c.m1, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, sa: 0 }); set('O', c.m1, p.O);
    /* WORLDS.  rule ENTER: the opening darkens and is gone through; rule ORBIT: ten worlds in 3 : 2 */
    c = S.worlds; holdAll(c.zoom0 - 0.2); var k = 800 / POSE.c08.G.rx;
    set('P3', c.zoom0 + 0.05, { c: NIGHT }); hold('P3', c.zoom0, ['rx', 'ry']); hold('SQ', c.zoom0, ['rx', 'ry']); hold('O', c.zoom0);
    set('P3', c.zoom1, { rx: 960, ry: 960 }); set('SQ', c.zoom1, { rx: POSE.c08.SQ.rx * k, ry: POSE.c08.SQ.ry * k }); hold('SQ', c.zoom1, ['fa']); set('SQ', c.zoom1 + 0.2, { fa: 0 });
    set('O', c.zoom1, { x: WC.x, y: WC.y, rx: 40, ry: 40 }); set('cam', c.zoom1, ID);
    /* 10 THE CONSTELLATION.  rule RELATE: every world goes out to one line and gathers into four */
    holdAll(c.exit0); p = POSE.c10;
    set('P3', c.exit1, xy(p.G)); set('P3', S.c10.a0, { rx: 0, ry: 0 });
    set('G', c.exit0, { x: p.G.x, y: p.G.y, rx: p.G.rx, ry: p.G.ry, fa: 0, sa: 0, sw: 4.6 }); hold('G', c.exit1, ['sa']); set('G', S.c10.a0, { sa: 1 });
    set('O', c.exit0 + 1.6, p.O); set('cam', c.exit1, camFor('c10'));
    [['D1', BLACK], ['D2', OCHRE], ['D3', GREEN]].forEach(function (d) { var q = p[d[0]]; set(d[0], c.exit1 - 0.01, { x: q.x, y: q.y, rx: q.rx, ry: q.ry, c: d[1], fa: 0 }); set(d[0], c.exit1, { fa: 1 }); });
    Z.push([c.exit1 - 0.01, ['SQ', 'P3', 'G', 'D1', 'D2', 'D3', 'O']]);
    /* HEXAGON.  rule FACET: the line takes six sides; the world sits in the side left open */
    c = S.hex; holdAll(c.m0); set('cam', c.in0 - 0.5, ID);
    ['D1', 'D2', 'D3'].forEach(function (a) { set(a, c.m0 + 0.9, { rx: 0, ry: 0 }); });
    set('G', c.in0 - 0.5, { x: HXC.x, y: HXC.y, rx: HXC.R, ry: HXC.R }); hold('fx', c.in0 - 0.6, ['hexm']); set('fx', c.in0 + 0.2, { hexm: 1 });
    hold('G', c.out0, ['sa']); set('G', c.out1, { sa: 0 });
    hold('O', c.in0 - 0.3); set('O', c.m1, { x: HXC.x + HXC.R * 0.866 * 0.75, y: HXC.y, rx: 40, ry: 40 });
    /* TITLE.  rule NAME: the world goes to the word and becomes its O */
    c = S.title; holdAll(c.m0); set('O', c.m1, { x: T.x0 + T.ox, y: TY + T.oy, rx: T.r, ry: T.r }); hold('O', c.m1, ['c']); set('O', c.red1, { c: RED }); hold('O', c.out0, ['fa']); set('O', c.out1, { fa: 0 });
  })();

  /* ---------- the ten worlds ---------- */
  var WORLDS = A.worlds.map(function (w, i) { return { name: w.name, ring: i < 4 ? 0 : 1, i: i < 4 ? i : i - 4, order: i }; });
  var W_IN = Math.PI / 4, W_OUT = Math.PI / 6, PH_OUT = 0.3, PH_IN = 0.3 - Math.PI / 12;   // 3 : 2, first alignment 1 s in
  var R_IN = 218, R_OUT = 372, SZ_IN = 52, SZ_OUT = 74;
  function KYat(t) { return lerp(0.5, 0.96, ease((t - S.worlds.t0) / (S.worlds.exit0 - S.worlds.t0))); }   // the plane of the orbits tilts until we look straight down on it
  function theta(w, tau) { return w.ring === 0 ? PH_IN + w.i * Math.PI / 2 + W_IN * tau : PH_OUT + w.i * Math.PI / 3 + W_OUT * tau; }
  /* turning coasts to a stop over about 0.6 s once the settling starts */
  function coast(tau) { var te = S.worlds.exit0 - S.worlds.t0; return tau < te ? tau : te + 0.6 * (1 - Math.exp(-(tau - te) / 0.6)); }
  /* RELATE: each world gathers into the nearest of the four places on the line (the disc's own place included);
     every place first takes the world nearest to it, so no place is filled from nothing */
  var TARGETS = (function () {
    var ring = POSE.c10.G, tg = [['O', OCHRE], ['D1', BLACK], ['D2', OCHRE], ['D3', GREEN]].map(function (d) { var q = POSE.c10[d[0]]; return { name: d[0], col: d[1], q: q, ang: Math.atan2(q.y - ring.y, q.x - ring.x) }; });
    var te = S.worlds.exit0 - S.worlds.t0 + 0.6, dist = function (a, b) { return Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b))); }, out = {}, free = WORLDS.slice();
    tg.forEach(function (g) { free.sort(function (a, b) { return dist(theta(a, te), g.ang) - dist(theta(b, te), g.ang); }); out[free.shift().name] = g; });
    return out;
  })();
  function worldState(w, t) {
    var c = S.worlds, tau = t - c.t0, e = clamp((t - c.exit0) / (c.exit1 - c.exit0)), e1 = ease(e / 0.5), e2 = ease((e - 0.42) / 0.58), g = ease((tau + 0.4 - 0.2 * w.order) / 1.3);
    var tg = TARGETS[w.name], th0 = theta(w, coast(tau)), th = tg ? th0 + Math.atan2(Math.sin(tg.ang - th0), Math.cos(tg.ang - th0)) * e2 : th0;
    var KY = KYat(t), d = Math.sin(th0) * (1 - KY) * 2, ky = lerp(KY, 1, e1), ring = POSE.c10.G;
    var cx = lerp(WC.x, ring.x, e1), cy = lerp(WC.y, ring.y, e1), R = lerp(w.ring === 0 ? R_IN : R_OUT, ring.rx, e1) * g * (tg ? 1 : 1 + 3.2 * ease(e / 0.7));
    var cam = 12 * Math.sin(2 * Math.PI * tau / c.span) * (1 - e1);
    var x = cx + R * Math.cos(th) + cam * (1 + 0.6 * d), y = cy + R * ky * Math.sin(th);
    var r = lerp((w.ring === 0 ? SZ_IN : SZ_OUT) * (1 + 0.12 * d * (1 - e1)) * g, tg ? tg.q.rx : (w.ring === 0 ? SZ_IN : SZ_OUT), tg ? e2 : 0);   // the six with no place on the line leave by their orbits
    return { x: x, y: y, r: r, d: tg && tg.name === 'O' && e2 > 0.3 ? -1 : d, th: th0, flat: tg ? ease((e2 - 0.25) / 0.6) : 0, col: tg ? tg.col : NIGHT, g: g, e: e, target: tg ? tg.name : null };
  }

  /* ---------- life: nothing in the picture is ever quite still ---------- */
  var PHASE = { SQ: 0.3, G: 1.1, P1: 2.3, P3: 3.9, P2: 5.2, O: 0.0, D1: 2.9, D2: 4.4, D3: 6.0 };
  function lifeW(t) { return ramp(t, S.seed.end, S.seed.end + 1.5) * (1 - ramp(t, S.worlds.zoom0 - 0.4, S.worlds.zoom0 + 0.4)) + ramp(t, S.c10.a0, S.c10.a0 + 1) * (1 - ramp(t, S.hex.m0, S.hex.m0 + 0.8)); }
  function live(n, s, t) { var w = lifeW(t), p = PHASE[n], k = n === 'O' ? 1.6 : 1, b = 1 + 0.013 * k * w * Math.sin(1.05 * t + p);
    if (n === 'SQ' || n === 'P3') { k = 0.5; b = 1; }
    s.x += 5 * k * w * Math.sin(0.83 * t + p); s.y += 4 * k * w * Math.sin(0.61 * t + 1.7 * p); s.rx *= b; s.ry *= b; s.t = t; return act(n, s, t); }
  /* what the worlds do while each line is read: every hold has an action, and each returns to the measured pose before the next rule */
  function rot(s, c, a) { var dx = s.x - c.x, dy = s.y - c.y; s.x = c.x + dx * Math.cos(a) - dy * Math.sin(a); s.y = c.y + dx * Math.sin(a) + dy * Math.cos(a); }
  function actW(k, t, i, o) { var c = S[k]; return ramp(t, c.a0 + 0.2, c.a0 + (i || 1.2)) * (1 - ramp(t, c.h1 - (o || 0.9), c.h1)); }
  function act(n, s, t) { var w, u, c;
    if ((w = actW('c01', t)) > 0 && n === 'G') s.x -= 26 * w * Math.sin(2 * Math.PI * (t - S.c01.a0) / 3.6);                       // the opening tries the edge
    if ((w = actW('c02', t)) > 0 && (n === 'O' || n === 'G')) s.x += (n === 'O' ? 16 : -16) * w * Math.sin(2 * Math.PI * (t - S.c02.a0) / 3.6);   // the two press together and ease
    if ((w = actW('c03', t)) > 0 && (n === 'O' || n === 'P2')) s.y -= 12 * w * Math.sin(2 * Math.PI * (t - S.c03.a0) / 3.6);   // the inner world rises in its shell
    if ((w = actW('c05', t, 1.9, 1.5)) > 0 && n === 'O') s.x -= (POSE.c05.O.x - POSE.c05.G.x) * 0.86 * w;                          // the world goes back through each version of itself
    if ((w = actW('c06', t)) > 0 && n === 'O') s.x += 46 * w * (0.5 - 0.5 * Math.cos(4 * Math.PI * (t - S.c06.a0 - 0.2) / 3.4));   // the world pulls away twice; the neck holds
    if ((w = actW('c07', t)) > 0 && (n === 'G' || n === 'P1')) rot(s, POSE.c07.O, (n === 'G' ? 0.2 : -0.26) * w * Math.sin(2 * Math.PI * (t - S.c07.a0) / 3.6));   // the traces turn over the world
    if (n === 'O' && t > S.c08.a0 && t < S.c08.h1) rot(s, POSE.c08.G, 2 * Math.PI * ramp(t, S.c08.a0 + 0.2, S.c08.h1 - 0.1));     // once round the elsewhere
    if ((w = actW('c10', t)) > 0 && (n === 'O' || n === 'D1' || n === 'D2' || n === 'D3')) rot(s, POSE.c10.G, 0.5 * w);            // the four move along their line
    if (n === 'O') { w = ramp(t, S.hex.m1, S.hex.m1 + 0.6) * (1 - ramp(t, S.title.m0 - 0.4, S.title.m0)); s.y += 11 * w * Math.sin(2.1 * t); }
    return s; }

  var FACETS = WORLDS.filter(function (w) { return !TARGETS[w.name]; }).map(function (w) { return w.name; });
  /* ---------- drawing ---------- */
  function ell(ctx, s) { ctx.beginPath(); var rx = Math.max(0, s.rx), ry = Math.max(0, s.ry), i;
    if (rx > 260) { for (i = 0; i <= 360; i++) ctx[i ? 'lineTo' : 'moveTo'](s.x + rx * Math.cos(i * Math.PI / 180), s.y + ry * Math.sin(i * Math.PI / 180)); }   // very large arcs are drawn as fine polygons so they stay round
    else ctx.ellipse(s.x, s.y, rx, ry, 0, 0, 6.2832); }
  function actor(ctx, n, s) {
    if (s.rx <= 0.3) return;
    if (n === 'SQ') { if (s.fa > 0.003) { if (s.flat !== undefined && s.flat < 0.99) { ctx.shadowColor = 'rgba(70,45,20,' + 0.38 * s.fa * (1 - s.flat) + ')'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12; ctx.shadowOffsetX = 5; }
      ctx.fillStyle = rgb(s.c, s.fa); ctx.fillRect(s.x - s.rx, s.y - s.ry, s.rx * 2, s.ry * 2); ctx.shadowColor = 'rgba(0,0,0,0)'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0; ctx.shadowOffsetX = 0; } return; }
    if (n === 'G' && s.hexm > 0.001) {   // the line takes six sides: radius eased from the circle to the hexagon with a vertex at the top
      ctx.beginPath(); for (var i = 0; i <= 180; i++) { var th = -Math.PI / 2 + i * Math.PI / 90, loc = ((i * 2) % 60) * Math.PI / 180 - Math.PI / 6, rr = lerp(s.rx, s.rx * Math.cos(Math.PI / 6) / Math.cos(loc), s.hexm); ctx[i ? 'lineTo' : 'moveTo'](s.x + rr * Math.cos(th), s.y + rr * s.ry / s.rx * Math.sin(th)); }
    } else if (n === 'O' && s.c[0] > 215 && s.c[1] < 100) { var rg = clamp((s.c[0] - 215) / 20); s = { x: s.x, y: s.y, rx: s.rx * (1 + 0.09 * rg * Math.sin(2.3 * (s.t || 0))), c: s.c, fa: s.fa, sa: s.sa, sw: s.sw, t: s.t }; ctx.beginPath();   // red: the edge tears
      for (var j2 = 0; j2 <= 240; j2++) { var a2 = j2 * Math.PI / 120, r3 = s.rx * (1 + rg * (0.045 * Math.sin(17 * a2 + 1 + 0.9 * (s.t || 0)) + 0.035 * Math.sin(29 * a2 + 2.2 - 1.3 * (s.t || 0)) + 0.03 * Math.sin(41 * a2 + 0.4 + 0.5 * (s.t || 0)) + 0.02 * Math.sin(7 * a2))); ctx[j2 ? 'lineTo' : 'moveTo'](s.x + r3 * Math.cos(a2), s.y + r3 * Math.sin(a2)); }
    } else ell(ctx, s);
    if (s.fa > 0.003) {
      var dk = clamp((PAPER[1] - s.c[1]) / 60) * clamp((s.c[0] + s.c[1] + s.c[2] - 60) / 60) * s.fa * (s.flat === undefined ? 1 : 1 - s.flat);   // cut paper casts a shadow; paper-coloured openings and the night do not
      if (dk > 0.01 && n !== 'P3') { ctx.shadowColor = 'rgba(70,45,20,' + 0.38 * dk + ')'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12; ctx.shadowOffsetX = 5; }
      var ct = s.t !== undefined && (n === 'O' || n === 'G') ? colT(n, s.t) : null;
      ctx.fillStyle = rgb(ct ? ct.from : s.c, s.fa); ctx.fill(); ctx.shadowColor = 'rgba(0,0,0,0)'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0; ctx.shadowOffsetX = 0;
      if (ct) { var sd = n === 'O' ? 1 : -1; ctx.save(); ctx.clip(); ctx.beginPath(); ctx.arc(s.x + sd * s.rx, s.y, 2.25 * s.rx * ct.u, 0, 6.2832); ctx.fillStyle = rgb(ct.to, s.fa); ctx.fill(); ctx.restore(); }   // the new colour spreads from the side where the other world is
    }
    if (s.sa > 0.003 && s.sw > 0) { ctx.lineWidth = s.sw; ctx.strokeStyle = rgb(BLACK, s.sa); ctx.stroke(); }
  }
  function cover(ctx, im, x, y, w, h, a) {
    var k = Math.max(w / im.width, h / im.height), iw = im.width * k, ih = im.height * k;
    ctx.globalAlpha = a; ctx.drawImage(im, x + (w - iw) / 2, y + (h - ih) / 2, iw, ih); ctx.globalAlpha = 1;
  }
  function band(ctx, im, b, a) { if (a <= 0.003) return; ctx.globalAlpha = a; ctx.drawImage(im, 0, b[0], F, b[1] - b[0], 0, b[0], F, b[1] - b[0]); ctx.globalAlpha = 1; }
  /* a line of the card's own type, lifted off the card and set in the picture: multiplied so only the ink shows */
  var INK = {};
  function ink(im, key, paper) {   // the card with its paper taken to white, so that multiplying leaves only the type
    if (INK[key]) return INK[key]; var c = document.createElement('canvas'); c.width = im.width; c.height = im.height; var g = c.getContext('2d'); g.drawImage(im, 0, 0);
    var d = g.getImageData(0, 0, c.width, c.height), p = d.data, i, j, n; for (i = 0; i < p.length; i += 4) for (j = 0; j < 3; j++) { n = (p[i + j] / paper[j] - 0.2) / 0.68; p[i + j] = n >= 1 ? 255 : n <= 0 ? 0 : Math.round(255 * n); }
    g.putImageData(d, 0, 0); return (INK[key] = c); }
  function type(ctx, im, b, a, cy, k) { if (a <= 0.003) return; var h = (b[1] - b[0]) * k, w = F * k; ctx.globalAlpha = a; ctx.globalCompositeOperation = 'multiply';
    ctx.drawImage(im, 0, b[0], F, b[1] - b[0], (F - w) / 2, cy - h / 2, w, h); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; }
  /* deterministic stars and paper grain */
  var STARS = (function () { var v = 12345, r = function () { v = (v * 1103515245 + 12345) % 2147483648; return v / 2147483648; }, a = [], i; for (i = 0; i < 260; i++) a.push({ x: r() * 1100 - 70, y: r() * 1100 - 70, r: 0.8 + r() * r() * 2.6, a: 0.4 + r() * 0.6, p: r() * 6.28, d: 0.3 + r() }); return a; })();
  var GRAIN = null;
  function grain(ctx) {
    if (!GRAIN && typeof document !== 'undefined') { GRAIN = document.createElement('canvas'); GRAIN.width = GRAIN.height = F; var g = GRAIN.getContext('2d'), d = g.createImageData(F, F), v = 777, i, n;
      for (i = 0; i < F * F; i++) { v = (v * 1103515245 + 12345) % 2147483648; n = 232 + (v >> 16) % 24; if ((v >> 8) % 97 === 0) n -= 26; d.data[i * 4] = n; d.data[i * 4 + 1] = n - 1; d.data[i * 4 + 2] = n - 3; d.data[i * 4 + 3] = 255; } g.putImageData(d, 0, 0);
      var vg = g.createRadialGradient(F / 2, F / 2, F * 0.42, F / 2, F / 2, F * 0.78); vg.addColorStop(0, 'rgba(60,40,20,0)'); vg.addColorStop(1, 'rgba(60,40,20,0.22)'); g.fillStyle = vg; g.fillRect(0, 0, F, F); }
    if (GRAIN) { ctx.globalCompositeOperation = 'multiply'; ctx.drawImage(GRAIN, 0, 0); ctx.globalCompositeOperation = 'source-over'; }
  }
  /* THE VARIATION: while the outlines fan out, each holds a different world (the same world, otherwise) */
  var ECHOW = { G: 'topography', P1: 'spiral', P3: 'arches', P2: 'swirl' };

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

    /* hexagon and title plates sit under the discs */
    var ha = ramp(t, S.hex.in0, S.hex.m1) * (1 - ramp(t, S.hex.out0, S.hex.out1)), qa = ramp(t, S.hex.quote0, S.hex.quote1) * (1 - ramp(t, S.hex.out0, S.hex.out1));
    var ta = ramp(t, S.title.in0, S.title.in1) * (1 - ramp(t, S.title.out0, S.title.out1));
    var lw = lifeW(t), cam = { x: val('cam.x', t) + 7 * lw * Math.sin(t / 3.1), y: val('cam.y', t) + 4 * lw * Math.sin(t / 4.3 + 1), z: val('cam.z', t) * (1 + 0.022 * lw * Math.sin(t / 2.7 + 2)) };
    ctx.setTransform(cam.z, 0, 0, cam.z, CAMC.x - cam.x * cam.z, CAMC.y - cam.y * cam.z);
    /* the opening: the world far off, with the contours of everything round it; the camera goes in until it fills the picture */
    if (t < S.seed.end) { var so = st('O', t), ra, ri, th2, rr2, sa2 = 1 - ramp(t, S.seed.end - 0.9, S.seed.end - 0.1);
      ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.strokeStyle = rgb(BLACK, sa2); ctx.lineWidth = 7.5 / SEEDZ;
      for (ri = 0; ri < 4; ri++) { ra = ramp(t, S.seed.in0 + 0.25 * ri, S.seed.in0 + 1.1 + 0.25 * ri); if (ra <= 0) continue; ctx.beginPath();
        for (i = 0; i <= Math.round(240 * ra); i++) { th2 = -1.9 + ri * 1.3 + i * Math.PI / 120; rr2 = [100, 170, 246, 326][ri] / SEEDZ * (1 + 0.075 * Math.sin(3 * th2 + 1.7 * ri) + 0.05 * Math.sin(5 * th2 + 0.9 + 2.3 * ri) + 0.035 * Math.sin(2 * th2 + 4 * ri));
          ctx[i ? 'lineTo' : 'moveTo'](so.x + rr2 * Math.cos(th2), so.y + rr2 * 0.93 * Math.sin(th2)); }
        ctx.stroke(); } }

    /* actors in z order; the worlds are drawn round O by depth */
    var order = Z[0][1]; for (i = 0; i < Z.length; i++) if (t >= Z[i][0]) order = Z[i][1];
    var inWorlds = t > S.worlds.t0 - 0.5 && t < S.worlds.exit1 - 0.01, ws = [];
    if (inWorlds) ws = WORLDS.map(function (w) { var q = worldState(w, t); q.w = w; return q; }).sort(function (a, b) { return a.d - b.d; });
    var O = live('O', st('O', t), t), G = live('G', st('G', t), t); G.hexm = val('fx.hexm', t);
    function worlds(front) {
      ws.forEach(function (q) {
        if ((q.d >= 0) !== front || q.r < 1) return;
        ctx.globalAlpha = 1 - q.flat; ctx.drawImage(img['w_' + q.w.name], q.x - q.r, q.y - q.r, q.r * 2, q.r * 2);
        var lx = O.x - q.x, ly = O.y - q.y, ll = Math.sqrt(lx * lx + ly * ly) || 1, sg = ctx.createRadialGradient(q.x + lx / ll * q.r * 0.45, q.y + ly / ll * q.r * 0.45, q.r * 0.25, q.x + lx / ll * q.r * 0.2, q.y + ly / ll * q.r * 0.2, q.r * 1.3);   // lit from the world in the middle
        sg.addColorStop(0, 'rgba(255,236,200,0.10)'); sg.addColorStop(0.45, 'rgba(0,0,12,0)'); sg.addColorStop(1, 'rgba(0,0,12,0.78)'); ctx.beginPath(); ctx.arc(q.x, q.y, Math.max(0, q.r - 0.6), 0, 6.2832); ctx.fillStyle = sg; ctx.fill(); ctx.globalAlpha = 1;
        if (q.flat > 0.003) { ctx.beginPath(); ctx.arc(q.x, q.y, q.r, 0, 6.2832); ctx.fillStyle = rgb(q.col, q.flat); ctx.fill(); }
      });
    }
    function earthIn(s) { var pe = val('fx.p2earth', t); if (pe > 0.003 && s.rx > 1) { ctx.save(); ell(ctx, s); ctx.clip(); ctx.translate(s.x, s.y); ctx.rotate(0.05 * (t - 20)); var m = Math.max(s.rx, s.ry) * 1.45; cover(ctx, img.earth, -m, -m, m * 2, m * 2, pe); ctx.restore(); } }
    for (i = 0; i < order.length; i++) {
      var n = order[i]; s = n === 'O' ? O : n === 'G' ? G : live(n, st(n, t), t);
      if (n === 'O' && inWorlds) {
        var c = S.worlds, tau = t - c.t0, ex = ramp(t, c.exit0, c.exit0 + 1.2), ga = ease((tau + 0.2) / 1.5) * (1 - ex), gr = ease((tau + 0.4) / 1.6);
        ctx.lineWidth = 1.3; ctx.strokeStyle = 'rgba(255,255,255,' + 0.28 * ga + ')';
        [R_IN, R_OUT].forEach(function (R) { ctx.beginPath(); ctx.ellipse(WC.x, WC.y, R * gr, R * KYat(t) * gr, 0, 0, 6.2832); ctx.stroke(); });
        /* each alignment sends a ring out from the world in the middle */
        for (var an = 0; an < 6; an++) { var age = (tau - 1 - 2 * an) / 2.2; if (age > 0 && age < 1) { ctx.strokeStyle = 'rgba(255,214,130,' + 0.55 * (1 - age) * (1 - age) * ga + ')'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(O.x, O.y, lerp(O.rx, 520, age), lerp(O.rx, 520, age) * KYat(t), 0, 0, 6.2832); ctx.stroke(); } }
        /* where an inner and an outer world line up, the line through them and their rims light */
        ws.forEach(function (a) { if (a.w.ring !== 0) return; ws.forEach(function (b) { if (b.w.ring !== 1) return;
          var df = Math.atan2(Math.sin(a.th - b.th), Math.cos(a.th - b.th)), f = Math.exp(-(df * df) / 0.006) * ga * a.g * b.g;
          if (f > 0.01) { ctx.lineCap = 'round'; ctx.strokeStyle = 'rgba(255,214,130,' + 0.28 * f + ')'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(O.x, O.y); ctx.lineTo(b.x, b.y); ctx.stroke();
            ctx.strokeStyle = 'rgba(255,240,205,' + f + ')'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(O.x, O.y); ctx.lineTo(b.x, b.y); ctx.stroke();
            [a, b].forEach(function (q) { ctx.beginPath(); ctx.arc(q.x, q.y, q.r + 7, 0, 6.2832); ctx.lineWidth = 4; ctx.stroke(); }); } }); });
        var og = ctx.createRadialGradient(O.x, O.y, O.rx * 0.8, O.x, O.y, O.rx * 5.5); og.addColorStop(0, 'rgba(255,196,92,' + 0.34 * ga + ')'); og.addColorStop(1, 'rgba(255,196,92,0)'); ctx.fillStyle = og; ctx.beginPath(); ctx.arc(O.x, O.y, O.rx * 5.5, 0, 6.2832); ctx.fill();
        worlds(false); actor(ctx, n, s); worlds(true); continue;
      }
      s.flat = 0; actor(ctx, n, s);
      if (n === 'P3') { var nt = clamp((PAPER[0] - s.c[0]) / (PAPER[0] - NIGHT[0])) * s.fa;   // the night has stars in it as soon as the opening darkens
        if (nt > 0.01 && s.rx > 1) { ctx.save(); ell(ctx, s); ctx.clip(); var tw = t - S.worlds.t0, dr = 12 * Math.sin(2 * Math.PI * tw / S.worlds.span), kk = s.rx / 800, j, q2;
          for (j = 0; j < STARS.length; j++) { q2 = STARS[j]; ctx.fillStyle = 'rgba(236,232,255,' + nt * q2.a * (0.72 + 0.28 * Math.sin(q2.p + t * q2.d * 2.2)) + ')'; ctx.beginPath(); ctx.arc(s.x + (q2.x - 480 + dr * 0.35 * q2.d) * Math.max(kk, 0.3), s.y + (q2.y - 480) * Math.max(kk, 0.3), q2.r * Math.max(Math.sqrt(kk), 0.5), 0, 6.2832); ctx.fill(); }
          ctx.restore(); } }
      if (ECHOW[n]) { var c5 = S.c05, ea = ramp(t, c5.m0 + 0.5, c5.m0 + 1.2) * (1 - ramp(t, S.c06.m1 - 0.9, S.c06.m1 - 0.45));
        if (ea > 0.003 && s.rx > 1) { ctx.save(); ell(ctx, s); ctx.clip(); cover(ctx, img['w_' + ECHOW[n]], s.x - s.rx, s.y - s.ry, s.rx * 2, s.ry * 2, ea); ctx.restore(); if (s.sa > 0.003) { ell(ctx, s); ctx.lineWidth = s.sw; ctx.strokeStyle = rgb(BLACK, s.sa); ctx.stroke(); } } }
      if (n === 'P2') earthIn(s);
    }
    /* the hexagon: five sides are the worlds that had no place on the line; the sixth is left open for the one we followed */
    if (ha > 0.003) { var hv = function (ii, r) { var a3 = (-90 + 60 * ii) * Math.PI / 180; return [G.x + r * Math.cos(a3), G.y + r * G.ry / G.rx * Math.sin(a3)]; }, fi, pa, pb, pc, pd, fa2, RI = 0.5;
      for (fi = 0; fi < 6; fi++) { pa = hv(fi, G.rx); pb = hv(fi + 1, G.rx); pc = hv(fi + 1, G.rx * RI); pd = hv(fi, G.rx * RI); fa2 = ha * ramp(t, S.hex.in0 + 0.2 + 0.18 * fi, S.hex.in0 + 0.9 + 0.18 * fi);
        ctx.beginPath(); ctx.moveTo(pa[0], pa[1]); ctx.lineTo(pb[0], pb[1]); ctx.lineTo(pc[0], pc[1]); ctx.lineTo(pd[0], pd[1]); ctx.closePath();
        if (fi === 1) { ctx.setLineDash([11, 9]); ctx.lineWidth = 3; ctx.strokeStyle = rgb(BLACK, fa2); ctx.stroke(); ctx.setLineDash([]); continue; }
        var fw = FACETS[fi > 1 ? fi - 1 : fi], bx = Math.min(pa[0], pb[0], pc[0], pd[0]), by = Math.min(pa[1], pb[1], pc[1], pd[1]), bw = Math.max(pa[0], pb[0], pc[0], pd[0]) - bx, bh = Math.max(pa[1], pb[1], pc[1], pd[1]) - by, mm = Math.max(bw, bh) * 1.4;
        ctx.save(); ctx.clip(); ctx.fillStyle = rgb(NIGHT, fa2); ctx.fill(); cover(ctx, img['w_' + fw], bx + bw / 2 - mm / 2 + 16 * Math.sin(t * 0.9 + fi), by + bh / 2 - mm / 2, mm, mm, fa2); ctx.restore();
        ctx.lineWidth = 4; ctx.lineJoin = 'round'; ctx.strokeStyle = rgb(BLACK, fa2); ctx.stroke(); }
    }
    /* the overlap of O and G: paper, then the third world */
    var L = val('fx.lens', t), E = val('fx.earth', t);
    L *= G.fa; if (L > 0.003 && t >= S.seed.end && G.rx > 0.5) {
      ctx.save(); ell(ctx, O); ctx.clip(); ell(ctx, G); ctx.clip(); ctx.fillStyle = rgb(PAPER, L); ctx.fillRect(0, 0, F, F);
      if (E > 0.003) { ctx.translate((O.x + G.x) / 2, O.y); ctx.rotate(0.05 * (t - 20)); cover(ctx, img.earth, -O.ry * 1.45, -O.ry * 1.45, O.ry * 2.9, O.ry * 2.9, E * L); }
      ctx.restore();
    }
    var pw = actW('c07', t, 1.4, 1.0); if (pw > 0.003) { var p1 = live('P1', st('P1', t), t); ctx.save(); ell(ctx, O); ctx.clip(); ell(ctx, p1); ctx.clip(); ctx.fillStyle = rgb(PAPER, 0.62 * pw); ctx.fillRect(-2000, -2000, 5000, 5000);
      ctx.strokeStyle = rgb(BLACK, 0.5 * pw); ctx.lineWidth = 2; for (var hi = -30; hi < 30; hi++) { ctx.beginPath(); ctx.moveTo(p1.x - 400 + hi * 18, p1.y - 400); ctx.lineTo(p1.x + 400 + hi * 18, p1.y + 400); ctx.stroke(); } ctx.restore(); }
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
      var bw = actW('c06', t, 0.8, 0.6); if (bw > 0.003) { var bu = 0.5 - 0.5 * Math.cos(2 * Math.PI * ramp(t, S.c06.a0 + 0.3, S.c06.h1 - 0.2)), bxx = lerp(x1 + 6, x2 - 6, bu);   // something crosses, and comes back
        ctx.beginPath(); ctx.arc(bxx, my, 13, 0, 6.2832); ctx.fillStyle = rgb(BLACK, bw); ctx.fill(); }
    }

    /* the cards themselves: heading, the printed figure (in register), the two lines */
    for (i = 0; i < ORDER.length; i++) {
      k = ORDER[i]; var cs = S[k]; if (t < cs.a0 - 1.4 || t > cs.h1 + 0.7) continue;
      var al = cardAlphas(k, t), cd = A.cards[k];
    }
    if (t > S.c03.a0 - 0.1 && t < S.c05.m0 + 1) earthIn(live('P2', st('P2', t), t));
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    for (i = 0; i < ORDER.length; i++) {
      k = ORDER[i]; cs = S[k]; if (t < cs.a0 - 1.4 || t > cs.h1 + 0.7) continue;
      al = cardAlphas(k, t); cd = A.cards[k];
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = rgb(BLACK, al.head); ctx.font = 'bold 40px "Bitstream Charter", "Liberation Serif", serif'; ctx.letterSpacing = '11px'; ctx.fillText(cd.name, 485, 70);
      ctx.fillStyle = rgb(BLACK, al.tag); ctx.font = 'italic 50px "Bitstream Charter", "Liberation Serif", serif'; ctx.letterSpacing = '0.5px'; ctx.fillText(cd.line, 480, 872); ctx.letterSpacing = '0px';
    }
    if (qa > 0.003) { ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = rgb(BLACK, qa); ctx.font = 'italic 44px "Bitstream Charter", "Liberation Serif", serif';
      ['\u201cThe philosophers have only interpreted', 'the world, in various ways;', 'the point is to change it.\u201d'].forEach(function (ln, li) { ctx.fillText(ln, 480, 656 + 60 * li); });
      ctx.font = '600 23px Inter, "Liberation Sans", sans-serif'; ctx.letterSpacing = '4px'; ctx.fillStyle = rgb(BLACK, 0.75 * qa); ctx.fillStyle = rgb(BLACK, qa); ctx.fillText('KARL MARX  \u00b7  THESES ON FEUERBACH, XI', 482, 872); ctx.letterSpacing = '0px'; }
    /* the title, set live; the world sits where the O of WORLDS would be */
    if (ta > 0.003) { var ox = T.x0 + T.ox, oy = TY + T.oy, fs = T.r * 2 / 0.727; ctx.fillStyle = rgb(BLACK, ta); ctx.font = '900 ' + fs + 'px Inter, "Liberation Sans", sans-serif'; ctx.letterSpacing = '-3px'; ctx.textBaseline = 'alphabetic';
      var wl = ox - T.r - 5 - ctx.measureText('W').width + 3; ctx.textAlign = 'left'; ctx.fillText('W', wl, oy + T.r); ctx.fillText('RLDS', ox + T.r + 5, oy + T.r); ctx.fillText('IN OTHER', wl, oy + T.r - fs * 0.86); ctx.letterSpacing = '0px'; }
    grain(ctx);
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
