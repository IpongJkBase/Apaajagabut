import subprocess, json
# COUNTDOWN launch #649 step 1 (clone module). Wallet 0x3B8E7724cC3a02Ab946c90A2078C2f0248aee9bB (new, handle UNKNOWN).
# Logo BYTE-IDENTICAL to #639 Capydotai (md5 e4a22f9463389bb4e047db4e8bd6b3db) -> reuse CID bafkreiakaezjkaq265qpzd2l64fzsza2dsojmhcjewelnsomwsxhdecct4 (confirmed by upload below).
# Settings: min buy 1 BNB (user), min pot 0.1 BNB, max payout 0.1 BNB (template); window 1h/maxRound 6h/idle 30d/payout 30%/last 20%/dev 0%/entries 10.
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
    with open("launch649-step1-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("module:", dd.get("module"))
    print("step:", dd.get("step"))
except Exception as e:
    print("parse error:", e)
