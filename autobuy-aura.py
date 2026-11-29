#!/usr/bin/env python3
"""Auto-buy AURA+ (graduated) dari dev wallet — 500x @ 0,004 ETH tiap 20 detik.

Cara pakai (di HP, Termux, dari folder repo):
  1. Pastikan GAMA_SNIPER_KEY sudah di-set (export GAMA_SNIPER_KEY='0x...').
     Key TIDAK PERNAH ditulis di file ini / di chat.
  2. Test dulu (tanpa kirim tx):
       DRY_RUN=1 NUM_BUYS=2 INTERVAL_SEC=2 python3 autobuy-aura.py
  3. Jalan live:
       DRY_RUN=0 python3 autobuy-aura.py
  4. Berhenti kapan saja dengan Ctrl+C — progress tersimpan di
     autobuy-aura-state.json, jalan ulang akan lanjut dari buy terakhir.

Kenapa quote on-chain tidak dipakai: untuk token graduated, fungsi quote
launchpad (quoteBuy/quoteBuyFor) revert QuoteInPool(). Sebagai gantinya tiap
buy di-quote lewat simulasi buy() itu sendiri (eth_call, minOut=0) lalu
minTokensOut dipasang 50% dari hasil simulasi — pola yang sama dengan
bot-lite.py (slippage 50%).

Per buy 0,004 ETH -> ~7.058 AURA+ (per simulasi 30 Nov 2026, harga
~5,04e-7 ETH/token, pool dex_eth ~21,7). Fee per buy ~11%: 10% creator fee
masuk ke wallet personal (creator AURA+), 1% platform. Dari total 2 ETH,
~0,2 ETH kembali ke wallet personal sebagai creator fee.
Total 500 buy = 2 ETH, durasi ~2 jam 47 menit (500 x 20 detik).
"""
import json
import os
import sys
import time
from datetime import datetime

from eth_abi import encode
from web3 import Web3

RPC = "https://sepolia-rpc.giwa.io"
CHAIN_ID = 91342
LAUNCHPAD = "0x5A1AEbbF39753a346FA99536fd123ABBBcDb859a"
TOKEN = os.environ.get("TOKEN", "0x3918011a9a13691f1d9353f2fa8a75d0d54f3333")  # AURA+
TOTAL_ETH = float(os.environ.get("TOTAL_ETH", "2.0"))
NUM_BUYS = int(os.environ.get("NUM_BUYS", "500"))
INTERVAL_SEC = float(os.environ.get("INTERVAL_SEC", "20"))
BUY_ETH = TOTAL_ETH / NUM_BUYS
DRY_RUN = os.environ.get("DRY_RUN", "1") != "0"
# Alamat pengirim untuk SIMULASI (eth_call) — default wallet sendiri. Diisi
# beda hanya untuk test kering di VM (key dummy tidak punya saldo ETH,
# node GIWA menolak simulasi value dari alamat kosong). Live: kosongkan.
SIM_FROM = os.environ.get("SIM_FROM", "").strip()
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autobuy-aura-state.json")
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autobuy-aura.log")
BUY_SEL = bytes.fromhex("cce7ec13")


def log(msg):
    line = f"[{datetime.now().strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    try:
        with open(LOG_FILE, "a") as f:
            f.write(line + "\n")
    except Exception:
        pass


def load_state():
    if DRY_RUN or not os.path.exists(STATE_FILE):
        return {"buys_done": 0, "spent_wei": 0, "tokens_bought": 0}
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except Exception:
        return {"buys_done": 0, "spent_wei": 0, "tokens_bought": 0}


def save_state(state):
    if DRY_RUN:
        return
    tmp = STATE_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f)
    os.replace(tmp, STATE_FILE)


