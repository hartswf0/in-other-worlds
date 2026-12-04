// usage: node render.js stills <out dir> t1 t2 ...   |   node render.js film <out.mp4 without sound>
// Needs a static server on :8765 at the repository root.  Frames go straight into ffmpeg.
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs');
const film = require('./film.js');
(async () => {
  const [mode, out, ...ts] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8765/film/two-worlds/build/frame.html'); await p.evaluate(() => window.READY);
  const grab = async (t, q) => Buffer.from((await p.evaluate(([t, q]) => FRAME(t, q), [t, q])).split(',')[1], 'base64');
  if (mode === 'stills') { for (const t of ts) fs.writeFileSync(`${out}/t${(+t).toFixed(2).padStart(6, '0')}.jpg`, await grab(+t, 0.9)); }
  else {
    const n = Math.round(film.DUR * film.FPS);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '' + film.FPS, '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < n; i++) { const buf = await grab(i / film.FPS, 0.95); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); if (i % 240 === 0) console.log('frame', i, '/', n); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  console.log(errs.join('|') || 'no page errors'); await b.close();
})();
