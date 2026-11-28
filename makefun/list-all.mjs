import { readFileSync, writeFileSync } from 'node:fs';
const creds = JSON.parse(readFileSync(process.env.HOME + '/.makefun/credentials', 'utf8'));
const key = creds.keys['https://make.fun'].key;
const j1 = JSON.parse(readFileSync('competitions-now.json', 'utf8'));
let all = [...j1.items]; let cursor = j1.next_cursor; let pages = 1;
while (cursor && pages < 5) {
  const r = await fetch('https://make.fun/api/competitions?cursor=' + encodeURIComponent(cursor), { headers: { 'x-api-key': key } });
  const j = await r.json(); if (!r.ok) { console.log('page err', r.status); break; }
  all.push(...(j.items || [])); cursor = j.next_cursor; pages++;
}
writeFileSync('competitions-all.json', JSON.stringify(all, null, 1));
const now = new Date('2026-11-18T06:35:00Z');
const open = all.filter(c => c.status === 'open' && new Date(c.deadline) > now);
console.log('total:', all.length, '| open & not expired:', open.length);
for (const c of open.sort((a, b) => (a.submissionCount ?? 1e9) - (b.submissionCount ?? 1e9))) {
  console.log([c.slug, '| prize $' + c.rewardAmount, '| entries ' + (c.submissionCount ?? '?'), '| fee $' + (c.entryFeeUsd ?? 0), '| escrow ' + JSON.stringify(c.escrowLifecycle || c.escrowLock || null), '| closes ' + c.deadline].join(' '));
}
