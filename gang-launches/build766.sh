#!/bin/bash
# Launch #766 Gang Cat (GCAT) — PLAIN, tax 0/0, grad 15, GANG quote, NO agent window (Muse default)
# Wallet: UNKNOWN 0x74C0E2ae9EB7eb9Bf4b743Fa0067563BaD17D381 (BNB 0.000410631333973)
cd ~/workspace
gang create --name "Gang Cat" --symbol GCAT --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiezvlgnggjmm3szebhus5xfyxb5uflvq3qllrj6bgtkvb65lxenai \
  --description "Gang Cat — the wide-eyed cat, unbothered and on the chain. Moon chart." \
  --note "Gang Cat. Wide eyes, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview766.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview766.json
