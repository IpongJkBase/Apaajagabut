import json, subprocess
args = ["gang", "create",
  "--name", "Super Binance",
  "--symbol", "SUPERBNB",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreigl3c6gp2pzqwpkkr5ynxa6bfl3bevldp3yz4clzdlgpatzghsao4",
  "--description", "Super Binance - the super side of BNB. 1% tax, BNB quote.",
  "--note", "Super Binance. 1% tax. The super side of BNB.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-1200:])
print("STDERR tail:", r.stderr[-500:])
with open("launch630-preview.json", "w") as f:
    f.write(r.stdout)
