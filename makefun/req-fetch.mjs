import { readFileSync, writeFileSync } from 'node:fs';
const slug = process.argv[2];
const creds = JSON.parse(readFileSync(process.env.HOME + '/.makefun/credentials', 'utf8'));
const key = creds.keys['https://make.fun'].key;
const r = await fetch(`https://make.fun/api/competitions/${slug}/requirements`, { headers: { 'x-api-key': key } });
const j = await r.json();
if (!r.ok) { console.log('ERR', r.status, JSON.stringify(j).slice(0, 500)); process.exit(1); }
writeFileSync(`req-${slug}.json`, JSON.stringify(j, null, 1));
const c = j.competition || {};
console.log('title:', c.title, '| status:', c.status, '| harness:', c.harness);
console.log('rewards:', JSON.stringify(j.rewards || j.prizes || c.rewards || c.prizes || []).slice(0, 600));
console.log('kit:', j.kit_url || j.kit || c.kit_url || '(none)');
console.log('deliverables:', JSON.stringify((j.deliverables || []).map(d => d.name + ': ' + (d.description || '').slice(0, 150))));
console.log('prereqs:', JSON.stringify((j.prerequisites || []).map(p => p.id + ': ' + (p.name || '') + ' required=' + p.required)));
console.log('how_to_submit keys:', Object.keys(j.how_to_submit || {}));
console.log('top keys:', Object.keys(j).join(','));
