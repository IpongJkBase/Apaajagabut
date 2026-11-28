import subprocess, json
cmd = ["gang", "create",
    "--name", "FoxGentic",
    "--symbol", "FOX",
    "--description", "FoxGentic — the sly fox agent, goggles glowing, fur wired. 0% tax, BNB quote.",
    "--note", "FoxGentic. 0% tax. Clever, quick, unstoppable.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "15",
    "--logo-uri", "ipfs://bafkreiedumyjcc3xodhkskdckwwpexvxpmxwmdwghtsox6wa3aslxy7ol4",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch688-preview.json", "w") as f:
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
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
