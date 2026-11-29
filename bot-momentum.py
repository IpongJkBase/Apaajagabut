"""Momentum bot Gama (GIWA Sepolia testnet) — beli top-5 volume 5 menit.

Aturan (sesuai permintaan user, 28 Nov 2026):
  - Ambil daftar token dari API, hitung volume 5 menit dari selisih volume
    kumulatif antar evaluasi (API tidak punya field volume 5 menit).
  - Filter mcap > $5 juta (API mcap dalam ETH, dikonversi dengan harga ETH
    saat setting: $1.648 -> ~3.034 ETH; hanya ~1 token yang lolos saat ini),
    urutkan berdasarkan volume 5 menit, ambil 5 teratas.
  - Beli 0.5 ETH per token (sekali per token), anggaran total 5 ETH.
  - Jual SEMUA saat nilai posisi >= 1.25x harga beli (0.625 ETH).
  - Tidak ada stop-loss; token buatan sendiri di-skip.

Fakta teknis (terverifikasi dari source code kontrak, 28 Nov 2026):
  - Launchpad buy()/sell() bekerja untuk token curve MAUPUN graduated
    (launchpad meneruskan sendiri ke GAMATILESRouter kalau sudah graduated).
  - Launchpad quoteBuy/quoteBuyFor/quoteSell REVERT QuoteInPool() untuk token
    graduated — quote token graduated harus lewat router.quoteBuy/quoteSell
    (eth_call biasa, hasilnya normal).
  - Router buy()/sell() hanya bisa dipanggil launchpad (onlyLaunchpad) —
    wallet tidak bisa memanggil router langsung.
  - Fee beli/jual pool = 1% platform + creator fee (0-10%): token ber-fee
    10% butuh harga naik ~58% hanya untuk balik modal, sebelum slippage.
    Pool top-volume umumnya TIPIS (CAT cuma ~0.97 ETH) — beli 0.5 ETH
    ke pool tipis bisa rugi 59% bolak-balik. Bot ini tetap jalan sesuai
    perintah user; pantau log-nya.

Dana: private key HANYA lewat env var GAMA_SNIPER_KEY (wallet bot yang sama
dengan bot sniper). DRY_RUN default ON — set DRY_RUN=0 untuk live.
"""

import json
import os
import time
import urllib.request

from web3 import Web3

RPC = "https://sepolia-rpc.giwa.io"
CHAIN_ID = 91342
LAUNCHPAD = "0x5A1AEbbF39753a346FA99536fd123ABBBcDb859a"
ROUTER = "0xdce8a69ccacf37017acab812e4f75e5e03b38502"
WALLET = "0xB4F86d2fF7F093081b5aa2E300990C464a5a8815"
MAIN_WALLET = "0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB"
SKIP_CREATORS = {WALLET.lower(), MAIN_WALLET.lower()}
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
API = "https://gamatiles.com/api/tokens?limit=100"

BUY_ETH = 0.5              # ETH per beli (per token)
SELL_MULT = 1.25           # jual saat nilai posisi >= 1.25x harga beli
TOTAL_BUDGET_ETH = 5.0     # total anggaran beli
MCAP_MIN_USD = float(os.environ.get("MOMENTUM_MCAP_MIN_USD", "5000000"))  # filter market cap (USD)
ETH_USD = float(os.environ.get("MOMENTUM_ETH_USD", "1648.14"))  # harga ETH saat setting (29 Nov 2026, CoinGecko)
MCAP_MIN_ETH = MCAP_MIN_USD / ETH_USD  # API mcap dalam ETH -> ~3033.7 ETH untuk $5 jt
TOP_N = 5                  # beli 5 teratas berdasarkan volume 5 menit
EVAL_S = int(os.environ.get("MOMENTUM_EVAL_S", "300"))  # interval evaluasi
SELL_CHECK_S = 30          # interval cek jualan
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state-momentum.json")

