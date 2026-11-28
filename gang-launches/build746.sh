#!/bin/bash
# Launch #746 改变 (改变) — PLAIN, tax 0/0, grad 15, GANG quote, wallet 0x5168
cd ~/workspace
gang create --name "改变" --symbol "改变" --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreibwed4uvcpdhkdrquriaa3cxvh7j5bue2i6xl7gmd37xncbuowf2a \
  --description "改变 — the scratched stick figure and the unbothered Pallas cat. Change is coming. GANG quote." \
  --note "改变. Change is coming, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview746.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview746.json
