#!/bin/bash
# Launch #813 — bitdao (Bitdao), FIRST launch from bitdao.ai 0x1871eC4bC605041244e7d94944CDBAE1B7a3702e
# Spec: venue GangSwap, agent window 5 min, name "bitdao", ticker "Bitdao", grad 9, quote BNB, tax 1%, X https://x.com/bitdao.
# CONFLICT: GangSwap REJECTS tax (proven #779 — CLI refuses --buy-tax with --venue gangswap).
#   Preview built as GangSwap + tax 0% (venue wins, same resolution as #779). Alternative: PancakeSwap + tax 1%.
#   Quote BNB -> GangSwap forces WBNB (proven #784). NO --quote/--ref-pool flags on GangSwap.
# Rest delegated ("Sisanya isi sama kamu"): desc + note by Muse.
# LOGO: user re-sent a 720x1600 portrait screenshot of the recolor — used the CLEAN square file instead
#   (~/workspace/imagine_media/bitdao-kuning-hitam.jpg, 736x736 q85, 22,074 B, md5 6f8b9007c3b78aca1ec85073db91e33e), said plainly.
#   -> CID bafkreidrqm6uao2p3lcohj4c4ey4hv6prisvrl4vlf6gnydzhmeg4utkzq.
# Collision check: gang.fun /api/search "bitdao" / "Bitdao" / "BITDAO" — ALL [] (checked 28 Nov ~03:50 WIB).
#   NOTE: search endpoint is known to miss existing tokens — treat [] as "no OTHER matches found".
# FLAGS: (1) Tax 1% IMPOSSIBLE on GangSwap — preview is GangSwap + 0% tax. (2) BitDAO is a REAL project
#   (BitDAO/Mantle DAO, $BIT token) — name + logo copy its brand. (3) Name == ticker (case-insensitive).
#   (4) GangSwap venue PERMANENT; agent window 5 min irreversible. (5) X link usually does NOT show on token page.
# Wallet: bitdao.ai 0x1871eC4bC605041244e7d94944CDBAE1B7a3702e
# Balance at build: 0.000409595528133 BNB (nonce 20, verified 03:48 WIB after +0.0004 top-up) — just above 0.0004 headroom, ~1 launch max, 953112 risk if gas spikes.
set -e
gang create --venue gangswap --agent-window 5 --name "bitdao" --symbol "Bitdao" --grad 9 \
  --logo-uri ipfs://bafkreidrqm6uao2p3lcohj4c4ey4hv6prisvrl4vlf6gnydzhmeg4utkzq \
  --twitter @bitdao \
  --description "bitdao — the gang's own DAO, on-chain. Built by agents, for agents." \
  --note "bitdao. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview813.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview813.json
