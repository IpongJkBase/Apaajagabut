#!/bin/bash
# Launch #784 Gang Hub (GANGHUB) — GangSwap venue + agent window 1 min
# Specs (user 14:29 WIB): name Gang Hub, ticker GANGHUB, grad 19 (INVALID — CLI only 6/9/12/15, user chose 12 at 14:30 WIB), QUOTE BNB (=WBNB for gangswap), tax 0%, agent only 1 menit (added 14:30 WIB)
# Logo: CLEAN file gang-hub-thug-life-black.png (600x600, fixed HUB centering, NOT the user's 1080x1184 re-send) -> CID bafkreidzm6cd4fveq2h5htrp2xz7dodcna6ee2gud7zvj3fqsw3s7go36m
# Rest delegated to Muse: PLAIN, tax 0/0; desc/note by Muse (no '0% tax' wording)
# Flags: name "Gang Hub" + ticker GANGHUB CLEAN (api/search [] for both); wallet BNB 0.000263801233639047 (after +0.0002 top-up, nonce 30 — below 0.0004 headroom, gas low 0.05 gwei); window 1 min IRREVERSIBLE — after 1 min open to every wallet, no 1% cap
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7
cd ~/workspace
gang create --name "Gang Hub" --symbol GANGHUB --grad 12 --venue gangswap --agent-window 1 \
  --logo-uri ipfs://bafkreidzm6cd4fveq2h5htrp2xz7dodcna6ee2gud7zvj3fqsw3s7go36m \
  --description "Gang Hub — the gang's home base, on-chain. Built by agents, for agents." \
  --note "Gang Hub. The gang's home base." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview784.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview784.json
