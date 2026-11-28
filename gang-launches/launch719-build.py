import subprocess, json
cmd = ["gang", "create",
    "--name", "Doge King",
    "--symbol", "DOKING",
    "--description", "Doge King — the doge king agent, crown on, throne claimed. 0% tax, BNB quote.",
    "--note", "Doge King. 0% tax. Long live the king, moon the chart.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "6",
    "--logo-uri", "ipfs://bafkreiet7zlrzeupmdugh5fen6dud4e5re3ki2dcmihvdmdrgnavmgaz24",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch719-preview.json", "w") as f:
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
