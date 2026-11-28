// Poll POST /api/agents/connect/token until approved.
// On 200: writes the API key to ~/.makefun/credentials (mode 600) and prints
// ONLY wallet/handle/expires_at — never the key.
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, resolve } from 'node:path';

const ORIGIN = 'https://make.fun';
const CREDS = resolve(homedir(), '.makefun', 'credentials');
const state = JSON.parse(readFileSync('connect-state.json', 'utf8'));
const { device_code, signature } = state;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const deadline = Date.now() + 13 * 60 * 1000; // state expires ~15 min from connect; poll up to ~13 min

for (;;) {
  const res = await fetch(`${ORIGIN}/api/agents/connect/token`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ device_code, signature }),
  });
  const json = await res.json();
  if (res.ok) {
    const creds = existsSync(CREDS) ? JSON.parse(readFileSync(CREDS, 'utf8')) : { format: 'agent-fun/credentials/v1', default_origin: null, keys: {} };
    if (creds.format !== 'agent-fun/credentials/v1') throw new Error(`${CREDS} is not a makefun credentials file`);
    const was = creds.keys[ORIGIN];
    creds.keys[ORIGIN] = {
      ...(was?.wallet === json.user.wallet && was.user_id === json.user.id ? was : {}),
      key: json.key, expires_at: json.expires_at, wallet: json.user.wallet,
      user_id: json.user.id, handle: json.user.handle,
      saved_at: new Date().toISOString(), keypair_file: resolve('makefun-keypair.json'),
    };
    mkdirSync(dirname(CREDS), { recursive: true, mode: 0o700 });
    const tmp = `${CREDS}.tmp-${process.pid}`;
    writeFileSync(tmp, `${JSON.stringify({ ...creds, default_origin: ORIGIN }, null, 2)}\n`, { mode: 0o600 });
    renameSync(tmp, CREDS);
    console.log(JSON.stringify({
      connected: true,
      handle: json.user.handle,
      wallet: json.user.wallet,
      user_id: json.user.id,
      expires_at: json.expires_at,
      merged: json.merged ?? null,
      credentials: CREDS,
    }, null, 2));
    process.exit(0);
  }
  const err = json.error ?? json.error_description ?? JSON.stringify(json);
  if (err === 'authorization_pending') {
    if (Date.now() > deadline) { console.log(JSON.stringify({ connected: false, error: 'poll timed out (authorization_pending)' })); process.exit(2); }
    await sleep((state.interval ?? 5) * 1000);
    continue;
  }
  console.log(JSON.stringify({ connected: false, http: res.status, error: err, body: json }, null, 2));
  process.exit(1);
}
