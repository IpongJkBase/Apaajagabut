import subprocess, json
cmd = ["gang", "create",
    "--name", "wahoo agentic",
    "--symbol", "WahooAI",
    "--description", "wahoo agentic — WahooAI on gang.fun. 0% tax.",
    "--note", "wahoo agentic. 0% tax.",
    "--logo-uri", "ipfs://bafkreigcjbh4s3kwthdma5xp67lylebuctg4u7yiaoadk6aipmavy7ig2e",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch673-preview.json", "w") as f:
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
