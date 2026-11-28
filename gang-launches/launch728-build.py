import subprocess, json
# LAUNCH #728 dog printr (PRINTR) — PLAIN, tax 1/1, grad 6, quote WBNB (BNB). NO agent window (default: agent-only forever, like #723-#726).
# Wallet 0xcda1D5e965acAf8C8bDFc575ef931c6a8a341535 (NEW wallet). Bound address NOT yet explicitly confirmed — re-ask plainly, do not block requested work. Handle UNKNOWN.
# User spec: name 'dog printr' / ticker 'PRINTR' / grad 6 / quote BNB / USER-SENT logo (cartoon dog holding green money, orange background, JPEG 512x512, 43,171 byte, md5 80730fcb7252cb66eb90ec5b37fddf6b -> 400x400 q85 jpg 34,856 byte).
# Rest delegated (tax 1/1 chosen by Muse for creator fee income, desc/note by Muse, 'yang menarik').
# Name 'dog printr' + ticker PRINTR CLEAN in register (0 matches).
# Wallet BNB 0.00021566131083861 (user silently topped up +0.00015 before launch; was 0.00006566 after #727) — enough for a plain create (~0.000085-0.00014 BNB).
# NOTE: #727 had --agent-window 10 (user's specific request). This launch omits it (default agent-only forever). Mention the 10-min window option in the presentation.
cmd = ["gang", "create",
    "--name", "dog printr",
    "--symbol", "PRINTR",
    "--description", "dog printr — the dog printer, paws on the press, money flying, visor glowing. 1% tax, BNB quote.",
    "--note", "dog printr. 1% tax. Print money, moon chart.",
    "--logo-uri", "ipfs://bafkreiffutb7mv7yaslynalfhwmaj7owydt3gwsrqfe3njaawm46y4ew24",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "6",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch728-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
