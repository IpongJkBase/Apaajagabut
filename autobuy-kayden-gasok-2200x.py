#!/usr/bin/env python3
"""Auto-buy KAYDEN (gasok.fun) dari dev/sniper wallet — 2200x @ 0,001 ETH tiap 8 detik.

Alokasi total 2,2 ETH (2200 buy x 0,001 ETH), durasi ~4 jam 53 menit.
Token KAYDEN 0x6c4122fBf8a59A800e9068115D529d6513fD5e96 — INI BUKAN tile
KAYDEN Gama (0x2dce...3333); ini deployment terpisah di gasok.fun,
dibuat 2 Des ~02:45 WIB oleh wallet personal user, pool Uniswap V3
0x8c18B9575e954D038D9572131e20e0f8F83648bB (WETH/KAYDEN, fee 1%).

Beli via gasok.fun swapRouter 0x6B1E6A114Ff1Cf1428c376d9b1A9010f051d69A1,
fungsi 0x04e45aaf(tokenIn, tokenOut, fee, recipient, amountIn,
amountOutMinimum, sqrtPriceLimitX96), payable ETH (router wrap ke WETH).
Fungsi ini DIVERIFIKASI dari tx buy asli di on-chain
(0x5a20a58d...: 0,00475484 ETH -> 85.868 KAYDEN) + simulasi live
2 Des ~02:55 WIB: 0,005 ETH -> ~90.178 KAYDEN.
BUKAN launchpad Gama (buy() launchpad revert untuk token ini) dan BUKAN
Moralume (token tidak ada di /api/launches).

Quote via simulasi buy() itu sendiri (eth_call, minOut=0) lalu
minTokensOut dipasang 50% dari hasil simulasi — pola yang sama dengan
autobuy-smug-3eth.py / bot-lite.py (slippage 50%).

SAMA seperti script autobuy lain: hanya butuh Python standar + `ecdsa`
(TANPA web3 — Termux di HP tidak punya web3/eth_abi).
    pip install ecdsa

Cara pakai (di HP, Termux, dari folder repo):
  1. Pastikan GAMA_SNIPER_KEY sudah di-set (export GAMA_SNIPER_KEY='0x...').
     Key TIDAK PERNAH ditulis di file ini / di chat.
  2. Test dulu (tanpa kirim tx):
       DRY_RUN=1 NUM_BUYS=2 INTERVAL_SEC=2 python3 autobuy-kayden-gasok-2200x.py
  3. Jalan live:
       DRY_RUN=0 python3 autobuy-kayden-gasok-2200x.py
  4. Berhenti kapan saja dengan Ctrl+C — progress tersimpan di
     autobuy-kayden-gasok-2200x-state.json, jalan ulang akan lanjut dari buy terakhir.

Per buy 0,001 ETH -> ~18.000 KAYDEN (simulasi live 2 Des 02:55 WIB:
0,005 ETH -> ~90.178 KAYDEN; harga bergerak cepat, jadi total akhir
akan jauh di bawah 2200 x 18.000 = ~40 jt token kalau harga terus naik).
Fee pool 1% ke LP.
Total 2200 buy = 2,2 ETH, durasi ~4 jam 53 menit (2200 x 8 detik).
"""
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

RPC = "https://sepolia-rpc.giwa.io"
CHAIN_ID = 91342
ROUTER = "0x6B1E6A114Ff1Cf1428c376d9b1A9010f051d69A1"  # gasok.fun swapRouter
WETH = "0x4200000000000000000000000000000000000006"
POOL_FEE = 10000  # 1%
TOKEN = os.environ.get("TOKEN", "0x6c4122fBf8a59A800e9068115D529d6513fD5e96")  # KAYDEN (gasok.fun)
TOTAL_ETH = float(os.environ.get("TOTAL_ETH", "2.2"))
NUM_BUYS = int(os.environ.get("NUM_BUYS", "2200"))
INTERVAL_SEC = float(os.environ.get("INTERVAL_SEC", "8"))
BUY_ETH = TOTAL_ETH / NUM_BUYS
DRY_RUN = os.environ.get("DRY_RUN", "1") != "0"
# Alamat pengirim untuk SIMULASI (eth_call) — default wallet sendiri. Diisi
# beda hanya untuk test kering di VM (key dummy tidak punya saldo ETH,
# node GIWA menolak simulasi value dari alamat kosong). Live: kosongkan.
SIM_FROM = os.environ.get("SIM_FROM", "").strip()
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autobuy-kayden-gasok-2200x-state.json")
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autobuy-kayden-gasok-2200x.log")
BUY_SEL = bytes.fromhex("04e45aaf")
WALLET = ""

# ---------------------------------------------------------------- keccak-256 (pure python, disalin dari bot-lite.py)
_MASK64 = (1 << 64) - 1
_RC = [0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
       0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
       0x8000000080008081, 0x8000000000008009, 0x000000000000008A,
       0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
       0x000000008000808B, 0x800000000000008B, 0x8000000000008089,
       0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
       0x000000000000800A, 0x800000008000000A, 0x8000000080008081,
       0x8000000000008080, 0x0000000080000001, 0x8000000080008008]
