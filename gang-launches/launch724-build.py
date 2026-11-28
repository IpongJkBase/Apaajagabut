import subprocess, json
cmd = ["gang", "create", "--fair",
    "--name", "Wagent",
    "--symbol", "WAGENT",
    "--raise", "6",
    "--cap", "1",
    "--hold", "60",
    "--mint-fee", "1",
    "--exit-fee", "1",
    "--quote", "0x38Dd26788Cf2d901E3aBf04efE3007d459d0Fc53",
    "--ref-pool", "0x5afb6e189a268c6adfc9da13ca13e3ba91171a31",
    "--logo-uri", "ipfs://bafkreigct5vslseolfytwmecwol7i5m5stdpm5oceam7rg2oricshd2zoq",
    "--description", "Wagent — the wallet agent, keys wired, diamond hands, visor glowing. Fair launch, ANTB quote.",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch724-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("kind:", dd.get("kind"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("logoURI:", dd.get("logoURI"))
    print("quote:", dd.get("quote"), "| quoteSymbol:", dd.get("quoteSymbol"))
    print("raise:", dd.get("raise"), "| raiseBnb:", dd.get("raiseBnb"))
    print("cap:", dd.get("cap"), "| capPct:", dd.get("capPct"))
    print("hold:", dd.get("hold"), "| mintFee:", dd.get("mintFee"), "| exitFee:", dd.get("exitFee"))
    print("shares:", dd.get("shares"), "| sharePrice:", dd.get("sharePrice"))
    print("description:", dd.get("description"))
    print("error:", d.get("error"))
    print("full keys:", sorted(dd.keys()))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
