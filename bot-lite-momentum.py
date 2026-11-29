#!/usr/bin/env python3
"""
Gama MOMENTUM bot — VERSI LITE (untuk HP / Termux).
SAMA dengan bot-momentum.py, tapi TANPA web3: hanya butuh Python standar
+ `ecdsa` (pure Python, tanpa compiler). Cocok untuk Termux di Android.

Aturan (sesuai permintaan user, 28 Nov 2026):
  - Setiap 5 menit: ambil daftar token dari API, hitung volume 5 menit dari
    selisih volume kumulatif, filter mcap > $5 juta (API mcap dalam ETH,
    dikonversi dengan harga ETH saat setting: $1.648 -> ~3.034 ETH; hanya
    ~1 token yang lolos saat ini), ambil 5 teratas.
  - Beli 0.5 ETH per token (sekali per token), anggaran total 5 ETH.
  - Jual SEMUA saat nilai posisi >= 1.25x harga beli (0.625 ETH).
  - Tidak ada stop-loss; token buatan sendiri di-skip.
  - Token graduated dibeli/dijual lewat launchpad yang sama (launchpad
    meneruskan sendiri ke pool); quote-nya lewat router (launchpad quote
    revert QuoteInPool untuk token graduated).

Jalankan:
  export GAMA_SNIPER_KEY='0x...'   # private key wallet bot (JANGAN di-chat)
  python3 bot-lite-momentum.py      # dry-run default ON (tidak ada tx)
  DRY_RUN=0 python3 bot-lite-momentum.py   # LIVE

Supaya bot tidak mati saat HP tidur:
  termux-wake-lock
  (dan matikan optimasi baterai untuk Termux di Pengaturan Android)
"""
import hashlib, json, os, sys, time, urllib.request, urllib.error

# ---------------------------------------------------------------- config
RPC = "https://sepolia-rpc.giwa.io"
LAUNCHPAD = "0x5A1AEbbF39753a346FA99536fd123ABBBcDb859a"
ROUTER = "0xdce8a69ccacf37017acab812e4f75e5e03b38502"
API = "https://gamatiles.com/api/tokens?limit=100"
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
BUY_ETH = 0.5            # ETH per beli (per token)
SELL_MULT = 1.25         # jual semua saat nilai posisi >= 1.25x harga beli
TOTAL_BUDGET_ETH = 5.0   # total anggaran beli
MCAP_MIN_USD = float(os.environ.get("MOMENTUM_MCAP_MIN_USD", "5000000"))  # filter market cap (USD)
ETH_USD = float(os.environ.get("MOMENTUM_ETH_USD", "1648.14"))  # harga ETH saat setting (29 Nov 2026, CoinGecko)
MCAP_MIN_ETH = MCAP_MIN_USD / ETH_USD  # API mcap dalam ETH -> ~3033.7 ETH untuk $5 jt
TOP_N = 5                # beli 5 teratas berdasarkan volume 5 menit
EVAL_S = int(os.environ.get("MOMENTUM_EVAL_S", "300"))  # interval evaluasi
SELL_CHECK_S = 30        # interval cek jualan
CHAIN_ID = 91342
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state-momentum.json")

# Selector (sudah diverifikasi sama dengan web3):
SEL_BUY = bytes.fromhex("cce7ec13")
SEL_SELL = bytes.fromhex("6a272462")
SEL_QUOTE_BUY_FOR = bytes.fromhex("1eef969c")
SEL_QUOTE_SELL = bytes.fromhex("d98b2f5c")
SEL_ROUTER_QUOTE_BUY = bytes.fromhex("1a0c8020")
SEL_ROUTER_QUOTE_SELL = bytes.fromhex("cc6c7ee2")
SEL_CREATOR_FEES = bytes.fromhex("9016af09")
SEL_SNIPE_TAX = bytes.fromhex("e6829fb0")
SEL_TRADE_FEE = bytes.fromhex("5faad8c5")
SEL_CURVES = bytes.fromhex("2cc3dc6e")
SEL_BALANCE_OF = bytes.fromhex("70a08231")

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
    """Ambil token dari API (3 halaman x 100, dedupe berdasarkan alamat)."""
    out = {}
    for offset in (0, 100, 200):
        req = urllib.request.Request(API + f"&offset={offset}", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)
        toks = data if isinstance(data, list) else data.get("tokens") or data.get("data") or []
        for t in toks:
            addr = (t.get("address") or "").lower()
            if not addr:
                continue
            prev = out.get(addr)
            if prev is None or float(t.get("volume") or 0) > float(prev.get("volume") or 0):
                out[addr] = t
        if len(toks) < 100:
            break
    return list(out.values())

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

