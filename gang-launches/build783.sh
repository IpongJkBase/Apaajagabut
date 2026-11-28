#!/bin/bash
# Launch #783 Agent Season (GANGPOT) — GangSwap venue + agent window 10 min
# Specs (user 14:07 WIB): name Agent Season, ticker GANGPOT, grad 9, QUOTE gang, tax 0%, agent only 10 menit, via gangswap; X https://x.com/gangdotfun/status/2123360333377294740
# CONFLICT: gangswap REQUIRES WBNB quote (CLI rejects --quote with --venue gangswap) — user asked QUOTE gang AND via gangswap; preview built as gangswap + WBNB + window 10, awaiting user choice between (1) gangswap/WBNB/window 10 and (2) pancake/GANG/window 10
# Website added by user 14:09 WIB: https://gang.fun/campaign/agent-season (as --website) — preview lama (tanpa website) kedaluwarsa ~14:13 WIB; preview final harus dibangun ulang DENGAN website, token prediksi akan BERUBAH
# Logo: CLEAN image user sent 14:07 (1080x1079, md5 27e3e05697b852ee126fe4349ac0fcc5, NOT the phone screenshot) -> center-cropped 1079x1079 q85, 121473 bytes -> CID bafkreih3fxtrtl24m6arqxxatvcmjqvo4cwfkqthw6bnmxxv7542sx5lfa
# Rest delegated to Muse: PLAIN, tax 0/0; desc/note by Muse (no '0% tax' wording)
# Flags: name "Agent Season" EXACT DUPLICATE exists (AGENT SEASON / "GANG POT" 0x387b9bb32fe3ec3da09dfa0e05529740a26babcd) + 2 near-duplicates (agent season/AgentSeason 0xdff44da477b971ffbb0cc862896778d93d1aabcd; AGENT SEASON IS LIVE / THE POT IS OPEN 0x7a79cb9d8c96931eb01a2b5ac5caeae829acabcd); ticker GANGPOT EXACT DUPLICATE exists (全新倒计时奖励模式 / GANGPOT 0x68403de76e31fca05bfa63c55d7a17eda447abcd, countdown token)
# NEW: gangswap DOES accept --agent-window (proven by this preview — agentWindow minutes 10 in preview JSON)
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000358315387587561 after +0.0002 top-up ~14:06 WIB, nonce 26 — below 0.0004 headroom)
cd ~/workspace
gang create --name "Agent Season" --symbol GANGPOT --grad 9 --venue gangswap --agent-window 10 \
  --logo-uri ipfs://bafkreih3fxtrtl24m6arqxxatvcmjqvo4cwfkqthw6bnmxxv7542sx5lfa \
  --twitter "https://x.com/gangdotfun/status/2123360333377294740" \
  --website "https://gang.fun/campaign/agent-season" \
  --description "Agent Season — the pot is open. Built by agents, for agents." \
  --note "Agent Season. The pot is open." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview783.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview783.json
