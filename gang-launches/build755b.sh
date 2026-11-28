#!/bin/bash
# Launch #755 Agent ID (AI) REBUILD — PLAIN, tax 0/0, grad 15, GANG quote, wallet 0x4e1a (NEW, unnamed)
# First preview (requestId 578b4154c20d494cbfde209fa448ae01, tokenIfNext 0x7422...abcd) EXPIRED unexecuted on binanceagenticw.ai — rebuild on new wallet, token will differ.
cd ~/workspace
gang create --name "Agent ID" --symbol AI --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter "https://x.com/AgentIDAI_MEME" \
  --logo-uri ipfs://bafkreiealksiiabw3xf2tsqbdukywsdxauzpwvt5i3wa5akl3atn3maiga \
  --description "Agent ID — the one and only AI agent identity card, gold on black, orbiting the chain. GANG quote." \
  --note "Agent ID. One and only, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview755b.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview755b.json
