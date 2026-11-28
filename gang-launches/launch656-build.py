import subprocess, json

cmd = [
    "gang", "create",
    "--name", "spark",
    "--symbol", "SPARK",
    "--buy-tax", "2",
    "--sell-tax", "2",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreiefx7ufzy2mf6amxtqpvglmbmbvmfmonkgkp3x5ttlb7i4ixwy6re",
    "--description", "spark — a small pixel spark with a big blue visor. 2% tax.",
    "--note", "spark. 2% tax.",
    "--json",
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch656-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"))
    print("symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
