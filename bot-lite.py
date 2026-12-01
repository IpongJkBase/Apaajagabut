#!/usr/bin/env python3
"""
Gama sniper bot — VERSI LITE (untuk HP / Termux).
SAMA dengan bot.py, tapi TANPA web3: hanya butuh Python standar + `ecdsa`
(pure Python, tanpa compiler). Cocok untuk Termux di Android.

Aturan (sama seperti bot.py):
  - Beli di DETIK KE-2 setelah launch (pajak snipe 3%)
  - 0.15 ETH per beli, tanpa batas anggaran — beli terus sampai saldo
    habis (berhenti beli kalau saldo < 0.16 ETH, sisakan 0.01 ETH buat gas jual)
  - Hanya beli token dengan creator fee <= 5% (buy tax max 5%)
  - Skip token kalau creator sudah pegang > 2% supply saat beli (dev buy)
  - TP 70% HIDUP: jual 70% saat nilai posisi >= 0.8 ETH, sisakan 30%;
    CL MATI (1 Des); token buatan sendiri di-skip

Deteksi launch LANGSUNG dari chain (event TokenCreated, ~1 detik).
API gamatiles.com hanya cadangan + pantau harga jual.

Install di Termux:
  pkg install python git
  pip install ecdsa
  git clone https://github.com/IpongJkBase/Apaajagabut.git
  cd Apaajagabut/gama-sniper-bot

Jalankan:
  export GAMA_SNIPER_KEY='0x...'   # private key wallet bot (JANGAN di-chat)
  python3 bot-lite.py               # dry-run default ON (tidak ada tx)
  DRY_RUN=0 python3 bot-lite.py     # LIVE

Supaya bot tidak mati saat HP tidur:
  termux-wake-lock
  (dan matikan optimasi baterai untuk Termux di Pengaturan Android)
"""
import hashlib, json, os, sys, time, urllib.request, urllib.error

# ---------------------------------------------------------------- config
RPC = "https://sepolia-rpc.giwa.io"
LAUNCHPAD = "0x5A1AEbbF39753a346FA99536fd123ABBBcDb859a"
ROUTER = "0xdce8a69ccacf37017acab812e4f75e5e03b38502"   # router pool (quote token graduated)
API = "https://gamatiles.com/api/tokens?limit=100&sort=createdAt&order=desc"
WALLET = "0xB4F86d2fF7F093081b5aa2E300990C464a5a8815"   # wallet bot (user)
SKIP_CREATORS = {
    WALLET.lower(),
    "0x0bf6af64903f8627d557ffb6d8d4d93019e9bbdb",  # wallet utama user (IpongJk)
}
BLACKLIST_CREATORS = {
    "0xbf4856913226944af3ef81ab0a48a81f535e2bf2",  # blacklist user (29 Nov 2026)
    "0xc25570c73f68464c55d05892876c971e64510701",  # blacklist user (29 Nov 2026)
    "0x400ab21cbbfe4ca7525fb7ee6ad176c0975683de",  # blacklist user (29 Nov 2026)
    "0x1c43025775d520db633f3be8698802fadca5bf25",  # blacklist user (29 Nov 2026)
    "0xbeef54577f15f5ad20d055872f52440cb859529e",  # blacklist user (29 Nov 2026)
    "0xd8a9d2b0abdbab6beea6c6f9b1b7403fa6096ee2",  # blacklist user (29 Nov 2026)
    "0xb911378e90b150d559ddeb657c67eac94328801d",  # blacklist user (29 Nov 2026)
    "0xd69dc0365987ec4a8095d1676e021a6d3d19358a",  # blacklist user (29 Nov 2026)
    "0xc9e05ad468d2f3faecd9976934662a0f38a8b331",  # blacklist user (29 Nov 2026)
}
BUY_ETH = 0.15           # ETH per beli (1 Des: user minta 0.15)
MAX_CREATOR_FEE_BPS = 500  # beli hanya token dengan creator fee <= 5% (buy tax max 5%)
DEV_MAX_HOLD_PCT = 2.0  # jangan beli kalau creator sudah pegang > 2% supply (20 jt token) saat beli — dev buy, risiko dump (DODOTFUN 25%, KOPI 35%); 0 = filter mati
BUY_AT_ELAPSED = 2       # beli saat token berumur N detik (pajak snipe 3%)
SELL_TARGET_ETH = 0.8    # jual TP_SELL_PCT saat nilai posisi >= ini (1 Des: user minta 0.8 ETH)
TP_SELL_PCT = 70           # % posisi yang dijual saat TP kena (30 Nov: user minta 70%)
STOP_LOSS_USD = 90.0  # auto cut-loss: jual SEMUA saat rugi posisi > ini (USD) dari nilai masuk; None = mati
AUTO_TP = True     # TP 70% @ 0.8 ETH hidup (1 Des: user minta)
AUTO_CL = False    # CL mati (1 Des: user minta gaada TP/SL)
TOTAL_BUDGET_ETH = None  # None = tanpa batas — beli terus sampai saldo habis (cadangan gas 0.01 ETH)
GAS_RESERVE_ETH = 0.01    # sisa saldo minimum agar jual tetap bisa bayar gas
POLL_S = 0.7             # interval pantau token baru
CHAIN_ID = 91342
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")

