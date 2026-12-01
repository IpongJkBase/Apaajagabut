#!/usr/bin/env python3
"""Jual SEMUA token di wallet sniper KECUALI 3 token ini:
  - Gangdotfun (GANGDOTFUN) 0x457bf821dd9d6261542e64c2cc6799526ae53333
  - Criminal (CRIMINAL) 0x857AF31Db37d4c66150025624B66d832cF623333
  - Morin (MORIN) 0xfc654185f0aab9ed4657c6865edaecc1f17a3333

Token lain ikut dijual (v2, 2 Des 2026 — ganti sell-all.py yang
mengecualikan AURA+ dan GANGDOTFUN).

Cara pakai (di Termux, dari folder Apaajagabut):
  1. Matikan dulu bot sniper (Ctrl+C) supaya tidak rebutan nonce.
  2. Preview dulu (tidak menjual apa-apa):
       DRY_RUN=1 python3 sell-all-v2.py
  3. Kalau daftarnya sudah benar, eksekusi:
       export GAMA_SNIPER_KEY='0x...'
       DRY_RUN=0 python3 sell-all-v2.py
  4. Nyalakan lagi bot sniper kalau mau (posisi yang terjual dibersihkan
     otomatis dari daftar bot saat restart).

Keamanan: kunci hanya dibaca dari env GAMA_SNIPER_KEY, tidak pernah dicetak.
Penjualan lewat launchpad sell() (berlaku untuk token curve maupun graduated).
Token yang nilainya ~$0 atau quote-nya gagal di-skip (jualnya pasti revert).
"""

import hashlib, json, os, sys, time, urllib.request, urllib.error

WALLET = "0xB4F86d2fF7F093081b5aa2E300990C464a5a8815"
RPC = "https://sepolia-rpc.giwa.io"
EXPLORER = "https://explorer.gamatiles.com/api/v2/addresses/%s/token-balances" % WALLET
LAUNCHPAD = "0x5A1AEbbF39753a346FA99536fd123ABBBcDb859a"
ROUTER = "0xdce8a69ccacf37017acab812e4f75e5e03b38502"
CHAIN_ID = 91342

# --- token yang TIDAK dijual (hanya 3 ini) ---
EXCLUDE = {
    "0x457bf821dd9d6261542e64c2cc6799526ae53333",  # Gangdotfun (GANGDOTFUN)
    "0x857af31db37d4c66150025624b66d832cf623333",  # Criminal (CRIMINAL)
    "0xfc654185f0aab9ed4657c6865edaecc1f17a3333",  # Morin (MORIN)
}

SEL_SELL = bytes.fromhex("6a272462")
SEL_QUOTE_SELL = bytes.fromhex("d98b2f5c")
SEL_ROUTER_QUOTE_SELL = bytes.fromhex("cc6c7ee2")
DUST_ETH = 0.001  # di bawah ini dianggap ~$0, di-skip (jualnya pasti revert)

def log(msg):
    print("[%s] %s" % (time.strftime("%H:%M:%S"), msg), flush=True)

# ---------------------------------------------------------------- keccak-256 (pure python)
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
        C = [state[x] ^ state[x+5] ^ state[x+10] ^ state[x+15] ^ state[x+20] for x in range(5)]
        D = [C[(x+4) % 5] ^ _rol(C[(x+1) % 5], 1) for x in range(5)]
        state = [state[x+5*y] ^ D[x] for y in range(5) for x in range(5)]
        B = [0]*25
        for x in range(5):
            for y in range(5):
                B[y + 5*((2*x + 3*y) % 5)] = _rol(state[x + 5*y], _R[x][y])
        for x in range(5):
            for y in range(5):
                state[x+5*y] = B[x+5*y] ^ ((~B[(x+1) % 5 + 5*y]) & B[(x+2) % 5 + 5*y])
        state[0] ^= _RC[rnd]
    return state

