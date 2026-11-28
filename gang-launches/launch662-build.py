import subprocess, json
cmd = ["gang", "create",
    "--name", "osagent",
    "--symbol", "OSAGENT",
    "--description", "osagent — OS agent on gang.fun. 1% tax.",
    "--note", "osagent. 1% tax.",
    "--logo-uri", "ipfs://bafkreig3gtvvmict3c7pjjunnl4vsozksug6tonwcty6zh7cn5xttxzw2i",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch662-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("step:", dd.get("step"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
