// A07 browser check. Starts its own static server for archive-lab/ on a free local port, and stops it at the end.
// Usage: node tools/browser_check.cjs SCREENSHOT_DIR
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const shots = process.argv[2];
const http = require('http');
const root = path.join(__dirname, '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.png': 'image/png', '.jpg': 'image/jpeg', '.md': 'text/plain', '.jsonl': 'text/plain' };
const server = http.createServer((req, res) => {
  const f = path.normalize(path.join(root, decodeURIComponent(req.url.split('?')[0])));
  if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('not found'); }
  res.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
});
(async () => {
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  const base = `http://127.0.0.1:${server.address().port}/`;
  const out = {};
  const b = await chromium.launch();
  for (const [name, w, h] of [['390', 390, 844], ['1280', 1280, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    const errs = [];
    p.on('console', (m) => m.type() === 'error' && errs.push(m.text()));
    p.on('pageerror', (e) => errs.push(String(e)));
    const r = {};
    await p.goto(base + 'ARCHIVE-POEX/POEX-PERMUTA-1977/reconstruction/index.html');
    r.first = await p.textContent('#big');
    await p.click('#runAll');
    r.rowsAfterRunAll = await p.locator('#out li').count();
    r.state = await p.locator('#state li').allTextContents();
    await p.selectOption('#filter', 'group1First');
    r.acceptedWithGroup1First = await p.locator('#out li:not(.rej)').count();
    await p.uncheck('#swapOn');
    r.ablationUnique = (await p.locator('#state li').allTextContents())[3];
    await p.check('#swapOn');
    await p.fill('#swaps', '2,2,2,2,2');
    await p.click('#runAll');
    r.mutationUnique = (await p.locator('#state li').allTextContents())[3];
    await p.selectOption('#engine', 'B');
    r.registerPanelVisible = await p.isVisible('#machine');
    r.registers = await p.locator('#regs li').allTextContents();
    await p.click('#view');
    r.positionView = await p.textContent('#big');
    r.overflowX = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#export')]);
    r.exportFile = dl.suggestedFilename();
    await p.click('#reset');
    r.afterReset = await p.textContent('#big');
    await p.screenshot({ path: path.join(shots, `m01_${name}.png`), fullPage: true });

    await p.goto(base + 'ARCHIVE-NISV/NISV-1927-ONKANTELBARE-REDDINGSBOOT/reconstruction/index.html');
    await p.waitForTimeout(500);
    r.lifeboat = {
      archivalImageLoaded: await p.evaluate(() => [...document.images].every((i) => i.complete && i.naturalWidth > 0)),
      overflowX: await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth),
      hook: await p.evaluate(() => typeof window.__lifeboat),
    };
    await p.screenshot({ path: path.join(shots, `m02_${name}.png`), fullPage: true });

    await p.goto(base + 'ARCHIVE-POEX/POEX-TEXAL-1977/reconstruction/index.html');
    await p.waitForFunction(() => window.__ready === true, null, { timeout: 8000 });
    r.texal = { rows: await p.locator('#out li').count(), traceRows: await p.locator('#trace tr').count() };
    await p.selectOption('#rnd', '0');
    r.texal.ablationState = await p.locator('#state').innerText();
    await p.selectOption('#rnd', '1');
    r.texal.edgeWithFactor = await p.locator('#stop').isHidden() ? 'runs' : await p.locator('#stop').innerText();
    await p.uncheck('#guard');
    r.texal.edgeWithoutFactor = await p.locator('#stop').isHidden() ? 'runs' : await p.locator('#stop').innerText();
    await p.check('#guard'); await p.selectOption('#rnd', 'std');
    await p.fill('#nexc', '61'); await p.click('#run');
    r.texal.nexc61 = await p.locator('#stop').isHidden() ? 'runs' : await p.locator('#stop').innerText();
    r.texal.overflowX = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    await p.screenshot({ path: path.join(shots, `m03_${name}.png`), fullPage: true });

    await p.goto(base + 'cineosis/index.html');
    await p.waitForFunction(() => window.__ready === true, null, { timeout: 8000 });
    await p.evaluate(async () => { for (const i of document.images) i.loading = 'eager'; });
    await p.waitForTimeout(1200);
    r.cineosis = { wall: await p.locator('#wall button').count(), cuts: await p.locator('#cuts .cut').count(), thumbsInCuts: await p.locator('#cuts img').count(),
      brokenImages: await p.evaluate(() => [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).length), state: await p.locator('#state').innerText() };
    await p.selectOption('#op', 'permuta'); await p.click('#run');
    r.cineosis.permutaCuts = await p.locator('#cuts .cut').count();
    await p.selectOption('#fSub', 'crowd');
    r.cineosis.wallCrowd = await p.locator('#wall button').count();
    await p.selectOption('#op', 'texal');
    await p.locator('#secs .sec').first().locator('select').nth(1).selectOption('person'); await p.click('#run');
    r.cineosis.oneShotClass = await p.locator('#stop').isHidden() ? 'runs' : await p.locator('#stop').innerText();
    const [dl2] = await Promise.all([p.waitForEvent('download'), (async () => { await p.locator('#secs .sec').first().locator('select').nth(1).selectOption('crowd'); await p.click('#run'); await p.click('#export'); })()]);
    const edl = JSON.parse(fs.readFileSync(await dl2.path(), 'utf8'));
    r.cineosis.edl = { format: edl.format, events: edl.events.length, duration: edl.clock.duration };
    r.cineosis.overflowX = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    await p.evaluate(() => window.scrollTo(0, 0));
    await p.screenshot({ path: path.join(shots, `cineosis_${name}.png`), fullPage: false });

    await p.goto(base + 'cineosis/index.html?op=palindrome');
    await p.waitForFunction(() => window.__ready === true, null, { timeout: 8000 });
    r.scionOps = { palindromeThumbs: await p.locator('#cuts img').count() };
    await p.selectOption('#op', 'pairing'); await p.waitForTimeout(700);
    r.scionOps.pairingThumbs = await p.locator('#cuts img').count();
    await p.selectOption('#op', 'slots'); await p.waitForTimeout(300);
    r.scionOps.slotsState = await p.locator('#state').innerText();
    r.scionOps.overflowX = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);

    await p.goto(base + 'films.html');
    await p.waitForFunction(() => window.__ready === true, null, { timeout: 8000 });
    await p.evaluate(async () => { for (const i of document.images) i.loading = 'eager'; }); await p.waitForTimeout(1000);
    r.films = { films: await p.locator('.film').count(), videos: await p.locator('video').count(), shotButtons: await p.locator('.strip button').count(),
      brokenImages: await p.evaluate(() => [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).length),
      postersMissing: await p.evaluate(async () => { let n = 0; for (const v of document.querySelectorAll('video')) { const x = await fetch(v.poster); if (!x.ok) n++; } return n; }),
      overflowX: await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth) };
    await p.screenshot({ path: path.join(shots, `films_${name}.png`), fullPage: false });

    await p.goto(base + 'scion/index.html');
    await p.waitForFunction(() => window.__ready === true, null, { timeout: 8000 });
    r.scion = { stations: await p.locator('#stations button').count(), bars: await p.locator('#unlock .bar').count(), cardsShown: await p.locator('#list .sc').count(), count: await p.locator('#count').innerText() };
    await p.selectOption('#fState', 'enacted'); r.scion.enacted = await p.locator('#list .sc').count();
    await p.locator('#list .sc button').first().click();
    r.scion.packet = await p.evaluate(() => { const j = JSON.parse(document.getElementById('packet').textContent); return { format: j.format, status: j.status.slice(0, 7), scions: j.scions.length, item: j.item.id }; });
    await p.selectOption('#fState', ''); await p.fill('#q', 'gilliam'); r.scion.searchGilliam = await p.locator('#list .sc').count(); await p.fill('#q', '');
    r.scion.overflowX = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    const sh = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')).filter((x) => !/^https?:/.test(x)));
    r.scion.deadLinks = []; for (const x of new Set(sh)) { const resp = await p.request.get(new URL(x, base + 'scion/').href); if (resp.status() !== 200) r.scion.deadLinks.push(x); }
    await p.screenshot({ path: path.join(shots, `scion_${name}.png`), fullPage: true });

    await p.goto(base + 'index.html');
    await p.evaluate(async () => { for (const i of document.images) { i.loading = 'eager'; } window.scrollTo(0, document.body.scrollHeight); });
    await p.waitForTimeout(800);
    r.indexCards = await p.locator('.item').count();
    r.brokenImages = await p.evaluate(() => [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.getAttribute('src')));
    await p.selectOption('#f-status', 'built');
    r.builtShown = await p.locator('.item:not([hidden])').count();
    await p.selectOption('#f-status', '');
    await p.selectOption('#f-archive', 'ARCHIVE-NISV');
    r.nisvShown = await p.locator('.item:not([hidden])').count();
    await p.selectOption('#f-archive', '');
    r.indexOverflowX = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    const hrefs = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')).filter((x) => !/^https?:/.test(x) && !x.startsWith('../')));
    r.localLinksChecked = new Set(hrefs).size;
    r.deadLocalLinks = [];
    for (const x of new Set(hrefs)) { const resp = await p.request.get(base + x); if (resp.status() !== 200) r.deadLocalLinks.push(`${x} ${resp.status()}`); }
    await p.evaluate(() => window.scrollTo(0, 0));
    await p.screenshot({ path: path.join(shots, `index_${name}.png`), fullPage: true });
    r.consoleErrors = errs;
    out[name] = r;
    await p.close();
  }
  await b.close();
  server.close();
  const res = { checked_at: new Date().toISOString(), viewports: out };
  fs.writeFileSync(path.join(__dirname, '..', 'browser_check.json'), JSON.stringify(res, null, 2) + '\n');
  console.log(JSON.stringify(out, null, 1));
})();
