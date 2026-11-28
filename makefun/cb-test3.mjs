// Crescent Bay — death/respawn check with a long wait (headless rendering
// runs game time slower than real time, so the 2.6 s death timer needs it).
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { chromium } from 'playwright';

const GAME = '/home/hatch/workspace/makefun/gta6-01/game';
const MIME = { '.html': 'text/html', '.js': 'text/javascript' };
const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = join(GAME, path === '/' ? 'index.html' : path);
  if (!file.startsWith(GAME)) { res.writeHead(403); res.end(); return; }
  try {
    const data = await readFile(file);
    res.writeHead(200, { 'content-type': MIME[extname(file)] ?? 'application/octet-stream' });
    res.end(data);
  } catch { res.writeHead(404); res.end('not found'); }
});
await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const base = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
const S = () => page.evaluate(() => {
  const g = window.__game;
  return { screen: g.state.screen, cash: Math.floor(g.state.cash), health: Math.round(g.state.health),
    wanted: g.state.wanted, player: [Math.round(g.player.x), Math.round(g.player.z)] };
});
await page.goto(`${base}/index.html`, { waitUntil: 'load' });
await page.waitForTimeout(800);
await page.click('#btn-new');
await page.waitForTimeout(300);
await page.evaluate(() => { const g = window.__game; g.state.cash = 1000; });
await page.evaluate(() => window.__game.damagePlayer(500, 'test'));
console.log('death:', JSON.stringify(await S()));
for (let i = 0; i < 6; i += 1) {
  await page.waitForTimeout(3000);
  const s = await S();
  console.log(`+${(i + 1) * 3}s:`, JSON.stringify(s));
  if (s.screen === 'play') break;
}
console.log(`console errors: ${errors.length}`);
await browser.close();
server.close();
