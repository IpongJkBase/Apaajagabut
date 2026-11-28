#!/bin/bash
# Launch #750 morsyxbt (MORSY) — PLAIN, tax 0/0, grad 15, GANG quote, wallet 0x9bc3
cd ~/workspace
gang create --name "morsyxbt" --symbol MORSY --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter "https://x.com/morsyxbt" \
  --logo-uri ipfs://bafkreicslwzk3csagpnbl6an7t3vrwwy23ovh73ocl2bapxb6zphritmca \
  --description "morsyxbt — the quiet blob sipping coffee, watching the chart. GANG quote." \
  --note "morsyxbt. Sip, watch, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview750.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview750.json
