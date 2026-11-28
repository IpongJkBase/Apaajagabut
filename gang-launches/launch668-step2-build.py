import subprocess, json
# COUNTDOWN launch #668 (370ai / 370AI) step 2 (create token). PLAIN command — NO --restart.
# Clone already executed (tx 0xf386e73e891458cd9f0686f2796353287a0dd62a08dbdbaca139b9d4b83b2b33, block 134554944).
# EXACT step-1 --cd-* values copied verbatim (never recompute).
cmd = ["gang", "create",
    "--name", "370ai",
    "--symbol", "370AI",
    "--description", "370ai — 370AI on gang.fun. Countdown rewards live. 2% tax.",
    "--note", "370ai. Countdown rewards live. 2% tax.",
    "--logo-uri", "ipfs://bafkreibayam5v7m63obyon5icl2prnfcpw5qkssyrf74llbakrg7fvxbau",
    "--twitter", "https://x.com/370official",
    "--buy-tax", "2",
    "--sell-tax", "2",
    "--grad", "15",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--countdown-reward",
    "--cd-min-buy", "14871.062886353882",
    "--cd-min-pot", "29732.91306317546",
    "--cd-max-payout", "29732.91306317546",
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
    with open("launch668-step2-preview.json", "w") as f:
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
