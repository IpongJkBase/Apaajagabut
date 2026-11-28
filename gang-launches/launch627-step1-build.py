import json, subprocess
args = ["gang", "create",
  "--name", "Gang Million",
  "--symbol", "GANGMILLION",
  "--buy-tax", "2", "--sell-tax", "2",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreigudw6kh5mvl5xolexh3migq2v4m54dss5uwhetjof3qtqmcyadwm",
  "--description", "Gang Million - the gang goes for a million. 2% tax, BNB quote, the clock is ticking.",
  "--note", "Gang Million. 2% tax. The gang goes for a million.",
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
with open("launch627-step1-preview.json", "w") as f:
    f.write(r.stdout)
