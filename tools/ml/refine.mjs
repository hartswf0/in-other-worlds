// Second pass: re-run SAM on a crop around each first-pass mask (box + one interior point) so the cut edge is at crop resolution.
import { AutoProcessor, Sam2Model, RawImage, env } from '@huggingface/transformers';
import fs from 'fs';
env.cacheDir = './cache';
const M = 'onnx-community/sam2.1-hiera-small-ONNX', R = new URL('../../field-atlas/media/', import.meta.url).pathname;
const jobs = JSON.parse(fs.readFileSync(process.argv[2])), [part, of] = process.argv.slice(3, 5).map(Number), OUT = process.argv[5] || 'ref';
const model = await Sam2Model.from_pretrained(M, { dtype: 'fp32' }), proc = await AutoProcessor.from_pretrained(M);
const ids = Object.keys(jobs).filter((_, i) => i % of === part);
for (const id of ids) {
  if (fs.existsSync(`${OUT}/${id}.json`)) continue;
  const t0 = Date.now(), img = await RawImage.read(R + id + '.webp'), W = img.width, H = img.height, l1 = fs.readFileSync(`seg/${id}.bin`), J = jobs[id];
  const buf = Buffer.alloc(J.length * 65536), meta = [];
  for (let j = 0; j < J.length; j++) {
    const { n, box, inner, pt } = J[j], cw = box[2] - box[0], ch = box[3] - box[1]; const c = await img.crop([box[0], box[1], box[2] - 1, box[3] - 1]);
    const i = await proc(c, { input_points: [[[pt]]], input_labels: [[[1]]], input_boxes: [[inner]] }); const e = await model.get_image_embeddings(i);
    const o = await model({ ...e, input_points: i.input_points, input_labels: i.input_labels, input_boxes: i.input_boxes }); const d = o.pred_masks.data;
    const ref = new Uint8Array(65536); for (let y = 0; y < 256; y++) for (let x = 0; x < 256; x++) { const ix = Math.min(255, Math.floor((box[0] + (x + .5) * cw / 256) * 256 / W)), iy = Math.min(255, Math.floor((box[1] + (y + .5) * ch / 256) * 256 / H)); ref[y * 256 + x] = l1[n * 65536 + iy * 256 + ix] > 127 ? 1 : 0; }
    let best = -1, bi = 0; for (let k = 0; k < 3; k++) { let a = 0, b = 0, u = 0; for (let p = 0; p < 65536; p++) { const m = d[k * 65536 + p] > 0 ? 1 : 0; a += m & ref[p]; u += m | ref[p]; } const iou = u ? a / u : 0; if (iou > best) { best = iou; bi = k; } }
    for (let p = 0; p < 65536; p++) { const v = d[bi * 65536 + p]; buf[j * 65536 + p] = v > 6 ? 255 : v < -6 ? 0 : Math.round(255 / (1 + Math.exp(-v))); }
    meta.push({ n, box, agree: +best.toFixed(3), score: +o.iou_scores.data[bi].toFixed(3) });
  }
  fs.writeFileSync(`${OUT}/${id}.bin`, buf); fs.writeFileSync(`${OUT}/${id}.json`, JSON.stringify(meta)); console.log(id, J.length, ((Date.now() - t0) / 1000).toFixed(0) + 's');
}
