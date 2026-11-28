#!/bin/bash
# superfastcard.ai claims #118-125, one-by-one preview+execute, stop on execute failure
declare -A TOKENS=(
  [118]="0x045DE18B973D7B7fA3940Ae4F23e97e7765daBCD KALSHI"
  [119]="0x52228b9d58270201294857B30B8525860c75ABCD SCISSORS"
  [120]="0x1dA645d69567b7D40A420c8Ed45e106294E5AbcD ganguponly"
  [121]="0x01f0C6d104A3F22d789b5c262FE102a88EE8aBcd UpOnly"
  [122]="0x58a8F838a11E1f2A77a676724fA2dbb65D9FAbCD UPONLY"
  [123]="0xFF51A39b8ba38Ac837FA9367576704F7FB07abCd ABCD491"
  [124]="0x7d5AEB2AE539Dc1B57E825E30401C74aFc2aaBcD PUMPONLY"
  [125]="0xa3Ec7485488df748b7BA9147fe7A4639acEdAbcd ABCD487"
)
for n in 118 119 120 121 122 123 124 125; do
  set -- ${TOKENS[$n]}
  ADDR=$1; SYM=$2
  echo "=== claim #$n $SYM $ADDR ==="
  gang creator-fee --token "$ADDR" --claim --json > "claim${n}-preview.txt" 2>&1
  RID=$(python3 -c "import json;d=json.load(open('claim${n}-preview.txt'));print(d.get('data',d).get('requestId',''))" 2>/dev/null)
  if [ -z "$RID" ]; then
    echo "preview failed/empty for #$n — retrying once"
    sleep 2
    gang creator-fee --token "$ADDR" --claim --json > "claim${n}-preview.txt" 2>&1
    RID=$(python3 -c "import json;d=json.load(open('claim${n}-preview.txt'));print(d.get('data',d).get('requestId',''))" 2>/dev/null)
  fi
  if [ -z "$RID" ]; then echo "PREVIEW FAILED #$n $SYM — STOPPING"; exit 1; fi
  echo "requestId: $RID"
  gang execute --request-id "$RID" --json > "claim${n}-execute.txt" 2>&1
  TXH=$(python3 -c "import json;d=json.load(open('claim${n}-execute.txt'));print(d.get('data',d).get('txHash',''))" 2>/dev/null)
  ST=$(python3 -c "import json;d=json.load(open('claim${n}-execute.txt'));print(d.get('data',d).get('status',''))" 2>/dev/null)
  echo "claim #$n $SYM status=$ST tx=$TXH"
  if [ "$ST" != "BROADCASTED" ] && [ -z "$TXH" ]; then echo "EXECUTE FAILED #$n $SYM — STOPPING"; exit 1; fi
done
echo "ALL 8 CLAIMS BROADCASTED"
