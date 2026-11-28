import json, subprocess
args = ["gang", "create",
  "--name", "Jooy Binance",
  "--symbol", "JOOYBNB",
  "--buy-tax", "0", "--sell-tax", "0",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiamcnyrs64wiogsrw2ngx66llej7er5tftxndjltsquy6me7xrrx4",
  "--description", "Jooy Binance - bright yellow, zero tax, pure BNB energy. The gang goes Binance.",
  "--note", "Jooy Binance. Zero tax. Bright and bold.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-900:])
print("STDERR tail:", r.stderr[-300:])
with open("launch612-preview.json", "w") as f:
    f.write(r.stdout)
