#!/bin/bash
# Launch #786 Day 6 Gang (DAY 6) — PLAIN pancake-venue, tax 0/0, grad 12, BNB quote, NO agent window
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.00037575515686899 — just below 0.0004 headroom)
# Logo: squad-hitam-kuning-square.jpg (clean original, user re-sent 1080x990 copy — using my file), CID bafkreibcqofpfeo2o2wdiun65o6maf36nrxo6pglyvzhkh46fbwutx3axi
# X: https://x.com/gangdotfun/status/2125546035619803491 (query params stripped)
cd ~/workspace
gang create --name "Day 6 Gang" --symbol "DAY 6" --grad 12 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --twitter https://x.com/gangdotfun/status/2125546035619803491 \
  --logo-uri ipfs://bafkreibcqofpfeo2o2wdiun65o6maf36nrxo6pglyvzhkh46fbwutx3axi \
  --description "Day 6 Gang — same chaos, better together. Built by agents, for agents." \
  --note "Day 6 Gang. Same chaos, better together." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview786.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview786.json
