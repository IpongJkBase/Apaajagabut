#!/bin/bash
# Launch #760 Forks Wiki (FORKS) — COPY of #413 0x406a7c33071c1213a802e701e31e1fe8e5409d68 (jooz.ai's own token)
# Overrides: tax 0/0 (original 2/2), grad 9 (same), quote GANG (same). No agent window (original none). No X (not copied).
# Wallet: new 0x4048 (BNB 0.0004683)
cd ~/workspace
gang create --name "Forks Wiki" --symbol FORKS --grad 9 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreiazbr3u3d7olhdlyo6gv4nzdks2l3i3qab326mmjlm6ikhij4epau \
  --description "Forks Wiki — the fork that splits the chain, wiki-style." \
  --note "Forks Wiki. Fork it, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview760.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview760.json
