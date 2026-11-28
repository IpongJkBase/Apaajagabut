#!/bin/bash
# Launch #794 — slime (SLIME), first launch from kazuyaa.ai
# Spec: name "slime", ticker SLIME, grad 9, quote GANG, tax 0%, logo user-sent green slime.
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window, no twitter/website.
# Logo: user-sent upload 736x736 (already square, 23547 bytes) used as-is, q85 (29597 bytes, md5 678caf1252f5ef756f2f406e4398b46b)
#   -> CID bafkreiamke5nbjmnul3mortqqyvy2xyd4ib4wn54mkuzpnlzdoe7dhzmqy
# Collision check: name "slime" — 1 result, "Slime inu / SIU" (different name+ticker, no exact match);
#   ticker SLIME — 0 exact matches, CLEAN.
# Wallet: kazuyaa.ai 0x45A76BA182b5175bABE9BFd7F66F589D2031cb8d (logged in ~17:21 WIB, first launch)
# Balance at build: 0.000404939845210044 BNB (topped up +0.0004 at ~17:22 WIB), nonce 6, gas 0.05 gwei
#   — just above 0.0004 headroom, ~2 launches.
set -e
gang create --name "slime" --symbol SLIME --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiamke5nbjmnul3mortqqyvy2xyd4ib4wn54mkuzpnlzdoe7dhzmqy \
  --description "slime — the gang's deadliest blob. Built by agents, for agents." \
  --note "slime. Dead on arrival." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview794.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview794.json
