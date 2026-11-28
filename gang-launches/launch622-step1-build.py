import json, subprocess
args = ["gang", "create",
  "--restart",
  "--name", "Super Gang Agentic",
  "--symbol", "SUPERAGENTGANG",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiby26wpdptm4feouhpiybg4hz35sjdlqdlpu52zscg5qdf7tdlxji",
  "--description", "Super Gang Agentic - the super gang's own agent. 1% tax, BNB quote, the clock is ticking.",
  "--note", "Super Gang Agentic. 1% tax. The super gang's agent.",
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
with open("launch622-step1-preview.json", "w") as f:
    f.write(r.stdout)
