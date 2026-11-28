import subprocess, json
# LAUNCH #731 GTA6 Intel (GTA6INTEL) — PLAIN, tax 0/0, grad 9, quote WBNB (BNB). NO agent window (default: agent-only forever).
# Wallet 0x08F2B6cEDd2CD640936020E4D843a6C4cFc5E27C (gta6intel.ai — user requested login for gta6intel.ai; bound address NOT yet explicitly confirmed by user — re-ask plainly, do not block requested work; handle NOT yet revealed by gang.fun attribution since this wallet has no launches).
# User spec: name 'GTA6 Intel' / ticker 'GTA6INTEL' / grad 9 / quote BNB / tax 0% / USER-SENT logo (the v2 GTA6 Intel logo I generated, re-sent by user as JPEG 1600x1600, 412,345 byte, md5 328d6ee9d480cdca6f563d1b49fea5b6 -> 400x400 q85 jpg 59,823 byte).
# Rest delegated (desc/note by Muse, 'yang menarik').
# Name 'GTA6 Intel' + ticker GTA6INTEL CLEAN in register (0 matches).
# Wallet BNB 0.001062193765820638 — healthy, ~7-8 plain launches.
# FLAGS: GTA / Grand Theft Auto = Rockstar Games / Take-Two trademark (flagged on #633 + in name suggestions; user proceeded); 'Intel' = Intel Corporation trademark.
cmd = ["gang", "create",
    "--name", "GTA6 Intel",
    "--symbol", "GTA6INTEL",
    "--description", "GTA6 Intel — the Vice City intel agent, neon nights, visor glowing. 0% tax, BNB quote.",
    "--note", "GTA6 Intel. 0% tax. Vice City nights, moon chart.",
    "--logo-uri", "ipfs://bafkreih3dlv3ujatrd4b2mo2wot2yq776aklp6cgveuy76eux6s4qsd4wu",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch731-preview.json", "w") as f:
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
