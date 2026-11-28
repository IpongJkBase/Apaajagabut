import json, subprocess
args = ["gang", "create",
  "--name", "Agent Cyber",
  "--symbol", "AGENTCYBER",
  "--buy-tax", "2", "--sell-tax", "2",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreih4sdh2q2a6q5tfqontpplrt7ig4ardjiq2njvog7pdzp4wqtl364",
  "--description", "Agent Cyber - the agent goes digital. 2% tax, BNB quote, the clock is ticking.",
  "--note", "Agent Cyber. 2% tax. The agent goes digital.",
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
with open("launch626-step1-preview.json", "w") as f:
    f.write(r.stdout)