# Selector & topic (sudah diverifikasi sama dengan web3):
SEL_BUY = bytes.fromhex("cce7ec13")
SEL_SELL = bytes.fromhex("6a272462")
SEL_QUOTE_BUY_FOR = bytes.fromhex("1eef969c")
SEL_QUOTE_SELL = bytes.fromhex("d98b2f5c")
SEL_ROUTER_QUOTE_SELL = bytes.fromhex("cc6c7ee2")
SEL_CREATOR_FEES = bytes.fromhex("9016af09")
SEL_SNIPE_TAX = bytes.fromhex("e6829fb0")
SEL_TRADE_FEE = bytes.fromhex("5faad8c5")
SEL_CURVES = bytes.fromhex("2cc3dc6e")
SEL_BALANCE_OF = bytes.fromhex("70a08231")
TOPIC_TOKEN_CREATED = "0x7073be125de4e2e7c98f6b818d7d0ff8fbc71384e2a45c83d54c8ffcb0c3912e"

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
    berurutan (mis. banyak CL sekaligus) tidak bentrok nonce."""
    try:
        return rpc_int(rpc("eth_getTransactionCount", [WALLET, "pending"]))
    except Exception:
        return rpc_int(rpc("eth_getTransactionCount", [WALLET, "latest"]))

def eth_call(to, data):
    res = rpc("eth_call", [{"to": to, "data": "0x" + data.hex()}, "latest"])
    return bytes.fromhex(res[2:])

def u256(b, i):
    return int.from_bytes(b[i*32:(i+1)*32], 'big')

def enc_addr(a):
    return bytes.fromhex(a[2:].rjust(64, '0'))

def enc_u256(n):
    return int(n).to_bytes(32, 'big')

# ---------------------------------------------------------------- signing (ecdsa, EIP-155)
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
    # RFC6979 deterministic (r, s); paksa low-s
    sig = sk.sign_digest_deterministic(digest, hashfunc=hashlib.sha256,
                                       sigencode=lambda r, s, o: (r, s))
    r, s = sig
    if s > n // 2:
        s = n - s  # low-s (canonical); recovery id dicari ulang dari s final
    # cari recovery id yang cocok dengan pubkey wallet (dari s final)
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

# ---------------------------------------------------------------- helpers
def snipe_bps(elapsed_s):
    if elapsed_s <= 0: return 9900
    return {1: 2500, 2: 300, 3: 40, 4: 5}.get(elapsed_s, 0)

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)

def fetch_tokens():
    req = urllib.request.Request(API, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)

def load_state():
    if os.path.exists(STATE_FILE):
        return json.load(open(STATE_FILE))
    return {"spent_eth": 0.0, "bought": [], "positions": []}

def save_state(s):
    tmp = STATE_FILE + ".tmp"
    json.dump(s, open(tmp, "w"), indent=1)
    os.replace(tmp, STATE_FILE)

def quote_buy(virt_eth, virt_tok, value_eth, total_bps):
    fee = value_eth * total_bps / 10000
    eth_in = value_eth - fee
    if eth_in <= 0: return 0.0
    return virt_tok * eth_in / (virt_eth + eth_in)

def quote_sell(virt_eth, virt_tok, real_eth, amount_tok, fee_bps):
    gross = virt_eth * amount_tok / (virt_tok + amount_tok)
    gross = min(gross, real_eth)
    return gross * (1 - fee_bps / 10000)

_ETH_USD = {"price": None, "at": 0.0}

def eth_usd_price():
    """Harga ETH/USD dari CoinGecko, cache 300 detik. None kalau belum pernah sukses."""
    now = time.time()
    if _ETH_USD["price"] is not None and now - _ETH_USD["at"] < 300:
        return _ETH_USD["price"]
    try:
        req = urllib.request.Request("https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as r:
            px = float(json.load(r)["ethereum"]["usd"])
        _ETH_USD["price"] = px
        _ETH_USD["at"] = now
        return px
    except Exception:
        return _ETH_USD["price"]

def decode_token_created(lg):
    """Decode log TokenCreated -> dict token."""
    topics = lg["topics"]
    token = "0x" + topics[1][-40:]
    creator = "0x" + topics[2][-40:]
    data = bytes.fromhex(lg["data"][2:])
    def read_str(off):
        ln = int.from_bytes(data[off:off+32], 'big')
        return data[off+32:off+32+ln].decode('utf-8', 'replace')
    name = read_str(int.from_bytes(data[0:32], 'big'))
    symbol = read_str(int.from_bytes(data[32:64], 'big'))
    virt_eth = int.from_bytes(data[128:160], 'big') / 10**18
    virt_tok = int.from_bytes(data[160:192], 'big') / 10**18
    return {"address": token, "name": name, "symbol": symbol, "creator": creator,
            "virtual_eth": virt_eth, "virtual_token": virt_tok, "creator_fee_bps": None}

def main():
    dry = os.environ.get("DRY_RUN", "1") != "0"
    key = os.environ.get("GAMA_SNIPER_KEY", "")
    wallet = WALLET.lower()
    state = load_state()
    spent = state["spent_eth"]
    bought = set(a.lower() for a in state["bought"])
    positions = state["positions"]
    quote_fail_logged = {}  # token -> waktu terakhir log "quote gagal" (throttle 60 dtk)
    # --- rekonsiliasi posisi dengan saldo on-chain (perbaiki catatan jumlah
    # yang pernah terbaca 0 karena RPC tertinggal satu blok) ---
    _changed = False
    for _p in list(positions):
        try:
            _bal = u256(eth_call(_p["token"], SEL_BALANCE_OF + enc_addr(WALLET)), 0) / 10**18
        except Exception:
            continue
        if _bal > 0 and abs(_bal - float(_p.get("amount") or 0)) > 1:
            log(f"  koreksi posisi {_p.get('name')}: {float(_p.get('amount') or 0):,.0f} -> {_bal:,.0f}")
            _p["amount"] = _bal
            _changed = True
        elif _bal <= 0 and float(_p.get("amount") or 0) <= 0:
            positions.remove(_p)
            _changed = True
    if _changed:
        state["positions"] = positions
        save_state(state)
    _budget = "tanpa batas" if TOTAL_BUDGET_ETH is None else f"{TOTAL_BUDGET_ETH} ETH"
    log(f"DRY_RUN={dry}  wallet={WALLET}  beli di detik {BUY_AT_ELAPSED}  maxFee<={MAX_CREATOR_FEE_BPS / 100:.0f}%  spent={spent:.3f}/{_budget}  posisi terbuka={len(positions)}" + (f"  CL=-${STOP_LOSS_USD:.0f}" if (STOP_LOSS_USD is not None and AUTO_CL) else ""))
    _tp_on = AUTO_TP
    _cl_on = AUTO_CL and STOP_LOSS_USD is not None
    if _tp_on and _cl_on:
        log("  mode: beli + auto-sell (TP %d%% / CL -$%.0f)" % (TP_SELL_PCT, STOP_LOSS_USD))
    elif _cl_on:
        log("  mode: beli + CL -$%.0f saja (TP manual)" % STOP_LOSS_USD)
    elif _tp_on:
        log("  mode: beli + TP %d%% saja (tanpa CL)" % TP_SELL_PCT)
    else:
        log("  mode: BELI SAJA — tidak ada auto-sell, jual manual (mis. sell-all.py)")
    _px0 = eth_usd_price() if AUTO_CL else None
    if _px0 and STOP_LOSS_USD is not None and AUTO_CL:
        log(f"  harga ETH ${_px0:,.0f} (CoinGecko) — CL -${STOP_LOSS_USD:.0f} = {STOP_LOSS_USD / _px0:.4f} ETH dari nilai masuk")
    if not dry:
        assert key, "GAMA_SNIPER_KEY belum di-set"
        assert address_from_key(key).lower() == wallet, "key bukan wallet bot!"
        bal = rpc_int(rpc("eth_getBalance", [WALLET, "latest"])) / 10**18
        log(f"Saldo wallet: {bal:.4f} ETH")
        assert bal >= BUY_ETH + 0.01, "saldo kurang dari 0.15 ETH — isi dulu walletnya"
    try:
        trade_fee_bps = u256(eth_call(LAUNCHPAD, SEL_TRADE_FEE), 0)
    except Exception:
        trade_fee_bps = 100

    def chain_quote_buy(token, value_wei):
        data = SEL_QUOTE_BUY_FOR + enc_addr(token) + enc_u256(value_wei) + enc_addr(WALLET)
        return eth_call(LAUNCHPAD, data)

    def chain_quote_sell(token, amount_wei):
        # coba DUA route: launchpad dulu (token curve); kalau revert
        # (token graduated), coba router. eth_call gratis jadi fallback aman.
        try:
            data = SEL_QUOTE_SELL + enc_addr(token) + enc_u256(amount_wei)
            return eth_call(LAUNCHPAD, data)
        except Exception:
            data = SEL_ROUTER_QUOTE_SELL + enc_addr(token) + enc_u256(amount_wei) + enc_addr(WALLET)
            return eth_call(ROUTER, data)

    def do_buy(t):
        nonlocal spent
        addr = t["address"].lower()
        if addr in bought:
            return
        creator = (t.get("creator") or "").lower()
        if creator in SKIP_CREATORS:
            log(f"SKIP {t.get('name')} {t['address'][:10]}... (buatan sendiri)")
            return
        if creator in BLACKLIST_CREATORS:
            log(f"SKIP {t.get('name')} {t['address'][:10]}... (creator di-blacklist)")
            return
        if TOTAL_BUDGET_ETH is not None and spent + BUY_ETH > TOTAL_BUDGET_ETH:
            log(f"Anggaran habis ({spent:.2f}/{TOTAL_BUDGET_ETH} ETH) — berhenti beli")
            return
        # tanpa batas: cek saldo on-chain sebelum beli — berhenti kalau
        # saldo kurang dari harga beli + cadangan gas (agar jual tetap jalan)
        try:
            _bal = rpc_int(rpc("eth_getBalance", [WALLET, "latest"])) / 10**18
        except Exception:
            _bal = None
        if _bal is not None and _bal < BUY_ETH + GAS_RESERVE_ETH:
            log(f"Saldo wallet {_bal:.4f} ETH < {BUY_ETH + GAS_RESERVE_ETH} ETH — berhenti beli (saldo habis)")
            return
        # pastikan token ini benar-benar dikenal launchpad: API kadang
        # menampilkan token yang bukan tile launchpad (alamat tidak berakhir
        # 3333, tidak ada event TokenCreated) — beli token seperti itu
        # pasti revert UnknownToken (terbukti di GPEPE 23:22:24)
        try:
            _cv = eth_call(LAUNCHPAD, SEL_CURVES + enc_addr(t["address"]))
            if _cv[12:32] == bytes(20):
                log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (tidak dikenal launchpad)")
                bought.add(addr)
                return
            _creator_onchain = "0x" + _cv[12:32].hex()
            if _creator_onchain in BLACKLIST_CREATORS:
                log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (creator di-blacklist, on-chain)")
                return
            # dev-buy filter: saldo creator on-chain saat mau beli — normalnya
            # creator pegang 0–1,4% supply; dev buy langsung kelihatan besar
            try:
                _dev_bal_b = eth_call(t["address"], SEL_BALANCE_OF + enc_addr(_creator_onchain))
                _dev_bal = u256(_dev_bal_b, 0) / 10**18
                if DEV_MAX_HOLD_PCT > 0 and _dev_bal > DEV_MAX_HOLD_PCT / 100 * 1_000_000_000:
                    log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (dev buy: creator pegang {_dev_bal:,.0f} token = {_dev_bal / 10**7:.1f}% supply)")
                    return
            except Exception:
                pass  # balance tidak terbaca — jangan blokir beli
        except Exception:
            pass
        elapsed = max(0, int(time.time()) - int(t["created_at"]))
        if t.get("creator_fee_bps") is None:
            try:
                cf = eth_call(LAUNCHPAD, SEL_CREATOR_FEES + enc_addr(t["address"]))
                t["creator_fee_bps"] = u256(cf, 1)
            except Exception:
                t["creator_fee_bps"] = 0
        if int(t.get("creator_fee_bps") or 0) > MAX_CREATOR_FEE_BPS:
            log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (creator fee {int(t['creator_fee_bps']) / 100:.1f}% > {MAX_CREATOR_FEE_BPS / 100:.0f}%)")
            return
        try:
            sn = eth_call(LAUNCHPAD, SEL_SNIPE_TAX + enc_addr(t["address"]) + enc_addr(WALLET))
            snipe = u256(sn, 0)
        except Exception:
            snipe = snipe_bps(elapsed)
        total_bps = trade_fee_bps + int(t.get("creator_fee_bps") or 0) + snipe
        exp = quote_buy(float(t["virtual_eth"]), float(t["virtual_token"]), BUY_ETH, total_bps)
        try:
            q = chain_quote_buy(t["address"], int(BUY_ETH * 10**18))
            if u256(q, 0) > 0:
                exp = u256(q, 0) / 10**18
        except Exception:
            pass
        min_out = int(exp * 0.5)
        log(f"BELI {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... elapsed~{elapsed}s pajak~{total_bps/100:.1f}% perkiraan token {exp:,.0f}")
        if dry:
            log(f"  [DRY] beli {BUY_ETH} ETH, minOut {min_out:,.0f}")
            bought.add(addr)
            return
        try:
            data = SEL_BUY + enc_addr(t["address"]) + enc_u256(min_out)
            nonce = get_nonce()
            gas_price = rpc_int(rpc("eth_gasPrice", []))
            raw = sign_tx(key, nonce, gas_price, 500_000, LAUNCHPAD, int(BUY_ETH * 10**18), data)
            h = rpc("eth_sendRawTransaction", [raw])
            log(f"  buy tx {h} — menunggu...")
            for _ in range(30):
                rc = rpc("eth_getTransactionReceipt", [h])
                if rc:
                    break
                time.sleep(1)
            if not rc or int(rc["status"], 16) != 1:
                log("  buy GAGAL (revert)")
                return
            # baca saldo — ulang beberapa kali karena RPC bisa mengembalikan
            # state yang tertinggal satu blok (pernah terbaca 0 padahal token sudah masuk)
            amt = 0.0
            for _try in range(6):
                try:
                    bal_b = eth_call(t["address"], SEL_BALANCE_OF + enc_addr(WALLET))
                    amt = u256(bal_b, 0) / 10**18
                except Exception:
                    amt = 0.0
                if amt > 0:
                    break
                time.sleep(1)
            if amt <= 0:
                log(f"  peringatan: saldo {t.get('symbol')} terbaca 0 — pakai perkiraan quote {exp:,.0f} (dikoreksi otomatis saat restart)")
                amt = exp
            spent += BUY_ETH
            bought.add(addr)
            # nilai masuk posisi (dipakai cut-loss): nilai token saat beli,
            # bukan 0.15 ETH — supaya fee beli (snipe+platform+creator) tidak
            # dihitung sebagai rugi
            entry_eth = None
            try:
                entry_eth = quote_sell(float(t["virtual_eth"]), float(t["virtual_token"]),
                                       float(t["real_eth"]), amt,
                                       trade_fee_bps + int(t.get("creator_fee_bps") or 0))
            except Exception:
                entry_eth = None
            positions.append({"token": t["address"], "name": t.get("name"), "amount": amt, "bought_at": int(time.time()), "entry_eth": entry_eth})
            state.update({"spent_eth": spent, "bought": sorted(bought), "positions": positions})
            save_state(state)
            log(f"  BELI OK: {amt:,.0f} {t.get('symbol')} (spent {spent:.2f}/{TOTAL_BUDGET_ETH} ETH)")
        except Exception as e:
            log(f"  buy error: {e}")

    seen = set()
    last_created = 0
    pending = []
    queued = set()
    first_poll = True
    last_block = None
    for _try in range(10):
        try:
            last_block = rpc_int(rpc("eth_blockNumber", []))
            break
        except Exception as e:
            log(f"  RPC blok awal gagal ({e}) — coba lagi...")
            time.sleep(2)
    if last_block is None:
        raise RuntimeError("RPC tidak bisa dijangkau saat start")
    block_ts = {}
    while True:
        # --- deteksi on-chain (UTAMA, ~1 detik): event TokenCreated ---
        try:
            latest = rpc_int(rpc("eth_blockNumber", []))
            if latest > last_block:
                logs = rpc("eth_getLogs", [{"fromBlock": hex(last_block + 1), "toBlock": hex(latest),
                                            "address": LAUNCHPAD, "topics": [TOPIC_TOKEN_CREATED]}])
                for lg in logs:
                    t = decode_token_created(lg)
                    addr = t["address"].lower()
                    if addr in seen:
                        continue
                    seen.add(addr)
                    bnum = int(lg["blockNumber"], 16)
                    if bnum not in block_ts:
                        block_ts[bnum] = int(rpc("eth_getBlockByNumber", [hex(bnum), False])["timestamp"], 16)
                    ts = block_ts[bnum]
                    t["created_at"] = ts
                    elapsed = int(time.time()) - ts
                    if elapsed < BUY_AT_ELAPSED:
                        if addr not in queued:
                            queued.add(addr)
                            pending.append((ts + BUY_AT_ELAPSED, t))
                            log(f"BARU (chain) {t['name']} ({t['symbol']}) — antre beli di detik {BUY_AT_ELAPSED}")
                    else:
                        do_buy(t)
                last_block = latest
        except Exception as e:
            log(f"chain poll gagal: {e}")
        # --- API sebagai cadangan + data harga jual ---
        try:
            toks = fetch_tokens()
        except Exception as e:
            log(f"API gagal: {e} — coba lagi")
            time.sleep(2)
            continue
        if first_poll:
            for t in toks:
                seen.add(t["address"].lower())
                last_created = max(last_created, int(t.get("created_at") or 0))
            first_poll = False
            log(f"Baseline: {len(seen)} token terbaru sudah ada — hanya beli yang LAUNCH SETELAH ini")
            time.sleep(POLL_S)
            continue
        by_addr = {}
        for t in toks:
            by_addr[t["address"].lower()] = t
            if t["address"].lower() not in seen:
                seen.add(t["address"].lower())
                if t.get("created_at", 0) > last_created:
                    last_created = t["created_at"]
                    elapsed = max(0, int(time.time()) - int(t["created_at"]))
                    if elapsed < BUY_AT_ELAPSED:
                        if t["address"].lower() not in queued:
                            queued.add(t["address"].lower())
                            pending.append((int(t["created_at"]) + BUY_AT_ELAPSED, t))
                            log(f"BARU {t.get('name')} ({t.get('symbol')}) — antre beli di detik {BUY_AT_ELAPSED}")
                    else:
                        do_buy(t)
        now = time.time()
        ready = [p for p in pending if p[0] <= now]
        pending = [p for p in pending if p[0] > now]
        for _, t in ready:
            fresh = by_addr.get(t["address"].lower())
            do_buy(fresh if fresh else t)
        px = eth_usd_price() if AUTO_CL else None  # harga ETH buat hitung rugi USD (cut-loss); cache 300 dtk
        # --- cek posisi: jual TP_SELL_PCT saat nilai >= 0.8 ETH, sisakan sisanya ---
        # (AUTO_TP=False: TP di-skip, hanya CL yang jalan; keduanya False = loop tidak jalan)
        for p in (list(positions) if (AUTO_TP or AUTO_CL) else []):
            if p.get("trimmed"):
                continue
            t = by_addr.get(p["token"].lower())
            q = None
            bal = None
            try:
                bal_b = eth_call(p["token"], SEL_BALANCE_OF + enc_addr(WALLET))
                bal = u256(bal_b, 0)
            except Exception:
                pass
            if bal == 0:
                # saldo sudah 0 (token terjual di tempat lain / posisi basi):
                # hapus dari daftar — quote jual amount 0 selalu revert di kedua route
                positions.remove(p)
                state["positions"] = positions
                save_state(state)
                log(f"  {p['name']}: saldo 0 — posisi basi dihapus dari daftar")
                continue
            if bal is not None:
                try:
                    qs = chain_quote_sell(p["token"], bal)
                    q = u256(qs, 0) / 10**18
                except Exception:
                    pass
            if q is None and t:
                try:
                    fee_bps = 100 + int(t.get("creator_fee_bps") or 0)
                    q = quote_sell(float(t["virtual_eth"]), float(t["virtual_token"]),
                                   float(t["real_eth"]), p["amount"], fee_bps)
                except Exception:
                    continue
            if q is None:
                _now = time.time()
                _last = quote_fail_logged.get(p["token"].lower(), 0)
                if _now - _last > 300:
                    quote_fail_logged[p["token"].lower()] = _now
                    log(f"  quote gagal {p['name']} — harga jual tidak bisa dicek (coba lagi nanti)")
                continue
            if q < SELL_TARGET_ETH:
                # --- CL: rugi > $90 dari nilai masuk -> jual SEMUA ---
                if AUTO_CL and STOP_LOSS_USD is not None and px is not None:
                    entry = float(p.get("entry_eth") or BUY_ETH)
                    loss_usd = (entry - q) * px
                    if loss_usd > STOP_LOSS_USD:
                        # posisi sudah tidak bernilai (~$0): tidak ada yang bisa
                        # diselamatkan — hapus dari daftar tanpa coba jual
                        # (token tetap di wallet), supaya tidak spam error
                        if q < 0.001:
                            positions.remove(p)
                            state["positions"] = positions
                            save_state(state)
                            log(f"CL {p['name']}: nilai ~${q * px:.2f} (~0) — posisi dihapus dari daftar, token tetap di wallet")
                            continue
                        # CL gagal sebelumnya: tunggu 10 menit sebelum coba lagi
                        if p.get("cl_fail_at") and time.time() - p["cl_fail_at"] < 600:
                            continue
                        log(f"CL {p['name']}: rugi ~${loss_usd:.0f} > ${STOP_LOSS_USD:.0f} (nilai ~{q:.3f} ETH, masuk ~{entry:.3f} ETH)")
                        if dry:
                            log("  [DRY] akan CL (jual semua)")
                            continue
                        try:
                            bal_b = eth_call(p["token"], SEL_BALANCE_OF + enc_addr(WALLET))
                            bal = u256(bal_b, 0)
                            min_eth = int(q * 0.95 * 10**18)
                            data = SEL_SELL + enc_addr(p["token"]) + enc_u256(bal) + enc_u256(min_eth)
                            nonce = get_nonce()
                            gas_price = rpc_int(rpc("eth_gasPrice", []))
                            raw = sign_tx(key, nonce, gas_price, 500_000, LAUNCHPAD, 0, data)
                            h = rpc("eth_sendRawTransaction", [raw])
                            rc = None
                            for _ in range(30):
                                rc = rpc("eth_getTransactionReceipt", [h])
                                if rc:
                                    break
                                time.sleep(1)
                            if rc and int(rc["status"], 16) == 1:
                                positions.remove(p)
                                state["positions"] = positions
                                save_state(state)
                                log(f"  CL OK tx {h[:18]}... — posisi {p['name']} ditutup")
                            else:
                                log("  CL GAGAL (revert) — coba lagi 10 menit lagi")
                                p["cl_fail_at"] = time.time()
                                state["positions"] = positions
                                save_state(state)
                        except Exception as e:
                            log(f"  CL error: {e} — coba lagi 10 menit lagi")
                            p["cl_fail_at"] = time.time()
                            state["positions"] = positions
                            save_state(state)
                continue
            if not AUTO_TP:
                continue  # TP mati — user jual manual; hanya CL yang jalan
            log(f"JUAL {TP_SELL_PCT}% {p['name']}: nilai ~{q:.3f} ETH >= {SELL_TARGET_ETH} (punya {p['amount']:,.0f})")
            if dry:
                log(f"  [DRY] akan jual {TP_SELL_PCT}%, sisakan {100 - TP_SELL_PCT}%")
                continue
            try:
                bal_b = eth_call(p["token"], SEL_BALANCE_OF + enc_addr(WALLET))
                bal = u256(bal_b, 0)
                sell_amt = bal * TP_SELL_PCT // 100
                try:
                    qs_tp = chain_quote_sell(p["token"], sell_amt)
                    q_tp = u256(qs_tp, 0) / 10**18
                except Exception:
                    q_tp = q * TP_SELL_PCT / 100
                min_eth = int(q_tp * 0.95 * 10**18)
                data = SEL_SELL + enc_addr(p["token"]) + enc_u256(sell_amt) + enc_u256(min_eth)
                nonce = get_nonce()
                gas_price = rpc_int(rpc("eth_gasPrice", []))
                raw = sign_tx(key, nonce, gas_price, 500_000, LAUNCHPAD, 0, data)
                h = rpc("eth_sendRawTransaction", [raw])
                rc = None
                for _ in range(30):
                    rc = rpc("eth_getTransactionReceipt", [h])
                    if rc:
                        break
                    time.sleep(1)
                if rc and int(rc["status"], 16) == 1:
                    rem = 0.0
                    for _try in range(6):
                        try:
                            rem_b = eth_call(p["token"], SEL_BALANCE_OF + enc_addr(WALLET))
                            rem = u256(rem_b, 0) / 10**18
                        except Exception:
                            rem = 0.0
                        if rem > 0:
                            break
                        time.sleep(1)
                    p["amount"] = rem if rem > 0 else float(p.get("amount") or 0) * (100 - TP_SELL_PCT) / 100
                    p["trimmed"] = True
                    state["positions"] = positions
                    save_state(state)
                    log(f"  JUAL {TP_SELL_PCT}% OK tx {h[:18]}... — sisa {p['amount']:,.0f} ({100 - TP_SELL_PCT}%) disimpan")
                else:
                    log("  jual GAGAL (revert)")
            except Exception as e:
                log(f"  sell error: {e}")
        time.sleep(POLL_S)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBerhenti (Ctrl+C). State tersimpan di state.json — jalankan lagi untuk lanjut.")
