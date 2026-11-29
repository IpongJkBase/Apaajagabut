#!/usr/bin/env python3
"""
Gama sniper bot — GIWA Sepolia (chain 91342).

Beli token baru di launch.gamatiles.com sedini mungkin, jual saat nilainya
mencapai target. Dijalankan di mesin pemilik wallet — private key TIDAK PERNAH
dikirim ke siapa pun, hanya dibaca dari environment variable di mesin ini.

Aturan (sesuai permintaan user, 28 Nov 2026):
  - Beli di DETIK KE-2 setelah launch (pajak snipe 3%, bukan 25% di detik 1)
  - 0.25 ETH per beli, tanpa batas anggaran — beli terus sampai saldo
    habis (berhenti beli kalau saldo < 0.26 ETH, sisakan 0.01 ETH buat gas jual)
  - Hanya beli token dengan creator fee <= 5% (buy tax max 5%)
  - Skip token kalau creator sudah pegang > 2% supply saat beli (dev buy)
  - TP 75% MATI (user jual manual); CL $90 HIDUP: jual SEMUA saat rugi
    posisi > $90 dari nilai masuk; token buatan sendiri di-skip

Fakta snipe tax (terverifikasi dari source code kontrak launchpad):
  elapsed 0 detik: 99%  | 1 detik: 25%  | 2 detik: 3%  | 3 detik: 0.4%
  4 detik: 0.05%  | >= 5 detik: 0%   (+ 1% platform + creator fee 0-10%)
  Di detik 2, beli 0.25 ETH dapat token senilai ~0.229 ETH (creator fee 0%).

Deteksi launch LANGSUNG dari chain (event TokenCreated, ~1 detik) — API
gamatiles.com telat ~10 detik, jadi tidak dipakai untuk deteksi beli.
API tetap dipakai sebagai cadangan + untuk memantau harga jual.
  export GAMA_SNIPER_KEY='0x...'        # private key wallet bot (JANGAN di-chat)
  python3 bot.py                          # dry-run default ON (tidak ada tx)
  DRY_RUN=0 python3 bot.py                # LIVE: benar-benar beli/jual
"""
import json, os, sys, time, urllib.request, urllib.error
from web3 import Web3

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
BUY_ETH = 0.25           # ETH per beli
MAX_CREATOR_FEE_BPS = 500  # beli hanya token dengan creator fee <= 5% (buy tax max 5%)
DEV_MAX_HOLD_PCT = 2.0  # jangan beli kalau creator sudah pegang > 2% supply (20 jt token) saat beli — dev buy, risiko dump (DODOTFUN 25%, KOPI 35%); 0 = filter mati
BUY_AT_ELAPSED = 2       # beli saat token berumur N detik (pajak snipe 3%)
SELL_TARGET_ETH = 0.5    # jual 75% saat nilai posisi >= ini (2x dari beli 0.25 ETH); sisakan 25%
STOP_LOSS_USD = 90.0  # auto cut-loss: jual SEMUA saat rugi posisi > ini (USD) dari nilai masuk; None = mati
AUTO_TP = False    # jual 75% saat nilai posisi >= 0.5 ETH (2x); False = user jual manual (29 Nov)
AUTO_CL = True     # cut-loss rugi > $90 jual semua (29 Nov: dihidupkan lagi); False = mati
TOTAL_BUDGET_ETH = None  # None = tanpa batas — beli terus sampai saldo habis (cadangan gas 0.01 ETH)
GAS_RESERVE_ETH = 0.01    # sisa saldo minimum agar jual tetap bisa bayar gas
POLL_S = 0.7             # interval pantau token baru
CHAIN_ID = 91342
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")

