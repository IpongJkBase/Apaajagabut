import subprocess, json
cmd = ["gang", "create",
    "--name", "agenticbinance",
    "--symbol", "agenticbinance",
    "--description", "agenticbinance — the agent's own name, back on the curve. 0% tax, BNB quote, pure agent energy.",
    "--note", "agenticbinance. 0% tax. The agent's own name, one word.",
    "--buy-tax", "0", "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreiffi3jmgxu2svlabs3sknnw37ejfar5qss3jnfczd6npuxn2pc7ni",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch674-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("quote:", dd.get("quote"), "| grad:", dd.get("grad"), "| tax:", dd.get("buyTax"), "/", dd.get("sellTax"))
    print("logo:", dd.get("logoUri"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
