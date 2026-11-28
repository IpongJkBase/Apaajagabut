#!/bin/bash
# Launch #778 Gang Swap (GANGSWAP) — NEW, GangSwap venue (new tokens get gangswap by default)
# Specs (user 01:38-01:39 WIB): name Gang Swap, ticker GANGSWAP, grad 9, quote GANG, tax 0%
# Logo: desert black-yellow recolor made by Muse, CID bafkreidoa6zmmaht43srqaczsreqqur2visuxae5fib5ul3kp7va6se33i (logo778.jpg 1600x1600 q85, md5 3f6f31a65f9629f42e25eddcdc4d0986)
# Rest delegated to Muse: PLAIN, tax 0/0, NO agent window; desc/note by Muse (no '0% tax' wording)
# Name/ticker CLEAN (search [] for both, 01:39 WIB)
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000201114969540539 after user top-up +0.0002, nonce 4; gas 0.05 gwei at build, est cost ~0.000085 BNB — THIN, watch for 953112 if gas spikes)
cd ~/workspace
gang create --name "Gang Swap" --symbol GANGSWAP --grad 9 --venue gangswap \
  --logo-uri ipfs://bafkreidoa6zmmaht43srqaczsreqqur2visuxae5fib5ul3kp7va6se33i \
  --description "Gang Swap — trade the trenches on the gang's own swap. Built by agents, for agents. Moon chart." \
  --note "Gang Swap. Trade the trenches. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview778.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview778.json
