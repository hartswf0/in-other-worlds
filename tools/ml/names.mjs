// CLIP text vectors for a naming vocabulary (names.json): three phrasings each, averaged. Writes namestext.bin.
import { AutoTokenizer, CLIPTextModelWithProjection, env } from '@huggingface/transformers';
import fs from 'fs';
env.cacheDir = './cache'; const M = 'Xenova/clip-vit-base-patch16';
const tok = await AutoTokenizer.from_pretrained(M), tm = await CLIPTextModelWithProjection.from_pretrained(M, { dtype: 'fp32' });
const names = JSON.parse(fs.readFileSync('names.json')), T = new Float32Array(names.length * 512);
for (let i = 0; i < names.length; i++) { const ph = ['a ' + names[i], 'a small drawing of a ' + names[i], 'an icon of a ' + names[i]]; const { text_embeds } = await tm(tok(ph, { padding: true, truncation: true })); const acc = new Float32Array(512);
  for (let k = 0; k < 3; k++) { let s = 0; for (let j = 0; j < 512; j++) s += text_embeds.data[k * 512 + j] ** 2; s = Math.sqrt(s); for (let j = 0; j < 512; j++) acc[j] += text_embeds.data[k * 512 + j] / s; }
  const s = Math.hypot(...acc); for (let j = 0; j < 512; j++) T[i * 512 + j] = acc[j] / s; }
fs.writeFileSync('namestext.bin', Buffer.from(T.buffer)); console.log('names', names.length);
