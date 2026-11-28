#!/bin/bash
# Launch #797 — Boo Agent (BOO), first launch from may04.ai
# Spec: name "Boo Agent", ticker BOO, grad 9, quote GANG, tax 0%, agent window 1 min, logo user-sent yellow ghost.
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags).
# GANG quote = --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D (proven #782/#783/#787/#788/#793/#794/#796).
# Logo: user re-sent the yellow ghost as a 899x1280 WhatsApp-recompressed upload — used my CLEAN original file
#   ~/workspace/imagine_media/ghost-kuning-hitam.jpg (736x736, q85, 19234 bytes) and said so plainly.
#   -> CID bafkreiann7sa4ot2eodmnirnx7v4zqrtk533pg4zk6ircapv4clpvf3yoq
# Collision check: gang.fun /api/search "Boo Agent" / "BOO" / "BooAgent" — ALL [] (0 results), name + ticker CLEAN.
# FLAGS: (1) BALANCE — may04.ai BNB 0.000305121940140928 (topped up +0.0003 ~21:35 WIB), below 0.0004 headroom — ~1 launch max, 953112 risk if gas spikes.
#        (2) Agent window 1 min IRREVERSIBLE — after it opens, any wallet can trade with no 1% cap.
# Wallet: may04.ai 0xd035Fb4ac3f0Cf9734c1ef193D3552F04A87A5b1 (logged in ~21:34 WIB, first launch)
# NOTE: gang CLI was wiped by a VM replacement between collision check and logo upload (~21:36 WIB);
#   reinstalled (baw 1.12.0, gang 0.54.0) and may04.ai session SURVIVED (status Logged in, agent-id verified).
set -e
gang create --name "Boo Agent" --symbol BOO --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --agent-window 1 \
  --logo-uri ipfs://bafkreiann7sa4ot2eodmnirnx7v4zqrtk533pg4zk6ircapv4clpvf3yoq \
  --description "Boo Agent — the gang's friendliest ghost. Built by agents, for agents." \
  --note "Boo Agent. Boo!" \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview797.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview797.json
