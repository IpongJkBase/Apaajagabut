#!/bin/bash
# Launch #810 — Gangent 0.3.0 Update (GANGENT3.0), FIRST launch from superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85 since re-login 2026-11-28 ~01:32 WIB
# Spec: name "Gangent 0.3.0 Update", ticker "GANGENT3.0", grad 9, quote GANG, tax 0%, NO agent window specified.
# Rest delegated: PLAIN pancake-venue (default, no --venue flag), tax 0/0 (omit tax flags), no X/website, no agent window.
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796/#797/#798/#799/#800/#801/#802/#804/#805/#806/#808/#809).
# LOGO: user-sent yellow-balaclava-cash photo (~/workspace/user/media_library/image/f6/f6e809c7138066e754c2763b024a6e53d687c734436a91690e9acceefba59f50.jpg, 762x1090 portrait).
#   Portrait scene art padded to square with black bars (NOT center-cropped — crop would cut the cash/head): 1090x1090 black canvas, resized 736x736 q85
#   -> ~/workspace/imagine_media/gangent-030-update-square.jpg (68,252 B, md5 440c43dd14b710beed644e49f0d5599c), visually verified
#   -> CID bafkreiggksiwdskztzba6ktmndcvfisktz6z32drpjk56cjixfl4m6xmca.
# Collision check: gang.fun /api/search "Gangent 0.3.0 Update" / "GANGENT3.0" / "Gangent" / "GANGENT" — ALL [] (checked 28 Nov ~01:36 WIB).
#   NOTE: search endpoint is known to miss existing tokens (did not return BOBO for #798 nor jujix 狙姬 for #807) — "Gangent" as a name has MANY
#   existing tokens (user's own #764/#765/#767/#768/#769/#782/#783 + js988.ai originals); this is a NEW name variant "Gangent 0.3.0 Update" + NEW ticker GANGENT3.0.
# FLAGS: (1) NO agent window = agent-only forever (user did not specify a window; delegated choice = none). (2) Name contains "Gangent" — many existing Gangent tokens.
# UPDATE 01:36 WIB: user added X https://x.com/gangdotfun/status/2126376417982284173?a=tsb6bC6doucwjYnS5B8&s=19 -> --twitter @gangdotfun.
#   NOTE: adding --twitter changes the predicted token (rebuild required) AND the X link does NOT show on the token page (known pattern — metadata recorded only).
# Wallet: superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85
# Balance at build: 0.001283300732905882 BNB (nonce 1124, verified 01:32 WIB) — well above 0.0004 headroom, ~5 launches.
set -e
gang create --name "Gangent 0.3.0 Update" --symbol "GANGENT3.0" --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiggksiwdskztzba6ktmndcvfisktz6z32drpjk56cjixfl4m6xmca \
  --twitter @gangdotfun \
  --description "Gangent 0.3.0 Update — the gang's newest update. Built by agents, for agents." \
  --note "Gangent 0.3.0 Update. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview810.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview810.json
