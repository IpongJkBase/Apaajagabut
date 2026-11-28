import subprocess, json
# LAUNCH #725 agentic (AGNT) — COUNTDOWN, step 2 (create token). PLAIN command, NO --restart.
# Module already on-chain: 0x1216Ae7fa6e23C8D9306e10E9226c6972508074d (clone tx 0x966b64fdcd3253fd6148df344fbfb87185e082c76860834b3b1f1b9b349bbcd2, block 134936478).
# --cd-* values HARDCODED EXACTLY as step 1 (35293.696818256752423731 GANG each) — NEVER recompute (#637 lesson).
# Token will be: 0x8380c8d8638de1eade31847fc5197776773eabcd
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
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch725-step2-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenWillBe:", dd.get("tokenWillBe"))
    print("step:", dd.get("step"))
    print("module:", dd.get("countdownModule") or dd.get("module") or dd.get("recipient"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
