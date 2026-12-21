// Make the printed instruction books (books/<id>.pdf) and the box-art pictures (data/thumbs/<id>.webp).
// Usage (needs Playwright; chromium with software WebGL):
//   node make_books.cjs [books|art|all] [id ...]
// Serves this folder on a local port, blocks all internet requests, renders book.html?id=<id> and prints it.
const {chromium} = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const root = __dirname;
const mode = ['books', 'art', 'all'].includes(process.argv[2]) ? process.argv[2] : 'all';
let ids = process.argv.slice(mode === process.argv[2] ? 3 : 2);
if (!ids.length) ids = JSON.parse(fs.readFileSync(path.join(root, 'data/builds.json'))).map(b => b.id);
const types = {'.html': 'text/html', '.json': 'application/json', '.js': 'text/javascript', '.ldr': 'text/plain', '.mpd': 'text/plain'};
const srv = http.createServer((q, s) => {
  let p = path.join(root, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
  if (!p.startsWith(root)) { s.statusCode = 403; return s.end(); }
  if (p.endsWith('/')) p += 'index.html';
  fs.readFile(p, (e, b) => { if (e) { s.statusCode = 404; return s.end(); } s.setHeader('Content-Type', types[path.extname(p)] || 'application/octet-stream'); s.end(b); });
}).listen(0);
(async () => {
  const port = srv.address().port;
  const b = await chromium.launch({args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader']});
  fs.mkdirSync(path.join(root, 'books'), {recursive: true});
  const done = [];
  for (const id of ids) {
    for (const what of mode === 'all' ? ['art', 'books'] : [mode]) {
      const t0 = Date.now();
      const pg = await b.newPage({viewport: {width: 1300, height: 900}});
      await pg.route('https://**', r => r.abort());
      pg.on('pageerror', e => console.log(`  [${id}] page error: ${e.message.slice(0, 160)}`));
      try {
        await pg.goto(`http://localhost:${port}/book.html?id=${encodeURIComponent(id)}${what === 'art' ? '&art' : ''}`);
        await pg.waitForFunction(() => window.bookReady || window.bookError, null, {timeout: 40 * 60 * 1000, polling: 1000});
        const err = await pg.evaluate(() => window.bookError);
        if (err) throw new Error(err.slice(0, 300));
        if (what === 'art') {
          const d = await pg.evaluate(() => window.artData);
          const out = path.join(root, 'data/thumbs', id + '.webp');
          fs.writeFileSync(out, Buffer.from(d.split(',')[1], 'base64'));
          console.log(`${id} art ${(fs.statSync(out).size / 1024).toFixed(0)} kB ${((Date.now() - t0) / 1000).toFixed(0)} s`);
        } else {
          const out = path.join(root, 'books', id + '.pdf');
          await pg.pdf({path: out, format: 'A4', landscape: true, printBackground: true, margin: {top: 0, bottom: 0, left: 0, right: 0}});
          const pages = await pg.evaluate(() => window.bookPages);
          console.log(`${id} book ${pages} pages ${(fs.statSync(out).size / 1048576).toFixed(2)} MB ${((Date.now() - t0) / 1000).toFixed(0)} s`);
          done.push(id);
        }
      } catch (e) { console.log(`${id} ${what} FAILED: ${e.message.slice(0, 300)}`); }
      await pg.close();
    }
  }
  await b.close(); srv.close();
})();
