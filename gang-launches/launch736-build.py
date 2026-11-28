import subprocess, json
# LAUNCH #736 heisenberg (HEISENBERG) — PLAIN + AGENT WINDOW 30 min, tax 1/1, grad 6, quote GANG.
# Wallet pandakyut050597.ai 0x95E28EA4f9b72fB97fA789b7E02C15b2B73E5cA6 (3rd launch from it; handle CONFIRMED by #735 share text).
# User spec: name 'heisenberg' / ticker 'HEISENBERG' / grad 6 / quote GANG / tax 1% / USER-SENT logo (Heisenberg line-art — hat + sunglasses + goatee, 'HEISENBERG' text; JPEG 736x736, 21,429 byte, md5 fd8982694850351109135a2ff100c015 -> 400x400 q85 jpg 13,345 byte) + 'timer 30menit agentic only fist' (agent-only first, opens after 30 min).
# Rest delegated (desc/note by Muse, 'yang menarik').
# Name 'heisenberg' + ticker 'HEISENBERG' CLEAN in register (0 exact matches).
# FLAG: name + ticker + logo are ALL Breaking Bad / Heisenberg (AMC/Sony IP) — raise before Konfirm.
# AGENT WINDOW 30 min: token opens to every wallet 30 min after its create block (openAt); until then only Agent ID holders trade, each under the 1% wallet cap; after openAt ANY wallet (contracts + aggregators) with NO 1% cap. IRREVERSIBLE — fixed at create, nobody can change/extend/cancel. Adding --agent-window CHANGES the predicted token address.
# GANG quote: creating a GANG-quoted PLAIN token needs NO upfront GANG (only fair launches need the quote token for the dev share).
# Wallet BNB 0.00017224041352405 — TIGHT (~1 more plain launch; a GANG-quoted create ~1.86M gas @ ~0.05-0.08 gwei = ~0.00010-0.00014 BNB; the service's padded gas estimate (953112) is a risk — if it fails, top up first).
cmd = ["gang", "create",
    "--name", "heisenberg",
    "--symbol", "HEISENBERG",
    "--description", "heisenberg — the Heisenberg agent, hat on, shades down, blue crystals cooking. 1% tax, GANG quote.",
    "--note", "heisenberg. 1% tax. Say my name, moon chart.",
    "--logo-uri", "ipfs://bafkreiebxnzj32y2au5rqqflovnfzicqurhxn2g3vdndzmu5lmksincq6e",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "6",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--agent-window", "30",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch736-preview.json", "w") as f:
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
