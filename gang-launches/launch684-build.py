import subprocess, json
cmd = ["gang", "create",
    "--name", "蚂蚁",
    "--symbol", "蚂蚁",
    "--description", "蚂蚁 — the ant, small but unstoppable, carrying the chain on its back. 0% tax, ANTB quote.",
    "--note", "蚂蚁. 0% tax. Small ant, big chain.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "6",
    "--quote", "0x38dd26788cf2d901e3abf04efe3007d459d0fc53",
    "--ref-pool", "0x5afb6e189a268c6adfc9da13ca13e3ba91171a31",
    "--logo-uri", "ipfs://bafkreidhwffpibd2id52diauetrarb6mlxdrnxznylyihjpdidefgbujru",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch684-preview.json", "w") as f:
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
