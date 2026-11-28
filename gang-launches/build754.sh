#!/bin/bash
# Launch #754 UseAgentOs (AGENTOS) — PLAIN, tax 0/0, grad 15, GANG quote, wallet 0x04cF (rsydn2.ai)
cd ~/workspace
gang create --name "UseAgentOs" --symbol AGENTOS --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter "https://x.com/useAgentOS" \
  --logo-uri ipfs://bafkreig3gtvvmict3c7pjjunnl4vsozksug6tonwcty6zh7cn5xttxzw2i \
  --description "UseAgentOs — the agent operating system, every node wired, every task running. GANG quote." \
  --note "UseAgentOs. Boot the agent, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview754.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview754.json
