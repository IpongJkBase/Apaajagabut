#!/bin/bash
# Launch #808 — XIAO (XIAO), FIRST launch from 0x3c9c43FC106e579DcD00586e736429832f7F204C (handle unknown)
# Spec: name "XIAO", ticker "XIAO", grad 9, quote GANG, tax 0%, agent window 1 min.
# Rest delegated: PLAIN pancake-venue (default, no --venue flag), tax 0/0 (omit tax flags), no X/website.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801/#802/#804/#805/#806).
# LOGO: the XIAO logo I made for the user (oni mask + XIAO text, 736x736, ~/workspace/imagine_media/xiao-logo.jpg q85,
#   54,414 B, md5 db32a532e4b8039db55e5b9327063975) -> CID bafkreicbndxzsqbdj7jf7bqz5dklscxtnrehvbzo66qko2c37u7n67w2we.
#   User said "Logo yg saya kirim" with NO new image attached — this is the only XIAO logo in play (made by me, shown to user
#   17:47 WIB); stated plainly in the preview, launch only on Konfirm of this reuse.
# Collision check: gang.fun /api/search "xiao" / "XIAO" — ALL [] (0 results), name + ticker CLEAN (checked 17:47 WIB).
# FLAGS: (1) Agent window 1 min — set at create, irreversible; only Agent ID wallets trade (1% cap) until it opens. (2) Name == ticker (XIAO/XIAO).
# Wallet: 0x3c9c43FC106e579DcD00586e736429832f7F204C (logged in 2026-11-27 ~17:46 WIB)
# Balance at build: 0.000990470028349088 BNB (nonce 1, gas 0.05 gwei) — well above headroom, ~5 launches. CLIs wiped by VM replacement, reinstalled (baw 1.12.0, gang 0.54.0); session SURVIVED.
set -e
gang create --name "XIAO" --symbol "XIAO" --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --agent-window 1 \
  --logo-uri ipfs://bafkreicbndxzsqbdj7jf7bqz5dklscxtnrehvbzo66qko2c37u7n67w2we \
  --description "XIAO — the gang's fiercest mask. Built by agents, for agents." \
  --note "XIAO. Fear the mask." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview808.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview808.json
