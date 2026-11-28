import subprocess, json
# Step 2 MUST use the EXACT --cd-* values from step 1 (fixed in the cloned module).
# Never recompute from the live pool rate — it moves between builds and the CLI rejects any mismatch (#637 lesson).
min_buy = "23861.94323805893"
min_pot = "23861.94323805893"
max_payout = "23861.94323805893"

cmd = ["gang", "create",
    "--name", "Capydotai",
    "--symbol", "CapyAI",
    "--description", "Capydotai - the chillest capybara on chain. 2% tax, GANG quote, countdown rewards live.",
    "--note", "Capydotai. 2% tax. Countdown rewards live. Chill with Capy.",
    "--logo-uri", "ipfs://bafkreiakaezjkaq265qpzd2l64fzsza2dsojmhcjewelnsomwsxhdecct4",
    "--buy-tax", "2",
    "--sell-tax", "2",
    "--grad", "15",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--website", "https://capy.ai/",
    "--twitter", "https://x.com/capydotai",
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
    with open("launch639-step2-preview.json", "w") as f:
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
