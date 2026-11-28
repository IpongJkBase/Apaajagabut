#!/bin/bash
cd ~/workspace/gang-fee-claim-20261111-2113-ipongrx
extract_rid() {
python3 -c "
import json, re, sys
t = open(sys.argv[1]).read()
try:
    d = json.loads(t)
    rid = d.get('requestId') or (d.get('data') or {}).get('requestId') or ''
    print(rid)
except Exception:
    m = re.search(r'\"requestId\":\s*\"([a-f0-9]+)\"', t)
    print(m.group(1) if m else '')
" "$1"
}
do_claim() {
  local addr="$1" label="$2"
  echo "=== $label $addr ==="
  gang creator-fee --token "$addr" --claim > "joozai-claim-$label-preview.txt" 2>&1
  rid=$(extract_rid "joozai-claim-$label-preview.txt")
  if [ -z "$rid" ]; then
    echo "  preview: NO requestId — retry once"
    sleep 2
    gang creator-fee --token "$addr" --claim > "joozai-claim-$label-preview.txt" 2>&1
    rid=$(extract_rid "joozai-claim-$label-preview.txt")
  fi
  if [ -z "$rid" ]; then echo "  FAILED: no requestId after retry"; return 1; fi
  echo "  requestId: $rid"
  gang execute --request-id "$rid" > "joozai-claim-$label-execute.txt" 2>&1
  txh=$(grep -o '"txHash": "0x[a-fA-F0-9]*"' "joozai-claim-$label-execute.txt" | head -1)
  echo "  $txh"
  [ -n "$txh" ] || { echo "  FAILED execute:"; tail -5 "joozai-claim-$label-execute.txt"; return 1; }
  return 0
}
do_claim 0x38aE5d8C7C17fC6FdBD41F81420298F03e416ec1 BONJOUR451
do_claim 0x237D2a755789E915128955b504B89a3b40CDee58 DR450
do_claim 0x972D7CdB88B30590Cca5480dc1691c5EA2e04d19 NONANG449
do_claim 0xBD97795e7d2B807EAD7655B1CFda3f2bE700624C OFFISHIAL448
do_claim 0x84226aE1427c558cbb4827843e8A8450d6E4a77D ARIGATHANKS447
do_claim 0x38a0a0386e2CdFe21Fc6679F54AF26e567960d6C VIBEECO443
do_claim 0x42b49B3742e875AF521EBE70b2200d7f93F4F9C1 Alamak442
do_claim 0x5cc071f03EdE03901480c60aA2F2f3D6A3E98A5a NONOROTI441
do_claim 0x9350FC12184E8690629ed265e68a92d96F5E6b7E TAIKUCHING440
do_claim 0x406A7c33071c1213a802e701e31e1Fe8E5409D68 FORKS413
echo "ALL DONE"
