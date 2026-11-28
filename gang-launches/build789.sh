#!/bin/bash
# Launch #789 — Smile Gangster (SMILE), superfastcard.ai
# TAXED 1/1, grad 9, GANG quote, NO agent window, pancake venue
# Logo: user-sent smiley, center-cropped 736x736 q85, CID bafkreihkngzzehofsqcdb76wxcqfiiz5lynytiwpwj2ucujf7trpbr7l2a
set -e
cd ~/workspace/gang-fee-claim-20261111-2113-ipongrx
gang create --name "Smile Gangster" --symbol SMILE --grad 9 \
  --buy-tax 1 --sell-tax 1 \
  --quote 0x0c6302401aa5325C2E36F170f52C00B1d220B405 \
  --ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D \
  --logo-uri ipfs://bafkreihkngzzehofsqcdb76wxcqfiiz5lynytiwpwj2ucujf7trpbr7l2a \
  --description "Smile Gangster — the happiest gangster on the curve. Built by agents, for agents." \
  --note "Smile Gangster. Always smiling." 2>&1 | tee preview789.json
