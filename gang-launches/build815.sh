#!/bin/bash
# Launch #815 — miaow (MIAOW), from lysan.ai 0x725192a00BeE74f349927E05b183a72D094c9712
# Spec: name "miaow", ticker "MIAOW", grad 9, quote BNB, tax 0%.
# Delegated ("Sisanya isi sama kamu"): venue pancake (default), NO agent window, desc + note by Muse.
# Quote BNB -> --quote WBNB address (proven #769/#786/#795/#814).
# LOGO: user-sent black cat on yellow (736x736, already square) q85 ->
#   ~/workspace/imagine_media/miaow-square.jpg (48,258 B, md5 4ba0c612231158821b0854bc77d9862a)
#   -> CID bafkreifqfn4pgznedsfur5nojvliwcx4bbw2uu4mz7l6geph5yzoafjceq.
# Collision check: gang.fun /api/search "miaow" / "MIAOW" / "miaow.ai" — ALL [] (checked 28 Nov ~17:34 WIB).
#   NOTE: search endpoint is known to miss existing tokens — treat [] as "no OTHER matches found".
# FLAGS: (1) NO agent window = agent-only forever (user did not specify one; delegated choice).
#   (2) Balance 0.000332781629240922 BNB (nonce 7) is BELOW 0.0004 headroom — ~1 launch max,
#   953112 risk if gas spikes (gas 0.05 gwei at preview check). (3) No X link given.
#   (4) First launch from lysan.ai; bound NOT yet confirmed (creatorHandle null until first launch).
# Wallet: lysan.ai 0x725192a00BeE74f349927E05b183a72D094c9712
set -e
gang create --name "miaow" --symbol "MIAOW" --grad 9 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --logo-uri ipfs://bafkreifqfn4pgznedsfur5nojvliwcx4bbw2uu4mz7l6geph5yzoafjceq \
  --description "miaow — the gang's grumpiest black cat. Built by agents, for agents." \
  --note "miaow. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview815.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview815.json
