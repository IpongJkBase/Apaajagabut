#!/bin/bash
# Launch #765 Gangent (Gangent) — COPY of js988.ai's 0x05b3bd953161dd4d952405a8736ef4885a3fabcd — PLAIN, tax 0/0 (user changed from 1/1), grad 15 (user changed from 6), GANG quote, agent window 1 min (as original)
# Wallet: UNKNOWN 0x3840 (BNB 0.00023497 — THIN)
# NOTE: first build (tax 1/1 + buyback 100, 3-step splitter flow, requestId ab5408421e994119b627da00ff761d4e) ABANDONED unexecuted after user changed spec — costs nothing
cd ~/workspace
gang create --name "Gangent" --symbol Gangent --grad 15 \
  --agent-window 1 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreihb3zol2p3atpqi24hxbyzeszb4vkzl4mwgmsw6q3k77364bl5bpq \
  --description "Gangent — your on-chain agent for BSC. The gang agent era, live. Moon chart." \
  --note "Gangent. Agent era, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview765.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview765.json
