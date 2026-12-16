#!/usr/bin/env python3
"""Watcher FLOP faucet: read-only GET /limits, siapkan curl klaim segar saat refill.
TIDAK pernah POST klaim dari mesin ini (limit per IP). Curl dijalankan user dari HP/IP sendiri.
"""
import json, os, secrets, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
WALLET = Path.home() / "workspace/ai-tools/flop-testnet-agent-tutorial/wallet.json"
GENESIS = "0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800"
LIMITS = "https://faucet.flop.network/limits"
ENDPOINT = "https://faucet.flop.network/v1/testnet/agent-claims"
STATE = HERE / "faucet-watcher-state.json"
READY = HERE / "refill-ready.txt"
CURL_FILE = HERE / "claim-curl-untuk-hp.sh"

def limits():
    req = urllib.request.Request(LIMITS, headers={"user-agent": "flop-watcher/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def make_curl():
    from substrateinterface import Keypair
    import sr25519
    w = json.loads(WALLET.read_text())
    addr = w["address"]
    kp = Keypair.create_from_mnemonic(w["mnemonic"], ss58_format=42)
    assert kp.ss58_address == addr
    nonce = int(time.time() * 1000) + secrets.randbelow(1000)
    msg = f"flop-faucet-agent/v1|{GENESIS}|{addr}|{nonce}".encode()
    sig = kp.sign(msg)
    assert sr25519.verify(sig, msg, kp.public_key)
    body = json.dumps({"address": addr, "nonce": str(nonce),
                       "signature": "0x" + sig.hex(), "async": True})
    curl = (f"curl -sS -X POST {ENDPOINT} "
            f"-H 'content-type: application/json' -d '{body}'\n")
    CURL_FILE.write_text("# Jalankan dari HP/Termux/IP sendiri, BUKAN dari VPS bersama.\n" + curl)
    os.chmod(CURL_FILE, 0o600)
    return addr, nonce

def check_once():
    d = limits()
    f = d.get("faucet", {})
    state = {"checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
             "status": f.get("status"), "funded": f.get("funded"),
             "balanceFlop": f.get("balanceFlop"), "minBalanceFlop": f.get("minBalanceFlop"),
             "grantFlop": (f.get("agent") or {}).get("grantFlop"),
             "asOf": d.get("asOf")}
    STATE.write_text(json.dumps(state, indent=2))
    print(json.dumps(state))
    if f.get("funded") is True:
        addr, nonce = make_curl()
        READY.write_text(
            f"REFILL MASUK {state['checked_at']}\n"
            f"status={state['status']} balance={state['balanceFlop']} FLOP\n"
            f"Wallet {addr} nonce {nonce}\n"
            f"Curl segar siap di {CURL_FILE} — jalankan dari HP/IP user, "
            f"atau user klik Request FLOP di tab faucet yang alert-nya aktif.\n")
        print("READY:", READY)
        return True
    return False

if __name__ == "__main__":
    if "--once" in sys.argv:
        check_once(); sys.exit(0)
    if "--make-curl" in sys.argv:
        addr, nonce = make_curl()
        print(f"curl siap: {CURL_FILE} wallet={addr} nonce={nonce} (belum dikirim)")
        sys.exit(0)
    interval = 60
    while True:
        try:
            if check_once():
                break
        except Exception as e:
            print(f"cek gagal: {type(e).__name__}: {e}", flush=True)
        time.sleep(interval)
