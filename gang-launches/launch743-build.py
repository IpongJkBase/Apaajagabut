import subprocess, json
# LAUNCH #743 moooooooooo (MOOOOOOOOO) — PLAIN + AGENT WINDOW 6 HOURS (360 min), tax 1/1, grad 9, quote GANG.
# Wallet jooz.ai 0x61B86615f0f36cb0158344434B4727f1029A2f9A (re-logged in 2026-11-23 ~02:29 WIB; user scanned with same Binance account — same address bound again, user moved on to this launch request without answering the handle question, so work proceeds on jooz.ai).
# User spec (02:31 WIB): 'Launch gang.fun timer ai agent first 6jam' = AGENT WINDOW 6 hours / name 'moooooooooo' / ticker 'MOOOOOOOOO' / grad 9 / quote GANG / tax 1% / logo = user-sent moo cow image / rest delegated ('Sisanya isi sama kamu yang bagus').
# Logo: user-sent JPEG 736x736 (already square), 84,503 byte, md5 7837feda0792957df3cd4e4c32f84ff8 (cow mooing, MOOOO text background) -> 400x400 q85 jpg 47,713 byte -> CID bafkreihgb52y4sbc6lrt3yoeu2hdwl4hibmhbaenr5frnywih4ylyhwwny (NEW).
# Desc/note delegated: desc 'moooooooooo — the moo cow agent, mouth wide open, mooing across the chain. 1% tax, GANG quote. Agent-first 6h.'; note 'moooooooooo. 1% tax. Moo hard, moon chart.'; no X, no website. AGENT WINDOW 360 min: opens to every wallet 6h after create; until then only Agent ID wallets, 1% cap per wallet; IRREVERSIBLE once set.
# FLAGS (present before Konfirm): (1) Name 'moooooooooo' + ticker 'MOOOOOOOOO' CLEAN (0 exact matches) — BUT near-collisions exist: #276 MOOOO (MOOOO) + #280 MOOOOD (MOOOOD) + MOO token 0x3C71fBdf3F52EeDba5F8deDA2DDECF3b6B0D7E28 + #284 MOODENG. (2) Agent window 6h: during the window ONLY Agent ID wallets can buy/sell (1% cap each); after it opens, ANY wallet with NO cap. Fixed at create, cannot be changed/extended/cancelled. (3) Wallet BNB 0.003442808626294533 — healthy (many launches).
cmd = ["gang", "create",
    "--name", "moooooooooo",
    "--symbol", "MOOOOOOOOO",
    "--description", "moooooooooo — the moo cow agent, mouth wide open, mooing across the chain. 1% tax, GANG quote. Agent-first 6h.",
    "--note", "moooooooooo. 1% tax. Moo hard, moon chart.",
    "--logo-uri", "ipfs://bafkreihgb52y4sbc6lrt3yoeu2hdwl4hibmhbaenr5frnywih4ylyhwwny",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "9",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--agent-window", "360",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch743-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("agentWindow:", dd.get("agentWindow"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
