import subprocess, json
# PLAIN launch #651 (user did NOT say countdown). dani601.ai 0x3B8E7724cC3a02Ab946c90A2078C2f0248aee9bB.
# Name "claw" + ticker "claw" kept lowercase as written. Tax 0/0, grad 15, quote BNB. No X, no website.
# Logo BYTE-IDENTICAL to #632 Myclaw (5,924 byte, md5 4117247c8e2543b50f9a127da253bea7) -> reuse CID bafkreihxonulkzmdo55qitvyahu3uftlc4iohzbng5mkfhv5g5h2zo64xq.
cmd = ["gang", "create",
    "--name", "claw",
    "--symbol", "claw",
    "--description", "claw - 0% tax, BNB quote.",
    "--note", "claw. 0% tax.",
    "--logo-uri", "ipfs://bafkreihxonulkzmdo55qitvyahu3uftlc4iohzbng5mkfhv5g5h2zo64xq",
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
    with open("launch651-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
    print("step:", dd.get("step"))
except Exception as e:
    print("parse error:", e)
