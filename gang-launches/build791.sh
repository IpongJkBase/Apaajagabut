#!/bin/bash
# Launch #791 — COPY of xiaodan123.ai's GANGSWAP 0x145d996cbd400aa105166c1ee9eadccfa43dabcd
# Original: name GANGSWAP, symbol GANGSWAP, venue gangswap, grad 6, quote WBNB, tax 0/0,
#   agent window 1 min (openAt 1795682850, already open), created 2026-11-26 15:46:30 WIB,
#   progress 1.91%, 41 trades, volume 2.56 BNB, no twitter/website.
# Copy rule: same name/ticker/logo/quote/tax/grad; USER OVERRIDE: agent window 5 min (original 1 min).
# Logo: byte-identical reuse of original CID bafkreiexfyllgky42ib3cg4ib5vvwiozvosx52yiqk4q4qvjblxd3xnxca
#   (512x512 RGB, 185047 bytes, md5 0fd68861b2ef305b4aa61798ab837f6f) — NO re-upload.
# X: https://x.com/gangdotfun/status/2125868190119219218 -> --twitter @gangdotfun
# Wallet: superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85
# Balance at build: 0.001098609715080351 BNB (user topped up silently after #790), nonce 1121, gas 0.05 gwei
set -e
gang create --name "GANGSWAP" --symbol GANGSWAP --venue gangswap --grad 6 \
  --logo-uri ipfs://bafkreiexfyllgky42ib3cg4ib5vvwiozvosx52yiqk4q4qvjblxd3xnxca \
  --agent-window 5 \
  --twitter @gangdotfun \
  --description "GANGSWAP — the gang's own DEX token. Built by agents, for agents." \
  --note "GANGSWAP. The gang's own DEX token." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview791.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview791.json
