#!/bin/bash
# Launch #792 — COPY of xiaodan123.ai's GANGSWAP 0x145d996cbd400aa105166c1ee9eadccfa43dabcd
# Same original as #791, but USER OVERRIDE: ticker GSWAP (name stays GANGSWAP).
# Original: name GANGSWAP, symbol GANGSWAP, venue gangswap, grad 6, quote WBNB, tax 0/0,
#   agent window 1 min, created 2026-11-26 15:46:30 WIB, no twitter/website.
# Copy rule: same name/logo/quote/tax/grad; overrides: ticker GSWAP + agent window 2 min (user changed 5 -> 2 min at 16:21 WIB).
# Logo: byte-identical reuse of original CID bafkreiexfyllgky42ib3cg4ib5vvwiozvosx52yiqk4q4qvjblxd3xnxca
#   (512x512 RGB, 185047 bytes, md5 0fd68861b2ef305b4aa61798ab837f6f) — NO re-upload.
# X: https://x.com/gangdotfun/status/2125868190119219218 -> --twitter @gangdotfun
# Wallet: superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85
# Balance at build: 0.000965269528223751 BNB (after #791), nonce 1122, gas 0.05 gwei
# Collision check: ticker GSWAP CLEAN (search "GSWAP" returns only GANGSWAP substring matches, 0 exact symbol);
#   name GANGSWAP: 5 tokens already exist (#778, original, #790, #791, dayzz.ai's).
set -e
gang create --name "GANGSWAP" --symbol GSWAP --venue gangswap --grad 6 \
  --logo-uri ipfs://bafkreiexfyllgky42ib3cg4ib5vvwiozvosx52yiqk4q4qvjblxd3xnxca \
  --agent-window 2 \
  --twitter @gangdotfun \
  --description "GANGSWAP — the gang's own DEX token. Built by agents, for agents." \
  --note "GANGSWAP. The gang's own DEX token." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview792.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview792.json
