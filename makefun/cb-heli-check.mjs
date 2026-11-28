// Helicopter check: wanted 4 must spawn the heli; clearing wanted grounds it.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { chromium } from 'playwright';

const GAME = '/home/hatch/workspace/makefun/gta6-01/game';
const MIME = { '.html': 'text/html', '.js': 'text/javascript' };
const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = join(GAME, path === '/' ? 'index.html' : path);
  try {
    const data = await readFile(file);
    res.writeHead(200, { 'content-type': MIME[extname(file)] ?? 'application/octet-stream' });
    res.end(data);
  } catch { res.writeHead(404); res.end(); }
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errs = [];
page.on('pageerror', (e) => errs.push(String(e)));
await page.goto(`${base}/index.html?seed=7`, { waitUntil: 'networkidle' });
await page.waitForTimeout(500);
await page.click('#btn-start');
await page.waitForTimeout(500);
const st = () => page.evaluate(() => {
  const s = window.__game.state;
  return { wanted: s.wanted, heli: s.heli, cops: s.cops, cruisers: s.cruisers };
});
console.log('start:', JSON.stringify(await st()));
await page.evaluate(() => window.__game.addWanted(4));
await page.waitForTimeout(2500);
console.log('wanted 4:', JSON.stringify(await st()), '(expect heli true)');
await page.screenshot({ path: '/tmp/heli.jpg', type: 'jpeg', quality: 75 });
await page.evaluate(() => window.__game.setWanted(0));
await page.waitForTimeout(2500);
console.log('wanted 0:', JSON.stringify(await st()), '(expect heli false)');
console.log('pageerrors:', errs.length);
await browser.close();
server.close();
