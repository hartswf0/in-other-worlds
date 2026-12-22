// trackworker.js: owns the hand and face models, one picture at a time, so the room never waits for them. From Head Butter.
let v, files, chain = Promise.resolve(); const models = {};
async function prepare(k, base) {
  v ??= await import(base + 'vision_bundle.mjs'); files ??= await v.FilesetResolver.forVisionTasks(base + 'wasm'); const head = k === 'head';
  models[k] = await (head ? v.FaceDetector : v.HandLandmarker).createFromOptions(files, {baseOptions: {modelAssetPath: base + (head ? 'face_detector.bin' : 'hand_landmarker.bin'), delegate: 'CPU'}, runningMode: 'VIDEO', ...(head ? {minDetectionConfidence: .55} : {numHands: 2})});
}
onmessage = ({data: m}) => {
  if (m.load) { chain = chain.then(() => prepare(m.load, m.base)).then(() => postMessage({k: m.load, ready: true})).catch(e => postMessage({k: m.load, error: String(e?.message || e)})); return; }
  const frame = new ImageData(new Uint8ClampedArray(m.pixels), m.width, m.height), out = {time: m.time, seq: m.seq, head: null, hands: [], sides: []};
  try { const x = models.hands.detectForVideo(frame, m.time); out.hands = x.landmarks || []; out.sides = (x.handednesses || x.handedness || []).map(r => r[0]?.score > .74 ? r[0].categoryName : null); } catch (e) { out.error = String(e); }
  if (m.head && models.head) try { const p = models.head.detectForVideo(frame, m.time).detections?.[0]?.keypoints; if (p?.length >= 2) out.head = {l: p[0], r: p[1]}; } catch {}
  postMessage(out);
};
