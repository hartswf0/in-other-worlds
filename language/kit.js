/* In Other Worlds: kit. A second icon set (what kind of thing sits at a node) and one graph renderer that draws any of the
   project's diagrams in three layers: structure, medium icons, operation marks, plus run / not-run status.
   Needs lego.js (and marks.js for the marks layer). Icons are redrawn by hand as plain line drawings after the labels on V033, V034 and V038; they are not traced. */
(function (root) {
  const I = {
    text: 'M4 6h16M4 10h16M4 14h16M4 18h10', image: 'M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 5M16 9h.01', video: 'M6 6h12a3 3 0 0 1 3 3v6a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3zM10 9.5l5 2.5-5 2.5z',
    film: 'M3 6h18v12H3zM3 9h18M3 15h18M7 6v3M12 6v3M17 6v3M7 15v3M12 15v3M17 15v3', audio: 'M4 11v2M6.5 9v6M9 6v12M11.5 9v6M14 4v16M16.5 9v6M19 7v10M21 11v2',
    archive: 'M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4', database: 'M5 6c0-1.7 3.1-3 7-3s7 1.3 7 3-3.1 3-7 3-7-1.3-7-3zM5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3',
    describe: 'M4 5h16v10H10l-4 4v-4H4zM8 10h.01M12 10h.01M16 10h.01', imagine: 'M12 3v5M12 16v5M3 12h5M16 12h5M5.6 5.6l3.5 3.5M14.9 14.9l3.5 3.5M18.4 5.6l-3.5 3.5M9.1 14.9l-3.5 3.5',
    build: 'M9 3h6v6H9zM4 13h6v6H4zM14 13h6v6h-6z', render: 'M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M9 9h6v6H9z', compare: 'M14.5 12a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0zM20.5 12a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0z',
    branch: 'M14 5a2 2 0 1 1-4 0 2 2 0 0 1 4 0zM8 19a2 2 0 1 1-4 0 2 2 0 0 1 4 0zM20 19a2 2 0 1 1-4 0 2 2 0 0 1 4 0zM12 7v4l-5 6M12 11l5 6', regenerate: 'M19 12a7 7 0 1 1-2.5-5.4M19 4v4h-4',
    transform: 'M12 4c4 0 3 4 6 5s2 6-2 6-3 5-6 4-2-5-5-6-1-6 3-6 1-3 4-3z', loop: 'M8 9a3 3 0 1 0 0 6c3 0 5-6 8-6a3 3 0 1 1 0 6c-3 0-5-6-8-6z',
    world: 'M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0zM15.5 12c0 4.4-1.6 8-3.5 8s-3.5-3.6-3.5-8 1.6-8 3.5-8 3.5 3.6 3.5 8zM4 12h16', portal: 'M6 20V11a6 6 0 0 1 12 0v9M9.5 20v-8.5a2.5 2.5 0 0 1 5 0V20',
    path: 'M5 20c0-6 14-4 14-10S11 7 11 3', grid: 'M4 8h16M4 12h16M4 16h16M8 4v16M12 4v16M16 4v16', map: 'M5 9c2-4 7-4 9-1s6 1 5 5-5 6-8 4-8-3-6-8zM9 11c1-1.5 3-1 4 0s2 1 2 2-2 2-3 1-4-1-3-3z',
    player: 'M15 7a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM6 20c0-4 2.5-7 6-7s6 3 6 7', executable: 'M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M10 9l5 3-5 3z', simulation: 'M3 9c3-3 6 3 9 0s6-3 9 0M3 13c3-3 6 3 9 0s6-3 9 0M3 17c3-3 6 3 9 0s6-3 9 0',
    translate: 'M3 4h10v9H3zM11 11h10v9H11zM6 8.5h4M15 15.5h3', overlap: 'M15 12a6 6 0 1 1-12 0 6 6 0 0 1 12 0zM21 12a6 6 0 1 1-12 0 6 6 0 0 1 12 0z', remix: 'M3 7h4l8 10h5M3 17h4l2.5-3M14 8.5L15 7h5M17 4l3 3-3 3M17 14l3 3-3 3',
    recurse: 'M12 12a1.5 1.5 0 1 1 1.5 1.5 3.5 3.5 0 1 1-3.5-3.5 5.5 5.5 0 1 1 5.5 5.5 7.5 7.5 0 0 1-7.5-7.5', layer: 'M12 5l9 4-9 4-9-4zM3 14l9 4 9-4',
    network: 'M12 4v8M12 12l-7 0M12 12l7 0M12 12l-4 7M12 12l4 7M5 12l3 7M19 12l-3 7M13.6 4a1.6 1.6 0 1 1-3.2 0 1.6 1.6 0 0 1 3.2 0zM6.6 12a1.6 1.6 0 1 1-3.2 0 1.6 1.6 0 0 1 3.2 0zM20.6 12a1.6 1.6 0 1 1-3.2 0 1.6 1.6 0 0 1 3.2 0zM9.6 19a1.6 1.6 0 1 1-3.2 0 1.6 1.6 0 0 1 3.2 0zM17.6 19a1.6 1.6 0 1 1-3.2 0 1.6 1.6 0 0 1 3.2 0z',
    signal: 'M2 12h3l2-6 3 12 3-9 2 6 2-3h5', variant: 'M3 9h10v10H3zM7 9V6h10v10h-4M11 6V3h10v10h-4', code: 'M9 7l-5 5 5 5M15 7l5 5-5 5', game: 'M7.5 8h9a4.5 4.5 0 0 1 0 9h-9a4.5 4.5 0 0 1 0-9zM7 11v3M5.5 12.5h3M15.5 11.5h.01M17.5 13.5h.01',
    camera: 'M3 10h12v9H3zM15 13l5-3v9l-5-3M8.5 6.5a2 2 0 1 1-4 0 2 2 0 0 1 4 0zM13.5 6.5a2 2 0 1 1-4 0 2 2 0 0 1 4 0z', play: 'M8 5l11 7-11 7z', pause: 'M8 5v14M16 5v14', rec: 'M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0zM12 11v2',
    explore: 'M18 12a6 6 0 1 1-12 0 6 6 0 0 1 12 0zM12 2v6M12 16v6M2 12h6M16 12h6', instrument: 'M5 5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM7 10h10M7 14h10M10 8.5v3M15 12.5v3'
  };
  const SETS = { Media: ['text', 'image', 'video', 'film', 'audio', 'archive', 'database'], Operations: ['describe', 'imagine', 'build', 'render', 'compare', 'branch', 'regenerate', 'transform', 'loop'],
    'World / Game': ['world', 'portal', 'path', 'grid', 'map', 'player', 'executable', 'simulation'], Relations: ['translate', 'overlap', 'remix', 'recurse', 'layer', 'network', 'signal', 'variant'],
    Controls: ['play', 'pause', 'rec', 'code', 'game', 'camera', 'explore', 'instrument'] };
  /* real cut icons, when disassembly/cut/icons.js is loaded: IOW.pic('portal') or IOW.pic('v023-17'); IOW.picBase is the path to disassembly/cut/ */
  function picOf(n) { const P = root.IOW_PICS || {}; return P[n] || P['v033-' + n] || null; }
  function pic(n, cls) { const p = picOf(n); if (!p) return icon(n); return `<img class="iow-pic${p.d ? ' dk' : ''}${cls ? ' ' + cls : ''}" src="${(root.IOW.picBase || '') + p.s}" width="${p.w}" height="${p.h}" alt="${p.n}" loading="lazy">`; }
  function icon(n, attrs) { return `<svg class="iow-ic" viewBox="0 0 24 24" role="img" aria-label="${n}"${attrs || ''}><path d="${I[n] || ''}"/></svg>`; }
  function irow(names, real) { return '<span class="iow-row">' + names.map(n => `<span class="iow-icl">${real ? pic(n) : icon(n)}<small>${n}</small></span>`).join('<b aria-hidden="true">→</b>') + '</span>'; }
  let uid = 0;
  /* graph({w,h,nodes:[{id,x,y,label,icon,w}],edges:[{a,b,mark,ret,status,bend}]}, {icons,marks,status}) */
  function graph(g, on) {
    on = on || {}; const id = 'g' + (++uid), N = {}, real = on.real && on.icons && root.IOW_PICS, up = real && !g.round ? 40 : 0; g.nodes.forEach(n => N[n.id] = n);
    let s = `<svg class="iow-g" viewBox="0 ${-up} ${g.w} ${g.h + up}" role="img" aria-label="${g.title || 'diagram'}"><defs><marker id="${id}k" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z" class="kf"/></marker><marker id="${id}a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z" class="af"/></marker></defs>`;
    const mids = [];
    g.edges.forEach(e => {
      const A = N[e.a], B = N[e.b], hw = n => (n.w || 78) / 2, round = g.round;
      let x1 = A.x, y1 = A.y, x2 = B.x, y2 = B.y; const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1, bend = e.bend || 0;
      const clip = (n, ux, uy) => round ? (n.r || 15) + 2 : Math.min(Math.abs(ux) < .01 ? 1e9 : (hw(n) + 2) / Math.abs(ux), Math.abs(uy) < .01 ? 1e9 : 15 / Math.abs(uy));
      const mx = (x1 + x2) / 2 - dy / L * bend, my = (y1 + y2) / 2 + dx / L * bend;
      const u1 = [mx - x1, my - y1], l1 = Math.hypot(u1[0], u1[1]) || 1, u2 = [x2 - mx, y2 - my], l2 = Math.hypot(u2[0], u2[1]) || 1;
      const c1 = clip(A, u1[0] / l1, u1[1] / l1), c2 = clip(B, u2[0] / l2, u2[1] / l2);
      x1 += u1[0] / l1 * c1; y1 += u1[1] / l1 * c1; x2 -= u2[0] / l2 * c2; y2 -= u2[1] / l2 * c2;
      const dash = on.status && e.status !== 'toy' ? ' d' : '';
      s += `<path class="e${e.ret ? ' r' : ''}${dash}" d="M${x1.toFixed(1)} ${y1.toFixed(1)}Q${mx.toFixed(1)} ${my.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}" marker-end="url(#${id}${e.ret ? 'a' : 'k'})"/>`;
      if (e.mark) mids.push([(x1 + 2 * mx + x2) / 4, (y1 + 2 * my + y2) / 4, e.mark]);
    });
    g.nodes.forEach(n => {
      const w = n.w || 78;
      s += g.round ? `<circle class="n" cx="${n.x}" cy="${n.y}" r="${n.r || 15}"/>` : `<rect class="n" x="${n.x - w / 2}" y="${n.y - 13}" width="${w}" height="26" rx="13"/>`;
      if (!g.round) s += `<text x="${n.x + (on.icons && n.icon && !(real && picOf(n.icon)) ? 8 : 0)}" y="${n.y + 3.5}">${n.label}</text>`;
      else if (!on.icons || !n.icon) s += `<text x="${n.x}" y="${n.y + 3.5}">${n.short || ''}</text>`;
      if (g.round && n.label) s += `<text class="lb" x="${n.x}" y="${n.y + (n.ly || 30)}">${n.label}</text>`;
      const pp = real && n.icon ? picOf(n.icon) : null;
      if (pp) { const R = g.round ? (n.r || 15) * 1.5 : 40, k = Math.min(R / pp.w, (g.round ? R : 34) / pp.h), iw = pp.w * k, ih = pp.h * k, cy = g.round ? n.y : n.y - 13 - 19; s += (pp.d ? `<rect class="pk" x="${n.x - R / 2 - 3}" y="${cy - (g.round ? R : 36) / 2}" width="${R + 6}" height="${g.round ? R : 36}" rx="${g.round ? R / 2 : 4}"/>` : '') + `<image href="${(root.IOW.picBase || '') + pp.s}" x="${n.x - iw / 2}" y="${cy - ih / 2}" width="${iw}" height="${ih}"/>`; }
      else if (on.icons && n.icon) s += icon(n.icon, g.round ? ` x="${n.x - 9}" y="${n.y - 9}" width="18" height="18"` : ` x="${n.x - w / 2 + 6}" y="${n.y - 8}" width="16" height="16"`);
    });
    if (on.marks && root.IOW && root.IOW_MARKS) mids.forEach(m => { s += `<circle class="mb" cx="${m[0]}" cy="${m[1]}" r="11"/>` + root.IOW.mark(m[2]).replace('<svg ', `<svg x="${m[0] - 8}" y="${m[1] - 8}" width="16" height="16" `).replace(/class="iow-lego iow-m/, 'class="iow-m'); });
    return s + '</svg>';
  }
  const CSS = `.iow-ic{width:var(--isize,24px);height:var(--isize,24px);fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;vertical-align:middle}
.iow-icl{display:inline-flex;flex-direction:column;align-items:center;gap:3px;min-width:52px}.iow-icl small{font:600 10.5px ui-monospace,Consolas,monospace;letter-spacing:.05em;text-transform:uppercase}
.iow-g{display:block;width:100%;height:auto;color:var(--ink,#181815);font:600 9.5px ui-monospace,Consolas,monospace;letter-spacing:.04em}.iow-g .n{fill:var(--ground,#f5f2ea);stroke:currentColor;stroke-width:1.5}
.iow-g .e{fill:none;stroke:currentColor;stroke-width:1.5}.iow-g .e.r{stroke:var(--signal,#2231da)}.iow-g .e.d{stroke-dasharray:4 4}.iow-g .kf{fill:currentColor}.iow-g .af{fill:var(--signal,#2231da)}
.iow-g text{fill:currentColor;text-anchor:middle;text-transform:uppercase}.iow-g .mb{fill:var(--ground,#f5f2ea);stroke:currentColor;stroke-width:1}.iow-g .iow-ic{stroke-width:1.9}.iow-g .iow-m{overflow:visible}.iow-g .pk{fill:#07081a}.iow-pic{display:inline-block;height:var(--psize,54px);width:auto;vertical-align:middle}.iow-pic.dk{background:#07081a;padding:5px;border-radius:5px;box-sizing:content-box}`;
  if (typeof document !== 'undefined' && !document.getElementById('iow-kit-css')) { const st = document.createElement('style'); st.id = 'iow-kit-css'; st.textContent = CSS; document.head.appendChild(st); }
  root.IOW = Object.assign(root.IOW || {}, { icon, pic, irow, graph, icons: Object.keys(I), iconSets: SETS, kitCss: CSS });
})(typeof window !== 'undefined' ? window : globalThis);
