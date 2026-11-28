import subprocess, json

cmd = [
    "gang", "create",
    "--name", "Agent City Ai",
    "--symbol", "AGENT CITY",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreihbmji5eii5sjae64fss6r4dy2s4ip6qax4yirixoyysiccah33bi",
    "--description", "Agent City — only .ai wallets get in. Hood up, gold chain on, city lights behind.",
    "--note", "Agent City Ai. Only .ai wallets get in. 0% tax.",
    "--json",
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch655-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"))
    print("symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
