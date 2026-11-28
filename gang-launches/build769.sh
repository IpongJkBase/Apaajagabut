#!/bin/bash
# Launch #769 Gangent (Gangent) — COPY of js988.ai's 0x05b3bd953161dd4d952405a8736ef4885a3fabcd — PLAIN + AGENT WINDOW 1 min (as original), tax 0/0, grad 9 (user), BNB quote (user; original GANG), NO agent window (user)
# Wallet: rafimad.ai 0x4A93b10FCF01A8d8f374044852C414EEFaFc1B81 (BNB 0.000172140875273731 — THIN, about 1 launch)
cd ~/workspace
gang create --name "Gangent" --symbol Gangent --grad 9 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --twitter https://x.com/gangdotfun/status/2125120984487235885 \
  --website https://gang.fun/download \
  --logo-uri ipfs://bafkreihb3zol2p3atpqi24hxbyzeszb4vkzl4mwgmsw6q3k77364bl5bpq \
  --description "Gangent — your on-chain agent for BSC. The gang agent era, live. Moon chart." \
  --note "Gangent. Agent era, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview769.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview769.json
