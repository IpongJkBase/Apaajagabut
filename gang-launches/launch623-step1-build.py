import json, subprocess
args = ["gang", "create",
  "--name", "Super Gang Agent",
  "--symbol", "SGA",
  "--buy-tax", "2", "--sell-tax", "2",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreidsxlxbelrswb3jspga5va2j53dufsita3jdfjz4cpr5pcn5dgrey",
  "--description", "Super Gang Agent - the super gang's own agent, one word shorter. 2% tax, BNB quote, the clock is ticking.",
  "--note", "Super Gang Agent. 2% tax. The super gang's agent.",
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
with open("launch623-step1-preview.json", "w") as f:
    f.write(r.stdout)
