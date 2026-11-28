#!/bin/bash
# Launch #759 this is the moment (AIMATTERMOST) — PLAIN, tax 0/0, grad 6, GANG quote, wallet jooz.ai 0x61B8
cd ~/workspace
gang create --name "this is the moment" --symbol AIMATTERMOST --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter "https://x.com/gangdotfun/status/2124894240392298794" \
  --logo-uri ipfs://bafkreifdtimzoxaziw5vz3zfsll4u5baa7cxoz6af47h2hwoodi3ehomi4 \
  --description "this is the moment — AI matters most, and the moment is now." \
  --note "this is the moment. AI matters most, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview759.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview759.json
