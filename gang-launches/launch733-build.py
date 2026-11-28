import subprocess, json
# LAUNCH #733 Agent id go first (Agent window) — PLAIN + AGENT WINDOW 3 min, tax 1/1, grad 9, quote WBNB (BNB).
# Wallet superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85 (re-logged in 2026-11-22 ~05:35 WIB, bound address CONFIRMED).
# User spec: name 'Agent id go first' / ticker 'Agent window' / grad 9 / quote BNB / tax 1% / USER-SENT logo (AGENT WINDOW graphic, JPEG 1080x938, 47,859 byte, md5 2d947396b0f29d3f73e983ec0df917b0 -> 400x400 q85 jpg 23,341 byte) + 'window 3minutes'.
# Rest delegated (desc/note by Muse, 'yang menarik').
# Name 'Agent id go first' + ticker 'Agent window' CLEAN in register (0 exact matches; 'agent window' mentions in #726/#727/#728/#731/#732 are descriptive text about their agent-window settings, NOT names/tickers).
# AGENT WINDOW 3 min: token opens to every wallet 3 min after its create block (openAt); until then only Agent ID holders trade, each under the 1% wallet cap; after openAt ANY wallet (contracts + aggregators) with NO 1% cap. IRREVERSIBLE — fixed at create, nobody can change/extend/cancel. Adding --agent-window CHANGES the predicted token address.
# Wallet BNB 0.000339739831378572 — enough for ~2 plain launches.
cmd = ["gang", "create",
    "--name", "Agent id go first",
    "--symbol", "Agent window",
    "--description", "Agent id go first — the agent window token, agents trade first, window opens in 3 minutes. 1% tax, BNB quote.",
    "--note", "Agent id go first. 1% tax. Agents first, window opens in 3 minutes.",
    "--logo-uri", "ipfs://bafkreihygg47dpwyixytxzmy552m4b4enem5w25nyyjlxcdz7qvne4hegu",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--agent-window", "3",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch733-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("agentWindow:", dd.get("agentWindow"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
