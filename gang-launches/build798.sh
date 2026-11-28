#!/bin/bash
# Launch #798 — bobo the bear (BOBO), COPY of hanterz.ai's own BOBO 0xdb1ccfcb951a81b9b90b4cc5ff3da3493bc1abcd
# Original (API, 2026-11-26 ~23:04 WIB): creator hanterz.ai (this wallet), created 20 Nov 2026 13:46 WIB,
#   V3, pancake venue, grad 15 BNB, quote BNB (WBNB), tax 0/0, agentWindow null (NO window), no twitter/website,
#   logo CID bafkreidzwy2p7pgnusm4mlfys6kjj7ixtnno6vtzszupf6yagyjmxe5qvu, progress 0%, 24 trades, not graduated.
# USER OVERRIDES: grad 9 (was 15), quote GANG (was BNB), tax 0% (same).
# Keep: name "bobo the bear", ticker BOBO, logo CID byte-identical reuse (NO re-upload — said plainly),
#   NO agent window (original had none), no twitter/website, pancake venue, PLAIN tax 0/0.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797).
# Collision check: gang.fun /api/search "bobo the bear" / "BOBO" — BOTH [] (0 results; the search endpoint did not
#   return the original itself — the copy is of the user's OWN token, so name+ticker duplication is inherent).
# FLAGS: (1) COPY of the user's OWN token from the same wallet — name+ticker identical to the original by design.
#        (2) BALANCE — hanterz.ai BNB 0.000185938878384754 (nonce 13), below 0.0004 headroom — ~1 launch max, 953112 risk if gas spikes.
#        (3) NO agent window = agent-only forever.
# Wallet: hanterz.ai 0xA8819bFf457E6a847E0dC21f17fbECAb4219E4fa (logged in ~22:19 WIB, first launch from this wallet in this chat)
set -e
gang create --name "bobo the bear" --symbol BOBO --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreidzwy2p7pgnusm4mlfys6kjj7ixtnno6vtzszupf6yagyjmxe5qvu \
  --description "bobo the bear — the gang's sleepiest bear. Built by agents, for agents." \
  --note "bobo the bear. Up only." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview798.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview798.json
