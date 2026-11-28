#!/bin/bash
# Launch #802 — Drunk (DRUNK), FIRST launch from owi02.ai
# Spec: name "Drunk", ticker DRUNK, grad 15, quote GANG, tax 0%.
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window, no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801).
# LOGO: user re-sent the black-yellow drunk image (1080x1080 upload) — used my CLEAN drunk-hitam-kuning.jpg
#   (736x736, q85, 29050 bytes, same image) and said so plainly.
#   -> CID bafkreiexf65hsfgepxfn2fmjsstshcbvhm3prnkfbjfttxsjk2adr2rsru
# Collision check: gang.fun /api/search "Drunk" / "DRUNK" / "Drunk DRUNK" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) NO agent window = agent-only forever.
#        (2) BALANCE — owi02.ai BNB 0.000709386746057498 (nonce 5), above 0.0004 headroom, ~3 launches.
# Wallet: owi02.ai 0xBF545fFf00f0a92E0e92D806368D29f544b552c2 (logged in 2026-11-27 ~13:34 WIB)
set -e
gang create --name "Drunk" --symbol DRUNK --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiexf65hsfgepxfn2fmjsstshcbvhm3prnkfbjfttxsjk2adr2rsru \
  --description "Drunk — the gang's loudest night out. Built by agents, for agents." \
  --note "Drunk. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview802.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview802.json
