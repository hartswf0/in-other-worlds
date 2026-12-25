// toy.js: the gifts of gifts.html. What each toy is called, and how it moves on the screen when it is finished.
// A move is drawn, not engineered: the real bricks stand still until your hand moves them.
import {V3, PI, THREE, bound, mix} from './room.js';
const toy = (noun, done, touch, cut = 0) => ({toy: true, noun, done, touch, cut, parts: [], say: {}});
export const TOYS = {
  'giant-chip': {...toy('Uncle Chip', 'Uncle Chip.', 'Touch Uncle Chip.'), giant: true, tell: {roots: 'The beard is the roots.', 'smoke 2': 'The smoke is the leaves.'}},
  'giant-garden': {...toy('garden', 'The garden is awake.', 'Touch the garden.'), giant: 'morning', tell: {'hair 2': 'The hair is the garden.', stream: 'Water goes from the hand.'}},
  'gift-chip': toy('Uncle Chip', 'Uncle Chip.', 'Touch Uncle Chip.'),
  'gift-hound': toy('dog', 'The tree dog.', 'Touch the dog.'),
  'gift-ship': toy('ship', 'The leaf ship.', 'Touch the ship.'),
  'gift-dog': toy('dog', 'A long dog for Mom.', 'Touch the dog.'),
  'gift-man': toy('man', 'A little man for Dad.', 'Touch the man.'),
  'gift-raft': toy('raft', 'A frog raft for Bro.', 'Touch the raft.'),
  'gift-all': {...toy('floor', 'Three gifts. One box.', 'Touch a gift.'), whole: true}};
export const TOYNEXT = {'gift-dog': 'gift-man', 'gift-man': 'gift-raft', 'gift-raft': 'gift-all', 'gift-all': 'giant-chip', 'gift-chip': 'gift-hound', 'gift-hound': 'gift-ship', 'gift-ship': 'gift-dog', 'giant-chip': 'giant-garden', 'giant-garden': 'gift-chip'};
export const END = 3.6;
// the pieces of a toy are its steps: the first step stands there, the others wait until what holds them is on
export function fill(D, K) { if (D.parts.length) return; const l = K.steps.assemblies[0].steps, ix = s => Array.from({length: s.count}, (_, i) => s.start + i); D.base = ix(l[0]); D.say.base = l[0].say; for (const s of l.slice(1)) { D.parts.push({id: s.key, p: ix(s), need: D.whole ? [] : s.need.filter(n => n !== l[0].key)}); D.say[s.key] = s.say; } }

const HEAD = {'gift-dog': ['collar', 'head', 'snout', 'nose', 'eyes', 'cap', 'left ear', 'right ear', 'crown'], 'gift-man': ['head', 'face', 'beard', 'hat', 'crown'],
  'gift-chip': ['chin', 'head', 'ears', 'face', 'glasses', 'nose', 'moustache', 'brim', 'crown', 'straw', 'straw edge', 'stowaway'],
  'gift-hound': ['chin', 'head', 'ears', 'forehead', 'snout', 'eyes']}, X = V3(1, 0, 0), Y = V3(0, 1, 0), Z = V3(0, 0, 1), A = new THREE.Matrix4(), B = new THREE.Matrix4(), C = new THREE.Matrix4(), one = new THREE.Matrix4();
