#!/bin/bash
# Launch #753 Bagent Binance (BAGENT) — PLAIN, tax 0/0, grad 15, GANG quote, wallet 0x04cF
cd ~/workspace
gang create --name "Bagent Binance" --symbol BAGENT --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter "https://x.com/Bagent_binance" \
  --logo-uri ipfs://bafkreibnp4mgx4eu5qqoqtaocwghzi5ddl35mpvsvyxwjdbixhew7yappa \
  --description "Bagent Binance — the Binance agent, circuits humming, eyes on the chain. GANG quote." \
  --note "Bagent Binance. Agent eyes on, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview753.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview753.json
