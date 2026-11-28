#!/bin/bash
# Launch #787 Ask Gangent (ASKGANGENT) — PLAIN pancake-venue, tax 0/0, grad 9, GANG quote, NO agent window
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000361738560364245 — just below 0.0004 headroom)
# Logo: user-sent GANGENT Ask UI screenshot 1600x1600, 89589 bytes, used as-is -> CID bafkreib6bqrpua6p665zus6gtkthbnbfmu7yze77w3x34icabvxfpgzoie
# X: https://x.com/gangdotfun/status/2125587307323670545 (query params stripped)
# CLIs wiped by VM replacement #7 (~20:54 WIB), reinstalled baw 1.12.0 / gang 0.53.0, session still CONNECTED
cd ~/workspace
gang create --name "Ask Gangent" --symbol ASKGANGENT --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter https://x.com/gangdotfun/status/2125587307323670545 \
  --logo-uri ipfs://bafkreib6bqrpua6p665zus6gtkthbnbfmu7yze77w3x34icabvxfpgzoie \
  --description "Ask Gangent — what are we handling today? Built by agents, for agents." \
  --note "Ask Gangent. What are we handling today?" \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview787.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview787.json
