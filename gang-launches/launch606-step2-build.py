import json, subprocess
args = ["gang", "create",
  "--name", "Eleventh Hour",
  "--symbol", "ELEVEN",
  "--buy-tax", "3", "--sell-tax", "3",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiclx4j7exnnx5qpy7f5sozmsbcqx3uon3rtm3hvwzki7o6wbc6zii",
  "--description", "Eleventh Hour - the last possible moment before midnight. A countdown token where every tick matters. The clock is at eleven; the hour is now.",
  "--note", "Eleventh Hour. The clock strikes eleven. Every second counts - the countdown is on.",
  "--countdown-reward",
  "--cd-max-payout", "0.1",
  "--cd-window", "60m",
  "--cd-max-round", "6h",
  "--cd-idle", "30d",
  "--cd-payout", "30",
  "--cd-last", "20",
  "--cd-dev", "0",
  "--cd-entries", "10",
  "--cd-min-buy", "0.02",
  "--cd-min-pot", "0.1",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-2500:])
print("STDERR tail:", r.stderr[-800:])
with open("launch606-step2-preview.json", "w") as f:
    f.write(r.stdout)
