import subprocess, json
cmd = ["gang", "create",
    "--name", "Ant",
    "--symbol", "蚂蚁",
    "--description", "Ant — the ant agent, tiny legs, giant colony. 1% tax, BNB quote.",
    "--note", "Ant. 1% tax. Small ant, big colony.",
    "--buy-tax", "1", "--sell-tax", "1",
    "--grad", "15",
    "--logo-uri", "ipfs://bafkreicsswcv6fgzrueftwcr24xje6ybjii774bv6bdso3jnuqismgphim",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch710-preview.json", "w") as f:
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
