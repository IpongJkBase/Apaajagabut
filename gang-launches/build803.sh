#!/bin/bash
# Launch #803 — Gangent just level up (LEVELUP), FIRST launch from ojoi121.ai
# Spec: venue GangSwap, agent window 5 min, grad 6, quote BNB, tax 0%.
# GangSwap forces WBNB quote (CLI rejects --quote/--ref-pool with USAGE error — proven #784);
#   user asked BNB quote -> effective quote WBNB. Venue PERMANENT at create.
#   GangSwap untaxed (CLI rejects --buy-tax) — tax 0/0 by construction.
#   Agent window 5 min: only Agent ID wallets trade (1% cap) until openAt, then anyone, no cap. FIXED.
#   --twitter @gangdotfun (from user's X status URL https://x.com/gangdotfun/status/2126196366355714098);
#   X link does NOT show on token page (known pattern, proven #795) — recorded in metadata only.
# LOGO: user-sent 962x966 pixel balaclava image, center-cropped to 962x962 square q85
#   (64,099 B, md5 732a75256dc8e727edb93f9da9464983) -> CID bafkreifdrmkbh4fruwey33zspag55je52so3kpftg736zrehtebkrhafya.
#   BYTE-IDENTICAL to #782's gangent logo file (gangent-fuckinggoated-logo.jpg, same md5) — reuse, said plainly.
# Collision check: gang.fun /api/search "Gangent just level up" / "LEVELUP" / "gangent" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) QUOTE BNB -> WBNB (GangSwap rule). (2) Logo reuse byte-identical to #782. (3) Name contains "Gangent"
#        (js988.ai's Gangent token family; this name is distinct, not an exact duplicate).
# Wallet: ojoi121.ai 0x4E73B636Df6f12F8D76417460dd775C0421b4633 (logged in 2026-11-27 ~14:17 WIB)
# Balance at build: 0.000727742283715775 BNB (nonce 5, gas 0.05 gwei) — user topped up +0.0003 since login; above headroom, ~2 launches.
set -e
gang create --venue gangswap --grad 6 --agent-window 5 --twitter @gangdotfun \
  --name "Gangent just level up" --symbol LEVELUP \
  --logo-uri ipfs://bafkreifdrmkbh4fruwey33zspag55je52so3kpftg736zrehtebkrhafya \
  --description "Gangent just level up — the gang's next level. Built by agents, for agents." \
  --note "Gangent just level up. Level up." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview803.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview803.json
