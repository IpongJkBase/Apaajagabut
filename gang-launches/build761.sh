#!/bin/bash
# Launch #761 smokey (SMOKEY) — PLAIN, tax 0/0, grad 6 (DEFAULT — user did not specify grad, flag at presentation), ANTB quote, NO agent window
# Wallet: new 0x841b (BNB 0.00010985 — THIN, top-up needed before execute)
cd ~/workspace
gang create --name "smokey" --symbol SMOKEY --grad 6 \
  --quote 0x38Dd26788Cf2d901E3aBf04efE3007d459d0Fc53 \
  --ref-pool 0x5afb6e189a268c6adfc9da13ca13e3ba91171a31 \
  --logo-uri ipfs://bafkreicho7sf2wiulg5pmoa5bzlxdmk6oou3blpgxrhgcjc33udrear5bu \
  --description "smokey — the yellow cat, puffing and unbothered. Middle finger up, moon chart." \
  --note "smokey. Puff it, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview761.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview761.json