const about = (M, p, axis, a) => M.multiply(A.makeTranslation(p.x, p.y, p.z)).multiply(B.makeRotationAxis(axis, a)).multiply(A.makeTranslation(-p.x, -p.y, -p.z)), lift = (M, y, x = 0) => M.premultiply(A.makeTranslation(x, y, 0)), hop = u => u > 0 && u < 1 ? 4 * u * (1 - u) : 0;
// where every piece of the finished toy is now. t: seconds since the touch (0 or END = still). gaze: how far the head turns to you.
export function pose(id, get, t, gaze, base, put) {
  const go = t > 0 && t < END, e = go ? Math.min(1, t * 5, (END - t) * 2.5) : 0, H = n => get(n).s.home, S = n => get(n).size, all = get('*');
  for (const p of [base, ...all]) {
    const M = C.identity().clone(), k = p.id;
    if (id === 'gift-dog') {
      if (k === 'tail') { const h = H('tail'); about(M, V3(h.x - S('tail').x / 2 + .5, h.y, h.z), Y, Math.sin(t * 21) * .6 * e); }
      if (HEAD[id].includes(k)) { const h = H('collar'); if (/ear$/.test(k)) about(M, V3(H(k).x, H(k).y + S(k).y, H(k).z), Z, (k[0] === 'l' ? -1 : 1) * (.18 + Math.sin(t * 10.7) * .18) * e); M.premultiply(about(one.clone(), V3(h.x, h.y, h.z), Z, Math.sin(t * 5.2) * .09 * e)).premultiply(about(one.clone(), V3(h.x, h.y, h.z), Y, gaze)); }
      if (go) lift(M, hop((t * 1.7) % 1) * 1.3 * e);
    } else if (id === 'gift-man') {
      if (k === 'high arm') { const h = H(k); about(M, V3(h.x, h.y, h.z), Z, (-.16 + Math.sin(t * 13) * .2) * e); }
      if (HEAD[id].includes(k)) { const h = H('head'); if (k === 'hat' || k === 'crown') lift(M, hop(bound((t - .5) / 1.1, 0, 1)) * 2.4 + hop(bound((t - 1.9) / 1.1, 0, 1)) * 2.4); M.premultiply(about(one.clone(), V3(h.x, h.y, h.z), Y, gaze)); }
      if (go) M.premultiply(about(one.clone(), V3(0, 0, base.s.home.z), Z, Math.sin(t * 6.5) * .05 * e));
    } else if (id === 'gift-raft') {
      const i = ['swimmer', 'sailor', 'captain', 'lookout'].indexOf(k); if (i >= 0 && go) { for (let n = 0; n < 2; n++) { const u = bound((t - .15 - i * .3 - n * 1.45) / .62, 0, 1); lift(M, hop(u) * 3.6); if (u > 0 && u < 1) about(M, V3(H(k).x, H(k).y, H(k).z), Y, u * PI * 2); } }
      const l = ['leaf 1', 'leaf 2', 'leaf 3'].indexOf(k); if (l >= 0) about(M, V3(H('trunk').x, 0, H('trunk').z), Y, Math.sin(t * 5 + l) * .12 * e);
      if (go) { M.premultiply(about(one.clone(), V3(0, 0, 0), Z, Math.sin(t * 4.4) * .07 * e)); lift(M, Math.abs(Math.sin(t * 4.4)) * .5 * e); }
    } else if (id === 'gift-chip') {
      const hat = /^(brim|crown|straw|straw edge|stowaway)$/.test(k), h = H('chin');
      if (hat) lift(M, hop(bound((t - .4) / 1.1, 0, 1)) * 2.4 + hop(bound((t - 1.9) / 1.1, 0, 1)) * 2.4);
      if (/beard/.test(k) && go) about(M, V3(0, H('beard root').y + S('beard root').y, H('beard root').z), X, (.5 + .5 * Math.sin(t * 6.5 - (k === 'beard' ? .5 : 0))) * -.12 * e);
      if (/^(high arm|smoke|more smoke)$/.test(k)) { const a = H('high arm'), w = S('high arm'); about(M, V3(a.x - w.x / 2 + 1, a.y, a.z), Z, Math.sin(t * 5) * .1 * e); if (k !== 'high arm' && go) about(M, V3(H('smoke').x, H('smoke').y, H('smoke').z), Z, Math.sin(t * 5 - .9) * .12 * e); }
      if (k === 'arm' || k === 'fingers') about(M, V3(H('arm').x, H('arm').y + S('arm').y, H('arm').z), X, Math.sin(t * 5) * .2 * e);
      if (HEAD[id].includes(k)) M.premultiply(about(one.clone(), V3(h.x, h.y, 0), Y, gaze * .3));
      if (go && !/^(feet|stones|front leg|back leg|bark)$/.test(k) && p !== base) M.premultiply(about(one.clone(), V3(0, 7, 0), Z, Math.sin(t * 2.5) * .035 * e));
    } else if (id === 'gift-hound') {
      const h = H('neck'), q = H('tail'), w = S('tail');
      if (/^(tail|tail leaves|friend)$/.test(k)) about(M, V3(q.x - w.x / 2 + 1, q.y, q.z), X, Math.sin(t * 15) * .22 * e);
      if (k === 'friend' && go) lift(M, hop((t * 1.8) % 1) * 1.6 * e);
      if (HEAD[id].includes(k)) { if (k === 'ears' && go) lift(M, hop((t * 2.6) % 1) * .35 * e); M.premultiply(about(one.clone(), V3(h.x, h.y, h.z), Y, gaze * .7)); if (go) M.premultiply(about(one.clone(), V3(h.x, h.y, h.z), Z, Math.sin(t * 5) * .1 * e)); }
      if (go) lift(M, hop((t * 1.3) % 1) * 1.1 * e);
    } else if (id === 'gift-ship') {
      const m = /^(main|front|back) (sail|sail 2)$|^top sail$/.exec(k);
      if (m && go) { const w = k === 'top sail' ? 'main sail' : `${m[1]} sail`, h = H(w), up = m[1] === 'main' ? h.y + S(w).y : h.y; about(M, V3(h.x, up, h.z), X, Math.sin(t * 4 + h.x * .2) * .1 * e); }
      if (/^(crew|captain)$/.test(k) && go) lift(M, hop((t * 1.7 + (k === 'crew' ? 0 : .5)) % 1) * 2.2 * e);
      if (go) { M.premultiply(about(one.clone(), V3(0, 0, 0), Z, Math.sin(t * 3.5) * .08 * e)); lift(M, (1 + Math.sin(t * 3.5 + 1)) * .7 * e); }
    } else { const i = [base, ...all].indexOf(p); if (go) { const u = (t * 1.5 - i / 3 + 3) % 1; lift(M, hop(u) * 2.2 * e * (t * 1.5 > i / 3 ? 1 : 0)); about(M, p.s.home, Y, Math.sin(t * 6 + i) * .1 * e); } }
    put(p, M);
  }
}
export const gazeAt = (id, sx, sy, x, y, W) => HEAD[id] || /^giant/.test(id) ? bound((x - sx) / W * 1.5, -.5, .5) : 0;
