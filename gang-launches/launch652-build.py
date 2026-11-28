import subprocess, json
# PLAIN launch #652 (user did NOT say countdown). Wallet 0x6bDf7DFdE580aDC152818F9e71429B05333C09A7 (handle UNKNOWN).
# Name "greencandle" (lowercase as written), ticker "Green Candle" (with space, as written — proven OK by #633 "GTA VI").
# Tax 0/0, grad 15, quote BNB. No X, no website.
# Logo user-sent (Pepe with green candle, JPEG 28,459 byte, md5 0402e9441ce54a475ed30912f08d98b2, NEW).
cmd = ["gang", "create",
    "--name", "greencandle",
    "--symbol", "Green Candle",
    "--description", "greencandle - 0% tax, BNB quote.",
    "--note", "greencandle. 0% tax.",
    "--logo-uri", "ipfs://bafkreifick333fezg3i7lpgaqk2fqkr3633rrrf2xwx3vo4pxtpp6kamoe",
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
    with open("launch652-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("symbol_echo:", dd.get("symbol"))
    print("step:", dd.get("step"))
except Exception as e:
    print("parse error:", e)
