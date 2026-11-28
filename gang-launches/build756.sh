#!/bin/bash
# Launch #756 xona agent (XONA) — PLAIN, tax 0/0, grad 6, GANG quote, wallet 0x4e1a (weka.ai)
cd ~/workspace
gang create --name "xona agent" --symbol XONA --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter "https://x.com/xona_agent" \
  --logo-uri ipfs://bafkreieiadwfam2nq67nocuj4ffwgldwb5ev3wrac6sb5bh63sm2oniszy \
  --description "xona agent — the black-and-white XO mark, sharp lines, silent signal. GANG quote." \
  --note "xona agent. Signal on, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview756.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview756.json
