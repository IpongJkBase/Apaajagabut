#!/bin/bash
# Launch #758 BOND (BOND) — COPY of twig.ai's 0xa55e95f6367345d391a976173f56f4e77b69b407 — PLAIN, tax 1/1, grad 15, BNB quote, wallet 0x1581 (handle UNKNOWN)
cd ~/workspace
gang create --name "BOND" --symbol BOND --grad 15 \
  --buy-tax 1 --sell-tax 1 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --logo-uri ipfs://bafkreigvogewu3hsdp3qzn5dmoq6xmd6poorsh54rhkhfntzknxr7mhwei \
  --description "BOND — the bond that holds the chain together. Strong hands, steady climb." \
  --note "BOND. Locked in, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview758.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview758.json
