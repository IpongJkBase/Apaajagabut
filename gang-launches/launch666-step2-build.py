import subprocess, json
# COUNTDOWN launch #666 (PUMP IT / PUMPIT) step 2 (create token). PLAIN command — NO --restart.
# Clone already executed (tx 0x8333fedd62b9a600722d8af0c50ff4a48233e016cea1816a65a3ddf7b680a67d, block 134552273).
# EXACT step-1 --cd-* values copied verbatim (never recompute).
cmd = ["gang", "create",
    "--name", "PUMP IT",
    "--symbol", "PUMPIT",
    "--description", "PUMP IT — PUMPIT on gang.fun. Countdown rewards live. 1% tax.",
    "--note", "PUMP IT. Countdown rewards live. 1% tax.",
    "--logo-uri", "ipfs://bafkreien2eafk6opywm4sipiexi262gvsgpsd3saimlgzhi67zlrdj67yq",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--countdown-reward",
    "--cd-min-buy", "0.05",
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
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch666-step2-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("step:", dd.get("step"))
    print("module:", dd.get("module") or dd.get("countdownModule") or dd.get("rewardModule"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
