#!/usr/bin/env python3
"""
Moralume sniper bot — VERSI LITE (untuk HP / Termux).
SAMA polanya dengan bot-lite.py Gama, tapi untuk launchpad moralume.fun
(GIWA Sepolia testnet, protokol Ammora v4).

Mekanik (terverifikasi on-chain 30 Nov 2026):
  - Factory moralume: 0x35353a2Dab7426EcCAe6f5FB267702a542ab68fA
    (ALCSegmentedFactoryV4, deployment sendiri — BUKAN factory shared
    0x1a305071...). Event LaunchCreated(token, curve, creator, configId).
  - Launch ~33/jam (sangat aktif). configId 114 paling umum (DUCK juga 114).
  - Beli LANGSUNG ke curve (ALCSegmentedPoolV4), TANPA router:
    router shared (0xB1914b...) menolak curve moralume (InvalidTarget),
    router moralume (0x176d8c...) tidak pernah dipakai siapa pun (0 tx).
    Jalur yang benar: approve WETH -> curve, lalu
    swapExactInput(amountIn, minOut, baseForQuote=false, allowPartialFill=true,
                   recipient, deadline). Terverifikasi via simulasi eth_call:
    tanpa approve -> revert TokenTransferCallFailed (artinya encoding benar,
    tinggal approve yang kurang).
  - Quote: quoteExactInput(0.005 ETH, false) -> ~233 jt token (6 desimal)
    pada token fresh. Fee curve 1% (100 bps). Status curve: 1 = aktif,
    3 = sudah migrasi/graduated (quote revert, jangan beli).
  - Quote token = WETH 0x4200000000000000000000000000000000000006.
    Wallet sniper sudah pegang 18,5 WETH — tidak perlu wrap (wrap otomatis
    kalau WETH < 0.005).

Aturan (perintah user 30 Nov 2026):
  - HANYA launch PERTAMA yang lolos filter, 0.005 ETH, lalu BERHENTI.
  - Skip token buatan wallet sendiri (personal + dev/sniper).
  - Skip curve yang status-nya bukan 1 (aktif) atau quote gagal/nol.

Hanya butuh Python standar + `ecdsa` (sama seperti bot-lite.py).

Jalankan di Termux:
  export GAMA_SNIPER_KEY='0x...'   # key wallet bot yang sama (JANGAN di-chat)
  python3 moralume-lite.py          # dry-run default ON (tidak ada tx)
  DRY_RUN=0 python3 moralume-lite.py  # LIVE — beli 0.005 ETH di launch pertama

Supaya bot tidak mati saat HP tidur:
  termux-wake-lock
  (dan matikan optimasi baterai untuk Termux di Pengaturan Android)
"""
import hashlib, json, os, sys, time, urllib.request, urllib.error

# ---------------------------------------------------------------- config
RPC = "https://sepolia-rpc.giwa.io"
MFACTORY = "0x35353a2Dab7426EcCAe6f5FB267702a542ab68fA"  # factory moralume
WETH = "0x4200000000000000000000000000000000000006"     # quote token (WETH GIWA)
EXPECTED_WALLET = "0xB4F86d2fF7F093081b5aa2E300990C464a5a8815"  # wallet bot (dev/sniper)
SKIP_CREATORS = {
    EXPECTED_WALLET.lower(),
    "0x0bf6af64903f8627d557ffb6d8d4d93019e9bbdb",  # wallet utama user (IpongJk)
}
BUY_ETH = float(os.environ.get("BUY_ETH", "0.005"))  # ETH per beli (WETH)
DRY_RUN = os.environ.get("DRY_RUN", "1") != "0"      # default ON
POLL_S = 1.0             # interval pantau launch baru (blok GIWA 1 detik)
CHAIN_ID = 91342
SLIPPAGE_NUM = 1         # minOut = quote * 1/2 (slippage 50%, sama seperti bot Gama)
SLIPPAGE_DEN = 2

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
# ---------------------------------------------------------------- selectors (dihitung dari keccak, bukan diketik manual)
def _sel(sig):
    return keccak_256(sig.encode())[:4]

TOPIC_LAUNCH_CREATED = "0x" + keccak_256(
    b"LaunchCreated(address,address,address,uint256,bytes32,uint16,string)").hex()
SEL_STATUS = _sel("status()")
SEL_QUOTE = _sel("quoteExactInput(uint256,bool)")
SEL_SWAP = _sel("swapExactInput(uint256,uint256,bool,bool,address,uint256)")
SEL_BALANCE_OF = _sel("balanceOf(address)")
SEL_ALLOWANCE = _sel("allowance(address,address)")
SEL_APPROVE = _sel("approve(address,uint256)")
SEL_DEPOSIT = _sel("deposit()")

WALLET = ""  # diisi dari key saat start


