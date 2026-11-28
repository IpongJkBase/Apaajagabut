#!/bin/bash
# Launch #809 — phantom wallet (phantom), SECOND launch from xiaodan1234.ai 0x3c9c43FC106e579DcD00586e736429832f7F204C
# Spec: name "phantom wallet", ticker "phantom", grad 9, quote GANG, tax 0%, NO agent window.
# Rest delegated: PLAIN pancake-venue (default, no --venue flag), tax 0/0 (omit tax flags), no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801/#802/#804/#805/#806/#808).
# LOGO: user re-sent the SAME white-ghost-on-purple source as #797 (~/workspace/user/media_library/image/51/519011bf55d26f44d2233e4e3139b70b074e1ef6acb7b73e854b71518650f49c.jpg).
#   Per the clean-file rule (proven #797 ghost, #799 busted, #801 crime, #802 drunk): use the clean recolored file
#   ~/workspace/imagine_media/ghost-kuning-hitam.jpg (yellow ghost on black, 736x736 q85, 19,234 B) -> CID
#   bafkreiann7sa4ot2eodmnirnx7v4zqrtk533pg4zk6ircapv4clpvf3yoq, BYTE-IDENTICAL to #797 BOO's logo. Stated plainly in the preview.
# Collision check: gang.fun /api/search "phantom wallet" / "phantom" / "PHANTOM" — ALL [] (0 results), name + ticker CLEAN (checked 27 Nov ~17:52 WIB).
# FLAGS: (1) Logo byte-identical reuse of #797 BOO's logo (same source image re-sent). (2) NO agent window = agent-only forever.
#   (3) Name "phantom wallet" contains a space; ticker "phantom" lowercase (CLI will show what it stores in the preview).
# Wallet: xiaodan1234.ai 0x3c9c43FC106e579DcD00586e736429832f7F204C
# Balance at build: 0.000650580419022398 BNB after #808 (nonce 2) — above headroom, ~3 launches. CLIs still present (gang 0.54.0, no wipe since #808).
set -e
gang create --name "phantom wallet" --symbol "phantom" --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiann7sa4ot2eodmnirnx7v4zqrtk533pg4zk6ircapv4clpvf3yoq \
  --description "phantom wallet — the gang's friendliest ghost, back again. Built by agents, for agents." \
  --note "phantom wallet. Boo!" \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview809.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview809.json
