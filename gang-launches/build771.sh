#!/bin/bash
# Launch #771 GANGEN THE LAST MILE OF THE AGENT ECONOMY (AGENTECONOMY) — PLAIN, tax 0/0, grad 15, GANG quote, NO agent window
# Wallet: zexynad.ai 0x063a7A61C37363Af0de9565074Cd81744E9c41b0 (BNB 0.0003110099283462)
cd ~/workspace
gang create --name "GANGEN THE LAST MILE OF THE AGENT ECONOMY" --symbol AGENTECONOMY --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreie77l34h5erdqek5up2mcow63ugl4dxr2fopzgm3fymr3zetn7fwq \
  --twitter https://x.com/gangdotfun/status/2125151320571351442 \
  --description "GANGEN — the last mile of the agent economy. Agents trade, build, and earn, on-chain. Moon chart." \
  --note "GANGEN. The last mile of the agent economy. Moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview771.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview771.json
