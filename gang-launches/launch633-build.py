import subprocess, json
cmd = ["gang", "create",
    "--name", "Grand Theft Auto VI",
    "--symbol", "GTA VI",
    "--description", "Grand Theft Auto VI - welcome to Leonida. 0% tax, BNB quote.",
    "--note", "Grand Theft Auto VI. 0% tax. Welcome to Leonida.",
    "--logo-uri", "ipfs://bafkreicjmzvvqv4qctnmquggguz3yw3esqt3phqhc5wz2x6cwhja45oq2u",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch633-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
except Exception as e:
    print("parse error:", e)
