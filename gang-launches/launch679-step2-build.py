import subprocess, json
# PLAIN command — NO --restart (clone already executed; --restart would create a NEW unexecuted module)
cmd = ["gang", "create",
    "--name", "Rare Pepe",
    "--symbol", "PEPE420",
    "--description", "Rare Pepe — the god frog above the city, candles green and the arrow pointing up. 1% tax, BNB quote, countdown rewards.",
    "--note", "Rare Pepe. 1% tax. Countdown rewards for the faithful.",
    "--buy-tax", "1", "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreiglb64hb7xzax7ozkmi7ogs2b7s5dbp6o5nw25hyaj7ytvx4oxp7m",
    "--countdown-reward",
    "--cd-min-buy", "0.05",
    "--cd-min-pot", "0.1",
    "--cd-max-payout", "0.1",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch679-step2-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("step:", dd.get("step"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("module:", dd.get("module"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("logoURI:", dd.get("logoURI"))
    print("graduationTargetBnb:", dd.get("graduationTargetBnb"))
    print("buyTaxPct:", dd.get("buyTaxPct"), "| sellTaxPct:", dd.get("sellTaxPct"))
    print("cdMinBuy:", dd.get("cdMinBuy"), "| cdMinPot:", dd.get("cdMinPot"), "| cdMaxPayout:", dd.get("cdMaxPayout"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
