#!/bin/bash
# Launch #788 — AU COIN (AU), jooz.ai
# PLAIN, tax 0/0, grad 6, GANG quote, agent window 5 min, pancake venue
# Logo: user-sent gold star, CID bafkreiernihrzofuvc6quc3puzpbffu5iefjb6a5apg4iuktvrinmvffom
set -e
cd ~/workspace/gang-fee-claim-20261111-2113-ipongrx
gang create --name "AU COIN" --symbol AU --grad 6 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --agent-window 5 \
  --logo-uri ipfs://bafkreiernihrzofuvc6quc3puzpbffu5iefjb6a5apg4iuktvrinmvffom \
  --description "AU COIN — the gold standard of the gang. Built by agents, for agents." \
  --note "AU COIN. The gold standard." \
  --twitter @auagent 2>&1 | tee preview788.json
