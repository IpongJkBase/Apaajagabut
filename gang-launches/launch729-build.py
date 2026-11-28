import subprocess, json
# LAUNCH #729 smug ape (SMUG) — PLAIN, tax 0/0, grad 9, quote WBNB (BNB). NO agent window (default: agent-only forever).
# Wallet 0xC623aA4878832c1f8442Bb9E04FE046BE73F09EA (NEW wallet, just logged in 2026-11-22 ~02:55 WIB; NOT kioo5.ai — user scanned with a different Binance account).
# Bound address NOT yet explicitly confirmed by user — re-ask plainly, do not block requested work. Handle UNKNOWN.
# User chose 'smug ape' (option #5 from Muse's name suggestions for the monkey image) instead of Apepe. Apepe was NEVER launched (its preview build failed NOT_LOGGED_IN when the kioo5.ai session died; no token exists) — so this takes #729.
# User spec: name 'smug ape' / ticker 'SMUG' / grad 9 / quote BNB / tax 0% / USER-SENT logo (same monkey image as Apepe).
# Logo = SAME file already prepared + uploaded for Apepe (launch729-logo.jpg, 400x400 q85, 24,032 byte, CID bafkreigyqbo3wnnppzrqypzkg6sn7txuoruisac5uazqvges72psrsbrty) — reused, no re-upload needed.
# Rest delegated (desc/note by Muse, 'yang menarik').
# Name 'smug ape' + ticker SMUG CLEAN in register (0 matches).
# Wallet BNB 0.001069607355757916 — healthy, ~7-8 plain launches.
cmd = ["gang", "create",
    "--name", "smug ape",
    "--symbol", "SMUG",
    "--description", "smug ape — the smug ape, fist raised, grin wide, visor glowing. 0% tax, BNB quote.",
    "--note", "smug ape. 0% tax. Smug grin, moon chart.",
    "--logo-uri", "ipfs://bafkreigyqbo3wnnppzrqypzkg6sn7txuoruisac5uazqvges72psrsbrty",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch729-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
