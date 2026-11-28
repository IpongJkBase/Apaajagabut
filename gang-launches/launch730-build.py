import subprocess, json
# LAUNCH #730 scuba (SCUBA) — PLAIN, tax 0/0, grad 9, quote ANTB. NO agent window (default: agent-only forever).
# Wallet 0xC623aA4878832c1f8442Bb9E04FE046BE73F09EA (NEW wallet). Bound address NOT yet explicitly confirmed — re-ask plainly, do not block requested work. Handle UNKNOWN.
# User spec: name 'scuba' / ticker 'SCUBA' / grad 9 / quote ANTB / tax 0% / USER-SENT logo (kitten on green screen, JPEG 968x896, 27,274 byte, md5 c771f5985b48e6fa786b5abc17747d87 -> 400x400 q85 jpg 11,102 byte).
# Rest delegated (desc/note by Muse, 'yang menarik').
# Name 'scuba' + ticker SCUBA CLEAN in register (0 matches).
# ANTB quote: --quote 0x38Dd26788Cf2d901E3aBf04efE3007d459d0Fc53 --ref-pool 0x5afb6e189a268c6adfc9da13ca13e3ba91171a31. V3 plain create with ANTB quote needs NO upfront ANTB (only fair launches need the quote token for the dev share). ANTB creates use MORE gas (~1.85-2.03M) than WBNB creates.
# Wallet BNB 0.00097033855495846 — healthy, enough for an ANTB create (~0.00010-0.00014 BNB).
cmd = ["gang", "create",
    "--name", "scuba",
    "--symbol", "SCUBA",
    "--description", "scuba — the scuba cat, paws up, diving deep, visor glowing. 0% tax, ANTB quote.",
    "--note", "scuba. 0% tax. Dive deep, moon chart.",
    "--logo-uri", "ipfs://bafkreiakeku6q52i5kbrjuhkm77kk3g7cgf7igrmf5gyxcrj23xwwq7k2y",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0x38Dd26788Cf2d901E3aBf04efE3007d459d0Fc53",
    "--ref-pool", "0x5afb6e189a268c6adfc9da13ca13e3ba91171a31",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch730-preview.json", "w") as f:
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
