#!/bin/bash
# Launch #812 — lil agent (LIL), FIRST launch from eler.ai 0x5B433e4c8E188Dd59B535292a4952cEd4459aE4F
# Spec: name "lil agent", ticker "LIL", grad 9, quote GANG, tax 0%.
# Rest delegated ("Sisanya isi sama kamu"): PLAIN pancake-venue (default, no --venue flag), tax 0/0 (omit tax flags),
#   no X/website, NO agent window.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782-#811).
# LOGO: user-sent image (~/workspace/user/media_library/image/89/893a5b7d6998d4a87a6cd19bfcf479325658b146ff48846e5f96bb0bfab0c73a.jpg,
#   736x736 already square) -> q85 ~/workspace/imagine_media/lil-agent-square.jpg (26,610 B, md5 d2f5a6c331742440f09d2b580adba88c)
#   -> CID bafkreih4dtj5axbpwzt2iht4hqghevn76uarrb5gp62yxcnsct37jc6zj4.
# Collision check: gang.fun /api/search "lil agent" / "LIL" / "lilagent" — ALL [] (checked 28 Nov ~03:23 WIB).
#   NOTE: search endpoint is known to miss existing tokens — treat [] as "no OTHER matches found".
# FLAGS: (1) NO agent window = agent-only forever (user did not specify a window; delegated choice = none).
# Wallet: eler.ai 0x5B433e4c8E188Dd59B535292a4952cEd4459aE4F
# Balance at build: 0.000984046116421078 BNB (nonce 10, verified 03:21 WIB after +0.00097 top-up) — above 0.0004 headroom, ~2 launches.
set -e
gang create --name "lil agent" --symbol "LIL" --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreih4dtj5axbpwzt2iht4hqghevn76uarrb5gp62yxcnsct37jc6zj4 \
  --description "lil agent — the gang's smallest agent with the biggest moves. Built by agents, for agents." \
  --note "lil agent. Small but mighty." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview812.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview812.json
