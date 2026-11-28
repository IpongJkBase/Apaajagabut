#!/bin/bash
# Launch #751 Trade any size win 10,000 usdt on the table (TAS) — PLAIN, tax 0/0, grad 15, GANG quote, wallet 0x9bc3
cd ~/workspace
gang create --name "Trade any size win 10,000 usdt on the table" --symbol TAS --grad 15 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --twitter "https://x.com/gangdotfun/status/2124726887771418658?a=c4tNXiMKmcgpZfV_ywI&s=19" \
  --logo-uri ipfs://bafkreifhcleaobj6ny4aw4z7anj6v7ogzdplzwc5otk26ijat4tpaxldhy \
  --description "Trade any size win 10,000 usdt on the table — Agent Season is live, the pot is open. GANG quote." \
  --note "Trade any size win 10,000 usdt on the table. Trade any size, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview751.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview751.json
