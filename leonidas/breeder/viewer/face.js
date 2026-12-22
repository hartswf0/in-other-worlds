// The smile we build together: a cartoon face (two eyes, one curved line) and the same face made of
// bricks that drop in one by one, each in a builder's colour. Shared by together.html and smile.html.
export const FRIENDS = ['#e3000b', '#0a5cd6', '#ffcf00', '#13a05a'];

export function faceMarkup(big) {
  const ex = big ? [62, 138] : [32, 68], ey = 34, er = big ? 15 : 11, pr = big ? 7 : 5;
  return ex.map(x => `<g class="eye"><ellipse cx="${x}" cy="${ey}" rx="${er}" ry="${er * .82}" fill="#fff"/><circle class="pup" cx="${x - 2}" cy="${ey + 1}" r="${pr}" fill="#111"/><circle cx="${x - 4}" cy="${ey - 2}" r="${pr * .3}" fill="#fff"/></g>`).join('') +
    `<path class="mouth" fill="none" stroke="#111" stroke-width="${big ? 4 : 6}" stroke-linecap="round"/>`;
}
export function setMouth(svg, v, big) {   // v 0 (sad) .. 1 (big smile)
  const m = svg && svg.querySelector('.mouth'); if (!m) return;
  const [x0, x1, y] = big ? [52, 148, 104] : [26, 74, 70], depth = (big ? 46 : 34) * (v * 2 - .7), lift = (big ? 10 : 6) * v;
  m.setAttribute('d', `M${x0} ${y - lift} Q${(x0 + x1) / 2} ${y + depth} ${x1} ${y - lift}`);
}
export function smallFace(el, v = .3) { el.innerHTML = `<svg viewBox="0 0 100 100">${faceMarkup(false)}</svg>`; setMouth(el.firstChild, v, false); return el.firstChild; }

// ---- the brick smile: 2 eye bricks + 7 mouth bricks, dropped in turn by up to 4 friends
const brick = (x, y, w, h, c, studs, cls, d) =>
  `<g class="${cls}" style="--d:${d}ms">` +
  Array.from({length: studs}, (_, k) => `<rect x="${x + (k + .5) * w / studs - 6}" y="${y - 5}" width="12" height="6" rx="2" fill="${c}" stroke="#0003" stroke-width="1.5"/>`).join('') +
  `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${c}" stroke="#0003" stroke-width="1.5"/><rect x="${x}" y="${y + h - 5}" width="${w}" height="5" rx="2" fill="#0002"/></g>`;
export function brickSmile(svg, {loop = true, pieces = null} = {}) {
  // pieces: how many bricks are placed (0..9); null = animate them all in, again and again
  const mouth = Array.from({length: 7}, (_, i) => { const x = 22 + i * 28, u = (i - 3) / 3; return [x, 86 + 38 * (1 - u * u)]; });
  const parts = [
    [48, 14, 48, 34, '#fff', 2, 'eye'], [144, 14, 48, 34, '#fff', 2, 'eye'],
    ...mouth.map(([x, y], i) => [x, y, 28, 22, FRIENDS[i % 4], 1, 'm'])
  ];
  const draw = n => {
    svg.innerHTML = parts.map((p, i) => i < n ? brick(p[0], p[1], p[2], p[3], p[4], p[5], 'bk' + (pieces == null ? ' anim' : ''), pieces == null ? 250 + i * 330 : 0) +
      (p[6] === 'eye' ? `<circle class="bk${pieces == null ? ' anim' : ''}" style="--d:${250 + i * 330}ms" cx="${p[0] + 24}" cy="${p[1] + 18}" r="9" fill="#111"/>` : '') : '').join('') +
      `<g class="ball" style="--d:${250 + parts.length * 330 + 300}ms"><circle cx="120" cy="160" r="11" fill="#ff3b5c"/><circle cx="116" cy="156" r="3.5" fill="#fff" opacity=".6"/></g>`;
    svg.classList.toggle('whole', n >= parts.length);
  };
  if (pieces != null) { draw(Math.max(0, Math.min(parts.length, Math.round(pieces)))); return () => {}; }
  draw(parts.length);
  if (!loop) return () => {};
  const iv = setInterval(() => { svg.innerHTML = ''; requestAnimationFrame(() => draw(parts.length)); }, 250 + parts.length * 330 + 2600);
  return () => clearInterval(iv);
}
export const BRICK_CSS = `
.bsmile{overflow:visible}
.bsmile .bk.anim{animation:bdrop .5s cubic-bezier(.3,1.5,.5,1) var(--d) both}
@keyframes bdrop{0%{transform:translateY(-200px);opacity:0}30%{opacity:1}100%{transform:none}}
.bsmile .ball{opacity:0;transform-box:fill-box;transform-origin:center}
.bsmile.whole .ball{animation:roll 1.4s ease-out var(--d) both}
@keyframes roll{0%{opacity:0;transform:translate(0,-20px) scale(.4)}25%{opacity:1;transform:translate(0,0) scale(1)}100%{opacity:1;transform:translate(70px,0) rotate(360deg)}}
@media(prefers-reduced-motion:reduce){.bsmile .bk.anim,.bsmile .ball{animation:none!important;opacity:1}}
`;