def keccak_256(data=b''):
    rate = 136
    state = [0]*25
    padded = bytearray(data)
    padded.append(0x01)
    while len(padded) % rate != rate - 1:
        padded.append(0x00)
    padded.append(0x80)
    for off in range(0, len(padded), rate):
        block = padded[off:off+rate]
        for i in range(rate // 8):
            state[i] ^= int.from_bytes(block[i*8:(i+1)*8], 'little')
        state = _keccak_f(state)
    out = b''
    while len(out) < 32:
        for i in range(rate // 8):
            out += state[i].to_bytes(8, 'little')
        if len(out) >= 32:
            break
        state = _keccak_f(state)
    return out[:32]

# ---------------------------------------------------------------- RLP
def _rlp_len(l, offset):
    if l < 56:
        return bytes([offset + l])
    bl = l.to_bytes((l.bit_length()+7)//8, 'big')
    return bytes([offset + 55 + len(bl)]) + bl

def rlp_encode(item):
    if isinstance(item, bytes):
        if len(item) == 1 and item[0] < 0x80:
            return item
        return _rlp_len(len(item), 0x80) + item
    if isinstance(item, int):
        return rlp_encode(b'' if item == 0 else item.to_bytes((item.bit_length()+7)//8, 'big'))
    if isinstance(item, list):
        payload = b''.join(rlp_encode(x) for x in item)
        return _rlp_len(len(payload), 0xc0) + payload
    raise TypeError(type(item))

# ---------------------------------------------------------------- RPC (urllib saja)
def rpc(method, params=None, tries=3):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method,
                       "params": params or []}).encode()
    for i in range(tries):
        try:
            req = urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json",
                                                                 "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                d = json.load(r)
            if "error" in d:
                raise RuntimeError(d["error"])
            return d["result"]
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(1)

def rpc_int(result_hex):
    return int(result_hex, 16)

def get_nonce():
    """Nonce berikutnya, hitung tx yang masih pending juga."""
    try:
        return rpc_int(rpc("eth_getTransactionCount", [WALLET, "pending"]))
    except Exception:
        return rpc_int(rpc("eth_getTransactionCount", [WALLET, "latest"]))

def eth_call(to, data, tries=3):
    for i in range(tries):
        try:
            res = rpc("eth_call", [{"to": to, "data": "0x" + data.hex()}, "latest"], tries=1)
            return bytes.fromhex(res[2:])
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(1)

def u256(b, i):
    return int.from_bytes(b[i*32:(i+1)*32], 'big')

def enc_addr(a):
    return b"\x00" * 12 + bytes.fromhex(a[2:])

def enc_u256(n):
    return int(n).to_bytes(32, 'big')

def chain_quote_sell(token, amount_wei):
    # coba DUA route: launchpad dulu (token curve); kalau revert
    # (token graduated), coba router. eth_call gratis jadi fallback aman.
    try:
        data = SEL_QUOTE_SELL + enc_addr(token) + enc_u256(amount_wei)
        return eth_call(LAUNCHPAD, data)
    except Exception:
        data = SEL_ROUTER_QUOTE_SELL + enc_addr(token) + enc_u256(amount_wei) + enc_addr(WALLET)
        return eth_call(ROUTER, data)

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

# ---------------------------------------------------------------- data
def fetch_balances():
    for i in range(3):
        try:
            req = urllib.request.Request(EXPLORER, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.load(r)
            return d if isinstance(d, list) else d.get("items", [])
        except Exception:
            if i == 2:
                raise
            time.sleep(2)

def eth_usd_price():
    try:
        req = urllib.request.Request("https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd",
                                     headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return float(json.load(r)["ethereum"]["usd"])
    except Exception:
        return None

def main():
    dry = os.environ.get("DRY_RUN", "1") == "1"
    key = os.environ.get("GAMA_SNIPER_KEY", "")
    if not dry and not key:
        log("GAMA_SNIPER_KEY belum di-export — jalankan dulu: export GAMA_SNIPER_KEY='0x...'")
        sys.exit(1)

    log("JUAL SEMUA token di %s, KECUALI GANGDOTFUN, CRIMINAL, MORIN" % WALLET)
    items = fetch_balances()
    log("Token di wallet: %d" % len(items))

    excluded, sellable, dust, noquote = [], [], [], []
    for it in items:
        t = it.get("token", {})
        addr = (t.get("address_hash") or "").lower()
        name = t.get("name") or t.get("symbol") or addr[:10]
        try:
            dec = int(t.get("decimals") or 18)
            bal_raw = int(it.get("value") or 0)
        except Exception:
            continue
        if bal_raw <= 0:
            continue
        if addr in EXCLUDE:
            excluded.append((name, addr))
            continue
        try:
            qs = chain_quote_sell(addr, bal_raw)
            q = u256(qs, 0) / 10**18
        except Exception:
            noquote.append((name, addr, bal_raw / 10**dec))
            continue
        if q < DUST_ETH:
            dust.append((name, addr, q))
            continue
        sellable.append({"name": name, "address": addr, "bal": bal_raw / 10**dec,
                         "bal_raw": bal_raw, "quote": q})
    sellable.sort(key=lambda x: -x["quote"])
    total = sum(s["quote"] for s in sellable)
    px = eth_usd_price()

    log("Tidak dijual (GANGDOTFUN / CRIMINAL / MORIN): %s" % (", ".join(n for n, _ in excluded) if excluded else "-"))
    log("Akan dijual: %d token, perkiraan total ~%.4f ETH%s" % (
        len(sellable), total, (" (~$%.0f)" % (total * px)) if px else ""))
    log("Skip nilai ~$0: %d token | skip quote gagal: %d token" % (len(dust), len(noquote)))
    for i, s in enumerate(sellable, 1):
        log(f"  {i}. {s['name']} — saldo {s['bal']:,.0f}, ~{s['quote']:.4f} ETH")

    if dry:
        log("DRY_RUN — tidak ada yang dijual. Cek daftar di atas, lalu jalankan dengan DRY_RUN=0 untuk eksekusi.")
        return

    bal_eth_before = rpc_int(rpc("eth_getBalance", [WALLET, "latest"])) / 10**18
    ok, fail = 0, 0
    for s in sellable:
        try:
            min_eth = int(s["quote"] * 0.95 * 10**18)
            data = SEL_SELL + enc_addr(s["address"]) + enc_u256(s["bal_raw"]) + enc_u256(min_eth)
            nonce = get_nonce()
            gas_price = rpc_int(rpc("eth_gasPrice", []))
            raw = sign_tx(key, nonce, gas_price, 500_000, LAUNCHPAD, 0, data)
            h = rpc("eth_sendRawTransaction", [raw], tries=1)
            rc = None
            for _ in range(30):
                rc = rpc("eth_getTransactionReceipt", [h], tries=1)
                if rc:
                    break
                time.sleep(1)
            if rc and int(rc["status"], 16) == 1:
                ok += 1
                log("  JUAL OK: %s tx %s... (~%.4f ETH)" % (s["name"], h[:18], s["quote"]))
            else:
                fail += 1
                log("  JUAL GAGAL (revert): %s" % s["name"])
        except Exception as e:
            fail += 1
            log("  JUAL error %s: %s" % (s["name"], e))
    bal_eth_after = rpc_int(rpc("eth_getBalance", [WALLET, "latest"])) / 10**18
    log("SELESAI: terjual %d, gagal %d. Saldo ETH wallet: %.4f -> %.4f (masuk ~%.4f ETH, sudah termasuk gas)" % (
        ok, fail, bal_eth_before, bal_eth_after, bal_eth_after - bal_eth_before))

if __name__ == "__main__":
    main()
