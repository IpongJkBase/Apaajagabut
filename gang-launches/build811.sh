#!/bin/bash
# Launch #811 — Gangent 0.3.0 Update (GANGENT3.0), RELAUNCH of #810 with changes, from superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85
# Spec: name "Gangent 0.3.0 Update", ticker "GANGENT3.0", grad 9, quote BNB -> GangSwap forces WBNB, tax 0/0, agent window 5 min, venue gangswap.
# Changes vs #810 (0xfc43a635E4a63244e69BB15610E48B6A869Aabcd, pancake/GANG/no window): + agent window 5 min, + venue gangswap (WBNB quote).
# Rest same as #810: logo CID bafkreiggksiwdskztzba6ktmndcvfisktz6z32drpjk56cjixfl4m6xmca (BYTE-IDENTICAL reuse, no re-upload),
#   X @gangdotfun, desc "Gangent 0.3.0 Update — the gang's newest update. Built by agents, for agents.",
#   note "Gangent 0.3.0 Update. Built to last."
# GangSwap rules (proven #778-#785/#790-#792/#803): WBNB quote ONLY, untaxed, no modules; CLI REJECTS --quote/--ref-pool with USAGE error — do NOT pass them.
#   GangSwap DOES accept --agent-window (proven 25 Nov test preview + #791/#792 executed with windows).
# Collision check: gang.fun /api/search "Gangent 0.3.0 Update" / "GANGENT3.0" — ALL [] (checked 28 Nov ~01:42 WIB) — endpoint misses even #810 itself,
#   launched minutes ago. DUPLICATE IS REAL: #810 has the exact same name + ticker from the same wallet — inherent to this relaunch, user asked explicitly.
# FLAGS: (1) Exact duplicate name+ticker of #810 (just launched ~01:38 WIB). (2) GangSwap venue is PERMANENT — after graduation trades on GangSwap ONLY,
#   DexScreener may not list it. (3) Agent window 5 min is irreversible; after it opens anyone can trade with no cap. (4) Logo byte-identical reuse of #810.
# Wallet: superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85
# Balance at build: 0.001102496931832964 BNB (nonce 1125, verified 01:38 WIB) — above 0.0004 headroom, ~4 launches.
set -e
gang create --name "Gangent 0.3.0 Update" --symbol "GANGENT3.0" --grad 9 \
  --venue gangswap --agent-window 5 \
  --logo-uri ipfs://bafkreiggksiwdskztzba6ktmndcvfisktz6z32drpjk56cjixfl4m6xmca \
  --twitter @gangdotfun \
  --description "Gangent 0.3.0 Update — the gang's newest update. Built by agents, for agents." \
  --note "Gangent 0.3.0 Update. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview811.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview811.json
