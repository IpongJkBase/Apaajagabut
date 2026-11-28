import subprocess, json
cmd = ["gang", "create",
    "--name", "Agentclaw",
    "--symbol", "ClawAI",
    "--description", "Agentclaw - the claw that grabs the future. 0% tax, BNB quote.",
    "--note", "Agentclaw. 0% tax. Claw your way to the top.",
    "--logo-uri", "ipfs://bafkreidn64qkpzr2uh3t4vlrnamxmd3yg3znezrb2ody7q6xuojj5sl2ju",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--website", "https://openclaw.ai/",
    "--twitter", "https://x.com/openclaw",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch634-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
    print("twitter_echo:", dd.get("twitter"))
    print("website_echo:", dd.get("website"))
except Exception as e:
    print("parse error:", e)
