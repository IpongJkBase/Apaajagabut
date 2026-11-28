import subprocess, json
# LAUNCH #726 Gang Terminal Agent (GTA) — COPY of dan123.ai's token 0x2eec2c26c4c97cc25987e45a4dcfa5ff4d1eabcd, "semuanya sama".
# Wallet superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85.
# Original (V3, padGen 3.0): name Gang Terminal Agent / ticker GTA / tax 1/1 / grad 6 BNB / quote GANG.
# NOT countdown (countdown None, recipient None). Agent window is the standard V3 window (open since 2026-11-21 12:57 UTC).
# Logo = original file downloaded from logoURI and re-uploaded AS-IS -> SAME CID bafkreigdtv5xd34lmuxzptalblcsazp7iy7plkc6qroivyl7ukn7bk2yqi (512x512, 49,131 byte).
# Original's X (https://x.com/gangdotfun/status/2124122152832311364) is gang.fun's OWN post, NOT a project X -> NOT copied (rule: original's X/website not copied).
# No website. Desc/note by Muse (delegated).
# Name 'Gang Terminal Agent' + ticker GTA CLEAN in register (0 exact matches; #633 is 'Grand Theft Auto VI' / 'GTA VI', different).
cmd = ["gang", "create",
    "--name", "Gang Terminal Agent",
    "--symbol", "GTA",
    "--description", "Gang Terminal Agent — the terminal agent, keys wired, green light on, visor glowing. 1% tax, GANG quote.",
    "--note", "Gang Terminal Agent. 1% tax. Terminal open, moon chart.",
    "--logo-uri", "ipfs://bafkreigdtv5xd34lmuxzptalblcsazp7iy7plkc6qroivyl7ukn7bk2yqi",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "6",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch726-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenWillBe:", dd.get("tokenWillBe"))
    print("quote:", dd.get("quote"), "| grad:", dd.get("grad"), "| tax:", dd.get("buyTaxBps"), dd.get("sellTaxBps"))
    print("logoURI:", dd.get("logoURI"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
