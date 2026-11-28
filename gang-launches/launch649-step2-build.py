import subprocess, json
# COUNTDOWN launch #649 step 2 (create). PLAIN command, NO --restart.
# Clone EXECUTED + verified on-chain (block 134479529, module 0x15B34287a5E68dF6FA53aC0D38cAc68207a5E041, token 0xb9318292f045fa03EBEfCCeFEF9C78A0d12EabCD).
# EXACT step-1 values hardcoded (same as launch649-step1-build.py).
cmd = ["gang", "create",
    "--name", "capyagent",
    "--symbol", "CAPY",
    "--description", "capyagent - 1% tax, countdown rewards live, BNB quote.",
    "--note", "capyagent. 1% tax. Countdown rewards live.",
    "--logo-uri", "ipfs://bafkreiakaezjkaq265qpzd2l64fzsza2dsojmhcjewelnsomwsxhdecct4",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--countdown-reward",
    "--cd-min-buy", "1",
    "--cd-min-pot", "0.1",
    "--cd-max-payout", "0.1",
    "--cd-window", "60m",
    "--cd-max-round", "6h",
    "--cd-idle", "30d",
    "--cd-payout", "30",
    "--cd-last", "20",
    "--cd-dev", "0",
    "--cd-entries", "10",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch649-step2-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("module:", dd.get("module"))
    print("step:", dd.get("step"))
except Exception as e:
    print("parse error:", e)
