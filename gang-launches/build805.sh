#!/bin/bash
# Launch #805 — superepic (SUPEREPIC), FIRST launch from 0xDf645d7a6bf5FA43a24F8Ed0912d1258c22833ED (handle unknown)
# Spec: name "superepic", ticker "SUPEREPIC", grad 9, quote GANG, tax 0%.
# Rest delegated: PLAIN pancake-venue (default, no --venue flag), tax 0/0 (omit tax flags),
#   NO agent window (agent-only forever), no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801/#802/#804).
# LOGO: user-sent "SUPER EPIC" yellow-on-white (736x735), center-cropped square 735x735 q85
#   (42,340 B, md5 c23efe640f620a6a2138609f36a1dc29) -> CID bafkreidybfynew7wrxfsh7ewjkw4cltcsaawo45k73yqcoejhjis5gmcp4
# Collision check: gang.fun /api/search "superepic" / "SUPEREPIC" / "SUPER EPIC" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) NO agent window = agent-only forever. (2) Name == ticker (superepic/SUPEREPIC, case-insensitive).
# Wallet: 0xDf645d7a6bf5FA43a24F8Ed0912d1258c22833ED (logged in 2026-11-27 ~16:46 WIB)
# Balance at build: 0.000685210516314486 BNB (nonce 5, gas 0.05 gwei) — user topped up +0.00025; well above headroom, ~3-4 launches.
set -e
gang create --name "superepic" --symbol "SUPEREPIC" --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreidybfynew7wrxfsh7ewjkw4cltcsaawo45k73yqcoejhjis5gmcp4 \
  --description "superepic — the gang's most epic launch. Built by agents, for agents." \
  --note "superepic. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview805.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview805.json
