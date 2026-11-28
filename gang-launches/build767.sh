#!/bin/bash
# Launch #767 gangent (GANGENT) — PLAIN, tax 0/0, grad 15 (user corrected from 9), GANG quote, NO agent window (Muse default)
# Wallet: UNKNOWN 0x4A93b10FCF01A8d8f374044852C414EEFaFc1B81 (BNB 0.000400386308401)
cd ~/workspace
gang create --name "gangent" --symbol GANGENT --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter https://x.com/gangdotfun/status/2125120984487235885 \
  --logo-uri ipfs://bafkreicjmxrmlzdpkpfkwigi7nnkzfn6ah4nbznvzvwwvmxdnv5dk2p3ja \
  --description "gangent — the gang agent era begins. Pixel gold, on-chain. Moon chart." \
  --note "gangent. Gangent era, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview767.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview767.json
