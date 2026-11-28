import subprocess, json
# PLAIN launch #650 (user did NOT say countdown). dani601.ai 0x3B8E7724cC3a02Ab946c90A2078C2f0248aee9bB.
# Name "wingsai" kept as written. Ticker "WINGSAGENT", tax 1/1, grad 15, quote BNB. No X, no website.
# Logo user-sent (colorful pinwheel, JPEG 6,439 byte, md5 2297d123d6972c03dc285f0d76c257d1, NEW) CID bafkreigpudcdoy6nznlgo5gq4sfngyatin6r5nmgrupx64w2vhl3trjmeu.
cmd = ["gang", "create",
    "--name", "wingsai",
    "--symbol", "WINGSAGENT",
    "--description", "wingsai - 1% tax, BNB quote.",
    "--note", "wingsai. 1% tax.",
    "--logo-uri", "ipfs://bafkreigpudcdoy6nznlgo5gq4sfngyatin6r5nmgrupx64w2vhl3trjmeu",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch650-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
    print("step:", dd.get("step"))
except Exception as e:
    print("parse error:", e)