def rpc_retry(method, params=None, tries=3):
    """rpc + retry (RPC GIWA sering putus koneksi — jangan sampai 1x gagal
    bikin launch kelewat)."""
    last_e = None
    for _ in range(tries):
        try:
            return rpc(method, params)
        except Exception as e:
            last_e = e
            time.sleep(0.5)
    raise last_e


def call_bytes(to, data, frm=None):
    """eth_call mentah (data bytes) -> bytes hasil (raise kalau revert)."""
    tx = {"to": to, "data": "0x" + data.hex()}
    if frm:
        tx["from"] = frm
    res = rpc_retry("eth_call", [tx, "latest"])
    return bytes.fromhex(res[2:])


def view_u256(to, data):
    return u256(call_bytes(to, data), 0)


def gas_price():
    try:
        return max(rpc_int(rpc("eth_gasPrice", [])), 10**6)  # min 0.001 gwei
    except Exception:
        return 10**6


def estimate_gas(to, value, data):
    try:
        g = rpc_int(rpc("eth_estimateGas", [{"from": WALLET, "to": to,
                                             "value": hex(value),
                                             "data": "0x" + data.hex()}]))
        return int(g * 1.2) + 20000
    except Exception:
        return 600000


def send_tx(to, value_wei, data):
    """Kirim 1 tx, tunggu receipt. Return (txhash, receipt)."""
    nonce = get_nonce()
    gp = gas_price()
    gas = estimate_gas(to, value_wei, data)
    raw = sign_tx(PRIVKEY, nonce, gp, gas, to, value_wei, data)
    txh = rpc("eth_sendRawTransaction", [raw])
    log(f"  tx terkirim: {txh} (nonce {nonce}, gas {gas}, gasPrice {gp})")
    for _ in range(60):
        try:
            rc = rpc("eth_getTransactionReceipt", [txh])
        except Exception:
            rc = None
        if rc:
            status = int(rc.get("status", "0x0"), 16)
            log(f"  receipt: status {status}, blok {int(rc['blockNumber'], 16)}")
            return txh, rc
        time.sleep(0.5)
    raise RuntimeError(f"receipt tidak muncul 30 detik: {txh}")


def curve_status(curve):
    return view_u256(curve, SEL_STATUS)


def quote_buy(curve, amount_in_wei):
    """amountOut (raw token) untuk beli amount_in_wei WETH. Raise kalau revert."""
    res = call_bytes(curve, SEL_QUOTE + enc_u256(amount_in_wei) + enc_u256(0))
    return u256(res, 1)  # result.amountOut


def token_balance(token, who):
    return view_u256(token, SEL_BALANCE_OF + enc_addr(who))


def weth_balance(who):
    return token_balance(WETH, who)


def wrap_eth(amount_wei):
    log(f"  WETH kurang — wrap {amount_wei / 1e18} ETH -> WETH...")
    txh, rc = send_tx(WETH, amount_wei, SEL_DEPOSIT)
    if int(rc.get("status", "0x0"), 16) != 1:
        raise RuntimeError("wrap WETH gagal")
    log("  wrap OK.")


def approve_curve(curve, amount_wei):
    log(f"  approve {amount_wei / 1e18} WETH -> curve {curve[:10]}...")
    data = SEL_APPROVE + enc_addr(curve) + enc_u256(amount_wei)
    txh, rc = send_tx(curve, 0, data)
    if int(rc.get("status", "0x0"), 16) != 1:
        raise RuntimeError("approve gagal")
    log("  approve OK.")


def buy_first_launch(token, curve, creator, config_id, block_no):
    """Beli 0.005 ETH di SATU launch ini, lalu return True (bot berhenti)."""
    amount_in = int(BUY_ETH * 1e18)
    log(f"LAUNCH PERTAMA: token {token} | curve {curve[:10]}... | "
        f"creator {creator[:10]}... | configId {config_id} | blok {block_no}")
    amount_out = None
    for _ in range(3):
        try:
            amount_out = quote_buy(curve, amount_in)
            break
        except Exception as e:
            log(f"  quote gagal ({e}) — coba lagi")
            time.sleep(0.5)
    if amount_out is None:
        log("  quote tetap gagal — skip, lanjut pantau launch berikutnya.")
        return False
    if amount_out <= 0:
        log("  quote 0 — skip, lanjut pantau launch berikutnya.")
        return False
    log(f"  quote: {amount_in / 1e18} ETH -> {amount_out / 1e6:,.2f} token (6 desimal)")
    min_out = amount_out * SLIPPAGE_NUM // SLIPPAGE_DEN
    if DRY_RUN:
        log(f"  [DRY RUN] akan approve {amount_in / 1e18} WETH -> curve, lalu "
            f"swapExactInput(minOut {min_out / 1e6:,.2f} token). TIDAK ADA tx.")
        log("  [DRY RUN] selesai — set DRY_RUN=0 untuk beli beneran.")
        return True
    # LIVE
    bal_weth = weth_balance(WALLET)
    log(f"  saldo WETH wallet: {bal_weth / 1e18}")
    if bal_weth < amount_in:
        wrap_eth(amount_in - bal_weth)
    approve_curve(curve, amount_in)
    deadline = int(time.time()) + 120
    data = (SEL_SWAP + enc_u256(amount_in) + enc_u256(min_out) + enc_u256(0)
            + enc_u256(1) + enc_addr(WALLET) + enc_u256(deadline))
    log(f"  beli {amount_in / 1e18} ETH -> token {token[:10]}... (minOut {min_out / 1e6:,.2f})")
    txh, rc = send_tx(curve, 0, data)
    if int(rc.get("status", "0x0"), 16) != 1:
        log("  BELI GAGAL (receipt status 0). Bot berhenti.")
        return True
    got = token_balance(token, WALLET)
    log(f"  BELI SUKSES! tx {txh}")
    log(f"  saldo token di wallet sekarang: {got / 1e6:,.2f}")
    return True


