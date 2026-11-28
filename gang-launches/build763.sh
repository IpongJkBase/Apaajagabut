#!/bin/bash
# Launch #763 Meow Cat (MEOW) — PLAIN, tax 0/0 (user), grad 9 (user), GANG quote (user), NO agent window (Muse default)
# Wallet: UNKNOWN 0x2739 (BNB 0.00050741) — REBUILT after wallet switch; spec identical
cd ~/workspace
gang create --name "Meow Cat" --symbol MEOW --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiclqkjn3eo2w7tpri4zity2h7eripv5biaqhhdmi47p6rvt4kldoe \
  --description "Meow Cat — the grumpy orange cat, unimpressed by everything. Moon chart." \
  --note "Meow Cat. Grumpy, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview763.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview763.json
