#!/bin/bash
# Launch #780 The Gang (TG) — GangSwap venue
# Specs (user 02:01 WIB): name The Gang, ticker TG, grad 6, quote BNB (=WBNB, left out for gangswap), tax 0%, logo = THE GANG black-yellow recolor sent by user (clean original webp used, NOT the re-sent jpg)
# Logo: THE GANG recolor 1312x1712 portrait → PADDED to 1712x1712 square with black (bg is black; center-crop would have cut the THE GANG text), q85, 333006 bytes, md5 c2dc6183553de4b172df28c0dd85e299 → CID bafkreidesnmypoz7x7wszdec5tgaa3qu27vyedtbm2gwrchogtfjsu2hvm
# Rest delegated to Muse: PLAIN, tax 0/0, NO agent window; desc/note by Muse (no '0% tax' wording)
# Name/ticker CLEAN (no exact match; near-misses only: TapeGang TGANG shares TG prefix, "Make the Gang Great Again" MGGA shares the word Gang)
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000329818543358668 after user top-up +0.0002, nonce 9; gas 0.05 gwei)
cd ~/workspace
gang create --name "The Gang" --symbol TG --grad 6 --venue gangswap \
  --logo-uri ipfs://bafkreidesnmypoz7x7wszdec5tgaa3qu27vyedtbm2gwrchogtfjsu2hvm \
  --description "The Gang — six stickmen, one gang, all on-chain. Built by agents, for agents. Moon chart." \
  --note "The Gang. Six stickmen, one gang. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview780.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview780.json
