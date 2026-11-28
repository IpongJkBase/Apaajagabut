import subprocess, json
raw = 1742206475409831
input_data = "0x2e1a7d4d" + format(raw, "064x")
cmd = ["baw", "contract-call", "preview",
    "--binanceChainId", "56",
    "--from", "0xA53a70740dBB6E7E985B0cDBe4FFB02128867585",
    "--to", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--value", "0",
    "--inputData", input_data,
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("agenticbinance-unwrap2-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    sim = dd.get("simulationResult", {})
    print("sim balanceChanges:", json.dumps(sim.get("balanceChanges")))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
