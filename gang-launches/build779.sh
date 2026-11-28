#!/bin/bash
# Launch #779 Get Back Gang (GBG) — GangSwap venue requested, tax 1% requested (CONFLICT: gangswap is untaxed per CLI help)
# Specs (user 01:50 WIB): name Get Back Gang, ticker GBG, grad 15, quote BNB (=WBNB), tax 1%, logo = GBG black-yellow recolor sent by user (clean original webp used, NOT the re-sent jpg)
# Logo: GBG recolor 1600x1600 → 1024x1024 q85 (563458 bytes at 1600 q85 EXCEEDED 512KB upload limit; 1024 q85 = 279441 bytes, md5 0665d8c53de94e127006e9a575d13bb6) → CID bafkreicprb4bxkigdc5zjipfnlxlrdeaxnx5sv6il4f7znk7drwcgc7yoa
# Rest delegated to Muse: NO agent window; desc/note by Muse (no '0% tax' wording)
# Name/ticker CLEAN (search [] for both, 01:50 WIB)
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000252822342314903 after user top-up +0.00015, nonce 5; gas 0.05 gwei)
# This build: user chose option 1 (01:52 WIB) — venue gangswap, tax 0% (tax 1% dropped, CLI rejects it with gangswap)
cd ~/workspace
gang create --name "Get Back Gang" --symbol GBG --grad 15 --venue gangswap \
  --logo-uri ipfs://bafkreicprb4bxkigdc5zjipfnlxlrdeaxnx5sv6il4f7znk7drwcgc7yoa \
  --description "Get Back Gang — the gang that always gets back. Built by agents, for agents. Moon chart." \
  --note "Get Back Gang. We always get back. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview779.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview779.json
