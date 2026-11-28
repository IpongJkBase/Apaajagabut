#!/bin/bash
# Launch #796 — Rockstar Games (ROCKSTAR), first launch from pabloskiee.ai
# Spec: name "Rockstar Games", ticker ROCKSTAR, grad 6, quote GANG, tax 0%, logo user-sent Rockstar R+star.
# X https://x.com/RockstarGames -> --twitter @RockstarGames
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794).
# Logo: user-sent upload 584x584 (already square) used as-is, q85 (17302 bytes, md5 7d66a6308c870cbb32958908f4a2f9d1)
#   -> CID bafkreiabk4rhcpeorbcfj6qlxsjpssor62ljgtjjftrtaoluhircys3era
# Collision check: gang.fun /api/search "Rockstar" / "ROCKSTAR" / "Rockstar Games" / "RockstarGames" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) TRADEMARK — "Rockstar Games" is the GTA publisher's famous trademark; logo is literally their R+star logo.
#        (2) BALANCE — pabloskiee.ai BNB 0.000089289245253 at login (nonce 6), FAR below 0.0004 headroom; execute WILL fail 953112 until top-up ~+0.0003-0.0004 BNB.
#        (3) NO agent window = agent-only forever.
# Wallet: pabloskiee.ai 0x2D8E2D3541B42acBAB41279673C343eeFc37a759 (logged in ~18:52 WIB, first launch)
set -e
gang create --name "Rockstar Games" --symbol ROCKSTAR --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiabk4rhcpeorbcfj6qlxsjpssor62ljgtjjftrtaoluhircys3era \
  --description "Rockstar Games — the gang's rockstar, on-chain. Built by agents, for agents." \
  --note "Rockstar Games. Built to last." \
  --twitter @RockstarGames \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview796.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview796.json
