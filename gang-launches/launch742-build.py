import subprocess, json
# LAUNCH #742 gta (GTA) — PLAIN, tax 0/0, grad 9, quote GANG.
# Wallet 0x25dfd189790921268496DD351F8AF0858728c1A1 (4th launch from it), first login 2026-11-23 ~01:15 WIB; handle UNKNOWN, bound address NOT yet explicitly confirmed.
# User spec (01:34 WIB): name 'gta' / ticker 'GTA' / grad 9 / quote GANG / tax 0% / logo = user-sent CJ yellow-cap screenshot / rest delegated ('Sisanya isi sama kamu yang bagus').
# Logo: user-sent file was a PHONE SCREENSHOT 720x1600, 41,960 byte, md5 8dc8be19eb8cc824ee01fb93c37f6a7e (chat header 'Nfa / Hari ini' + black bars top/bottom) — CROPPED to the photo band only (rows y=440-1160, detected by row brightness >40) -> 720x720 square -> 400x400 q85 jpg 17,335 byte -> CID bafkreihtcipjebv2zvcyttuf62ekb62y5bteh5n3wqslkv2tke4u5hz2du (NEW). Cropped logo VERIFIED visually: CJ with yellow cap, no chat UI, no black bars; 'CJZUERO' watermark bottom-left (part of the original image).
# Desc/note delegated: desc 'gta — CJ on the block, yellow cap on, GANG on the brim, San Andreas sky behind. 0% tax, GANG quote.'; note 'gta. 0% tax. Grove Street, moon chart.'; no X, no website, NO agent window (agent-only forever).
# FLAGS (present before Konfirm): (1) TICKER GTA ALREADY TAKEN TWICE — #726 Gang Terminal Agent (GTA, 2026-11-22, superfastcard.ai, 0x44768270...) + #739 Gang Terminal Agent (GTA, 2026-11-23, THIS wallet 0x25df, 0xee7027cc...). Name 'gta' itself is new as a standalone name, but the ticker duplicates. (2) GTA = Rockstar/Take-Two trademark; CJ is the GTA San Andreas protagonist (Rockstar IP). (3) CAP TEXT TYPO: the cap in the logo literally reads 'juninh GANG' in red — the image generator misread 'kuning' as 'juninh'. (4) Wallet BNB 0.00062121428759995 — healthy (~4-5 plain launches).
cmd = ["gang", "create",
    "--name", "gta",
    "--symbol", "GTA",
    "--description", "gta — CJ on the block, yellow cap on, GANG on the brim, San Andreas sky behind. 0% tax, GANG quote.",
    "--note", "gta. 0% tax. Grove Street, moon chart.",
    "--logo-uri", "ipfs://bafkreihtcipjebv2zvcyttuf62ekb62y5bteh5n3wqslkv2tke4u5hz2du",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch742-preview.json", "w") as f:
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
