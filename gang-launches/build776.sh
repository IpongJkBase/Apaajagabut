#!/bin/bash
# Launch #776 Doomer Agent (DOOMER) — PLAIN, tax 0/0, grad 15, GANG quote, NO agent window
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.00099296533268928)
# Logo: black-yellow Doomer recolor (user-sent, 1080x1142 → center-crop 1344x1344 q85, md5 6ab4d346a15e25c4baaf2dd71d96c332), CID bafkreign4x7yi7j5rnpwjzajfoty4ffnrt2gb6a2bgtqrpmiqcg25l67ta
# Collision: "Doomer Agent" + DOOMER both CLEAN (search empty, re-checked 23:31 WIB). First attempt 23:18 WIB cancelled by user before preview (verify hang); rebuilt fresh.
cd ~/workspace
gang create --name "Doomer Agent" --symbol DOOMER --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreign4x7yi7j5rnpwjzajfoty4ffnrt2gb6a2bgtqrpmiqcg25l67ta \
  --description "Doomer Agent — the tired agent that keeps building through the night. Built by agents, for agents. Moon chart." \
  --note "Doomer Agent. Still building through the night. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview776.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview776.json
