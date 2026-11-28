import subprocess, json
cmd = ["gang", "create",
    "--name", "stock memes💛",
    "--symbol", "STOCK",
    "--description", "stock memes💛 — a golden heart, a green arrow, straight up. 0% tax, BNB quote.",
    "--note", "stock memes💛 0% tax. Love the chart, ride the arrow.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "15",
    "--twitter", "https://x.com/gangdotfun/status/2123718068983804269?a=NUrfJLJeVixH9xmq7BE&s=19",
    "--logo-uri", "ipfs://bafkreiafcqpezlecalbmzvwts3gncckffdtbsv5tpf6hkupcq23dy6wnda",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch690-preview.json", "w") as f:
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
