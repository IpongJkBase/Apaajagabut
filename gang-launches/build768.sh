#!/bin/bash
# Launch #768 Gangent (Gangent) — COPY of js988.ai's 0x05b3bd953161dd4d952405a8736ef4885a3fabcd — PLAIN + AGENT WINDOW 1 min (as original), tax 0/0 (user; original 1%), grad 6 (user; = original), GANG quote
# Wallet: rafimad.ai 0x4A93b10FCF01A8d8f374044852C414EEFaFc1B81 (BNB 0.000288352952022106)
cd ~/workspace
gang create --name "Gangent" --symbol Gangent --grad 6 \
  --agent-window 1 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreihb3zol2p3atpqi24hxbyzeszb4vkzl4mwgmsw6q3k77364bl5bpq \
  --description "Gangent — your on-chain agent for BSC. The gang agent era, live. Moon chart." \
  --note "Gangent. Agent era, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview768.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview768.json
