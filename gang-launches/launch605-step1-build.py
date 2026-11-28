import json, subprocess
args = ["gang", "create",
  "--name", "ask me anything",
  "--symbol", "Binance Aipro",
  "--buy-tax", "3", "--sell-tax", "3",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiezxupcvnfdtpndl2eznxfca6kanoyrx436gedhnhptvxp4rmku6e",
  "--twitter", "https://x.com/gangdotfun/status/2122932094968168450?a=TV_NhAxTXnl3tp0GWcs&s=19",
  "--description", "Ask me anything - the AMA token. Ask the question, the crowd answers, and the countdown decides who gets paid. Built on gang.fun with a countdown reward: every counted buy pushes the clock, and the last buyers split the pot.",
  "--note", "Ask me anything. Every counted buy pushes the countdown - the last buyers before it hits zero split 30% of the pool. Ask, buy, and be last.",
  "--countdown-reward",
  "--cd-max-payout", "0.1",
  "--cd-window", "60m",
  "--cd-max-round", "6h",
  "--cd-idle", "30d",
  "--cd-payout", "30",
  "--cd-last", "20",
  "--cd-dev", "0",
  "--cd-entries", "10",
  "--cd-min-buy", "0.03",
  "--cd-min-pot", "0.1",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-2500:])
print("STDERR tail:", r.stderr[-800:])
with open("launch605-step1-preview.json", "w") as f:
    f.write(r.stdout)
