import subprocess, json
cmd = ["gang", "create",
    "--name", "Gangstar OG",
    "--symbol", "OGSTAR",
    "--description", "Gangstar OG — the original masked star, yellow mask on, finger to the lips. 0% tax, GANG quote.",
    "--note", "Gangstar OG. 0% tax. Mask on, chart up.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--logo-uri", "ipfs://bafkreie6lfd3fmvzwvt3pcqi46rr3qs64v5xpcjhv7l3hz7d4fmee6svqa",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch698-preview.json", "w") as f:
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
