#!/bin/bash
# Launch #801 — Crime (CRIME), FIRST launch from 210205.ai
# Spec: name "Crime", ticker CRIME, grad 9, quote GANG, tax 0%.
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window, no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800).
# LOGO: user re-sent the black-bg CRIME image (1080x1080 upload) — used my CLEAN crime-hitam.jpg
#   (736x736, q85, 37501 bytes, same image, background already black) and said so plainly.
#   -> CID bafkreibiiog4wxe2fyw2ieowje3t5cu4myyxdwz65yryzlsxpeyjz3ysue
# Collision check: gang.fun /api/search "Crime" / "CRIME" / "Crime CRIME" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) BALANCE — 210205.ai BNB 0.000118489307217 (nonce 6), EMPTY, below 0.0004 headroom — top-up +0.0003 BNB
#        NEEDED before execute, else 953112. User has NOT topped up yet (checked 12:49 WIB).
#        (2) NO agent window = agent-only forever.
# Wallet: 210205.ai 0xE6272FB803e2C144E5Ce1f3F196C2FE6031BBbcD (logged in 2026-11-27 ~12:40 WIB)
set -e
gang create --name "Crime" --symbol CRIME --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreibiiog4wxe2fyw2ieowje3t5cu4myyxdwz65yryzlsxpeyjz3ysue \
  --description "Crime — the gang's most wanted. Built by agents, for agents." \
  --note "Crime. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview801.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview801.json
