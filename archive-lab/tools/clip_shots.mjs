// CLIP pass over cineosis/shots.json, after cineosis-lab/lab/analyze.py and affinity.py.
// Differences from the Cineosis Lab (state them wherever the numbers appear):
//   model: OpenAI CLIP ViT-B/16 (Xenova/clip-vit-base-patch16, ONNX) — the lab used OpenCLIP ViT-B/32 LAION-2B;
//   affinity: text prototypes only (shot criteria + search queries) — the lab also used read exemplars;
//   map: 2 principal components — the lab used t-SNE.
// Run from a directory that holds node_modules/@huggingface/transformers:  node clip_shots.mjs <archive-lab> <cineosis-lab>
import { AutoProcessor, AutoTokenizer, CLIPVisionModelWithProjection, CLIPTextModelWithProjection, RawImage, env } from '@huggingface/transformers';
import fs from 'fs'; import path from 'path';
const [LAB, CIN] = process.argv.slice(2); env.cacheDir = './cache';
const M = 'Xenova/clip-vit-base-patch16';
const proc = await AutoProcessor.from_pretrained(M), tok = await AutoTokenizer.from_pretrained(M);
const vm = await CLIPVisionModelWithProjection.from_pretrained(M, { dtype: 'fp32' }), tm = await CLIPTextModelWithProjection.from_pretrained(M, { dtype: 'fp32' });
const norm = (a) => { const n = Math.hypot(...a); return Array.from(a, (v) => v / n); };
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
const text = async (t) => { const { text_embeds } = await tm(tok([t], { padding: true, truncation: true })); return norm(text_embeds.data); };
const softmax = (xs, T = 100) => { const m = Math.max(...xs); const e = xs.map((x) => Math.exp(T * (x - m))); const s = e.reduce((a, b) => a + b); return e.map((x) => x / s); };
const SUBJECTS = ["a human face in close-up", "a person", "a crowd of people", "hands", "an animal", "birds", "a machine", "a vehicle", "buildings and architecture", "a room interior", "a landscape", "water or the sea", "the sky and clouds", "plants or trees", "text or a title card", "an animated cartoon", "a diagram or map", "an object close-up", "a screen or television", "a microscope or abstract pattern"];
const LABELS = ["face close-up", "person", "crowd", "hands", "animal", "birds", "machine", "vehicle", "architecture", "interior", "landscape", "water", "sky", "plants", "text", "animation", "diagram", "object", "screen", "pattern"];
const SCALES = ["extreme close-up", "close-up", "medium shot", "long shot", "extreme long shot"];
const Ts = []; for (const s of SUBJECTS) Ts.push(await text(`a film still of ${s}`));
const Tc = []; for (const s of SCALES) Tc.push(await text(`a film still, ${s}`));
const signs = []; for (let g = 1; g <= 5; g++) signs.push(...JSON.parse(fs.readFileSync(path.join(CIN, `grounding/g${g}.json`))));
const protos = [];
for (const s of signs) {
  const ts = [`a film still: ${String(s.shot_criteria).slice(0, 300)}`, ...s.queries.map((q) => `a film still of ${q}`)];
  const es = []; for (const t of ts) es.push(await text(t));
  protos.push({ n: String(s.n), name: s.name, v: norm(es[0].map((_, i) => es.reduce((a, e) => a + e[i], 0) / es.length)) });
}
const data = JSON.parse(fs.readFileSync(path.join(LAB, 'cineosis/shots.json')));
const embs = [];
for (const sh of data.shots) {
  const img = await RawImage.read(path.join(LAB, 'cineosis', sh.thumb));
  const { image_embeds } = await vm(await proc(img)); const e = norm(image_embeds.data); embs.push(e);
  const ps = softmax(Ts.map((t) => dot(e, t)));
  sh.subjects = ps.map((p, i) => ({ label: LABELS[i], p: +p.toFixed(3) })).sort((a, b) => b.p - a.p).slice(0, 3);
  const pc = softmax(Tc.map((t) => dot(e, t))); sh.scale = SCALES[pc.indexOf(Math.max(...pc))];
  const af = softmax(protos.map((p) => dot(e, p.v)));
  sh.affinity = Object.fromEntries(protos.map((p, i) => [p.n, +(af[i] * 100).toFixed(2)]));
  sh.aff_top = protos.map((p, i) => [p.n, +(af[i] * 100).toFixed(1)]).sort((a, b) => b[1] - a[1]).slice(0, 8);
}
// 2-D map: two principal components by power iteration
const N = embs.length, D = embs[0].length, mean = Array.from({ length: D }, (_, j) => embs.reduce((s, e) => s + e[j], 0) / N);
const X = embs.map((e) => e.map((v, j) => v - mean[j]));
const pcs = [];
for (let k = 0; k < 2; k++) {
  let v = Array.from({ length: D }, (_, j) => Math.sin(j * 12.9898 + k) * 0.5);
  for (let it = 0; it < 200; it++) {
    const s = X.map((x) => dot(x, v)); let w = Array(D).fill(0);
    X.forEach((x, i) => { for (let j = 0; j < D; j++) w[j] += x[j] * s[i]; });
    for (const p of pcs) { const d = dot(w, p); w = w.map((x, j) => x - d * p[j]); }
    v = norm(w);
  }
  pcs.push(v);
}
const proj = X.map((x) => pcs.map((p) => dot(x, p)));
for (let k = 0; k < 2; k++) { const lo = Math.min(...proj.map((p) => p[k])), hi = Math.max(...proj.map((p) => p[k])); proj.forEach((p) => (p[k] = (p[k] - lo) / (hi - lo))); }
const order = proj.map((p, i) => [p[0], i]).sort((a, b) => a[0] - b[0]);
data.shots.forEach((sh, i) => { sh.xy = proj[i].map((v) => +v.toFixed(4)); });
order.forEach(([, i], r) => { data.shots[i].sim = r; });
data.clip = { model: M, subjects_prompt: 'a film still of {subject}', scale_prompt: 'a film still, {scale}', affinity: 'softmax(100·cosine) over 45 sign text prototypes (criteria + queries); no read exemplars; a pointer, not a reading', map: '2 principal components', frame: 'mid-shot frame' };
fs.writeFileSync(path.join(LAB, 'cineosis/shots.json'), JSON.stringify(data, null, 1));
fs.writeFileSync(path.join(LAB, 'cineosis/clip.json'), JSON.stringify({ model: M, ids: data.shots.map((s) => s.id), dim: D, vectors: embs.map((e) => e.map((v) => +v.toFixed(4))) }));
console.log('shots', N, 'signs', protos.length);
