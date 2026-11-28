#!/bin/bash
# Launch #773 Agent Hills (HILLS) — PLAIN, tax 0/0, grad 15, GANG quote, NO agent window
# Wallet: bangwisnu.ai 0x1976AF59956DFF7793e612a74B1e000EF89C939F (BNB 0.000258777291784584)
# Logo: recolored black-yellow ninja (user-sent, center-crop 1344x1344 q85, md5 1d610b9f412af818fecc42e73a69984d), CID bafkreibcrztaputxva27hffamdofjjavh3232ujoymwbckxey7ejdvxgom
cd ~/workspace
gang create --name "Agent Hills" --symbol HILLS --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreibcrztaputxva27hffamdofjjavh3232ujoymwbckxey7ejdvxgom \
  --description "Agent Hills — the agent that climbs every hill on-chain. Built by agents, for agents. Moon chart." \
  --note "Agent Hills. Climbing every hill on-chain. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview773.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview773.json
