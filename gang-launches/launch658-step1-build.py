import subprocess, json

# COUNTDOWN re-launch #658 (gang pot / GPOT) step 1 (clone module). Wallet syuyun.ai 0x155CDfBe291c24E7fB7FB3b865a05686DC5F72e0.
# Re-launch of #657 (PLAIN) with countdown. Tax 1/1, grad 15, quote GANG (user override from BNB).
# Logo = #657's CID bafkreifla7m4rrvomqzffmo6novmyucjc5rgs4n4af7bicn3aat2wv3wmq (reuse).
# X = #657's @gangdotfun tweet link (carried over, stated in preview).
# Conversions from live GANG/WBNB ref-pool (constant-product): min buy 0.05 BNB = 13026.290961423104057212 GANG;
# min pot 0.1 BNB = 26045.022387764905872334 GANG; max payout 0.1 BNB = 26045.022387764905872334 GANG.
# Template: window 1h/maxRound 6h/idle 30d/payout 30%/last 20%/dev 0%/entries 10.
cmd = ["gang", "create",
    "--name", "gang pot",
    "--symbol", "GPOT",
    "--description", "gang pot — the pot is open. Countdown rewards live. 1% tax.",
    "--note", "gang pot. Countdown rewards live. 1% tax.",
    "--logo-uri", "ipfs://bafkreifla7m4rrvomqzffmo6novmyucjc5rgs4n4af7bicn3aat2wv3wmq",
    "--twitter", "https://x.com/gangdotfun/status/2123360333377294740?a=fDah3NV-VK2IHDkGWvw&s=19",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--countdown-reward",
    "--cd-min-buy", "13026.290961423104057212",
    "--cd-min-pot", "26045.022387764905872334",
    "--cd-max-payout", "26045.022387764905872334",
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
    with open("launch658-step1-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("module:", dd.get("module"))
    print("step:", dd.get("step"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
