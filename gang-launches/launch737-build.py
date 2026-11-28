import subprocess, json
# LAUNCH #737 make AI happen on gang (MAKEAIHAPPEN) — PLAIN, tax 0/0, grad 6, quote GANG. FINAL SPEC.
# Wallet superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85 (re-logged in ~16:37 WIB; handle CONFIRMED).
# User spec: name 'make AI happen on gang' / ticker 'MAKEAIHAPPEN' (CORRECTED twice: first 'ai happen', then 'make ai happen', FINAL 'MAKEAIHAPPEN' 16:43:02 WIB) / grad 6 / tax 0% / quote GANG (CORRECTED 16:44:47 WIB: 'Qoute gang bukan bnb') / X https://x.com/gangdotfun/status/2124436279735861354 (clean URL; user asked to add it 16:44:16 WIB) / logo = Muse-generated yellow-black version (user: 'Dominan gambar kuning hitam') / rest delegated.
# Logo: media-generation-makeaihappen-logo-yb-0-4b6410b2-a6a4-4835-9f0f-0b43f523c280.webp (1600x1600, 570,062 byte, md5 a1822d8f2e30c0653acaa269165580df -> 400x400 q85 jpg 63,828 byte) -> CID bafkreidirrodk6rx3z2kpbywcrepbiivgfmtqn47srtjdp3zsoa6lkylui. First version (blue/green) SUPERSEDED by the yellow-black version.
# Name 'make AI happen on gang' + ticker 'MAKEAIHAPPEN' CLEAN in register (0 exact matches each).
# X link: --twitter included (both full URL and clean URL tried) — preview shows twitter: None BOTH times. Per the #689/#690/#723 lesson, the gang.fun X link NEVER attaches to a token and cannot be added post-create. Flagged to user before Konfirm.
# FIRST execute FAILED 953112 at balance 0.000219637589197625 (padded gas estimate exceeded balance) — user topped up +0.0003 BNB (0.00021964 -> 0.00051964) and said 'Sudah saya isi 0.0003bnb konfirm launch'. REBUILD identically and execute on the carried-over Konfirm.
# NO agent window (default agent-only forever).
cmd = ["gang", "create",
    "--name", "make AI happen on gang",
    "--symbol", "MAKEAIHAPPEN",
    "--description", "make AI happen on gang — the make-it-happen agent, fists up, circuits buzzing, visor glowing. 0% tax, GANG quote.",
    "--note", "make AI happen on gang. 0% tax. Make it happen, moon chart.",
    "--logo-uri", "ipfs://bafkreidirrodk6rx3z2kpbywcrepbiivgfmtqn47srtjdp3zsoa6lkylui",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "6",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--twitter", "https://x.com/gangdotfun/status/2124436279735861354",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch737-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"), "| symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("twitter:", dd.get("twitter"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:2000])
