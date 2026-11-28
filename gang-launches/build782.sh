#!/bin/bash
# Launch #782 gangent (FUCKINGGOATED) — PLAIN V3, pancake venue
# Specs (user 13:53 WIB): name gangent, ticker FUCKINGGOATED, grad 6, quote GANG, tax 0%, logo = pixel balaclava GANG image (user-sent, 962x966 -> cropped 962x962 q85, 64099 bytes)
# Logo CID: bafkreifdrmkbh4fruwey33zspag55je52so3kpftg736zrehtebkrhafya
# X: https://x.com/gangdotfun/status/2125391013778796626 (passed as --twitter; historically the link records in API but may not display on token page)
# Rest delegated to Muse: PLAIN, tax 0/0, NO agent window; desc/note by Muse (no '0% tax' wording)
# Flags: name "gangent" HEAVILY USED (js988.ai Gangent 0x05b3bd... graduated; user's own #764 Agent Era GANGENT 0x563db557..., #765 Gangent 0xDF5fca8e..., #767 gangent 0xcF78c18d..., #768, #769, #771, #772) — near-duplicate name, user launches gangent variants repeatedly; ticker FUCKINGGOATED CLEAN (api/search [])
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000274731778074251 after +0.00022 top-up ~13:52 WIB, nonce 25 — BELOW 0.0004 headroom, launch gas ~0.00012-0.00017, tight if gas spikes)
cd ~/workspace
gang create --name "gangent" --symbol FUCKINGGOATED --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreifdrmkbh4fruwey33zspag55je52so3kpftg736zrehtebkrhafya \
  --twitter "https://x.com/gangdotfun/status/2125391013778796626" \
  --description "gangent — the agent economy's everyday runner. Built by agents, for agents." \
  --note "gangent. Built by agents, for agents." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview782.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview782.json
