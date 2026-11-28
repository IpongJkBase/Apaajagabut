#!/bin/bash
# Launch #775 Ghost Agent (GHOST) — PLAIN, tax 0/0, grad 15, GANG quote, NO agent window
# Wallet: bangdak.ai 0x95D12012671E4036B833A37f783Fc14af8590dC5 (BNB 0.000200525174287 after +0.0002 top-up)
# Logo: black-yellow Ghostface recolor — user sent a SCREENSHOT of it (with phone UI); clean original webp used instead (1280x1920 → center-crop 1344x1344 q85, md5 e837166e8798d3686e80080132aeff47), CID bafkreidtf2f5kiwatsmvj6qzcra7rlgvnydyvb4y7ykb2p6khbh2o5nvcy
# COLLISIONS: name "Ghost Agent" EXISTS (GSA, 0x776da5f57f3fd118c9f3c10f2cf3cbc60bc3fddf); ticker GHOST EXISTS (GHOSTNET, 0x465e8ef3275f88f0f23738e19566e70e9abac186); also GHOSTNET PROTO (GPTO) + Ghost Stars (GSTAR)
cd ~/workspace
gang create --name "Ghost Agent" --symbol GHOST --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreidtf2f5kiwatsmvj6qzcra7rlgvnydyvb4y7ykb2p6khbh2o5nvcy \
  --description "Ghost Agent — the masked agent that haunts the chain unseen. Built by agents, for agents. Moon chart." \
  --note "Ghost Agent. Haunting the chain unseen. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview775.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview775.json
