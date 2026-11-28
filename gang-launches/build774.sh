#!/bin/bash
# Launch #774 Shadow Agent (SHADOW) — PLAIN, tax 0/0, grad 15, GANG quote, NO agent window
# Wallet: bebasajalah.ai 0x30B12D9900dDb0916081eB2b92526B4DD2571286 (BNB 0.000631977483645118 after +0.0002 top-up)
# Logo: recolored black-yellow balaclava (user-sent, center-crop 1344x1344 q85, md5 cbc6cfa4f5f10e789ecbe0fd5edb2db6), CID bafkreic5ysvv5nw25sdbuv3aaxffuskgxdcesdqie7pgeycwd5i6qvaav4
# Collision: "Shadow Agent" search empty; "SHADOW" search only finds 2x SHADOW EMPIRE (SHE) — different name + ticker
cd ~/workspace
gang create --name "Shadow Agent" --symbol SHADOW --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreic5ysvv5nw25sdbuv3aaxffuskgxdcesdqie7pgeycwd5i6qvaav4 \
  --description "Shadow Agent — the masked agent that moves unseen on-chain. Built by agents, for agents. Moon chart." \
  --note "Shadow Agent. Moving unseen on-chain. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview774.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview774.json