LAUNCHPAD_ABI = [
    {"name": "buy", "type": "function", "stateMutability": "payable",
     "inputs": [{"name": "token", "type": "address"}, {"name": "minTokensOut", "type": "uint256"}],
     "outputs": [{"name": "tokensOut", "type": "uint256"}]},
    {"name": "sell", "type": "function", "stateMutability": "nonpayable",
     "inputs": [{"name": "token", "type": "address"}, {"name": "tokenAmount", "type": "uint256"},
                {"name": "minEthOut", "type": "uint256"}],
     "outputs": [{"name": "ethOut", "type": "uint256"}]},
    {"name": "quoteBuyFor", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}, {"name": "value", "type": "uint256"},
                {"name": "trader", "type": "address"}],
     "outputs": [{"name": "", "type": "uint256"}, {"name": "", "type": "uint256"}, {"name": "", "type": "uint256"}]},
    {"name": "quoteSell", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}, {"name": "tokenAmount", "type": "uint256"}],
     "outputs": [{"name": "", "type": "uint256"}, {"name": "", "type": "uint256"}]},
    {"name": "creatorFees", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}],
     "outputs": [{"name": "", "type": "address"}, {"name": "", "type": "uint16"},
                 {"name": "", "type": "uint40"}, {"name": "", "type": "uint16"}, {"name": "", "type": "bool"}]},
    {"name": "tradeFeeBps", "type": "function", "stateMutability": "view",
     "inputs": [], "outputs": [{"name": "", "type": "uint256"}]},
    {"name": "snipeTaxBps", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}, {"name": "trader", "type": "address"}],
     "outputs": [{"name": "", "type": "uint256"}]},
    {"name": "curves", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}],
     "outputs": [{"name": "creator", "type": "address"}, {"name": "virtualEth", "type": "uint256"},
                 {"name": "virtualToken", "type": "uint256"}, {"name": "realEth", "type": "uint256"},
                 {"name": "realToken", "type": "uint256"}, {"name": "graduated", "type": "bool"},
                 {"name": "feeBps", "type": "uint16"}]},
    {"name": "TokenCreated", "type": "event", "anonymous": False,
     "inputs": [{"name": "token", "type": "address", "indexed": True},
                {"name": "creator", "type": "address", "indexed": True},
                {"name": "name", "type": "string", "indexed": False},
                {"name": "symbol", "type": "string", "indexed": False},
                {"name": "meta", "type": "tuple", "indexed": False,
                 "components": [{"name": "imageURI", "type": "string"}, {"name": "description", "type": "string"},
                                {"name": "twitter", "type": "string"}, {"name": "telegram", "type": "string"},
                                {"name": "website", "type": "string"}]},
                {"name": "pair", "type": "address", "indexed": False},
                {"name": "virtualEth", "type": "uint256", "indexed": False},
                {"name": "virtualToken", "type": "uint256", "indexed": False},
                {"name": "curveSupply", "type": "uint256", "indexed": False}]},
]
ROUTER_ABI = [
    {"name": "quoteSell", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}, {"name": "tokenAmount", "type": "uint256"},
                {"name": "trader", "type": "address"}], "outputs": [{"name": "", "type": "uint256"}]},
]
ERC20_ABI = [
    {"name": "balanceOf", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "a", "type": "address"}], "outputs": [{"name": "", "type": "uint256"}]},
]

def snipe_bps(elapsed_s: int) -> int:
    if elapsed_s <= 0: return 9900
    return {1: 2500, 2: 300, 3: 40, 4: 5}.get(elapsed_s, 0)

def log(msg: str):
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

