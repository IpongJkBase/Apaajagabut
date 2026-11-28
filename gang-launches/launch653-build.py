import subprocess, json, sys

cmd = [
    "gang", "create",
    "--name", "AGENT SEASON IS LIVE",
    "--symbol", "THE POT IS OPEN",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreihokeayg2fcbk7dbf6ypsncb6x62jqobwyeytoxqtqkili2rcxfwi",
    "--description", "Agent Season is live. The pot is open — 10,000 USDT up for grabs. Launch, trade, invite, win.",
    "--note", "Agent Season is live and the pot is open. 0% tax.",
    "--json",
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
out = r.stdout + r.stderr
try:
    d = json.loads(r.stdout)
    with open("launch653-preview.json", "w") as f:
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
    print(out[:1500])
