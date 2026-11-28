#!/bin/bash
# Launch #781 Oficial Gang Member (OGM) — GangSwap venue
# Specs (user 11:39 WIB): name Oficial Gang Member, ticker OGM, grad 9, quote BNB (=WBNB, left out for gangswap), tax 0%, logo = OFICIAL/GANG MEMBER image (made this chat, PNG 736x736, 251847 bytes)
# Logo CID: bafkreicwriiozjmgo4dxc6vahzkcglod645hjfgk7l4sdphi54c6kemtce
# Rest delegated to Muse: PLAIN, tax 0/0, NO agent window; desc/note by Muse (no '0% tax' wording)
# Name/ticker CLEAN (api/search OGM + "Oficial Gang Member" both [])
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000283092584035793 after user top-up +0.00022, nonce 23)
cd ~/workspace
gang create --name "Oficial Gang Member" --symbol OGM --grad 9 --venue gangswap \
  --logo-uri ipfs://bafkreicwriiozjmgo4dxc6vahzkcglod645hjfgk7l4sdphi54c6kemtce \
  --description "Oficial Gang Member — the gang's official crew, on-chain. Built by agents, for agents. Moon chart." \
  --note "Oficial Gang Member. The official crew. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview781.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview781.json
