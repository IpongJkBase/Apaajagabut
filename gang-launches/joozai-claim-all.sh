#!/bin/bash
# Claim all 15 jooz.ai creator fees, one by one: preview -> execute. Logs everything.
LOG=joozai-claims-2203.log
echo "=== jooz.ai fee claims started $(date -u '+%Y-%m-%d %H:%M:%S UTC') ===" | tee $LOG
declare -a TOKENS=(
"HMPH|0xc6309f0720E177260EaD63837630346fe77C4171|0.000665806328266895 WBNB"
"TIKUS|0x84009F3F10C2D5dfa5f4D1f6c45e36326FFc80Bd|0.000665806328266895 WBNB"
"KOKOK|0xcab9aB4e764cC50e1A6C2e3161EbF06459982E75|0.000399483796960137 WBNB"
"OVERTHING|0xB123067a0fDa7EF048EdC17fB73b936D620dF252|0.000665806328266895 WBNB"
"AGREED|0x0ee110fF26cf0B9AA666e187De2f4955dD2Bb635|0.000693666328266894 WBNB"
"REVENGE|0x737Be4B3ec8ca9fD46849e9C8950F3924129CA18|0.000399483796960137 WBNB"
"HAPPEN|0xF6c25A71A72c32784aDFC1062578A1205e9489B1|0.000266322531306757 WBNB"
"SOLITUDE|0x65806347f12049dA1D60AD366e2F78A2E56c5fa2|0.000665806328266895 WBNB"
"LOOSE5|0x77D48Cf8DA3CC6891684B4Af5E15aad37c5b1212|0.000266322531306757 WBNB"
"TYB|0x8C1c28e77A5467BeD42795d95E75cE7cA12663DA|0.000399483796960137 WBNB"
"Around|0x84E59A6F1cB0d763152E1e8dE77560AB30e6be58|0.000266322531306757 WBNB"
"RESPERCT|0xEf4818F0a6E8aF368BB2837C03328759ab92D6C3|61.232605449592525686 GANG"
"MIAU|0xcB7D9BfE3b8DE4b88fc4eea43FBd26Aca3A4c073|61.274620855623878313 GANG"
"FORKS|0x406A7c33071c1213a802e701e31e1Fe8E5409D68|262.83717837189230022 GANG"
"SFROG|0x1ea9a599Bf2447466508830Ce6265063ce2cEa2e|0.008428341242094111 WBNB"
)
i=0
for entry in "${TOKENS[@]}"; do
  i=$((i+1))
  sym="${entry%%|*}"; rest="${entry#*|}"; addr="${rest%%|*}"; amt="${rest#*|}"
  echo "--- [$i/15] $sym $addr expected $amt ---" | tee -a $LOG
  gang creator-fee --token "$addr" --claim > "claim-${sym}-preview.txt" 2>&1
  rid=$(python3 -c "
import json,sys
try:
    d=json.load(open('claim-${sym}-preview.txt'))
    data=d.get('data',d)
    print(data.get('requestId','') or d.get('requestId',''))
except Exception as e:
    print('')
")
  if [ -z "$rid" ]; then
    echo "[$i/15] $sym PREVIEW FAILED - no requestId. See claim-${sym}-preview.txt" | tee -a $LOG
    tail -5 "claim-${sym}-preview.txt" | tee -a $LOG
    continue
  fi
  echo "[$i/15] $sym requestId $rid" | tee -a $LOG
  gang execute --request-id "$rid" > "claim-${sym}-execute.txt" 2>&1
  python3 -c "
import json
d=json.load(open('claim-${sym}-execute.txt'))
print('[$i/15] $sym execute success:', d.get('success'), '| status:', d.get('status'), '| txHash:', d.get('txHash'))
" | tee -a $LOG
done
echo "=== done $(date -u '+%Y-%m-%d %H:%M:%S UTC') ===" | tee -a $LOG
