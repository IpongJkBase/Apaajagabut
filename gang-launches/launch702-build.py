import subprocess, json
cmd = ["gang", "create",
    "--name", "Labubu",
    "--symbol", "LABUBU",
    "--description", "Labubu — the viral fuzzy monster agent, ears up, teeth out, visor glowing. 0% tax, BNB quote.",
    "--note", "Labubu. 0% tax. Viral monster, moon chart.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "15",
    "--logo-uri", "ipfs://bafkreidf4utrqxajawfoa5knah63lzfzh5q2k25fkqjmwa64rl24xb5pte",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch702-preview.json", "w") as f:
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