def is_graduated(cv_bytes):
    """curves() mengembalikan (creator, virtualEth, virtualToken, realEth,
    realToken, graduated, feeBps) — graduated adalah nilai ke-6 (offset 160)."""
    if len(cv_bytes) < 224:
        return False
    return u256(cv_bytes, 5) != 0

def main():
    dry = os.environ.get("DRY_RUN", "1") != "0"
    key = os.environ.get("GAMA_SNIPER_KEY", "")
    wallet = WALLET.lower()
    state = load_state()
    spent = state["spent_eth"]
    bought = set(a.lower() for a in state["bought"])
    positions = state["positions"]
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
    log(f"DRY_RUN={dry}  wallet={WALLET}  beli {BUY_ETH} ETH/token  jual +{int((SELL_MULT-1)*100)}%  mcap>${MCAP_MIN_USD:,.0f} (~{MCAP_MIN_ETH:,.0f} ETH)  spent={spent:.2f}/{TOTAL_BUDGET_ETH} ETH  posisi terbuka={len(positions)}")
    if not dry:
        assert key, "GAMA_SNIPER_KEY belum di-set"
        assert address_from_key(key).lower() == wallet, "key bukan wallet bot!"
        bal = rpc_int(rpc("eth_getBalance", [WALLET, "latest"])) / 10**18
        log(f"Saldo wallet: {bal:.4f} ETH")
        assert bal >= BUY_ETH + 0.01, "saldo kurang dari 0.5 ETH — isi dulu walletnya"
    try:
        trade_fee_bps = u256(eth_call(LAUNCHPAD, SEL_TRADE_FEE), 0)
    except Exception:
        trade_fee_bps = 100

    def chain_quote_buy(token, value_wei):
        # quote lewat launchpad kalau curve, lewat router kalau graduated
        # (launchpad quote revert QuoteInPool untuk token graduated)
        cv = eth_call(LAUNCHPAD, SEL_CURVES + enc_addr(token))
        if is_graduated(cv):
            data = SEL_ROUTER_QUOTE_BUY + enc_addr(token) + enc_u256(value_wei) + enc_addr(WALLET)
            return eth_call(ROUTER, data), True
        data = SEL_QUOTE_BUY_FOR + enc_addr(token) + enc_u256(value_wei) + enc_addr(WALLET)
        return eth_call(LAUNCHPAD, data), False

    def chain_quote_sell(token, amount_wei):
        cv = eth_call(LAUNCHPAD, SEL_CURVES + enc_addr(token))
        if is_graduated(cv):
            data = SEL_ROUTER_QUOTE_SELL + enc_addr(token) + enc_u256(amount_wei) + enc_addr(WALLET)
            return eth_call(ROUTER, data)
        data = SEL_QUOTE_SELL + enc_addr(token) + enc_u256(amount_wei)
        return eth_call(LAUNCHPAD, data)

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
        if spent + BUY_ETH > TOTAL_BUDGET_ETH:
            log(f"Anggaran habis ({spent:.2f}/{TOTAL_BUDGET_ETH} ETH) — berhenti beli")
            return
        # pastikan token ini benar-benar dikenal launchpad: API kadang
        # menampilkan token yang bukan tile launchpad — beli token seperti
        # itu pasti revert UnknownToken (terbukti di GPEPE 23:22:24)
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
            _grad = is_graduated(_cv)
        except Exception:
            _grad = False
        try:
            q, _grad = chain_quote_buy(t["address"], int(BUY_ETH * 10**18))
            exp = u256(q, 0) / 10**18
        except Exception as e:
            log(f"  quote gagal {t.get('symbol')}: {e}")
            return
        if exp <= 0:
            log(f"  quote 0 untuk {t.get('symbol')} — skip")
            return
        min_out = int(exp * 0.5)
        log(f"BELI {t.get('name')} ({t.get('symbol')}) mcap {float(t.get('mcap') or 0):,.0f} ETH "
            f"vol5m {t.get('_vol5m', 0):,.2f} {'graduated' if _grad else 'curve'} perkiraan {exp:,.0f} token")
        if dry:
            log(f"  [DRY] beli {BUY_ETH} ETH, minOut {min_out:,.0f}")
            bought.add(addr)
            return
        try:
            data = SEL_BUY + enc_addr(t["address"]) + enc_u256(min_out)
            nonce = rpc_int(rpc("eth_getTransactionCount", [WALLET, "latest"]))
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
            positions.append({"token": t["address"], "name": t.get("name"), "amount": amt,
                              "bought_at": int(time.time()), "cost_eth": BUY_ETH})
            state.update({"spent_eth": spent, "bought": sorted(bought), "positions": positions})
            save_state(state)
            log(f"  BELI OK: {amt:,.0f} {t.get('symbol')} (spent {spent:.2f}/{TOTAL_BUDGET_ETH} ETH)")
        except Exception as e:
            log(f"  buy error: {e}")

    prev_vol = None
    last_eval = 0
    last_sell_check = 0
    while True:
        now = time.time()
        # --- evaluasi top-5 setiap EVAL_S detik ---
        if now - last_eval >= EVAL_S:
            last_eval = now
            try:
                toks = fetch_tokens()
            except Exception as e:
                log(f"API gagal: {e} — coba lagi nanti")
                time.sleep(10)
                continue
            cur_vol = {}
            for t in toks:
                cur_vol[(t.get("address") or "").lower()] = float(t.get("volume") or 0)
            if prev_vol is None:
                prev_vol = cur_vol
                log(f"Baseline volume diambil ({len(cur_vol)} token) — evaluasi beli pertama dalam {EVAL_S}s")
            else:
                for t in toks:
                    addr = (t.get("address") or "").lower()
                    t["_vol5m"] = cur_vol.get(addr, 0) - prev_vol.get(addr, 0)
                prev_vol = cur_vol
                cands = [t for t in toks
                         if float(t.get("mcap") or 0) > MCAP_MIN_ETH and t.get("_vol5m", 0) > 0]
                cands.sort(key=lambda x: -x["_vol5m"])
                top = cands[:TOP_N]
                if top:
                    log(f"Top {TOP_N} volume {EVAL_S // 60} mnt (mcap > ${MCAP_MIN_USD:,.0f} ~{MCAP_MIN_ETH:,.0f} ETH): " +
                        ", ".join(f"{t.get('symbol')}({t['_vol5m']:.1f})" for t in top))
                else:
                    log("Top 5: tidak ada kandidat (volume 5 mnt 0 semua)")
                for t in top:
                    do_buy(t)
        # --- cek jualan setiap SELL_CHECK_S detik (jual SEMUA saat +25%) ---
        if now - last_sell_check >= SELL_CHECK_S:
            last_sell_check = now
            for p in list(positions):
                target = float(p.get("cost_eth") or BUY_ETH) * SELL_MULT
                try:
                    bal_b = eth_call(p["token"], SEL_BALANCE_OF + enc_addr(WALLET))
                    bal = u256(bal_b, 0)
                except Exception:
                    continue
                if bal <= 0:
                    log(f"  posisi {p['name']} saldo 0 — hapus dari daftar")
                    positions.remove(p)
                    state["positions"] = positions
                    save_state(state)
                    continue
                try:
                    qs = chain_quote_sell(p["token"], bal)
                    q = u256(qs, 0) / 10**18
                except Exception:
                    continue
                if q < target:
                    continue
                log(f"JUAL {p['name']}: nilai ~{q:.3f} ETH >= target {target:.3f} (+25%) (punya {bal / 10**18:,.0f})")
                if dry:
                    log("  [DRY] akan jual semua")
                    continue
                try:
                    min_eth = int(q * 0.95 * 10**18)
                    data = SEL_SELL + enc_addr(p["token"]) + enc_u256(bal) + enc_u256(min_eth)
                    nonce = rpc_int(rpc("eth_getTransactionCount", [WALLET, "latest"]))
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
                        log(f"  JUAL OK tx {h[:18]}... (+{(q - float(p.get('cost_eth') or BUY_ETH)):.3f} ETH)")
                        positions.remove(p)
                        state["positions"] = positions
                        save_state(state)
                    else:
                        log("  jual GAGAL (revert)")
                except Exception as e:
                    log(f"  sell error: {e}")
        time.sleep(5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBerhenti (Ctrl+C). State tersimpan di state-momentum.json — jalankan lagi untuk lanjut.")
