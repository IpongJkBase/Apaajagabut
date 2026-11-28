import subprocess, json
cmd = ["gang", "create",
    "--name", "piuu",
    "--symbol", "PIUU",
    "--description", "piuu — the piuu agent, coffee in hand, hat on, vibes up. 1% tax, ANTB quote.",
    "--note", "piuu. 1% tax. Sip slow, moon fast.",
    "--buy-tax", "1", "--sell-tax", "1",
    "--grad", "6",
    "--quote", "0x38Dd26788Cf2d901E3aBf04efE3007d459d0Fc53",
    "--ref-pool", "0x5afb6e189a268c6adfc9da13ca13e3ba91171a31",
    "--logo-uri", "ipfs://bafkreiamjj6aym5hir7kwu5mysycqmldbnzbymkll3gsn2kwmmuh6watju",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch722-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("logoURI:", dd.get("logoURI"))
    print("quote:", dd.get("quote"), "| quoteSymbol:", dd.get("quoteSymbol"))
    print("graduationTargetBnb:", dd.get("graduationTargetBnb"))
    print("buyTaxPct:", dd.get("buyTaxPct"), "| sellTaxPct:", dd.get("sellTaxPct"))
    print("twitter:", dd.get("twitter"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
