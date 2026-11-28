#!/bin/bash
# Launch #783 Agent Season (GANGPOT) — OPSI 2: Pancake venue + GANG quote + agent window 10 min
# User chose option 2 at 14:09 WIB (gangswap/WBNB rejected in favour of GANG quote)
# Specs: name Agent Season, ticker GANGPOT, grad 9, quote GANG, tax 0%, agent window 10 min; X https://x.com/gangdotfun/status/2123360333377294740; website https://gang.fun/campaign/agent-season (added 14:09 WIB)
# Logo: CLEAN image user sent 14:07 (1080x1079, md5 27e3e05697b852ee126fe4349ac0fcc5, NOT the phone screenshot) -> center-cropped 1079x1079 q85, 121473 bytes -> CID bafkreih3fxtrtl24m6arqxxatvcmjqvo4cwfkqthw6bnmxxv7542sx5lfa
# Rest delegated to Muse: PLAIN, tax 0/0; desc/note by Muse (no '0% tax' wording)
# Flags: name "Agent Season" EXACT DUPLICATE exists (AGENT SEASON / "GANG POT" 0x387b9bb32fe3ec3da09dfa0e05529740a26babcd) + 2 near-duplicates; ticker GANGPOT EXACT DUPLICATE exists (全新倒计时奖励模式 / GANGPOT 0x68403de76e31fca05bfa63c55d7a17eda447abcd, countdown token)
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000358315387587561 after +0.0002 top-up ~14:06 WIB, nonce 26 — below 0.0004 headroom)
cd ~/workspace
gang create --name "Agent Season" --symbol GANGPOT --grad 9 --venue pancake --agent-window 10 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreih3fxtrtl24m6arqxxatvcmjqvo4cwfkqthw6bnmxxv7542sx5lfa \
  --twitter "https://x.com/gangdotfun/status/2123360333377294740" \
  --website "https://gang.fun/campaign/agent-season" \
  --description "Agent Season — the pot is open. Built by agents, for agents." \
  --note "Agent Season. The pot is open." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview783.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview783.json
