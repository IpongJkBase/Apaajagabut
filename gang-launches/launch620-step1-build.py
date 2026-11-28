import json, subprocess
args = ["gang", "create",
  "--name", "Gang Dollar",
  "--symbol", "GANGDOLLAR",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreihw5ae4oe4am3tvjqtwhmbeu3st22d4oncdnkiwsdu2ztxpxjm7ka",
  "--description", "Gang Dollar - the balaclava gang counts cash. 1% tax, BNB quote, the clock is ticking.",
  "--note", "Gang Dollar. 1% tax. Count the cash.",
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
with open("launch620-step1-preview.json", "w") as f:
    f.write(r.stdout)