_R = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61],
      [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]]


def _rol(x, n):
    return ((x << n) | (x >> (64 - n))) & _MASK64


def _keccak_f(state):
    for rnd in range(24):
        C = [state[x] ^ state[x + 5] ^ state[x + 10] ^ state[x + 15] ^ state[x + 20] for x in range(5)]
        D = [C[(x + 4) % 5] ^ _rol(C[(x + 1) % 5], 1) for x in range(5)]
        state = [state[x + 5 * y] ^ D[x] for y in range(5) for x in range(5)]
        B = [0] * 25
        for x in range(5):
            for y in range(5):
                B[y + 5 * ((2 * x + 3 * y) % 5)] = _rol(state[x + 5 * y], _R[x][y])
        for x in range(5):
            for y in range(5):
                state[x + 5 * y] = B[x + 5 * y] ^ ((~B[(x + 1) % 5 + 5 * y]) & B[(x + 2) % 5 + 5 * y])
        state[0] ^= _RC[rnd]
    return state


def keccak_256(data=b''):
    rate = 136
    state = [0] * 25
    padded = bytearray(data)
    padded.append(0x01)
    while len(padded) % rate != rate - 1:
        padded.append(0x00)
    padded.append(0x80)
    for off in range(0, len(padded), rate):
        block = padded[off:off + rate]
        for i in range(rate // 8):
            state[i] ^= int.from_bytes(block[i * 8:(i + 1) * 8], 'little')
        state = _keccak_f(state)
    out = b''
    while len(out) < 32:
        for i in range(rate // 8):
            out += state[i].to_bytes(8, 'little')
        if len(out) >= 32:
            break
        state = _keccak_f(state)
    return out[:32]


# ---------------------------------------------------------------- RLP (disalin dari bot-lite.py)
def _rlp_len(l, offset):
    if l < 56:
        return bytes([offset + l])
    bl = l.to_bytes((l.bit_length() + 7) // 8, 'big')
    return bytes([offset + 55 + len(bl)]) + bl


def rlp_encode(item):
    if isinstance(item, bytes):
        if len(item) == 1 and item[0] < 0x80:
            return item
        return _rlp_len(len(item), 0x80) + item
    if isinstance(item, int):
        return rlp_encode(b'' if item == 0 else item.to_bytes((item.bit_length() + 7) // 8, 'big'))
    if isinstance(item, list):
        payload = b''.join(rlp_encode(x) for x in item)
        return _rlp_len(len(payload), 0xc0) + payload
    raise TypeError(type(item))


# ---------------------------------------------------------------- RPC (urllib saja, disalin dari bot-lite.py)
def rpc(method, params=None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method,
                       "params": params or []}).encode()
    req = urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json",
                                                         "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        d = json.load(r)
    if "error" in d:
        raise RuntimeError(d["error"])
    return d["result"]


def rpc_int(result_hex):
    return int(result_hex, 16)


def get_nonce():
    """Nonce berikutnya, hitung tx yang masih pending juga — supaya tx
    berurutan tidak bentrok nonce."""
    try:
        return rpc_int(rpc("eth_getTransactionCount", [WALLET, "pending"]))
    except Exception:
        return rpc_int(rpc("eth_getTransactionCount", [WALLET, "latest"]))


def enc_addr(a):
    return bytes.fromhex(a[2:].rjust(64, '0'))


def enc_u256(n):
    return int(n).to_bytes(32, 'big')


# ---------------------------------------------------------------- signing (ecdsa, EIP-155, disalin dari bot-lite.py)
def sign_tx(privkey_hex, nonce, gas_price, gas, to, value_wei, data):
    from ecdsa import SigningKey, SECP256k1
    from ecdsa.ellipticcurve import Point
    sk = SigningKey.from_string(bytes.fromhex(privkey_hex[2:] if privkey_hex.startswith("0x") else privkey_hex),
                                curve=SECP256k1)
    curve = SECP256k1
    n, p = curve.order, curve.curve.p()
    G = curve.generator
    unsigned = [nonce, gas_price, gas, bytes.fromhex(to[2:]), value_wei, data, CHAIN_ID, 0, 0]
    digest = keccak_256(rlp_encode(unsigned))
    digest_int = int.from_bytes(digest, 'big')
    sig = sk.sign_digest_deterministic(digest, hashfunc=hashlib.sha256,
                                       sigencode=lambda r, s, o: (r, s))
    r, s = sig
    if s > n // 2:
        s = n - s  # low-s (canonical); recovery id dicari ulang dari s final
    pub = sk.verifying_key.pubkey.point
    r_inv = pow(r, -1, n)
    found = None
    for recid in (0, 1):
        y2 = (pow(r, 3, p) + 7) % p
        y = pow(y2, (p + 1) // 4, p)
        if (y & 1) != recid:
            y = p - y
        R = Point(curve.curve, r, y)
        Q = (-digest_int * r_inv % n) * G + (s * r_inv % n) * R
        if Q == pub:
            found = recid
            break
    assert found is not None, "recovery id tidak ketemu"
    v = CHAIN_ID * 2 + 35 + found
    signed = [nonce, gas_price, gas, bytes.fromhex(to[2:]), value_wei, data, v, r, s]
    return "0x" + rlp_encode(signed).hex()


def address_from_key(privkey_hex):
    from ecdsa import SigningKey, SECP256k1
    sk = SigningKey.from_string(bytes.fromhex(privkey_hex[2:] if privkey_hex.startswith("0x") else privkey_hex),
                                curve=SECP256k1)
    pub = sk.verifying_key.to_string()
    return "0x" + keccak_256(pub)[-20:].hex()


# ---------------------------------------------------------------- helpers autobuy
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


def buy_data(min_out, value_wei):
    """Calldata router buy: 0x04e45aaf(WETH, TOKEN, fee, recipient, amountIn, minOut, 0)."""
    return (BUY_SEL + enc_addr(WETH) + enc_addr(TOKEN) + enc_u256(POOL_FEE)
            + enc_addr(WALLET) + enc_u256(value_wei) + enc_u256(min_out) + enc_u256(0))


def buy_sim(from_addr, value_wei):
    """Quote via simulasi buy() (minOut=0) — kembalikan tokensOut (int)."""
    res = rpc("eth_call", [{"from": from_addr, "to": ROUTER,
                            "value": hex(value_wei), "data": "0x" + buy_data(0, value_wei).hex()}, "latest"])
    return int(res, 16)


def wait_receipt(tx_hash, timeout=60):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            rc = rpc("eth_getTransactionReceipt", [tx_hash])
        except Exception:
            rc = None
        if rc:
            return rc
        time.sleep(2)
    raise RuntimeError(f"receipt tidak muncul setelah {timeout} dtk: {tx_hash}")


def main():
    global WALLET
    key = os.environ.get("GAMA_SNIPER_KEY", "").strip()
    if not key:
        print("GAMA_SNIPER_KEY belum di-set. export GAMA_SNIPER_KEY='0x...' dulu.")
        sys.exit(1)
    WALLET = address_from_key(key)
    sim_from = SIM_FROM if SIM_FROM else WALLET
    buy_wei = int(BUY_ETH * 1e18)
    state = load_state()
    done = int(state.get("buys_done", 0))
    spent = int(state.get("spent_wei", 0))
    tokens = int(state.get("tokens_bought", 0))

    log(f"mode: {'DRY_RUN (simulasi saja, tidak kirim tx)' if DRY_RUN else 'LIVE'}")
    log(f"wallet: {WALLET}")
    log(f"token: {TOKEN} | per buy: {BUY_ETH} ETH | total: {TOTAL_ETH} ETH / {NUM_BUYS} buy / tiap {INTERVAL_SEC:g} dtk")
    log(f"lanjut dari buy ke-{done + 1} (sudah {done} buy, {spent / 1e18:.4f} ETH, {tokens / 1e18:,.0f} token)")

    if not DRY_RUN:
        bal = rpc_int(rpc("eth_getBalance", [WALLET, "latest"])) / 1e18
        need = (NUM_BUYS - done) * BUY_ETH
        log(f"saldo ETH wallet: {bal:.4f} (butuh {need:.4f} + gas)")
        if bal < need + 0.01:
            log("SALDO TIDAK CUKUP — berhenti.")
            return

    fails = 0
    for i in range(done + 1, NUM_BUYS + 1):
        t0 = time.time()
        try:
            tokens_out = buy_sim(sim_from, buy_wei)
            if tokens_out <= 0:
                raise RuntimeError("simulasi buy mengembalikan 0 token")
            min_out = tokens_out // 2
            if DRY_RUN:
                log(f"buy #{i}/{NUM_BUYS}: simulasi {BUY_ETH} ETH -> {tokens_out / 1e18:,.0f} token (minOut {min_out / 1e18:,.0f}) [DRY]")
            else:
                data = buy_data(min_out, buy_wei)
                gas_price = rpc_int(rpc("eth_gasPrice"))
                raw = sign_tx(key, get_nonce(), gas_price, 500_000, ROUTER, buy_wei, data)
                h = rpc("eth_sendRawTransaction", [raw])
                rc = wait_receipt(h)
                if rc.get("status") != "0x1":
                    raise RuntimeError(f"tx gagal (status {rc.get('status')}) hash {h}")
                spent += buy_wei
                tokens += tokens_out
                state.update({"buys_done": i, "spent_wei": spent, "tokens_bought": tokens,
                              "last_buy_at": datetime.now().isoformat()})
                save_state(state)
                log(f"buy #{i}/{NUM_BUYS} OK: {BUY_ETH} ETH -> ~{tokens_out / 1e18:,.0f} token | tx {h[:18]}... | total {spent / 1e18:.4f} ETH, {tokens / 1e18:,.0f} token")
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
