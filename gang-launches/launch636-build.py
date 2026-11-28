import subprocess, json
cmd = ["gang", "create",
    "--name", "polymarket",
    "--symbol", "Polymarket",
    "--description", "polymarket - predict everything. 0% tax, GANG quote.",
    "--note", "polymarket. 0% tax. Predict everything.",
    "--logo-uri", "ipfs://bafkreigkjgf7tc6urlijsgmbc3txh2ekr6nhpp63efbakaqdy7vtiymybe",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--website", "https://polymarket.com/",
    "--twitter", "https://x.com/Polymarket",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch636-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
    print("quote_echo:", dd.get("quote"))
except Exception as e:
    print("parse error:", e)
