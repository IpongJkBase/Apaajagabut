import json, subprocess
args = ["gang", "create",
  "--name", "GangBlackDog",
  "--symbol", "GBD",
  "--buy-tax", "2", "--sell-tax", "2",
  "--grad", "15",
  "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
  "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
  "--logo-uri", "ipfs://bafkreihzwxewp25nrenozpbnb5utporzn34jl6kletzav2hhaexvr6vulm",
  "--description", "GangBlackDog - the black dogs guard the gang's cash. 2% tax, GANG quote, the clock is ticking.",
  "--note", "GangBlackDog. 2% tax. The black dogs guard the cash.",
  "--countdown-reward",
  "--cd-max-payout", "0.1",
  "--cd-window", "60m",
  "--cd-max-round", "6h",
  "--cd-idle", "30d",
  "--cd-payout", "30",
  "--cd-last", "20",
  "--cd-dev", "0",
  "--cd-entries", "10",
  "--cd-min-buy", "11101.17",
  "--cd-min-pot", "0.1",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-1200:])
print("STDERR tail:", r.stderr[-500:])
with open("launch621-step1-preview.json", "w") as f:
    f.write(r.stdout)
