import subprocess, json
# LAUNCH #732 Vice Intel (VICEINTEL) — PLAIN, tax 0/0, grad 9, quote WBNB (BNB). NO agent window (default: agent-only forever).
# Wallet 0x08F2B6cEDd2CD640936020E4D843a6C4cFc5E27C (gta6intel.ai — 2nd launch from it; sibling of #731 GTA6 Intel).
# User: "Launch 1 token yg coock untuk domain ai ini" — FULLY DELEGATED. Muse chose Vice Intel (VICEINTEL): Vice City is GTA 6's setting, thematically linked to gta6intel.ai without duplicating #731; logo = option #3 generated + shown to user 2026-11-22 ~04:46 WIB (media-generation-viceintel-logo-0-dee8a6e2-b328-46b2-8b92-38c307ab399d.webp, 1600x1600, 532,818 byte, md5 a84d31c3686e505391f71b9e9c4a48e0 -> 400x400 q85 jpg 52,673 byte).
# Spec (delegated, matching #731's pattern): tax 0/0, grad 9, quote BNB, no agent window.
# Name 'Vice Intel' + ticker VICEINTEL CLEAN in register (0 matches).
# Wallet BNB 0.000937626518976246 — healthy, ~7 plain launches.
# FLAGS: 'Vice' / Vice City = GTA universe (Rockstar Games / Take-Two trademark, same as #731); 'Intel' = Intel Corporation trademark.
cmd = ["gang", "create",
    "--name", "Vice Intel",
    "--symbol", "VICEINTEL",
    "--description", "Vice Intel — the Vice City intel agent, neon nights, palm trees swaying. 0% tax, BNB quote.",
    "--note", "Vice Intel. 0% tax. Vice nights, moon chart.",
    "--logo-uri", "ipfs://bafkreiawi7oq2tlrkni556hlqovrqlryvshkksf55y6dyuy6atwxjgwoaa",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch732-preview.json", "w") as f:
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
