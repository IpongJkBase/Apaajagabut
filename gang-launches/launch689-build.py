import subprocess, json
cmd = ["gang", "create",
    "--name", "BSTOCKS 💛 GANG.FUN 💛 ANTHROPIC 💛 ANTB 💛",
    "--symbol", "stock memes 💛",
    "--description", "Stock memes, golden hearts, green candles. BSTOCKS meets GANG.FUN, Anthropic and ANTB. 0% tax, ANTB quote.",
    "--note", "Stock memes 💛 0% tax. Love the chart.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "6",
    "--quote", "0x38Dd26788Cf2d901E3aBf04efE3007d459d0Fc53",
    "--ref-pool", "0x5afb6e189a268c6adfc9da13ca13e3ba91171a31",
    "--twitter", "https://x.com/gangdotfun/status/2123718068983804269?a=NUrfJLJeVixH9xmq7BE&s=19",
    "--logo-uri", "ipfs://bafkreibjst72s6w47qo5gibqngexyxeqrkjbmkom6i6nmvcxf4jcu3ty7m",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch689-preview.json", "w") as f:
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