def main():
    key = os.environ.get("GAMA_SNIPER_KEY", "").strip()
    if not key:
        print("GAMA_SNIPER_KEY belum di-set. export GAMA_SNIPER_KEY='0x...' dulu.")
        sys.exit(1)
    w3 = Web3(Web3.HTTPProvider(RPC, request_kwargs={"headers": {"User-Agent": "Mozilla/5.0"}}))
    acct = w3.eth.account.from_key(key)
    wallet = acct.address
    sim_from = Web3.to_checksum_address(SIM_FROM) if SIM_FROM else wallet
    lp = Web3.to_checksum_address(LAUNCHPAD)
    token = Web3.to_checksum_address(TOKEN)
    buy_wei = int(BUY_ETH * 1e18)
    state = load_state()
    done = int(state.get("buys_done", 0))
    spent = int(state.get("spent_wei", 0))
    tokens = int(state.get("tokens_bought", 0))

    log(f"mode: {'DRY_RUN (simulasi saja, tidak kirim tx)' if DRY_RUN else 'LIVE'}")
    log(f"wallet: {wallet}")
    log(f"token: {TOKEN} | per buy: {BUY_ETH} ETH | total: {TOTAL_ETH} ETH / {NUM_BUYS} buy / tiap {INTERVAL_SEC:g} dtk")
    log(f"lanjut dari buy ke-{done + 1} (sudah {done} buy, {spent / 1e18:.4f} ETH, {tokens / 1e18:,.0f} token)")

    if not DRY_RUN:
        bal = w3.eth.get_balance(wallet) / 1e18
        need = (NUM_BUYS - done) * BUY_ETH
        log(f"saldo ETH wallet: {bal:.4f} (butuh {need:.4f} + gas)")
        if bal < need + 0.01:
            log("SALDO TIDAK CUKUP — berhenti.")
            return

    fails = 0
    for i in range(done + 1, NUM_BUYS + 1):
        t0 = time.time()
        try:
            # 1. quote via simulasi buy() (minOut=0) — quoteBuy revert utk graduated
            sim_data = BUY_SEL + encode(["address", "uint256"], [token, 0])
            sim = w3.eth.call({"from": sim_from, "to": lp, "value": buy_wei, "data": sim_data})
            tokens_out = int.from_bytes(sim, "big")
            if tokens_out <= 0:
                raise RuntimeError("simulasi buy mengembalikan 0 token")
            min_out = tokens_out // 2
            if DRY_RUN:
                log(f"buy #{i}/{NUM_BUYS}: simulasi {BUY_ETH} ETH -> {tokens_out / 1e18:,.0f} token (minOut {min_out / 1e18:,.0f}) [DRY]")
            else:
                data = BUY_SEL + encode(["address", "uint256"], [token, min_out])
                nonce = w3.eth.get_transaction_count(wallet, "pending")
                try:
                    gas = w3.eth.estimate_gas({"from": wallet, "to": lp, "value": buy_wei, "data": data})
                    gas = int(gas * 1.2) + 10000
                except Exception:
                    gas = 500000
                tx = {
                    "from": wallet, "to": lp, "value": buy_wei, "data": data,
                    "nonce": nonce, "gas": gas, "gasPrice": w3.eth.gas_price,
                    "chainId": CHAIN_ID,
                }
                signed = acct.sign_transaction(tx)
                h = w3.eth.send_raw_transaction(signed.raw_transaction)
                rc = w3.eth.wait_for_transaction_receipt(h, timeout=60)
                if rc.get("status") != 1:
                    raise RuntimeError(f"tx gagal (status {rc.get('status')}) hash {h.hex()}")
                spent += buy_wei
                tokens += tokens_out
                state.update({"buys_done": i, "spent_wei": spent, "tokens_bought": tokens,
                              "last_buy_at": datetime.now().isoformat()})
                save_state(state)
                log(f"buy #{i}/{NUM_BUYS} OK: {BUY_ETH} ETH -> ~{tokens_out / 1e18:,.0f} token | tx {h.hex()[:18]}... | total {spent / 1e18:.4f} ETH, {tokens / 1e18:,.0f} token")
            fails = 0
        except KeyboardInterrupt:
            log("Diberhentikan user (Ctrl+C) — progress tersimpan, jalan ulang untuk lanjut.")
            return
        except Exception as e:
            fails += 1
            log(f"buy #{i} GAGAL ({fails}x berturut-turut): {str(e)[:200]}")
            if fails >= 3:
                log("3x gagal berturut-turut — berhenti. Cek RPC/saldo, lalu jalan ulang untuk lanjut.")
                return
        if i < NUM_BUYS:
            wait = INTERVAL_SEC - (time.time() - t0)
            if wait > 0:
                time.sleep(wait)
    log(f"SELESAI — {NUM_BUYS} buy, total {spent / 1e18:.4f} ETH -> {tokens / 1e18:,.0f} token.")


if __name__ == "__main__":
    main()
