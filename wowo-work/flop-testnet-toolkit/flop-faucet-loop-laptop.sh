#!/bin/bash
# FLOP Testnet faucet loop — dari tutorial qlueID/flop-testnet-toolkit
# JALANKAN DI LAPTOP + WIFI RUMAH SENDIRI, BUKAN DI VPS/IP BERSAMA.
# Faucet membatasi per IP: VPS/shared IP biasanya dapat 429 (cooldown 24 jam) atau 503 (antrean penuh).
# Isi <...> dengan datamu sendiri. Seed phrase / password keystore JANGAN pernah dibagikan.
ADDR="<alamat-SS58-kamu>"
KEYSTORE="$HOME/Downloads/<file-keystore-kamu>.json"

MAX_ATTEMPTS=${FLOP_RETRY_MAX:-1000}
INTERVAL=${FLOP_RETRY_INTERVAL:-60}
NONCE=${FLOP_NONCE:?isi nonce awal}

for i in $(seq 1 $MAX_ATTEMPTS); do
  echo "=== PERCOBAAN $i/$MAX_ATTEMPTS ($(date '+%H:%M:%S')) nonce=$NONCE ==="
  OUT=$(flop --network testnet --keystore "$KEYSTORE" --password-env FLOP_PW faucet request "$ADDR" --nonce "$NONCE" 2>&1)
  echo "$OUT" | grep -v "RPC-CORE\|subscribeRuntimeVersion\|API/INIT"
  if ! echo "$OUT" | grep -qi "failed\|error"; then
    echo ">>> KEMUNGKINAN BERHASIL — cek saldo:"
    flop --network testnet balance "$ADDR" 2>/dev/null | tail -3
    echo ">>> Kalau saldo naik ~10 FLOP, tekan Ctrl+C untuk berhenti."
  fi
  NONCE=$((NONCE + 1))
  if [ "$i" -lt "$MAX_ATTEMPTS" ]; then
    echo "Belum. Tunggu ${INTERVAL} detik (nonce berikutnya $NONCE)..."
    sleep $INTERVAL
  fi
done
