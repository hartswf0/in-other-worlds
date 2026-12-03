/* In Other Worlds: Lego. Thirteen shapes, eight operators, the cut-out marks, and rows of marks.
   Everything returns an SVG string in a 100 x 100 box that takes its colours from the world it is placed in
   (--ink, --ground, --fc for the family colour). No dependencies. Marks need marks.js loaded first. */
(function (root) {
  const W = 6;                                   // stroke weight shared by every shape
  const P = {                                    // each shape: outline (stroked) or solid (filled) pieces
    line:   () => '<path d="M8 50H92"/>',
    frame:  () => '<rect x="16" y="16" width="68" height="68"/>',
    circle: () => '<circle cx="50" cy="50" r="36"/>',
    door:   () => '<path d="M30 88V14H70V88"/><path class="fl" d="M30 88V14l22 10V88z"/>',
    hex:    () => '<path d="M50 12L83 31V69L50 88L17 69V31z"/>',
    grid:   () => [0, 1, 2].map(i => [0, 1, 2].map(j => `<rect class="fl" x="${17 + i * 24}" y="${17 + j * 24}" width="18" height="18"/>`).join('')).join(''),
    arrow:  () => '<path d="M10 50H86M64 28L88 50L64 72"/>',
    dot:    () => '<circle class="fl" cx="50" cy="50" r="13"/>',
    step:   () => '<path class="fl" d="M12 88V68H36V48H60V28H88V88z"/>',
    letter: () => '<path class="fl" d="M26 12H44V70H78V88H26z"/>',
    split:  () => '<path class="fl" d="M12 14H46V86H12z"/><path d="M57 17H85V83H57z"/>',
    wave:   () => '<path d="M6 50C20 26 34 26 50 50S80 74 94 50"/>',
    film:   () => '<rect x="10" y="22" width="80" height="56"/>' + [0, 1, 2, 3].map(i => `<rect class="fl" x="${16 + i * 19}" y="27" width="9" height="7"/><rect class="fl" x="${16 + i * 19}" y="66" width="9" height="7"/>`).join('')
  };
  const MEAN = {
    line: 'a sentence or a rule laid down', frame: 'the edge of a world: room, screen, page', circle: 'a world seen whole, or the lens it is seen through',
    door: 'passage from saying to doing', hex: 'one world among many, joined edge to edge', grid: 'a field of positions; a rule-space', arrow: 'direction, return, translation',
    dot: 'the one who is in it: inhabitant, token, point', step: 'something you can stand on', letter: 'the word itself', split: 'two versions of one thing', wave: 'flow, weather, time passing', film: 'what has been recorded'
  };
  const OPS = {
    open: 'leave a gap: an invitation', cut: 'take a bite out: another view', double: 'set a second beside the first: a version', nest: 'put a second inside the first: a world within',
    dash: 'draw it dashed: not yet, absent, proposed', turn: 'turn the second one round: a reversal', repeat: 'make seven: a field of them', accent: 'colour the part that changes'
  };
  function g(body, cls, tf) { return `<g class="lg ${cls || ''}"${tf ? ` transform="${tf}"` : ''}>${body}</g>`; }
  /* shape('circle', ['cut','double']) or shape('hex+repeat+open') */
  function shape(name, ops) {
    if (!ops && name.indexOf('|') > 0) { const ab = name.split('|'); return svg(inner(ab[0]) + '<rect class="hole" x="32" y="26" width="36" height="48"/>' + `<g transform="translate(26 26) scale(.48)" style="--w:1">${inner(ab[1], true)}</g>`); }
    return svg(inner(name, false, ops));
  }
  function inner(name, accent, ops) {
    if (!ops && name.indexOf('+') > 0) { const p = name.split('+'); name = p[0]; ops = p.slice(1); }
    ops = (ops || []).slice(); if (accent) ops.push('accent'); const has = o => ops.indexOf(o) >= 0, base = (P[name] || P.circle)();
    const dash = has('dash') ? ' dsh' : '', acc = has('accent') ? ' ac' : '';
    let out = '';
    if (has('repeat')) {
      const pos = [[50, 50], [50, 18], [78, 34], [78, 66], [50, 82], [22, 66], [22, 34]];
      out = pos.map((p, i) => { const last = i === 2 && has('open'); return g(base, (last ? 'dsh ac' : dash) + (i === 0 && has('accent') && !has('open') ? ' ac' : ''), `translate(${p[0] - 16} ${p[1] - 16}) scale(.32)`); }).join('');
      return out;
    }
    if (has('double')) {
      out = g(base, dash, 'translate(2 22) scale(.56)') + g(base, 'ac' + dash, has('turn') ? 'translate(98 22) scale(-.56 .56)' : 'translate(42 22) scale(.56)');
    } else {
      out = g(base, dash + (has('nest') ? '' : acc), has('turn') ? 'rotate(90 50 50)' : '');
      if (has('nest')) out += g(base, 'ac' + dash, 'translate(27 27) scale(.46)');
    }
    if (has('cut')) out += '<circle class="hole" cx="74" cy="50" r="30"/><path class="lg ac" d="M60 24A36 36 0 0 1 60 76"/>';
    if (has('open')) out += '<rect class="hole" x="68" y="38" width="30" height="24"/>';
    return out;
  }
  function svg(inner, label) { return `<svg class="iow-lego" viewBox="0 0 100 100" role="img"${label ? ` aria-label="${label}"` : ''}>${inner}</svg>`; }
  /* mark('m50') -> the traced mark, two paths */
  function mark(id, anim) {
    const m = (root.IOW_MARKS || {})[id]; if (!m) return svg('');
    return `<svg class="iow-lego iow-m f${m.f || 0}${anim ? ' go' : ''}" viewBox="0 0 100 100" role="img" aria-label="${m.n}" style="--fc:var(--f${m.f || 2})"><path class="mi" fill-rule="evenodd" d="${m.i || ''}"/>${m.a ? `<path class="ma" fill-rule="evenodd" d="${m.a}"/>` : ''}</svg>`;
  }
  /* row(['m50','m76','m94']) -> marks joined by arrows: a sentence */
  function row(ids) { return '<span class="iow-row">' + ids.map(i => /^[mex]\d/.test(i) ? mark(i) : shape(i)).join('<b aria-hidden="true">→</b>') + '</span>'; }
  const CSS = `.iow-lego{display:inline-block;width:var(--size,72px);height:var(--size,72px);color:var(--ink,#181815);vertical-align:middle;overflow:visible}
.iow-lego .lg *{fill:none;stroke:currentColor;stroke-width:${W};stroke-linejoin:miter}.iow-lego .lg .fl{fill:currentColor;stroke:none}
.iow-lego .lg.ac *,.iow-lego path.lg.ac{stroke:var(--fc,var(--signal,#2550cc));fill:none;stroke-width:${W}}.iow-lego .lg.ac .fl{fill:var(--fc,var(--signal,#2550cc));stroke:none}
.iow-lego .lg.dsh *{stroke-dasharray:9 7}.iow-lego .lg.dsh .fl{fill:none;stroke:currentColor;stroke-width:3;stroke-dasharray:5 4}.iow-lego .lg.dsh.ac .fl{stroke:var(--fc,var(--signal,#2550cc))}
.iow-lego .hole{fill:var(--ground,#f5f2ea);stroke:none}.iow-m .mi{fill:currentColor}.iow-m .ma{fill:var(--fc,#2550cc);transform-box:fill-box;transform-origin:center}
.iow-row{display:inline-flex;align-items:center;gap:8px;flex-wrap:wrap}.iow-row b{font:900 20px system-ui}
@media(prefers-reduced-motion:no-preference){
.iow-m.go.f1 .ma,.iow-m.f1:hover .ma{animation:iow-press 1.8s ease-in-out infinite}.iow-m.go.f2 .ma,.iow-m.f2:hover .ma{animation:iow-vary 2s steps(1) infinite}
.iow-m.go.f3 .ma,.iow-m.f3:hover .ma{animation:iow-turn 2.4s ease-in-out infinite}.iow-m.go.f4 .ma,.iow-m.f4:hover .ma{animation:iow-carry 2s ease-out infinite}
.iow-m.go.f5 .ma,.iow-m.f5:hover .ma{animation:iow-play 1.1s ease-in-out infinite}.iow-m.go.f6 .ma,.iow-m.f6:hover .ma,.iow-m.go.f0 .ma,.iow-m.f0:hover .ma{animation:iow-grow 2.2s ease-in-out infinite}}
@keyframes iow-press{0%,15%{transform:translateY(-14%);opacity:.25}45%,100%{transform:none;opacity:1}}
@keyframes iow-vary{0%{transform:none}50%{transform:translate(9%,-9%) skewX(-10deg)}}
@keyframes iow-turn{0%,20%{transform:none}50%{transform:scaleX(-1)}80%,100%{transform:none}}
@keyframes iow-carry{0%{transform:translateX(-45%);opacity:0}60%,100%{transform:none;opacity:1}}
@keyframes iow-play{0%,100%{transform:none}30%{transform:translate(6%,-10%) rotate(8deg)}60%{transform:translate(-5%,3%) rotate(-6deg)}}
@keyframes iow-grow{0%,100%{transform:scale(.82)}50%{transform:scale(1.1)}}`;
  if (typeof document !== 'undefined' && !document.getElementById('iow-lego-css')) { const s = document.createElement('style'); s.id = 'iow-lego-css'; s.textContent = CSS; document.head.appendChild(s); }
  root.IOW = { shape, mark, row, shapes: Object.keys(P), ops: Object.keys(OPS), meaning: MEAN, opMeaning: OPS, css: CSS };
})(typeof window !== 'undefined' ? window : globalThis);
