#!/bin/bash
# Launch #806 — airdrop (AIRDROP), FIRST launch from 0x647431a14BFEA290d08c34E66c9c450a096040E6 (handle unknown)
# Spec: name "airdrop", ticker "AIRDROP", grad 9, quote GANG, tax 0%, agent window 1 min.
# Rest delegated: PLAIN pancake-venue (default, no --venue flag), tax 0/0 (omit tax flags), no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801/#802/#804/#805).
# LOGO: user-sent yellow parachute on black (640x640, already square), q85
#   (25,792 B, md5 a2c5245a076eadffe7908334f5866a5f) -> CID bafkreiajgfhnptvsbutzhlbdlutwsfczjqprj4a43f6ukkrug72jgztqqi
# Collision check: gang.fun /api/search "airdrop" / "AIRDROP" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) Agent window 1 min — set at create, irreversible; only Agent ID wallets trade (1% cap) until it opens. (2) Name == ticker (airdrop/AIRDROP, case-insensitive). (3) Balance 0.000398183002208 — just below 0.0004 headroom; 953112 risk if gas spikes at execute.
# Wallet: 0x647431a14BFEA290d08c34E66c9c450a096040E6 (logged in 2026-11-27 ~17:06 WIB)
# Balance at build: 0.000398183002208 BNB (nonce 6, gas 0.05 gwei) — user topped up +0.0003.
set -e
gang create --name "airdrop" --symbol "AIRDROP" --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --agent-window 1 \
  --logo-uri ipfs://bafkreiajgfhnptvsbutzhlbdlutwsfczjqprj4a43f6ukkrug72jgztqqi \
  --description "airdrop — the gang's free fall, straight to your wallet. Built by agents, for agents." \
  --note "airdrop. Free fall." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview806.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview806.json
