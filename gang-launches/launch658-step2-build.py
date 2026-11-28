import subprocess, json

# COUNTDOWN re-launch #658 (gang pot / GPOT) step 2 (create) — PLAIN command, NO --restart.
# Module 0x64EE8159F49fBE9a8Bc11a809286C668466d0296 already on-chain (clone tx 0x9fba91d3b8bdc99fa027b3c15706d97077b65bbc03045889154ad88cc1fe7026, block 134517182).
# EXACT step-1 --cd-* values hardcoded (never recompute): minBuy 13026.290961423104057212, minPot 26045.022387764905872334, maxPayout 26045.022387764905872334 GANG.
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
    with open("launch658-step2-preview.json", "w") as f:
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
