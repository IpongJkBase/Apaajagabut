import subprocess, json
# LAUNCH #735 cook club (CC) — PLAIN, tax 0/0, grad 6, quote WBNB (BNB). NO agent window (agent-only forever).
# Wallet NEW 0x95E28EA4f9b72fB97fA789b7E02C15b2B73E5cA6 (2nd launch from it; handle UNKNOWN; bound address NOT yet explicitly confirmed by user).
# User spec: name 'cook club' / ticker 'CC' / grad 6 / quote BNB / tax 0% / USER-SENT logo (Breaking Bad 'COOK CLUB' meme — Walter White + Jesse Pinkman in yellow hazmat suits, holding a bag labeled 'COOK CLUB' with blue crystals; JPEG 450x450, 34,996 byte, md5 accd0bd372430ebedddd2067bc27faf7 -> 400x400 q85 jpg 38,101 byte).
# Rest delegated (desc/note by Muse, 'yang menarik').
# Name 'cook club' + ticker 'CC' CLEAN in register (0 exact matches each).
# FLAG: logo depicts Walter White + Jesse Pinkman from Breaking Bad (AMC/Sony IP) — raise before Konfirm. Companion to #734 'let's cook gang' (same Breaking Bad theme, different image/name/ticker — NOT a duplicate launch).
# Wallet BNB 0.000290089608493326 — enough for ~2 plain launches.
cmd = ["gang", "create",
    "--name", "cook club",
    "--symbol", "CC",
    "--description", "cook club — the cook club, aprons on, bag in hand, blue crystals flying. 0% tax, BNB quote.",
    "--note", "cook club. 0% tax. Cook club, moon chart.",
    "--logo-uri", "ipfs://bafkreigi5k5vilf54bwtpavwfpvrpdq65ahfsmcawchqilnqdh7y3d6boq",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "6",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch735-preview.json", "w") as f:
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
