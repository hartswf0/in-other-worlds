/* In Other Worlds: openings. One picture seen through a line, a frame, a door, a porthole, a hexagon cell, or many cells at once.
   Line, frame, door and porthole are one CSS shape, inset(... round ...), under two numbers: how far it is open and how round it is.
   IOW.opening(kind | {open, round, arch}, src, alt)  ->  html     IOW.eye([src...], rings)  ->  html (a compound eye of hexagon cells) */
(function (root) {
  const KIND = { line: { open: .04, round: 0, arch: 0 }, slit: { open: .2, round: 0, arch: 0 }, frame: { open: 1, round: 0, arch: 0 }, door: { open: .56, round: 0, arch: 1 }, porthole: { open: 1, round: 1, arch: 0 } };
  function clip(o) { const side = (1 - Math.max(.02, Math.min(1, o.open))) * 50, r = Math.max(0, Math.min(1, o.round)) * 50, a = Math.max(0, Math.min(1, o.arch));
    const top = a > 0 && o.round < .5 ? `50% 50% ${r}% ${r}% / ${Math.max(r, a * 32)}% ${Math.max(r, a * 32)}% ${r}% ${r}%` : `${r}%`;
    return `inset(0 ${side.toFixed(2)}% 0 ${side.toFixed(2)}% round ${top})`; }
  function opening(k, src, alt) { const o = typeof k === 'string' ? KIND[k] || KIND.frame : k, hex = k === 'hex';
    return `<span class="iow-op${hex ? ' hex' : ''}"${hex ? '' : ` style="clip-path:${clip(o)}"`}><img src="${src}" alt="${alt || ''}" loading="lazy"></span>`; }
  function eye(srcs, rings) { rings = rings == null ? 2 : rings; const cells = []; for (let q = -rings; q <= rings; q++) for (let r = Math.max(-rings, -q - rings); r <= Math.min(rings, -q + rings); r++) cells.push([q, r]);
    cells.sort((a, b) => (Math.abs(a[0]) + Math.abs(a[1]) + Math.abs(a[0] + a[1])) - (Math.abs(b[0]) + Math.abs(b[1]) + Math.abs(b[0] + b[1])));
    const n = 2 * rings + 1, w = 100 / (n * .75 + .25); // flat-top hexagons: columns 3/4 of a width apart, rows .866 of a width apart
    return `<span class="iow-eye" style="--n:${n}">` + cells.map((c, i) => { const x = 50 + c[0] * w * .75 - w / 2, y = 50 + (c[1] + c[0] / 2) * w * .866 - w * .433;
      return srcs[i % srcs.length] ? `<span class="iow-op hex" style="left:${x.toFixed(2)}%;top:${y.toFixed(2)}%;width:${w.toFixed(2)}%"><img src="${srcs[i % srcs.length]}" alt="" loading="lazy"></span>` : ''; }).join('') + '</span>'; }
  const CSS = `.iow-op{display:block;position:relative;aspect-ratio:1;overflow:hidden;transition:clip-path .5s}.iow-op img{display:block;width:100%;height:100%;object-fit:cover}
.iow-op.hex{clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);aspect-ratio:1.1547}
.iow-eye{display:block;position:relative;aspect-ratio:1;border-radius:50%;overflow:hidden;background:var(--ink,#181815)}.iow-eye .iow-op{position:absolute;transition:transform .3s}.iow-eye .iow-op:hover{transform:scale(1.12);z-index:2}`;
  if (typeof document !== 'undefined' && !document.getElementById('iow-op-css')) { const st = document.createElement('style'); st.id = 'iow-op-css'; st.textContent = CSS; document.head.appendChild(st); }
  root.IOW = Object.assign(root.IOW || {}, { opening, eye, openingClip: clip, openingKinds: KIND });
})(typeof window !== 'undefined' ? window : globalThis);
