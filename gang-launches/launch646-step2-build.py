import subprocess, json
# Step 2 MUST use the EXACT --cd-* values from step 1 (fixed in the cloned module).
# Never recompute from the live pool rate — it moves between builds and the CLI rejects any mismatch (#637 lesson).
min_buy = "0.05"
min_pot = "0.1"
max_payout = "0.1"

cmd = ["gang", "create",
    "--name", "Agentic Binance",
    "--symbol", "AGENTICBNB",
    "--description", "Agentic Binance - the agentic way to Binance. 1% tax, BNB quote, countdown rewards live.",
    "--note", "Agentic Binance. 1% tax. Countdown rewards live.",
    "--logo-uri", "ipfs://bafkreic5s7z4sfvvzm4hm6l575j32oulaw34b34bjmvl5dymah2j3a22yq",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--countdown-reward",
    "--cd-max-payout", max_payout,
    "--cd-window", "60m",
    "--cd-max-round", "6h",
    "--cd-idle", "30d",
    "--cd-payout", "30",
    "--cd-last", "20",
    "--cd-dev", "0",
    "--cd-entries", "10",
    "--cd-min-buy", min_buy,
    "--cd-min-pot", min_pot,
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch646-step2-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
    print("step:", dd.get("step"))
    print("recipient:", dd.get("recipient"))
except Exception as e:
    print("parse error:", e)