LP_ABI = [
    {"name": "buy", "type": "function", "stateMutability": "payable",
     "inputs": [{"name": "token", "type": "address"}, {"name": "minTokensOut", "type": "uint256"}],
     "outputs": [{"name": "tokensOut", "type": "uint256"}]},
    {"name": "sell", "type": "function", "stateMutability": "nonpayable",
     "inputs": [{"name": "token", "type": "address"}, {"name": "tokenAmount", "type": "uint256"}, {"name": "minEthOut", "type": "uint256"}],
     "outputs": [{"name": "ethOut", "type": "uint256"}]},
    {"name": "quoteBuyFor", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}, {"name": "value", "type": "uint256"}, {"name": "trader", "type": "address"}],
     "outputs": [{"name": "tokensOut", "type": "uint256"}, {"name": "fee", "type": "uint256"}, {"name": "refund", "type": "uint256"}]},
    {"name": "quoteSell", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "token", "type": "address"}, {"name": "tokenAmount", "type": "uint256"}],
     "outputs": [{"name": "ethOut", "type": "uint256"}, {"name": "fee", "type": "uint256"}]},
    {"name": "curves", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "", "type": "address"}],
     "outputs": [{"name": "creator", "type": "address"}, {"name": "virtualEth", "type": "uint256"}, {"name": "virtualToken", "type": "uint256"}, {"name": "realEth", "type": "uint256"}, {"name": "realToken", "type": "uint256"}, {"name": "graduated", "type": "bool"}, {"name": "feeBps", "type": "uint256"}]},
    {"name": "tradeFeeBps", "type": "function", "stateMutability": "view", "inputs": [], "outputs": [{"name": "", "type": "uint256"}]},
]
ROUTER_ABI = [
    {"name": "quoteBuy", "type": "function", "stateMutability": "nonpayable",
     "inputs": [{"name": "token", "type": "address"}, {"name": "value", "type": "uint256"}, {"name": "trader", "type": "address"}],
     "outputs": [{"name": "tokensOut", "type": "uint256"}, {"name": "fee", "type": "uint256"}]},
    {"name": "quoteSell", "type": "function", "stateMutability": "nonpayable",
     "inputs": [{"name": "token", "type": "address"}, {"name": "tokenAmount", "type": "uint256"}, {"name": "trader", "type": "address"}],
     "outputs": [{"name": "ethOut", "type": "uint256"}, {"name": "fee", "type": "uint256"}]},
]
ERC20_ABI = [
    {"name": "balanceOf", "type": "function", "stateMutability": "view",
     "inputs": [{"name": "account", "type": "address"}], "outputs": [{"name": "", "type": "uint256"}]},
]


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def fetch_tokens():
    """Ambil token dari API (3 halaman x 100, dedupe berdasarkan alamat)."""
    out = {}
    for offset in (0, 100, 200):
        url = API + f"&offset={offset}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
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
    try:
        with open(STATE_FILE) as f:
            s = json.load(f)
    except Exception:
        s = {}
    s.setdefault("spent_eth", 0.0)
    s.setdefault("bought", [])
    s.setdefault("positions", [])
    return s


def save_state(s):
    tmp = STATE_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(s, f)
    os.replace(tmp, STATE_FILE)


