import subprocess, json
# LAUNCH #739 Gang Terminal Agent (GTA) — PLAIN, tax 1/1, grad 9, quote GANG.
# Wallet NEW 0x25dfd189790921268496DD351F8AF0858728c1A1 (Solana ActoM429c1h9zgMDven8t8sLSAkZG6zn2LSPfFa5ZfP2), first login 2026-11-23 ~01:15 WIB; handle UNKNOWN, bound address NOT yet explicitly confirmed.
# User spec (01:18 WIB): name 'Gang Terminal Agent' / ticker 'GTA' / grad 9 / quote GANG / tax 1% / logo = user-sent yellow-shirt Pepe gang image / rest delegated ('Sisanya isi sama kamu yang bagus').
# Logo: user-sent JPEG 1080x1046, 184,399 byte, md5 0dd166595e964920bdfa7f2bed00735f (the yellow-shirt edit of the green-shirt Pepe gang image, re-sent by user) -> 400x400 q85 jpg 53,946 byte -> CID bafkreie6d7h6fyqhpb3u2binomm5byqq2tdowgm65cbirclw7k47saqvzq (NEW).
# Desc/note delegated: desc 'Gang Terminal Agent — the terminal agent, yellow crew on the block, sunset over the city. 1% tax, GANG quote.'; note 'Gang Terminal Agent. 1% tax. Yellow crew, moon chart.'; no X, no website, NO agent window (agent-only forever).
# FLAGS (present before Konfirm): (1) DUPLICATE name + ticker — #726 'Gang Terminal Agent (GTA)' already exists, launched 2026-11-22 ~01:44 WIB from superfastcard.ai, token 0x44768270A4849987786a96a6e3b54Cb2F8BaAbcd (copy of dan123.ai's GTA). This #739 differs only in grad (9 vs 6), logo (yellow Pepe gang vs original GTA art) and wallet. (2) Pepe IP (Pepe the Frog, Matt Furie) + GTA/Rockstar trademark ('GTA' name/ticker + 'San Adreas' + 'LS' caps in the logo). (3) Logo scene near-identical to #599 Pepe Gang (PEGANG) logo — same 6-frog sunset street composition, now yellow shirts. (4) Wallet BNB 0.000991357549671685 — healthy (~6-7 plain launches); GANG-quoted create ~1.7-1.9M gas.
cmd = ["gang", "create",
    "--name", "Gang Terminal Agent",
    "--symbol", "GTA",
    "--description", "Gang Terminal Agent — the terminal agent, yellow crew on the block, sunset over the city. 1% tax, GANG quote.",
    "--note", "Gang Terminal Agent. 1% tax. Yellow crew, moon chart.",
    "--logo-uri", "ipfs://bafkreie6d7h6fyqhpb3u2binomm5byqq2tdowgm65cbirclw7k47saqvzq",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "9",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch739-preview.json", "w") as f:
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
