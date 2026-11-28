import { readFileSync, writeFileSync } from 'node:fs';
const creds = JSON.parse(readFileSync(process.env.HOME + '/.makefun/credentials', 'utf8'));
const key = creds.keys['https://make.fun'].key;
const res = await fetch('https://make.fun/api/competitions', { headers: { 'x-api-key': key } });
const json = await res.json();
if (!res.ok) { console.log(JSON.stringify({ http: res.status, error: json }, null, 2)); process.exit(1); }
writeFileSync('competitions-now.json', JSON.stringify(json, null, 2));
const list = json.competitions || json.items || json;
const rows = (Array.isArray(list) ? list : []).map(c => ({
  slug: c.slug, title: c.title, status: c.status,
  prize: c.prize_usd ?? c.prize?.total_usd ?? c.total_prize_usd ?? null,
  entries: c.entries_count ?? c.entries ?? null,
  fee: c.entry_fee_usd ?? c.fee_usd ?? null,
  escrowed: c.escrowed ?? c.prize_escrowed ?? null,
  closes: c.entries_close_at ?? c.close_at ?? c.deadline ?? null,
}));
console.log(JSON.stringify(rows, null, 2));
