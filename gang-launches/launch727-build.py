import subprocess, json
# LAUNCH #727 bullish (BULLISH) — PLAIN, tax 0/0, grad 6, quote WBNB (BNB) + AGENT WINDOW 10 min.
# REBUILT: user asked "Buat seperti ini agent only" (screenshot of FROG 0xec28...abcd by nortierz.ai, "AGENT ONLY · OPENS IN 8M 36S").
# --agent-window 10 = token opens to every wallet 10 minutes after its create block. Until then only Agent ID holders trade it (1% wallet cap); from openAt on any wallet, no 1% cap. Fixed at create, cannot be changed/extended/cancelled.
# FROG's window opens in ~8m36s at screenshot time (01:55 WIB) -> ~10 min window is the natural match.
# NOTE: adding --agent-window changes the predicted token address (new tokenIfNext). The previous preview (requestId 4811099f777649cd98344b5744618590, tokenIfNext 0x1f4b4b879ef84539750dc753be6730bd4d0dabcd) is SUPERSEDED — do NOT execute it.
# Wallet 0xcda1D5e965acAf8C8bDFc575ef931c6a8a341535 (NEW wallet). Bound address NOT yet explicitly confirmed — re-ask plainly, do not block requested work. Handle UNKNOWN.
# User spec: name bullish / ticker BULLISH / grad 6 / quote BNB / tax 0% / USER-SENT logo (green muscular character + green candlestick chart, CID bafkreidmkm4nd5rbhdxrfnqrwf7ns2i5wgl7wghuslsuyt6ygomd4qkola).
# Rest delegated (desc/note by Muse). Name 'bullish' + ticker BULLISH CLEAN in register (0 matches).
# Wallet BNB 0.00015136152110164 (user topped up +0.00015) — TIGHT for a plain create; 953112 padded-estimate risk. Flag thin balance.
cmd = ["gang", "create",
    "--name", "bullish",
    "--symbol", "BULLISH",
    "--description", "bullish — the bullish agent, muscles flexed, chart green, visor glowing. 0% tax, BNB quote.",
    "--note", "bullish. 0% tax. Chart green, moon chart.",
    "--logo-uri", "ipfs://bafkreidmkm4nd5rbhdxrfnqrwf7ns2i5wgl7wghuslsuyt6ygomd4qkola",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "6",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--agent-window", "10",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout)
    with open("launch727-preview.json", "w") as f:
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
