#!/bin/bash
# Launch #793 — killer clown (KCLOWN), first launch from willyprst.ai
# Spec: name "killer clown", ticker KCLOWN, grad 15, quote GANG, tax 0%, logo user-sent yellow clown.
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window, no twitter/website.
# Logo: user re-sent the yellow clown as a new upload (982x1280, recompressed) — used my CLEAN edited
#   file clown-kuning-gang.png (735x976) instead, center-cropped 735x735 q85 (53582 bytes, md5 9a21409073a753e86d2d74ff7473d0d4)
#   -> CID bafkreifubzj7nkuihlvpavwq7k3kboatfxhm267je3sg5y5nkkgmixb3uu
# Collision check: name "killer clown" 0 results, ticker KCLOWN 0 results — both CLEAN.
# Wallet: willyprst.ai 0xD64bB4caD85d5aa0f7fE84F3863f65FCA3Bc909a (logged in ~16:56 WIB, first launch)
# Balance at build: 0.000252281818418992 BNB (topped up +0.00025 at ~16:57 WIB), nonce 6, gas 0.05 gwei
#   — BELOW 0.0004 headroom; 953112 risk if gas spikes (same level failed twice on #789).
set -e
gang create --name "killer clown" --symbol KCLOWN --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreifubzj7nkuihlvpavwq7k3kboatfxhm267je3sg5y5nkkgmixb3uu \
  --description "killer clown — the gang's creepiest clown. Built by agents, for agents." \
  --note "killer clown. Don't laugh too loud." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview793.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview793.json
