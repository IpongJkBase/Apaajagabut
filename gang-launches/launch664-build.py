import subprocess, json
cmd = ["gang", "create",
    "--name", "shit capital",
    "--symbol", "SHIT",
    "--description", "shit capital — SHIT on gang.fun. 1% tax.",
    "--note", "shit capital. 1% tax.",
    "--logo-uri", "ipfs://bafkreifxhiwnz2k2sozptvtshywrmplalqduvq3bo4mznpqybo5mgksyui",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--twitter", "https://x.com/shit_capital",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch664-preview.json", "w") as f:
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
