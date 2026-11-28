import subprocess, json
# COPY launch #669 — copy of #617 TripleS (SSS) 0x4b06d833647531c594fb46f8cb74a27a49faabcd (bebasss.ai).
# Same name/ticker/logo CID/quote/tax/grad as original; desc/note fresh by Muse; no X/website (original had none).
cmd = ["gang", "create",
    "--name", "TripleS",
    "--symbol", "SSS",
    "--description", "TripleS — SSS on gang.fun. 0% tax.",
    "--note", "TripleS. 0% tax.",
    "--logo-uri", "ipfs://bafkreiccsvxdnuvfnme7agsrlguxohhfeluycb3tyc5fl5swzwbq7yx66e",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch669-preview.json", "w") as f:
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
