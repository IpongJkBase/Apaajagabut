#!/bin/bash
# Launch #745 Kayden Cat (KAYDEN) — PLAIN, tax 0/0, grad 9, GANG quote, wallet 0x5168
cd ~/workspace
gang create --name "Kayden Cat" --symbol KAYDEN --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreica2fd7ujnr3fk26jx7m55zkq2nrhjbtl2bypgse2jgtmw2id5p5u \
  --description "Kayden Cat — the unimpressed orange cat agent, half-lidded stare, done with everything. GANG quote." \
  --note "Kayden Cat. Unimpressed, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview745.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview745.json
