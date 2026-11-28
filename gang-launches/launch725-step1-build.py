import subprocess, json
# LAUNCH #725 agentic (AGNT) — COUNTDOWN, step 1 (clone module). Wallet superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85.
# User spec: name agentic / ticker AGNT / grad 6 / quote GANG / min buy 0.1 BNB / user-sent logo.
# Rest delegated: tax 1/1 (countdown REQUIRES 1-5%), desc + note by Muse.
# GANG values HARDCODED from live-pool conversion at spec time (0.1 BNB = 35293.696818256752423731 GANG,
# constant-product from GANG/WBNB ref-pool 0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D, GANG/BNB 353173.64).
# NEVER recompute — the clone fixes them (#637 lesson).
# Logo = user-sent file, BYTE-IDENTICAL to #660 AGENT's logo (same md5 3b28155976867f49011a1442a332f0b8,
# same CID bafkreibizlfki4d7pq2vnzkzesw76tqpjpiczufmadaqzlcnnnzdnqre2m) — reuse flagged to user before Konfirm.
# TICKER COLLISION: AGNT used once before — #660 AGENT (AGNT) 0x069d46Fc6C36E1311d5c27778266E807c699aBCD (wallet 0x6fCf).
# Template: window 1h/maxRound 6h/idle 30d/payout 30%/last 20%/dev 0%/entries 10.
min_buy = "35293.696818256752423731"
min_pot = "35293.696818256752423731"
max_payout = "35293.696818256752423731"

cmd = ["gang", "create",
    "--name", "agentic",
    "--symbol", "AGNT",
    "--description", "agentic — the agnt agent, green light on, keys wired, visor glowing. 1% tax, GANG quote, countdown rewards live.",
    "--note", "agentic. 1% tax. Green light on, countdown live.",
    "--logo-uri", "ipfs://bafkreibizlfki4d7pq2vnzkzesw76tqpjpiczufmadaqzlcnnnzdnqre2m",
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
    with open("launch725-step1-preview.json", "w") as f:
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
    print("quote:", dd.get("quote"), "| grad:", dd.get("grad"), "| tax:", dd.get("buyTaxBps"), dd.get("sellTaxBps"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
