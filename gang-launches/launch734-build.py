import subprocess, json
# LAUNCH #734 let's cook gang (COOK) — PLAIN, tax 1/1, grad 9, quote WBNB (BNB). NO agent window (agent-only forever).
# Wallet NEW 0x95E28EA4f9b72fB97fA789b7E02C15b2B73E5cA6 (logged in 2026-11-22 ~13:18 WIB, 1st launch from it; handle UNKNOWN — user has not named it; bound address NOT yet explicitly confirmed by user — user moved straight to the launch request).
# User spec: name 'let's cook gang' / ticker 'COOK' / grad 9 / quote BNB / tax 1% / USER-SENT logo (Breaking Bad 'LET'S COOK' meme — Walter White in yellow hazmat suit, pink gas mask, blue crystals, flask; JPEG 630x630, 38,860 byte, md5 6db398b4beaa996ebe7309eea2c94609 -> 400x400 q85 jpg 28,271 byte).
# Rest delegated (desc/note by Muse, 'yang menarik').
# Name 'let's cook gang' + ticker 'COOK' CLEAN in register (0 exact matches each).
# FLAG: logo is a Breaking Bad / Walter White depiction (AMC/Sony IP) — raise before Konfirm.
# Wallet BNB 0.00042757668461944 — enough for ~3 plain launches.
cmd = ["gang", "create",
    "--name", "let's cook gang",
    "--symbol", "COOK",
    "--description", "let's cook gang — the cook agent, apron on, flask in hand, blue crystals flying. 1% tax, BNB quote.",
    "--note", "let's cook gang. 1% tax. Cook it up, moon chart.",
    "--logo-uri", "ipfs://bafkreialat3b4ks7nktmwq5gfb7rpclsicq3vea3mhbfqbr3eeylxnx47q",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch734-preview.json", "w") as f:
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
