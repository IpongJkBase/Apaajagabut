#!/bin/bash
# Launch #799 — gang busted (BUSTED), first launch from 2105.ai
# Spec: name "gang busted", ticker BUSTED, grad 9, quote GANG, tax 0%.
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window, no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798).
# Logo: user re-sent the black-yellow "busted" as a 1080x1056 WhatsApp-recompressed upload — used my CLEAN original file
#   ~/workspace/imagine_media/busted-hitam-kuning.jpg (736x736, q85, 19354 bytes) and said so plainly.
#   -> CID bafkreicty3htofjqdk5egkp4l66adu2imqy2itnby7eirboiee4pwn3dcm
# Collision check: gang.fun /api/search "gang busted" / "BUSTED" / "gangbusted" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) BALANCE — 2105.ai BNB 0.000166807514520856 (nonce 5), below 0.0004 headroom — ~1 launch max, 953112 risk if gas spikes.
#        (2) NO agent window = agent-only forever.
# Wallet: 2105.ai 0xB77368Ab326648a4ACB6A9DE3dB95423A92098a9 (logged in ~23:14 WIB, first launch)
set -e
gang create --name "gang busted" --symbol BUSTED --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreicty3htofjqdk5egkp4l66adu2imqy2itnby7eirboiee4pwn3dcm \
  --description "gang busted — the gang's loudest bust. Built by agents, for agents." \
  --note "gang busted. Busted." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview799.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview799.json
