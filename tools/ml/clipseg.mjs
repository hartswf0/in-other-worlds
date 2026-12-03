// CLIP (ViT-B/16) on every segment crop in ./crops, and on a small vocabulary of plain phrases.
import { AutoProcessor, AutoTokenizer, CLIPVisionModelWithProjection, CLIPTextModelWithProjection, RawImage, env } from '@huggingface/transformers';
import fs from 'fs';
env.cacheDir = './cache'; const M = 'Xenova/clip-vit-base-patch16';
const proc = await AutoProcessor.from_pretrained(M), tok = await AutoTokenizer.from_pretrained(M);
const vm = await CLIPVisionModelWithProjection.from_pretrained(M, { dtype: 'fp32' }), tm = await CLIPTextModelWithProjection.from_pretrained(M, { dtype: 'fp32' });
const V = JSON.parse(fs.readFileSync('vocab.json')), labels = Object.keys(V), T = new Float32Array(labels.length * 512);
for (let i = 0; i < labels.length; i++) { const { text_embeds } = await tm(tok(V[labels[i]], { padding: true, truncation: true })); const n = V[labels[i]].length, acc = new Float32Array(512);
  for (let k = 0; k < n; k++) { let s = 0; for (let j = 0; j < 512; j++) s += text_embeds.data[k * 512 + j] ** 2; s = Math.sqrt(s); for (let j = 0; j < 512; j++) acc[j] += text_embeds.data[k * 512 + j] / s; }
  let s = Math.hypot(...acc); for (let j = 0; j < 512; j++) T[i * 512 + j] = acc[j] / s; }
const DIR = process.argv[2] || 'crops', PRE = process.argv[3] || 'seg';
const files = fs.readdirSync(DIR).filter(f => f.endsWith('.jpg')).sort(), X = new Float32Array(files.length * 512), B = 16, t0 = Date.now();
for (let i = 0; i < files.length; i += B) { const imgs = await Promise.all(files.slice(i, i + B).map(f => RawImage.read(DIR + '/' + f))); const { image_embeds } = await vm(await proc(imgs));
  for (let k = 0; k < imgs.length; k++) { let s = 0; for (let j = 0; j < 512; j++) s += image_embeds.data[k * 512 + j] ** 2; s = Math.sqrt(s); for (let j = 0; j < 512; j++) X[(i + k) * 512 + j] = image_embeds.data[k * 512 + j] / s; }
  if (i % 800 === 0) console.log(i, files.length, ((Date.now() - t0) / 1000 | 0) + 's'); }
fs.writeFileSync(PRE + 'clip.bin', Buffer.from(X.buffer)); fs.writeFileSync(PRE + 'text.bin', Buffer.from(T.buffer)); fs.writeFileSync(PRE + 'clip.json', JSON.stringify({ model: M, labels, files })); console.log('done', files.length);
