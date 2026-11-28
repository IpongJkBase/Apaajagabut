import json, subprocess
args = ["gang", "create",
  "--name", "Midnight Hour",
  "--symbol", "MHOUR",
  "--buy-tax", "3", "--sell-tax", "3",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreig2v6b25ewg6eu5agi3hq6fq2wvmok5zmefohbkpmf47w4cmso5he",
  "--description", "Midnight Hour - when the clock strikes twelve, the hour belongs to the last buyer. Every tick matters, every second counts.",
  "--note", "Midnight Hour. The clock strikes twelve. Every second counts - the hour is now.",
  "--countdown-reward",
  "--cd-max-payout", "0.1",
  "--cd-window", "60m",
  "--cd-max-round", "6h",
  "--cd-idle", "30d",
  "--cd-payout", "30",
  "--cd-last", "20",
  "--cd-dev", "0",
  "--cd-entries", "10",
  "--cd-min-buy", "0.01",
  "--cd-min-pot", "0.1",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-1200:])
print("STDERR tail:", r.stderr[-500:])
with open("launch607-step1-preview.json", "w") as f:
    f.write(r.stdout)
