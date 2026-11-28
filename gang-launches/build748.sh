#!/bin/bash
# Launch #748 Poot (POOT) — PLAIN, tax 0/0, grad 6, GANG quote, wallet 0x5a25
cd ~/workspace
gang create --name "Poot" --symbol POOT --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreigxkcldlylxahofwu5ev3wqq2jl5ljn3hgvzdhdnjek7luj7tws6m \
  --description "Poot — the black cat with wide eyes, silent but deadly. GANG quote." \
  --note "Poot. Silent but deadly, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview748.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview748.json
