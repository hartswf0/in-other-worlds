// handworker.js: owns the hand model, one picture at a time, so the game never waits for it.
let hands = null;
onmessage = async ({data: m}) => {
  if (m.load) {
    try { const v = await import(m.base + 'vision_bundle.mjs'), files = await v.FilesetResolver.forVisionTasks(m.base + 'wasm');
      hands = await v.HandLandmarker.createFromOptions(files, {baseOptions: {modelAssetPath: m.base + 'hand_landmarker.bin', delegate: 'CPU'}, runningMode: 'VIDEO', numHands: 2, minHandDetectionConfidence: .5, minHandPresenceConfidence: .5, minTrackingConfidence: .5});
      postMessage({ready: true}); } catch (e) { postMessage({error: String(e?.message || e)}); }
    return;
  }
  const out = {seq: m.seq, time: m.time, hands: []};
  try { const r = hands.detectForVideo(m.frame, m.time); out.hands = (r.landmarks || []).map((p, i) => ({p, w: r.worldLandmarks?.[i] || null, side: (r.handednesses || r.handedness || [])[i]?.[0]?.categoryName || ''})); } catch (e) { out.fault = String(e?.message || e); }
  m.frame.close?.(); postMessage(out);
};
