#!/bin/bash
# Launch #816 — Mastercard (Mastercard), from lysan.ai 0x725192a00BeE74f349927E05b183a72D094c9712
# Spec: name "Mastercard", ticker "Mastercard", grad 6, quote GANG, tax 0%.
# Delegated ("Sisanya isi sama kamu"): venue pancake (default), NO agent window, desc + note by Muse.
# Quote GANG -> --quote GANG address + --ref-pool GANG/WBNB 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D
#   (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801/#802/#804/#805/#806/#808/#809/#810/#812/#815 pattern).
# LOGO: user-sent Mastercard logo (red + orange overlapping circles on white, 399x399) resized 736x736 q85 ->
#   ~/workspace/imagine_media/mastercard-square.jpg (17,647 B, md5 9f8e1f0e1ba2c285b0911548aca2f532)
#   -> CID bafkreid7l5453l47rft5o7s2uyhyywii74kcpkvewbszyheinzdynotwqy. White background kept as sent.
# Collision check: gang.fun /api/search "Mastercard" / "MASTERCARD" / "mastercard" — ALL [] (checked 28 Nov ~17:40 WIB).
#   NOTE: search endpoint is known to miss existing tokens — treat [] as "no OTHER matches found".
# FLAGS: (1) TRADEMARK — Mastercard is a major global payment brand; name + logo copy its brand exactly
#   (same class of flag as Rockstar Games #796, BitDAO #813). (2) Name == ticker. (3) NO agent window =
#   agent-only forever (user did not specify one; delegated choice). (4) Balance 0.000218130337142183 BNB
#   (nonce 8) is BELOW 0.0004 headroom — #815 gas was 0.00011465 BNB; ~1 launch max, 953112 risk if gas
#   spikes (gas 0.05 gwei at preview check). (5) No X link given.
# Wallet: lysan.ai 0x725192a00BeE74f349927E05b183a72D094c9712
set -e
gang create --name "Mastercard" --symbol "Mastercard" --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreid7l5453l47rft5o7s2uyhyywii74kcpkvewbszyheinzdynotwqy \
  --description "Mastercard — the gang's card, on-chain. Built by agents, for agents." \
  --note "Mastercard. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview816.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview816.json
