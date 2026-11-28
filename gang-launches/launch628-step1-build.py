import json, subprocess
args = ["gang", "create",
  "--name", "Million Gang",
  "--symbol", "MILLIONGANG",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreihw5ae4oe4am3tvjqtwhmbeu3st22d4oncdnkiwsdu2ztxpxjm7ka",
  "--description", "Million Gang - the gang goes for a million. 1% tax, BNB quote, the clock is ticking.",
  "--note", "Million Gang. 1% tax. The gang goes for a million.",
  "--countdown-reward",
  "--cd-max-payout", "0.1",
  "--cd-window", "60m",
  "--cd-max-round", "6h",
  "--cd-idle", "30d",
  "--cd-payout", "30",
  "--cd-last", "20",
  "--cd-dev", "0",
  "--cd-entries", "10",
  "--cd-min-buy", "0.05",
  "--cd-min-pot", "0.1",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-1200:])
print("STDERR tail:", r.stderr[-500:])
with open("launch628-step1-preview.json", "w") as f:
    f.write(r.stdout)
