import subprocess, json
cmd = ["gang", "create",
    "--name", "Myclaw",
    "--symbol", "MYCLAW",
    "--description", "Myclaw - the claw that grabs the gains. 0% tax, WBNB quote.",
    "--note", "Myclaw. 0% tax. The claw that grabs the gains.",
    "--logo-uri", "ipfs://bafkreihxonulkzmdo55qitvyahu3uftlc4iohzbng5mkfhv5g5h2zo64xq",
    "--twitter", "https://x.com/MyClaw_Official",
    "--website", "https://myclaw.ai/",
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
    with open("launch632-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("sim:", json.dumps(dd.get("simulationResult", dd.get("sim", {})), indent=1)[:500])
except Exception as e:
    print("parse error:", e)