def main():
    global WALLET, PRIVKEY
    PRIVKEY = os.environ.get("GAMA_SNIPER_KEY", "").strip()
    if not PRIVKEY:
        print("Butuh GAMA_SNIPER_KEY (export dulu). Contoh:")
        print("  export GAMA_SNIPER_KEY='0x...'")
        sys.exit(1)
    WALLET = address_from_key(PRIVKEY)
    log(f"moralume sniper — wallet {WALLET}")
    log(f"mode: {'DRY RUN (tidak ada tx)' if DRY_RUN else 'LIVE — beli 0.005 ETH di launch pertama'}")
    if not DRY_RUN and WALLET.lower() != EXPECTED_WALLET.lower():
        print(f"Key ini wallet-nya {WALLET}, bukan wallet bot {EXPECTED_WALLET}. Berhenti.")
        sys.exit(1)
    log(f"factory moralume: {MFACTORY}")
    log(f"skip creator sendiri: personal + dev wallet")
    log("menghubungi RPC GIWA...")
    last_block = None
    while last_block is None:
        try:
            last_block = rpc_int(rpc_retry("eth_blockNumber", [], tries=5))
        except Exception as e:
            log(f"RPC belum bisa dihubungi ({e}) — coba lagi 5 detik...")
            time.sleep(5)
    log(f"mulai pantau dari blok {last_block} (launch baru saja)...")
    seen = 0
    last_beat = time.time()
    while True:
        try:
            cur = rpc_int(rpc_retry("eth_blockNumber", []))
        except Exception as e:
            log(f"eth_blockNumber gagal: {e}")
            time.sleep(POLL_S)
            continue
        if cur > last_block:
            try:
                logs = rpc_retry("eth_getLogs", [{"address": MFACTORY,
                                                  "topics": [TOPIC_LAUNCH_CREATED],
                                                  "fromBlock": hex(last_block + 1),
                                                  "toBlock": hex(cur)}])
            except Exception as e:
                # JANGAN majukan last_block — range yang sama dicoba lagi
                # di poll berikutnya, supaya launch tidak kelewat.
                log(f"getLogs gagal: {e} — coba lagi range yang sama")
                time.sleep(POLL_S)
                continue
            for lg in logs:
                seen += 1
                token = "0x" + lg["topics"][1][26:]
                curve = "0x" + lg["topics"][2][26:]
                creator = "0x" + lg["topics"][3][26:]
                config_id = u256(bytes.fromhex(lg["data"][2:]), 0)
                blk = int(lg["blockNumber"], 16)
                if creator.lower() in SKIP_CREATORS:
                    log(f"launch #{seen} blok {blk}: {token[:10]}... creator SENDIRI — skip")
                    continue
                log(f"launch #{seen} blok {blk}: {token[:10]}... creator {creator[:10]}... configId {config_id}")
                st = None
                for _ in range(3):
                    try:
                        st = curve_status(curve)
                        break
                    except Exception as e:
                        log(f"  status curve gagal dibaca ({e}) — coba lagi")
                        time.sleep(0.5)
                if st is None:
                    log("  status curve tetap gagal — skip launch ini")
                    continue
                if st != 1:
                    log(f"  status curve {st} (bukan 1=aktif) — skip")
                    continue
                try:
                    done = buy_first_launch(token, curve, creator, config_id, blk)
                except Exception as e:
                    log(f"  BELI GAGAL/error: {e}")
                    done = True  # berhenti juga kalau buy error (jangan kejar launch lain)
                if done:
                    log("Selesai — bot berhenti (hanya 1 launch).")
                    return
            last_block = cur
        if time.time() - last_beat >= 60:
            log(f"masih memantau... blok {cur}, launch baru belum ada")
            last_beat = time.time()
        time.sleep(POLL_S)


if __name__ == "__main__":
    main()
