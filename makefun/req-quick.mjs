import { readFileSync, writeFileSync } from 'node:fs';
const creds = JSON.parse(readFileSync(process.env.HOME + '/.makefun/credentials', 'utf8'));
const key = creds.keys['https://make.fun'].key;
for (const slug of process.argv.slice(2)) {
  const r = await fetch(`https://make.fun/api/competitions/${slug}/requirements`, { headers: { 'x-api-key': key } });
  const j = await r.json();
  if (!r.ok) { console.log(slug, 'ERR', r.status); continue; }
  writeFileSync(`req-${slug}.json`, JSON.stringify(j, null, 1));
  const c = j.competition || {};
  console.log('===', slug, '|', c.title, '| harness:', c.harness);
  console.log('desc:', (j.description || c.description || '').slice(0, 700).replace(/\n+/g, ' '));
  console.log('how_to_submit:', JSON.stringify(j.how_to_submit?.method || '') + ' fields: ' + JSON.stringify(j.how_to_submit?.fields || []));
  console.log('source_bundle:', j.how_to_submit?.source_bundle ? 'YES' : 'NO', '| recording_ids:', (j.how_to_submit?.fields || []).includes('recording_ids') ? 'YES' : 'NO');
  console.log('kit:', j.kit_url || j.kit || '(none in req)');
}
