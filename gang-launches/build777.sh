#!/bin/bash
# Launch #777 Agent Hills (HILLS) — COPY of #773 0x1ffb7889763d16b74a62c8bd402cb3bcf7bdabcd, grad 15 -> 9
# Source verified 23:35 WIB via gang.fun API: name Agent Hills, symbol HILLS, creator bangwisnu.ai 0x1976af59956dff7793e612a74b1e000ef89c939f, quote GANG, taxed False, taxBps 0, not graduated, raised 0, no website/twitter.
# Copy: same name/ticker/logo CID/quote/tax/no window; grad 9 only.
# Logo REUSE (byte-identical, same CID as #773): black-yellow ninja, CID bafkreibcrztaputxva27hffamdofjjavh3232ujoymwbckxey7ejdvxgom
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7 (BNB 0.000818494577988743 after #776)
cd ~/workspace
gang create --name "Agent Hills" --symbol HILLS --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreibcrztaputxva27hffamdofjjavh3232ujoymwbckxey7ejdvxgom \
  --description "Agent Hills — the agent that climbs every hill on-chain. Built by agents, for agents. Moon chart." \
  --note "Agent Hills. Climbing every hill on-chain. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview777.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview777.json
