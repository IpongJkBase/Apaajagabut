import subprocess, json
# STEP 1 (clone module). GANG values HARDCODED from the live-pool conversion at spec time
# (min_buy 0.05 BNB, min_pot/max_payout 0.1 BNB each). NEVER recompute — the clone fixes them (#637 lesson).
min_buy = "16748.426155838293"
min_pot = "33485.91297655502"
max_payout = "33485.91297655502"

cmd = ["gang", "create",
    "--name", "Bear",
    "--symbol", "BEAR",
    "--description", "Bear — the strong bear agent, paws up, visor glowing. 1% tax, GANG quote, countdown rewards live.",
    "--note", "Bear. 1% tax. Countdown rewards live.",
    "--logo-uri", "ipfs://bafkreia2md4wxc2bn6e7ypk45rw5fpmsbzx2fihqzffq5cbog7vab2jzdi",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "6",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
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
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch718-step1-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenWillBe:", dd.get("tokenWillBe"))
    print("step:", dd.get("step"))
    print("module:", dd.get("countdownModule") or dd.get("module") or dd.get("recipient"))
    print("cd_rules:", dd.get("countdown", {}).get("rules", {}))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
