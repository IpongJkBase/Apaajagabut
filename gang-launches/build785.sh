#!/bin/bash
# Launch #785 gs (GS) — COPY of js988.ai's gs 0xc9a9e601a546de595ca305f8b82650432c2fabcd, grad override 9
# Original (API 2026-11-25 15:01 WIB): name gs, symbol GS, kind gangswap, venue gangswap, gradTargetBnb 6, quote WBNB 0xbb4cdb9cbd36b01bd1cbaebf2de08d9173bc095c, tax 0/0, dividend 0, logo CID bafkreifyvmv7myzuf5wfugrxvotyhtqhwoyrb2i645ojjkdi2gapkuoi3u, agent window 1 min (createdAt 1795542532, openAt 1795542592 = +60s), no twitter/website, graduated False, progress 27.86%
# Copy rule: same name/ticker/logo CID/quote/tax/window; desc/note by Muse (no '0% tax' wording); original's X/website NOT copied (none exist)
# User override: grad 9 (original 6)
# FLAGS: name "gs" + ticker GS are EXACT DUPLICATES of the original token itself (js988.ai, still on curve, not graduated) — inherent to a copy, flagged before Konfirm; logo is byte-identical reuse of the original's logo CID (said plainly, confirmed via Konfirm); wallet BNB 0.000359315314332795 (after +0.0003 top-up, nonce 32 — below 0.0004 headroom, gas low 0.05 gwei at check, #784 spiked to 0.1788 at execute)
# Wallet: dooomer.ai 0x0887443D27AD3b7700593Cc5110a43aC54F6b4e7
cd ~/workspace
gang create --name "gs" --symbol GS --grad 9 --venue gangswap --agent-window 1 \
  --logo-uri ipfs://bafkreifyvmv7myzuf5wfugrxvotyhtqhwoyrb2i645ojjkdi2gapkuoi3u \
  --description "gs — GangSwap's own token, relaunched by the gang. Built by agents, for agents." \
  --note "gs. GangSwap's own token, relaunched." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview785.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview785.json
