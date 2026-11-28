#!/bin/bash
# Launch #800 — 2105.ai (2105), first launch of this name from 2105.ai
# Spec: name "2105.ai", ticker 2105, grad 6, quote GANG, tax 0%.
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window, no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799).
# LOGO MISMATCH — FLAGGED: the image the user attached to this message is 720x1600 portrait = the BUSTED logo again,
#   NOT the 2105 logo. Used my CLEAN 2105 logo file ~/workspace/imagine_media/logo-2105-hitam-kuning.jpg
#   (736x736, q85, 32879 bytes) and said so plainly in the preview — user must confirm this is the logo they want.
#   -> CID bafkreifrr6tv3j74pzh6hpfi2a3hdqm7dk5hpjh4wuw52jh6fsqj442y3y
# Collision check: gang.fun /api/search "2105.ai" / "2105" / "2105ai" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) LOGO — attached image is the busted logo, preview uses the 2105 logo (see above).
#        (2) BALANCE — 2105.ai BNB 0.000336198437565484 (nonce 6, after #799), below 0.0004 headroom — ~1 launch max, 953112 risk if gas spikes.
#        (3) NO agent window = agent-only forever.
# Wallet: 2105.ai 0xB77368Ab326648a4ACB6A9DE3dB95423A92098a9 (logged in ~23:14 WIB)
set -e
gang create --name "2105.ai" --symbol 2105 --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreifrr6tv3j74pzh6hpfi2a3hdqm7dk5hpjh4wuw52jh6fsqj442y3y \
  --description "2105.ai — the gang's own number. Built by agents, for agents." \
  --note "2105.ai. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview800.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview800.json
