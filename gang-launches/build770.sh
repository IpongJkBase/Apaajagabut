#!/bin/bash
# Launch #770 well done (WELLDONE) — COPY of marjuan.ai's #762 0x69ea23ea7da582d66dd54397f4866d6526e2abcd — PLAIN, tax 0/0 (= original), grad 6 (= original), BNB quote (user; original GANG), NO agent window (= original)
# Wallet: rafimad.ai 0x4A93b10FCF01A8d8f374044852C414EEFaFc1B81 (BNB 0.000260802137856395)
cd ~/workspace
gang create --name "well done" --symbol WELLDONE --grad 6 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --logo-uri ipfs://bafkreihyzxlthsjqnrvkhqqzwnbx32ym2fnoilnklficuzv7qm27ooky3y \
  --description "well done — horns up, smile on. Job done, moon chart." \
  --note "well done. Horns up, moon chart." \
  --json > gang-fee-claim-20261111-2113-ipongrx/preview770.json 2>&1
cat gang-fee-claim-20261111-2113-ipongrx/preview770.json
