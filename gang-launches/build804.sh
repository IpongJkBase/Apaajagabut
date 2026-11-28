#!/bin/bash
# Launch #804 — +999AURA (+999AURA), SECOND launch from ojoi121.ai
# Spec: name "+999AURA", ticker "+999AURA", grad 9, quote GANG, tax 0%.
# Rest delegated: PLAIN pancake-venue (default, no --venue flag), tax 0/0 (omit tax flags),
#   NO agent window (agent-only forever), no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801/#802).
# LOGO: user-sent pixel "+999 AURA" sticker (736x736, white bg, black +999 / yellow AURA), used as-is q85
#   (34,160 B, md5 79dbd89bdba36e9ba1f982f6400c8144) -> CID bafkreie56dl6xitsnbaqiaibcjrqsu4kvajd27ihziviskhfdthicyf7uq
# Collision check: gang.fun /api/search "+999AURA" / "999AURA" / "AURA" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) NO agent window = agent-only forever. (2) Name == ticker (+999AURA).
# Wallet: ojoi121.ai 0x4E73B636Df6f12F8D76417460dd775C0421b4633 (logged in 2026-11-27 ~14:17 WIB)
# Balance at build: 0.000749349578887471 BNB (nonce 6, gas 0.05 gwei) — user topped up +0.0002 since #803; above headroom, ~2 launches.
set -e
gang create --name "+999AURA" --symbol "+999AURA" --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreie56dl6xitsnbaqiaibcjrqsu4kvajd27ihziviskhfdthicyf7uq \
  --description "+999AURA — the gang's maximum aura. Built by agents, for agents." \
  --note "+999AURA. Maximum aura." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview804.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview804.json
