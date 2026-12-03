import { AutoProcessor, AutoTokenizer, CLIPVisionModelWithProjection, CLIPTextModelWithProjection, RawImage, env } from '@huggingface/transformers';
import fs from 'fs';
env.cacheDir = './cache';
const M = 'Xenova/clip-vit-base-patch16', R = new URL('../../', import.meta.url).pathname;
const proc = await AutoProcessor.from_pretrained(M), tok = await AutoTokenizer.from_pretrained(M);
const vm = await CLIPVisionModelWithProjection.from_pretrained(M, { dtype: 'fp32' }), tm = await CLIPTextModelWithProjection.from_pretrained(M, { dtype: 'fp32' });
const norm = a => { const n = Math.hypot(...a); return Array.from(a, v => +(v / n).toFixed(5)); };
const cat = JSON.parse(fs.readFileSync(R + 'field-atlas/catalogue.json')); const recs = cat.records || cat.images || cat;
const out = { model: M, images: {}, texts: {} };
for (const r of recs) { const img = await RawImage.read(R + 'field-atlas/' + r.image); const { image_embeds } = await vm(await proc(img)); out.images[r.id] = norm(image_embeds.data); }
const P = JSON.parse(fs.readFileSync('prompts.json'));
for (const [k, t] of Object.entries(P)) { const { text_embeds } = await tm(tok([t], { padding: true, truncation: true })); out.texts[k] = norm(text_embeds.data); }
fs.writeFileSync('clip.json', JSON.stringify(out)); console.log(Object.keys(out.images).length, Object.keys(out.texts).length);
