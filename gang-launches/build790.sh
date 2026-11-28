#!/bin/bash
# Launch #790 — gangswap (GANGSWAP), superfastcard.ai
# GangSwap venue, grad 9, WBNB (forced), tax 0% (untaxed), NO agent window
# Logo: user-sent GANG SWAP brush text on yellow 933x1280, center-cropped 933x933 q85, CID bafkreicspo3rbuoc74jznp7esy4jh62kg3k34ayay55tp5w4i2i2ommhmy
# NOTE: exact duplicate of #778 Gang Swap (GANGSWAP) 0x1792421baa83e21a7cbea77fc4d4d2ce8770abcd (dooomer.ai, gangswap venue, grad 9) — flagged before Konfirm
# NOTE: another gangswap/GANGSWAP exists: 0xa0da59b998411992c079e345e4373a14ceadabcd (dayzz.ai / wallet ke-8, pancake venue, grad 15, GANG)
set -e
cd ~/workspace/gang-fee-claim-20261111-2113-ipongrx
gang create --name "gangswap" --symbol GANGSWAP --venue gangswap --grad 9 \
  --logo-uri ipfs://bafkreicspo3rbuoc74jznp7esy4jh62kg3k34ayay55tp5w4i2i2ommhmy \
  --twitter @gangdotfun \
  --description "gangswap — the gang's own DEX token. Built by agents, for agents." \
  --note "gangswap. The gang's own DEX token." 2>&1 | tee preview790.json
