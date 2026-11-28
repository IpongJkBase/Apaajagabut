import subprocess, json
# BNB-quoted countdown: --cd-* values are in BNB directly, no conversion needed.
# User spec: name "Aixbt Agent", ticker "AIXBT", tax 1%, grad 15, quote BNB, min buy 0.2 BNB, X https://x.com/aixbt_agent, no website; rest delegated.
min_buy = "0.2"
min_pot = "0.1"
max_payout = "0.1"

cmd = ["gang", "create",
    "--name", "Aixbt Agent",
    "--symbol", "AIXBT",
    "--description", "Aixbt Agent - the aixbt agent. 1% tax, BNB quote, countdown rewards live.",
    "--note", "Aixbt Agent. 1% tax. Countdown rewards live.",
    "--logo-uri", "ipfs://bafkreidg37whik4prbts5weeuw6js56flls4ujl3q5aqfkcix2mujsegc4",
    "--twitter", "https://x.com/aixbt_agent",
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
    "--restart",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch647-step1-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenWillBe:", dd.get("tokenWillBe"))
    print("step:", dd.get("step"))
    print("module:", dd.get("module"))
    cd = dd.get("countdown", {}).get("rules", {})
    print("cd_rules:", cd)
except Exception as e:
    print("parse error:", e)
