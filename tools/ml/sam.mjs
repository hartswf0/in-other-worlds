import { AutoProcessor, Sam2Model, RawImage, env } from '@huggingface/transformers';
import fs from 'fs';
env.cacheDir = './cache';
const M = 'onnx-community/sam2.1-hiera-small-ONNX', R = new URL('../../field-atlas/media/', import.meta.url).pathname;
const DENSE = new Set(['V033', 'V034', 'V038', 'V039', 'V040', 'V023', 'V012', 'V026', 'V042', 'V059', 'V001', 'V057']);
const [part, of] = process.argv.slice(2).map(Number);
const model = await Sam2Model.from_pretrained(M, { dtype: 'fp32' }), proc = await AutoProcessor.from_pretrained(M);
const pop = x => { x -= (x >>> 1) & 0x55555555; x = (x & 0x33333333) + ((x >>> 2) & 0x33333333); return (((x + (x >>> 4)) & 0x0f0f0f0f) * 0x01010101) >>> 24; };
const ids = Array.from({ length: 100 }, (_, i) => 'V' + String(i + 1).padStart(3, '0')).filter((_, i) => i % of === part);
ids.sort((a, b) => DENSE.has(b) - DENSE.has(a));
for (const id of ids) {
  if (fs.existsSync(`seg/${id}.json`)) continue;
  const t0 = Date.now(), img = await RawImage.read(R + id + '.webp'), W = img.width, H = img.height, G = DENSE.has(id) ? 32 : 20;
  const first = await proc(img, { input_points: [[[[W / 2, H / 2]]]], input_labels: [[[1]]] }); const emb = await model.get_image_embeddings(first);
  const sx = first.input_points.data[0] / (W / 2), sy = first.input_points.data[1] / (H / 2);
  const cand = [];
  for (let gy = 0; gy < G; gy++) for (let gx = 0; gx < G; gx++) {
    const px = (gx + .5) * W / G, py = (gy + .5) * H / G; const ip = first.input_points.clone(); ip.data[0] = px * sx; ip.data[1] = py * sy;
    const o = await model({ ...emb, input_points: ip, input_labels: first.input_labels }); const d = o.pred_masks.data, sc = o.iou_scores.data;
    for (let k = 0; k < 3; k++) { if (sc[k] < .7) continue; const off = k * 65536; let area = 0, x0 = 256, y0 = 256, x1 = -1, y1 = -1, stab = 0; const bits = new Uint32Array(2048), q = new Uint8Array(65536);
      for (let i = 0; i < 65536; i++) { const v = d[off + i]; q[i] = v > 6 ? 255 : v < -6 ? 0 : Math.round(255 / (1 + Math.exp(-v))); if (v > 1) stab++; if (v > 0) { area++; bits[i >>> 5] |= 1 << (i & 31); const x = i & 255, y = i >>> 8; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; } }
      if (area < 10 || area > 62000) continue; let lo = 0; for (let i = 0; i < 65536; i++) if (d[off + i] > -1) lo++; const st = stab / lo; if (st < .8) continue;
      cand.push({ s: sc[k] * st, iou: +sc[k].toFixed(3), st: +st.toFixed(3), area, box: [x0, y0, x1, y1], pt: [Math.round(px), Math.round(py)], k, bits, q }); }
  }
  cand.sort((a, b) => b.s - a.s); const keep = [];
  for (const c of cand) { let dup = false; for (const m of keep) { if (c.box[0] > m.box[2] || c.box[2] < m.box[0] || c.box[1] > m.box[3] || c.box[3] < m.box[1]) continue; let inter = 0; for (let i = 0; i < 2048; i++) inter += pop(c.bits[i] & m.bits[i]); if (inter / (c.area + m.area - inter) > .8) { dup = true; break; } } if (!dup) keep.push(c); }
  const buf = Buffer.alloc(keep.length * 65536); keep.forEach((m, i) => buf.set(m.q, i * 65536)); fs.writeFileSync(`seg/${id}.bin`, buf);
  fs.writeFileSync(`seg/${id}.json`, JSON.stringify({ id, w: W, h: H, grid: G, model: M, candidates: cand.length, masks: keep.map(m => ({ iou: m.iou, st: m.st, area: m.area, box: m.box, pt: m.pt, k: m.k })) }));
  console.log(id, G, cand.length, keep.length, ((Date.now() - t0) / 1000).toFixed(0) + 's');
}
