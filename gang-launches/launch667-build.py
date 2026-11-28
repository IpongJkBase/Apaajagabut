import subprocess, json
cmd = ["gang", "create",
    "--name", "ANTHROP/C AI",
    "--symbol", "ANT",
    "--description", "ANTHROP/C AI — ANT on gang.fun. 1% tax.",
    "--note", "ANTHROP/C AI. 1% tax.",
    "--logo-uri", "ipfs://bafkreih5qmhumq7jafmh2bv3fiotphqeeznficbwtcze35yhh2pqpvgjzi",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch667-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("step:", dd.get("step"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
