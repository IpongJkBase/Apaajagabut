import subprocess, json
cmd = ["gang", "create",
    "--name", "Agentclaw",
    "--symbol", "AGENTCLAW",
    "--description", "Agentclaw - the claw that grabs the future. 1% tax, BNB quote, countdown rewards live.",
    "--note", "Agentclaw. 1% tax. Countdown rewards live. Claw your way to the top.",
    "--logo-uri", "ipfs://bafkreieiipst5ukylsv5wlj23saxfg2mhsvxmfxdlz4lwuoqmt4h4g37bu",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--website", "https://openclaw.ai/",
    "--twitter", "https://x.com/openclaw",
    "--countdown-reward",
    "--cd-max-payout", "0.1",
    "--cd-window", "60m",
    "--cd-max-round", "6h",
    "--cd-idle", "30d",
    "--cd-payout", "30",
    "--cd-last", "20",
    "--cd-dev", "0",
    "--cd-entries", "10",
    "--cd-min-buy", "0.05",
    "--cd-min-pot", "0.1",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch635-step1-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
    print("step:", dd.get("step"))
except Exception as e:
    print("parse error:", e)
