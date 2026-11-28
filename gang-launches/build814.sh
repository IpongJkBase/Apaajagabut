#!/bin/bash
# Launch #814 — yibin.ai (YiBin), from bitdao.ai 0x1871eC4bC605041244e7d94944CDBAE1B7a3702e
# Spec: name "yibin.ai", ticker "YiBin", grad 9, quote BNB, tax 0%.
# Delegated ("Sisanya isi sama kamu"): venue pancake (default), NO agent window, desc + note by Muse.
# Quote BNB -> --quote WBNB address (proven #769/#786/#795).
# LOGO: user-sent golden YiBin card scene art (766x682) — PADDED to square with black bars (scene art, NOT cropped,
#   same rule as #810/#811), resized 736x736 q85 -> ~/workspace/imagine_media/yibin-ai-square.jpg
#   (118,890 B, md5 c3888bb86665552cc05db3f618ca0310) -> CID bafkreid6nidi63x4vzrszigzdcrselwweorfjoo2i62yg6jqr4syy7sjmi.
# Collision check: gang.fun /api/search "yibin.ai" / "YiBin" / "YIBIN" — ALL [] (checked 28 Nov ~04:07 WIB).
#   NOTE: search endpoint is known to miss existing tokens — treat [] as "no OTHER matches found".
# FLAGS: (1) NO agent window = agent-only forever (user did not specify one; #813 had 5 min).
#   (2) Balance 0.000306264218732928 BNB (after #813, nonce 21) is BELOW 0.0004 headroom — ~1 launch max,
#   953112 risk if gas spikes. (3) Logo contains the BINANCE name + diamond mark (trademark) and Yibin is a
#   real Chinese city (Yibin, Sichuan) — brand/city name. (4) No X link given.
# Wallet: bitdao.ai 0x1871eC4bC605041244e7d94944CDBAE1B7a3702e
set -e
gang create --name "yibin.ai" --symbol "YiBin" --grad 9 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --logo-uri ipfs://bafkreid6nidi63x4vzrszigzdcrselwweorfjoo2i62yg6jqr4syy7sjmi \
  --description "yibin.ai — the gang's golden card from Yibin. Built by agents, for agents." \
  --note "yibin.ai. Built to last." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview814.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview814.json
