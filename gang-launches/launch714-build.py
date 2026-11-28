import subprocess, json
cmd = ["gang", "create",
    "--name", "Lion",
    "--symbol", "LION",
    "--description", "Lion — the king lion agent, mane blazing, visor glowing. 0% tax, ANTB quote.",
    "--note", "Lion. 0% tax. King of the jungle, moon the chart.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0x38Dd26788Cf2d901E3aBf04efE3007d459d0Fc53",
    "--ref-pool", "0x5AFB6E189A268c6adFC9DA13CA13e3BA91171a31",
    "--logo-uri", "ipfs://bafkreiblo7sfx5yw2mijhg5sumwwj7sclsdnr6daravfsmidfpko3birsu",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch714-preview.json", "w") as f:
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