def main():
    dry = os.environ.get("DRY_RUN", "1") != "0"
    key = os.environ.get("GAMA_SNIPER_KEY", "")
    w3 = Web3(Web3.HTTPProvider(RPC, request_kwargs={"headers": {"User-Agent": "Mozilla/5.0"}}))
    assert w3.is_connected(), "RPC tidak bisa dijangkau"
    wallet = Web3.to_checksum_address(WALLET)
    lp = w3.eth.contract(address=Web3.to_checksum_address(LAUNCHPAD), abi=LP_ABI)
    rt = w3.eth.contract(address=Web3.to_checksum_address(ROUTER), abi=ROUTER_ABI)
    state = load_state()
    spent = state["spent_eth"]
    bought = set(a.lower() for a in state["bought"])
    positions = state["positions"]

    # --- rekonsiliasi posisi dengan saldo on-chain ---
    _changed = False
    for p in list(positions):
        try:
            tok = w3.eth.contract(address=Web3.to_checksum_address(p["token"]), abi=ERC20_ABI)
            bal = tok.functions.balanceOf(wallet).call() / 10**18
        except Exception:
            continue
        if bal > 0 and abs(bal - float(p.get("amount") or 0)) > 1:
            log(f"  koreksi posisi {p.get('name')}: {float(p.get('amount') or 0):,.0f} -> {bal:,.0f}")
            p["amount"] = bal
            _changed = True
        elif bal <= 0 and float(p.get("amount") or 0) <= 0:
            positions.remove(p)
            _changed = True
    if _changed:
        state["positions"] = positions
        save_state(state)

    log(f"DRY_RUN={dry}  wallet={WALLET}  beli {BUY_ETH} ETH/token  jual +{int((SELL_MULT-1)*100)}%  "
        f"mcap>${MCAP_MIN_USD:,.0f} (~{MCAP_MIN_ETH:,.0f} ETH)  spent={spent:.2f}/{TOTAL_BUDGET_ETH} ETH  posisi terbuka={len(positions)}")
    if not dry:
        assert key, "GAMA_SNIPER_KEY belum di-set"
        acct = w3.eth.account.from_key(key)
        assert acct.address.lower() == WALLET.lower(), "key bukan wallet bot!"
        bal = w3.eth.get_balance(wallet) / 10**18
        log(f"Saldo wallet: {bal:.4f} ETH")
        assert bal >= BUY_ETH + 0.01, "saldo kurang — isi dulu walletnya"

    def is_graduated(token):
        c = lp.functions.curves(Web3.to_checksum_address(token)).call()
        return c[0] != "0x0000000000000000000000000000000000000000", c[5], c[0]

    def quote_buy(token, value_wei):
        """Perkiraan token yang didapat untuk value_wei ETH (lewat router kalau graduated)."""
        known, grad, _ = is_graduated(token)
        if not known:
            return 0.0, grad
        if grad:
            out, _fee = rt.functions.quoteBuy(Web3.to_checksum_address(token), value_wei, wallet).call()
        else:
            out, _fee, _ref = lp.functions.quoteBuyFor(Web3.to_checksum_address(token), value_wei, wallet).call()
        return out / 10**18, grad

    def quote_sell_value(token, amount_wei):
        """Nilai ETH (setelah fee) kalau menjual amount_wei token sekarang."""
        known, grad, _ = is_graduated(token)
        if not known:
            return 0.0
        if grad:
            out, _fee = rt.functions.quoteSell(Web3.to_checksum_address(token), amount_wei, wallet).call()
        else:
            out, _fee = lp.functions.quoteSell(Web3.to_checksum_address(token), amount_wei).call()
        return out / 10**18

    def token_balance(token):
        tok = w3.eth.contract(address=Web3.to_checksum_address(token), abi=ERC20_ABI)
        return tok.functions.balanceOf(wallet).call()

    def do_buy(t):
        nonlocal spent
        addr = t["address"].lower()
        if addr in bought:
            return
        if (t.get("creator") or "").lower() in SKIP_CREATORS:
            log(f"SKIP {t.get('name')} {t['address'][:10]}... (buatan sendiri)")
            return
        if (t.get("creator") or "").lower() in BLACKLIST_CREATORS:
            log(f"SKIP {t.get('name')} {t['address'][:10]}... (creator di-blacklist)")
            return
        if spent + BUY_ETH > TOTAL_BUDGET_ETH:
            log(f"Anggaran habis ({spent:.2f}/{TOTAL_BUDGET_ETH} ETH) — berhenti beli")
            return
        try:
            known, grad, _creator = is_graduated(t["address"])
        except Exception:
            known, grad, _creator = False, False, ""
        if not known:
            log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (tidak dikenal launchpad)")
            bought.add(addr)
            return
        if _creator.lower() in BLACKLIST_CREATORS:
            log(f"SKIP {t.get('name')} ({t.get('symbol')}) {t['address'][:12]}... (creator di-blacklist, on-chain)")
            return
        try:
            exp, _ = quote_buy(t["address"], int(BUY_ETH * 10**18))
        except Exception as e:
            log(f"  quote gagal {t.get('symbol')}: {e}")
            return
        if exp <= 0:
            log(f"  quote 0 untuk {t.get('symbol')} — skip")
            return
        min_out = int(exp * 0.5 * 10**18)
        log(f"BELI {t.get('name')} ({t.get('symbol')}) mcap {float(t.get('mcap') or 0):,.0f} ETH "
            f"vol5m {t.get('_vol5m', 0):,.2f} {'graduated' if grad else 'curve'} perkiraan {exp:,.0f} token")
        if dry:
            log(f"  [DRY] beli {BUY_ETH} ETH, minOut {min_out/10**18:,.0f}")
            bought.add(addr)
            return
        try:
            tx = lp.functions.buy(Web3.to_checksum_address(t["address"]), min_out).build_transaction({
                "from": wallet, "value": int(BUY_ETH * 10**18), "nonce": w3.eth.get_transaction_count(wallet),
                "gas": 500_000, "gasPrice": w3.eth.gas_price, "chainId": CHAIN_ID})
            signed = w3.eth.account.sign_transaction(tx, key)
            h = w3.eth.send_raw_transaction(signed.raw_transaction)
            log(f"  buy tx {h.hex()} — menunggu...")
            rc = w3.eth.wait_for_transaction_receipt(h, timeout=60)
            if rc["status"] != 1:
                log("  buy GAGAL (revert)")
                return
            amt = 0.0
            for _ in range(6):
                amt = token_balance(t["address"]) / 10**18
                if amt > 0:
                    break
                time.sleep(1)
            if amt <= 0:
                log(f"  peringatan: saldo {t.get('symbol')} terbaca 0 — pakai perkiraan {exp:,.0f}")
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

    def check_sells():
        for p in list(positions):
            target = float(p.get("cost_eth") or BUY_ETH) * SELL_MULT
            try:
                bal = token_balance(p["token"])
            except Exception:
                continue
            if bal <= 0:
                log(f"  posisi {p['name']} saldo 0 — hapus dari daftar")
                positions.remove(p)
                state["positions"] = positions
                save_state(state)
                continue
            try:
                q = quote_sell_value(p["token"], bal)
            except Exception:
                continue
            if q < target:
                continue
            log(f"JUAL {p['name']}: nilai ~{q:.3f} ETH >= target {target:.3f} (punya {bal/10**18:,.0f})")
            if dry:
                log("  [DRY] akan jual semua")
                continue
            try:
                min_eth = int(q * 0.95 * 10**18)
                tx = lp.functions.sell(Web3.to_checksum_address(p["token"]), bal, min_eth).build_transaction({
                    "from": wallet, "value": 0, "nonce": w3.eth.get_transaction_count(wallet),
                    "gas": 500_000, "gasPrice": w3.eth.gas_price, "chainId": CHAIN_ID})
                signed = w3.eth.account.sign_transaction(tx, key)
                h = w3.eth.send_raw_transaction(signed.raw_transaction)
                rc = w3.eth.wait_for_transaction_receipt(h, timeout=60)
                if rc["status"] == 1:
                    log(f"  JUAL OK tx {h.hex()[:18]}... (+{(q - float(p.get('cost_eth') or BUY_ETH)):.3f} ETH)")
                    positions.remove(p)
                    state["positions"] = positions
                    save_state(state)
                else:
                    log("  jual GAGAL (revert)")
            except Exception as e:
                log(f"  sell error: {e}")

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
                log(f"Top {TOP_N} volume {EVAL_S//60} mnt (mcap > ${MCAP_MIN_USD:,.0f} ~{MCAP_MIN_ETH:,.0f} ETH): " +
                    ", ".join(f"{t.get('symbol')}({t['_vol5m']:.1f})" for t in top) if top else "Top 5: tidak ada kandidat (volume 5 mnt 0 semua)")
                for t in top:
                    do_buy(t)
        # --- cek jualan setiap SELL_CHECK_S detik ---
        if now - last_sell_check >= SELL_CHECK_S:
            last_sell_check = now
            try:
                check_sells()
            except Exception as e:
                log(f"cek jual gagal: {e}")
        time.sleep(5)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("berhenti (Ctrl+C)")
