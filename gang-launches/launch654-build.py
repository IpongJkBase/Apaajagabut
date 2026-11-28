import subprocess, json

cmd = [
    "gang", "create",
    "--name", "AGENT SEASON",
    "--symbol", "GANG POT",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreifla7m4rrvomqzffmo6novmyucjc5rgs4n4af7bicn3aat2wv3wmq",
    "--description", "Agent Season. The GANG pot is open — 10,000 USDT up for grabs. Launch, trade, invite, win.",
    "--note", "Agent Season. The GANG pot is open. 0% tax.",
    "--json",
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch654-preview.json", "w") as f:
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
