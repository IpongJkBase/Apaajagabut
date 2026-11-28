import subprocess, json
cmd = ["gang", "create",
    "--name", "jager",
    "--symbol", "JAGER",
    "--description", "Jager — the hunter agent, sharp eyes, visor glowing. 1% tax, BNB quote.",
    "--note", "Jager. 1% tax. Hunt the chart.",
    "--buy-tax", "1", "--sell-tax", "1",
    "--grad", "9",
    "--logo-uri", "ipfs://bafkreigpdvdu5ejhzfbn6pzc7upu2imuihcebdpc6vtntansbezc2q3mge",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch709-preview.json", "w") as f:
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
