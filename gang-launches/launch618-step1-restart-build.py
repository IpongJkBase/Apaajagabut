import json, subprocess
args = ["gang", "create",
  "--name", "Agentic Binance",
  "--symbol", "AGENTICBNB",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
  "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
  "--logo-uri", "ipfs://bafkreic5s7z4sfvvzm4hm6l575j32oulaw34b34bjmvl5dymah2j3a22yq",
  "--description", "Agentic Binance - the agent's own card. One and only. 1% tax, GANG quote, the clock is ticking.",
  "--note", "Agentic Binance. 1% tax. One and only.",
  "--countdown-reward",
  "--cd-max-payout", "0.1",
  "--cd-window", "60m",
  "--cd-max-round", "6h",
  "--cd-idle", "30d",
  "--cd-payout", "30",
  "--cd-last", "20",
  "--cd-dev", "0",
  "--cd-entries", "10",
  "--cd-min-buy", "10857.59",
  "--cd-min-pot", "0.1",
  "--restart",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-1200:])
print("STDERR tail:", r.stderr[-500:])
with open("launch618-step1-restart-preview.json", "w") as f:
    f.write(r.stdout)
