#!/bin/bash
# Launch #762 well done (WELLDONE) — PLAIN, tax 0/0 (DEFAULT — user did not specify), grad 6 (DEFAULT — user did not specify), GANG quote, NO agent window
# Wallet: marjuan.ai 0x841b (BNB 0.00027609)
cd ~/workspace
gang create --name "well done" --symbol WELLDONE --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreihyzxlthsjqnrvkhqqzwnbx32ym2fnoilnklficuzv7qm27ooky3y \
  --description "well done — horns up, smile on. Job done, moon chart." \
  --note "well done. Horns up, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview762.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview762.json
