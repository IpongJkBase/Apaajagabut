#!/bin/bash
# Launch #747 boof (BOOF) — PLAIN, tax 1/1, grad 15, BNB quote, wallet 0x5a25
cd ~/workspace
gang create --name "boof" --symbol BOOF --grad 15 \
  --buy-tax 1 --sell-tax 1 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --twitter https://x.com/BOOF \
  --logo-uri ipfs://bafkreih4m3vmwwds3wjagp2hvtsosustu5yei2o7zdzfocsh26yi6wqt2m \
  --description "boof — the hand-drawn blob cat, wide eyes, boof energy. BNB quote." \
  --note "boof. Boof hard, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview747.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview747.json
