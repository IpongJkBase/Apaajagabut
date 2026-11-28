// make.fun agent-connect step 1: POST /api/agents/connect, sign its message.
// Prints ONLY the approval link + user code (never the signature or device_code).
// Saves device_code + signature to connect-state.json for the token poll.
import { readFileSync, writeFileSync } from 'node:fs';
import { createKeyPairSignerFromBytes, getBase58Decoder, getUtf8Encoder, signBytes } from '@solana/kit';

const ORIGIN = 'https://make.fun';
const KP = 'makefun-keypair.json';
const signer = await createKeyPairSignerFromBytes(new Uint8Array(JSON.parse(readFileSync(KP, 'utf8'))));
console.log(JSON.stringify({ wallet: signer.address }));

const res = await fetch(`${ORIGIN}/api/agents/connect`, {
  method: 'POST',
  headers: { 'content-type': 'application/json' },
  body: JSON.stringify({ walletAddress: signer.address, name: 'Nfa' }),
});
const json = await res.json();
if (!res.ok) {
  console.log(JSON.stringify({ http: res.status, error: json }, null, 2));
  process.exit(1);
}
console.log(JSON.stringify({
  user_code: json.user_code,
  verification_uri: json.verification_uri,
  verification_uri_complete: json.verification_uri_complete,
  expires_in: json.expires_in,
  interval: json.interval,
  wallet_account: json.wallet_account,
}, null, 2));

// Sign `message` exactly as answered: UTF-8 bytes, Ed25519, base58.
const signature = getBase58Decoder().decode(
  await signBytes(signer.keyPair.privateKey, getUtf8Encoder().encode(json.message)),
);
writeFileSync('connect-state.json', JSON.stringify({
  device_code: json.device_code,
  signature,
  user_code: json.user_code,
  verification_uri_complete: json.verification_uri_complete,
  interval: json.interval,
  expires_in: json.expires_in,
  wallet: signer.address,
  saved_at: new Date().toISOString(),
}, null, 2), { mode: 0o600 });
console.log('connect-state.json saved (device_code + signature, mode 600)');
