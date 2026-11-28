import subprocess, json
# LAUNCH #738 gang ny (GANGNY) — PLAIN, tax 0/0, grad 6, quote GANG.
# Wallet superfastcard.ai 0x67230d320F714Ac82c6Ec253d238CfA309fB1b85 (re-logged in ~16:37 WIB; handle CONFIRMED).
# User spec: 'Launch token gambar ini' (the edited Pepe Liberty image with 'gang ny' on the tablet) -> Muse proposed name 'gang ny' / ticker 'GANGNY' / grad 6 / tax 0% / quote GANG (same as #737); user said 'Konfirm' 17:10:16 WIB (confirms the SPEC — build preview, present + flags, wait for a FRESH Konfirm before executing).
# Logo: media-generation-pepe-liberty-gangny-0-551fdc9b-9ea6-4ed2-a734-22f54ae4a2d1.webp (1600x1600, 218,314 byte, md5 99381b9bc3ba026d9fdcdff6ea01d631 -> 400x400 q85 jpg 28,050 byte) -> CID bafkreihqnxkzo26hcgjbnp2hv7xrp3s3hy432ugjtr23jcumoljbaq5bmq. Original image: user-uploaded Pepe Statue of Liberty holding a tablet 'LFG PONKE NY' (orange bg); user asked 'Ubah tulisan yg dilingkari menjadi gang ny' -> edited to 'gang ny', green circle removed.
# Name 'gang ny' + ticker 'GANGNY' + 'pepe liberty' ALL CLEAN in register (0 exact matches each).
# FLAGS: Pepe IP (Pepe the Frog is a copyrighted character — flag before Konfirm); Statue of Liberty is public-domain imagery, but the Pepe rendering is IP. NO agent window (default agent-only forever). Wallet BNB 0.000313887122766701 — TIGHT (~1 more plain launch; a GANG-quoted create ~1.86M gas @ ~0.05-0.11 gwei = ~0.00010-0.00019 BNB; the service's padded gas estimate (953112) is a risk — #737's first execute failed 953112 at 0.00021964 with gas at 0.1098 gwei).
cmd = ["gang", "create",
    "--name", "gang ny",
    "--symbol", "GANGNY",
    "--description", "gang ny — the liberty agent, torch up, tablet ready, visor glowing. 0% tax, GANG quote.",
    "--note", "gang ny. 0% tax. Liberty calls, moon chart.",
    "--logo-uri", "ipfs://bafkreihqnxkzo26hcgjbnp2hv7xrp3s3hy432ugjtr23jcumoljbaq5bmq",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "6",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch738-preview.json", "w") as f:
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
