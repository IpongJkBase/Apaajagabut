#!/bin/bash
# Launch #757 Chip Bnb (CHIP) — PLAIN, tax 0/0, grad 6, BNB quote, wallet 0x1581 (handle UNKNOWN)
cd ~/workspace
gang create --name "Chip Bnb" --symbol CHIP --grad 6 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --logo-uri ipfs://bafkreic5tmuue7poknixohs55mmsvy5urxmajxbyykl3otmwckmcxnunja \
  --description "Chip Bnb — the yellow-black chip, wired for the chain." \
  --note "Chip Bnb. Wired in, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview757.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview757.json