def main():
    dry = os.environ.get("DRY_RUN", "1") != "0"
    key = os.environ.get("GAMA_SNIPER_KEY", "")
    w3 = Web3(Web3.HTTPProvider(RPC))

    def get_nonce():
        """Nonce berikutnya, hitung tx yang masih pending juga — supaya tx
        berurutan (mis. banyak CL sekaligus) tidak bentrok nonce."""
        try:
            return w3.eth.get_transaction_count(wallet, "pending")
        except Exception:
            return w3.eth.get_transaction_count(wallet)
    assert w3.is_connected(), "RPC tidak terjangkau"
    wallet = w3.to_checksum_address(WALLET)
    lp = w3.eth.contract(address=w3.to_checksum_address(LAUNCHPAD), abi=LAUNCHPAD_ABI)
    router = w3.eth.contract(address=w3.to_checksum_address(ROUTER), abi=ROUTER_ABI)
    state = load_state()
    spent = state["spent_eth"]
    bought = set(a.lower() for a in state["bought"])
    positions = state["positions"]  # [{token, name, amount, bought_at}]
    # --- rekonsiliasi posisi dengan saldo on-chain (perbaiki catatan jumlah
    # yang pernah terbaca 0 karena RPC tertinggal satu blok) ---
    _changed = False
    for _p in list(positions):
        try:
            _tok = w3.eth.contract(address=w3.to_checksum_address(_p["token"]), abi=ERC20_ABI)
            _bal = _tok.functions.balanceOf(wallet).call() / 10**18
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
        log("  mode: beli + auto-sell (TP 75% / CL -$%.0f)" % STOP_LOSS_USD)
    elif _cl_on:
        log("  mode: beli + CL -$%.0f saja (TP manual)" % STOP_LOSS_USD)
    elif _tp_on:
        log("  mode: beli + TP 75% saja (tanpa CL)")
    else:
        log("  mode: BELI SAJA — tidak ada auto-sell, jual manual (mis. sell-all.py)")
    _px0 = eth_usd_price() if AUTO_CL else None
    if _px0 and STOP_LOSS_USD is not None and AUTO_CL:
        log(f"  harga ETH ${_px0:,.0f} (CoinGecko) — CL -${STOP_LOSS_USD:.0f} = {STOP_LOSS_USD / _px0:.4f} ETH dari nilai masuk")
    if not dry:
        assert key, "GAMA_SNIPER_KEY belum di-set"
        acct = w3.eth.account.from_key(key)
        assert acct.address.lower() == WALLET.lower(), "key bukan wallet bot!"
        bal = w3.from_wei(w3.eth.get_balance(wallet), "ether")
        log(f"Saldo wallet: {bal:.4f} ETH")
        assert bal >= BUY_ETH + 0.01, "saldo kurang dari 0.25 ETH — isi dulu walletnya"
    else:
        acct = None
    try:
        trade_fee_bps = int(lp.functions.tradeFeeBps().call())
    except Exception:
        trade_fee_bps = 100

    def do_buy(t):
        """Beli token t (0.25 ETH). Dipanggil saat token sudah masuk detik target."""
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
            _bal = w3.from_wei(w3.eth.get_balance(wallet), "ether")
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
            _cv = lp.functions.curves(w3.to_checksum_address(t["address"])).call()
            if _cv[0] == "0x0000000000000000000000000000000000000000":
                log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (tidak dikenal launchpad)")
                bought.add(addr)
                return
            if _cv[0].lower() in BLACKLIST_CREATORS:
                log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (creator di-blacklist, on-chain)")
                return
            # dev-buy filter: saldo creator on-chain saat mau beli — normalnya
            # creator pegang 0–1,4% supply; dev buy langsung kelihatan besar
            try:
                _dev_tok = w3.eth.contract(address=w3.to_checksum_address(t["address"]), abi=ERC20_ABI)
                _dev_bal = _dev_tok.functions.balanceOf(w3.to_checksum_address(_cv[0])).call() / 10**18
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
                cf = lp.functions.creatorFees(w3.to_checksum_address(t["address"])).call()
                t["creator_fee_bps"] = int(cf[1])
            except Exception:
                t["creator_fee_bps"] = 0
        if int(t.get("creator_fee_bps") or 0) > MAX_CREATOR_FEE_BPS:
            log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (creator fee {int(t['creator_fee_bps']) / 100:.1f}% > {MAX_CREATOR_FEE_BPS / 100:.0f}%)")
            return
        try:
            snipe = int(lp.functions.snipeTaxBps(w3.to_checksum_address(t["address"]), wallet).call())
        except Exception:
            snipe = snipe_bps(elapsed)
        total_bps = trade_fee_bps + int(t.get("creator_fee_bps") or 0) + snipe
        exp = quote_buy(float(t["virtual_eth"]), float(t["virtual_token"]), BUY_ETH, total_bps)
        try:  # quote persis dari kontrak di detik beli (sudah termasuk pajak saat itu)
            q = lp.functions.quoteBuyFor(w3.to_checksum_address(t["address"]), w3.to_wei(BUY_ETH, "ether"), wallet).call()
            if q[0] > 0:
                exp = q[0] / 10**18
        except Exception:
            pass
        min_out = int(exp * 0.5 * 10**18)
        log(f"BELI {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... elapsed~{elapsed}s pajak~{total_bps/100:.1f}% perkiraan token {exp:,.0f}")
        if dry:
            log(f"  [DRY] beli {BUY_ETH} ETH, minOut {min_out/1e18:,.0f}")
            bought.add(addr)
            return
        try:
            nonce = get_nonce()
            tx = lp.functions.buy(w3.to_checksum_address(t["address"]), min_out).build_transaction({
                "from": wallet, "value": w3.to_wei(BUY_ETH, "ether"),
                "gas": 500_000, "gasPrice": w3.eth.gas_price,
                "nonce": nonce, "chainId": CHAIN_ID,
            })
            signed = acct.sign_transaction(tx)
            h = w3.eth.send_raw_transaction(signed.raw_transaction)
            log(f"  buy tx {h.hex()} — menunggu...")
            rc = w3.eth.wait_for_transaction_receipt(h, timeout=30)
            if rc["status"] != 1:
                log("  buy GAGAL (revert)")
                return
            tok = w3.eth.contract(address=w3.to_checksum_address(t["address"]), abi=ERC20_ABI)
            # baca saldo — ulang beberapa kali karena RPC bisa mengembalikan
            # state yang tertinggal satu blok (pernah terbaca 0 padahal token sudah masuk)
            amt = 0.0
            for _try in range(6):
                try:
                    amt = tok.functions.balanceOf(wallet).call() / 10**18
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
            # bukan 0.25 ETH — supaya fee beli (snipe+platform+creator) tidak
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
    pending = []   # [(target_ts, token)] — token yang antre beli di detik target
    queued = set()
    first_poll = True
    last_block = None
    for _try in range(10):
        try:
            last_block = w3.eth.block_number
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
            latest = w3.eth.block_number
            if latest > last_block:
                logs = lp.events.TokenCreated.get_logs(from_block=last_block + 1, to_block=latest)
                for lg in logs:
                    a = lg["args"]
                    addr = a["token"].lower()
                    if addr in seen:
                        continue
                    seen.add(addr)
                    bnum = lg["blockNumber"]
                    if bnum not in block_ts:
                        block_ts[bnum] = w3.eth.get_block(bnum).timestamp
                    ts = block_ts[bnum]
                    t = {"address": a["token"], "name": a["name"], "symbol": a["symbol"],
                         "creator": a["creator"], "created_at": ts,
                         "virtual_eth": a["virtualEth"] / 10**18,
                         "virtual_token": a["virtualToken"] / 10**18,
                         "creator_fee_bps": None}
                    elapsed = int(time.time()) - ts
                    if elapsed < BUY_AT_ELAPSED:
                        if addr not in queued:
                            queued.add(addr)
                            pending.append((ts + BUY_AT_ELAPSED, t))
                            log(f"BARU (chain) {a['name']} ({a['symbol']}) — antre beli di detik {BUY_AT_ELAPSED}")
                    else:
                        do_buy(t)
                last_block = latest
        except Exception as e:
            log(f"chain poll gagal: {e}")
        try:
            toks = fetch_tokens()
        except Exception as e:
            log(f"API gagal: {e} — coba lagi")
            time.sleep(2)
            continue
        if first_poll:
            # Poll pertama hanya jadi baseline — JANGAN beli token yang sudah ada.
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
                    # --- token baru: antre beli di detik target ---
                    elapsed = max(0, int(time.time()) - int(t["created_at"]))
                    if elapsed < BUY_AT_ELAPSED:
                        if t["address"].lower() not in queued:
                            queued.add(t["address"].lower())
                            pending.append((int(t["created_at"]) + BUY_AT_ELAPSED, t))
                            log(f"BARU {t.get('name')} ({t.get('symbol')}) — antre beli di detik {BUY_AT_ELAPSED}")
                    else:
                        do_buy(t)
        # --- proses antrean yang sudah masuk detik target ---
        now = time.time()
        ready = [p for p in pending if p[0] <= now]
        pending = [p for p in pending if p[0] > now]
        for _, t in ready:
            # pakai data kurva terbaru kalau ada di hasil poll ini
            fresh = by_addr.get(t["address"].lower())
            do_buy(fresh if fresh else t)
        px = eth_usd_price() if AUTO_CL else None  # harga ETH buat hitung rugi USD (cut-loss); cache 300 dtk
        # --- cek posisi: jual 75% saat nilai >= 2x (0.5 ETH), sisakan 25% ---
        # (AUTO_TP=False: TP di-skip, hanya CL yang jalan; keduanya False = loop tidak jalan)
        for p in (list(positions) if (AUTO_TP or AUTO_CL) else []):
            if p.get("trimmed"):
                continue
            t = by_addr.get(p["token"].lower())
            q = None
            bal0 = None
            try:
                tok0 = w3.eth.contract(address=w3.to_checksum_address(p["token"]), abi=ERC20_ABI)
                bal0 = tok0.functions.balanceOf(wallet).call()
            except Exception:
                pass
            if bal0 == 0:
                # saldo sudah 0 (token terjual di tempat lain / posisi basi):
                # hapus dari daftar — quote jual amount 0 selalu revert di kedua route
                positions.remove(p)
                state["positions"] = positions
                save_state(state)
                log(f"  {p['name']}: saldo 0 — posisi basi dihapus dari daftar")
                continue
            if bal0 is not None:
                try:
                    # coba DUA route: launchpad dulu (token curve); kalau revert
                    # (token graduated), coba router
                    q = lp.functions.quoteSell(w3.to_checksum_address(p["token"]), bal0).call()[0] / 10**18
                except Exception:
                    q = router.functions.quoteSell(w3.to_checksum_address(p["token"]), bal0, wallet).call() / 10**18
            if q is None and t:
                try:
                    fee_bps = 100 + int(t.get("creator_fee_bps") or 0)
                    q = quote_sell(float(t["virtual_eth"]), float(t["virtual_token"]),
                                   float(t["real_eth"]), p["amount"], fee_bps)
                except Exception:
                    continue
            if q is None:
                continue
            if AUTO_TP and q >= SELL_TARGET_ETH:
                log(f"JUAL 75% {p['name']}: nilai ~{q:.3f} ETH >= {SELL_TARGET_ETH} (2x) (punya {p['amount']:,.0f})")
                if dry:
                    log("  [DRY] akan jual 75%, sisakan 25%")
                    continue
                try:
                    tok = w3.eth.contract(address=w3.to_checksum_address(p["token"]), abi=ERC20_ABI)
                    bal = tok.functions.balanceOf(wallet).call()
                    sell_amt = bal * 75 // 100
                    min_eth = int(q * 0.75 * 0.95 * 10**18)
                    nonce = get_nonce()
                    tx = lp.functions.sell(w3.to_checksum_address(p["token"]), sell_amt, min_eth).build_transaction({
                        "from": wallet, "gas": 500_000, "gasPrice": w3.eth.gas_price,
                        "nonce": nonce, "chainId": CHAIN_ID,
                    })
                    signed = acct.sign_transaction(tx)
                    h = w3.eth.send_raw_transaction(signed.raw_transaction)
                    rc = w3.eth.wait_for_transaction_receipt(h, timeout=30)
                    if rc["status"] == 1:
                        rem = tok.functions.balanceOf(wallet).call() / 10**18
                        p["amount"] = rem if rem > 0 else float(p.get("amount") or 0) * 0.25
                        p["trimmed"] = True
                        state["positions"] = positions
                        save_state(state)
                        log(f"  JUAL 75% OK tx {h.hex()[:18]}... — sisa {p['amount']:,.0f} (25%) disimpan")
                    else:
                        log("  jual GAGAL (revert)")
                except Exception as e:
                    log(f"  sell error: {e}")
            elif AUTO_CL and STOP_LOSS_USD is not None and px is not None:
                # --- CL: rugi > $90 dari nilai masuk -> jual SEMUA ---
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
                    # CL gagal sebelumnya: tunggu 10 menit sebelum coba lagi
                    elif p.get("cl_fail_at") and time.time() - p["cl_fail_at"] < 600:
                        pass
                    else:
                        log(f"CL {p['name']}: rugi ~${loss_usd:.0f} > ${STOP_LOSS_USD:.0f} (nilai ~{q:.3f} ETH, masuk ~{entry:.3f} ETH)")
                        if dry:
                            log("  [DRY] akan CL (jual semua)")
                        else:
                            try:
                                tok = w3.eth.contract(address=w3.to_checksum_address(p["token"]), abi=ERC20_ABI)
                                bal = tok.functions.balanceOf(wallet).call()
                                min_eth = int(q * 0.95 * 10**18)
                                nonce = get_nonce()
                                tx = lp.functions.sell(w3.to_checksum_address(p["token"]), bal, min_eth).build_transaction({
                                    "from": wallet, "gas": 500_000, "gasPrice": w3.eth.gas_price,
                                    "nonce": nonce, "chainId": CHAIN_ID,
                                })
                                signed = acct.sign_transaction(tx)
                                h = w3.eth.send_raw_transaction(signed.raw_transaction)
                                rc = w3.eth.wait_for_transaction_receipt(h, timeout=30)
                                if rc["status"] == 1:
                                    positions.remove(p)
                                    state["positions"] = positions
                                    save_state(state)
                                    log(f"  CL OK tx {h.hex()[:18]}... — posisi {p['name']} ditutup")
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
        time.sleep(POLL_S)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBerhenti (Ctrl+C). State tersimpan di state.json — jalankan lagi untuk lanjut.")
