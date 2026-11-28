#!/bin/bash
# Launch #744 Black Cat (BC) — PLAIN, tax 0/0, grad 9, GANG quote, jooz.ai
cd ~/workspace
gang create --name "Black Cat" --symbol BC --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreid6w7rkqb67xomezxn2uwgffz3u4b5c6pm7eztnybq54dzed53y7a \
  --description "Black Cat — the black cat agent, cool stare, blue sky behind. 0% tax, GANG quote." \
  --note "Black Cat. 0% tax. Nine lives, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview744.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview744.json
