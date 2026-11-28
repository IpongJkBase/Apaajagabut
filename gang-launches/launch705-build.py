import subprocess, json
cmd = ["gang", "create",
    "--name", "Chill Guy",
    "--symbol", "CHILLGUY",
    "--description", "Chill Guy — the chill guy agent, hands in pockets, visor glowing. 0% tax, BNB quote.",
    "--note", "Chill Guy. 0% tax. Just a chill guy.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "15",
    "--logo-uri", "ipfs://bafkreihwmriwywyvflbliwjrxng6nv5cjq66nwppqj3ddregudcjfopioq",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch705-preview.json", "w") as f:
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
