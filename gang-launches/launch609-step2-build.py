import json, subprocess
args = ["gang", "create",
  "--name", "Golden Hour",
  "--symbol", "GHOUR",
  "--buy-tax", "3", "--sell-tax", "3",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreicvf7qpx77xnl5h5hnys64eat7ash4puzwxryx4wzlkzb5jhcyld4",
  "--description", "Golden Hour - the last light before dark is the brightest. Every grain of sand counts.",
  "--note", "Golden Hour. The sand is falling. Every grain counts - the hour is now.",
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
print("STDOUT tail:", r.stdout[-900:])
print("STDERR tail:", r.stderr[-300:])
with open("launch609-step2-preview.json", "w") as f:
    f.write(r.stdout)
