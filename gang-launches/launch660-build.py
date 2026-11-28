import subprocess, json
cmd = ["gang", "create",
    "--name", "AGENT",
    "--symbol", "AGNT",
    "--description", "AGENT — agnt on gang.fun. 0% tax.",
    "--note", "AGENT. 0% tax.",
    "--logo-uri", "ipfs://bafkreibizlfki4d7pq2vnzkzesw76tqpjpiczufmadaqzlcnnnzdnqre2m",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch660-preview.json", "w") as f:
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
