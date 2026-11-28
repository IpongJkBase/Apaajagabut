#!/bin/bash
# Launch #764 Agent Era (GANGENT) — PLAIN, tax 0/0 (user), grad 9 (user), GANG quote (user), NO agent window (Muse default)
# Wallet: UNKNOWN 0x3840 (BNB 0.00041490)
# COPY-WITH-DIFFERENCES of js988.ai's Gangent 0x05b3bd953161dd4d952405a8736ef4885a3fabcd (launched today ~14:14 WIB, already graduated, 361 holders, 754 trades, tax 1%) — name changed to Agent Era, tax 0%, grad 9
cd ~/workspace
gang create --name "Agent Era" --symbol GANGENT --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiefu3lkkfuhv5x5q7aco4mw37ied2zvebh57wrlsvrq7fvy5jewyu \
  --twitter "https://x.com/gangdotfun/status/2125120984487235885?a=ZsL0qj3-ZWjD6cPONfg&s=19" \
  --description "Agent Era — the gang agent era begins. Pixel gold, on-chain. Moon chart." \
  --note "Agent Era. Gangent era, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview764.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview764.json
