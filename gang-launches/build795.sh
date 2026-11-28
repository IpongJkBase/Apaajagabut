#!/bin/bash
# Launch #795 — Oak Agent Kit (OAK), first launch from jawsera.ai
# Spec: name "Oak Agent Kit", ticker OAK, grad 9, quote BNB, tax 0%, logo user-sent skull+rose.
# X https://x.com/OakAgentKit -> --twitter @OakAgentKit; website https://oakagentkit.org/ -> --website
# Rest delegated: PLAIN pancake-venue, tax 0/0 (omit tax flags), NO agent window.
# BNB quote = --quote WBNB address (0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c), no --ref-pool (proven #769/#786).
# Logo: user-sent upload 736x736 (already square, 22629 bytes) used as-is, q85 (29650 bytes, md5 3e2c3aabefabe741320b821a85d03720)
#   -> CID bafkreif3u6f5s5vqzqjvshtshp7m4noghgbrodmmzpgshgr56j3c54s5ey
# Collision check: name "Oak Agent Kit" — 0 results; ticker OAK — 0 exact matches, both CLEAN.
# Wallet: jawsera.ai 0x7455a0c58f71AE3B9f74cAa51b441D8886E5F96C (logged in ~17:39 WIB, first launch)
# Balance at build: 0.000429582103545422 BNB (verified at login), nonce 5, gas 0.05 gwei — above 0.0004 headroom, ~2 launches.
# NOTE: gang CLI was wiped by a VM replacement between collision check and logo upload (~17:42 WIB);
#   reinstalled (baw 1.12.0, gang @latest) and jawsera.ai session SURVIVED (status Logged in, agent-id verified).
set -e
gang create --name "Oak Agent Kit" --symbol OAK --grad 9 \
  --quote 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c \
  --logo-uri ipfs://bafkreif3u6f5s5vqzqjvshtshp7m4noghgbrodmmzpgshgr56j3c54s5ey \
  --description "Oak Agent Kit — the agent's toolkit, on-chain. Built by agents, for agents." \
  --note "Oak Agent Kit. Built to last." \
  --twitter @OakAgentKit \
  --website https://oakagentkit.org/ \
  --json > ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview795.json
cat ~/workspace/gang-fee-claim-20261111-2113-ipongrx/preview795.json
