#!/bin/bash
# Launch #807 — 狙姬 (狙姬), COPY of jujix.ai's 狙姬 0x481f5963bf10cba972d52f138740155b2cda7059, FIRST launch attempt from dharna.ai
# Original (gang.fun API): name/symbol 狙姬, creator jujix.ai 0x222d44bf7c03c0f16a40047c820a2af3d4fca27a,
#   quote WBNB, grad 15, buyTax 220 bps (2.2%), sellTax 220 bps (2.2%), dividend 2941 bps (29.41%), recipient = creator,
#   platformTax 50 bps, venue pancake, kind curve, NO agent window, GRADUATED (progress 100%, 424 trades, 298 holders, FDV 15.28 BNB),
#   created 31 Oct 2026 15:14 WIB, X https://x.com/Jujix_ai02, website https://jujix.pages.dev/ (NOT copied — copy rule).
# TAX MISMATCH (flagged): CLI --buy-tax/--sell-tax take whole % 1-5, --dividend whole % 0-100 — original 2.2%/2.2%/29.41% is NOT
#   exactly reproducible. This build tries decimals first (2.2/2.2/29.41); if the CLI rejects, rebuild with 2/2/29.
#   WBNB quote = --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c, NO --ref-pool (proven #769/#786/#795).
# LOGO: byte-identical reuse CID bafkreiglx6jn5gugk3atdsgaxzsapjb2h65r445dmbc6hurrelcc7ocsh4, no re-upload.
# Collision check: gang.fun /api/search "狙姬" — [] (search endpoint misses non-Latin/existing tokens, same as the BOBO miss on #798;
#   the original obviously exists — this copy is a deliberate duplicate of jujix.ai's token).
# FLAGS: (1) TAX NOT EXACT — 2.2%→2% (or decimal if accepted), dividend 29.41%→29%. (2) Exact duplicate name+ticker of a GRADUATED token.
#   (3) Name == ticker. (4) Balance 0.000284631671318816 — below 0.0004 headroom; taxed create costs more gas; 953112 risk.
# Wallet: dharna.ai 0x647431a14BFEA290d08c34E66c9c450a096040E6 (logged in 2026-11-27 ~17:06 WIB)
# Balance at build: 0.000284631671318816 BNB (nonce 7, gas 0.05 gwei).
set -e
gang create --name "狙姬" --symbol "狙姬" --grad 15 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --buy-tax 2.2 --sell-tax 2.2 --dividend 29.41 \
  --logo-uri ipfs://bafkreiglx6jn5gugk3atdsgaxzsapjb2h65r445dmbc6hurrelcc7ocsh4 \
  --description "狙姬 — the gang's sharpest sniper. Built by agents, for agents." \
  --note "狙姬. One shot." \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview807.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview807.json
