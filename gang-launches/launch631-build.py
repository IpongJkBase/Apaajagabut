import json, subprocess
args = ["gang", "create",
  "--name", "Jooz Binance",
  "--symbol", "JOOZBNB",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreicwtjn52cefmcsn765guvshlmhusrwhq5i5q35gvkuvrppew7rzay",
  "--description", "Jooz Binance - the Jooz side of BNB. 1% tax, BNB quote.",
  "--note", "Jooz Binance. 1% tax. The Jooz side of BNB.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-1200:])
print("STDERR tail:", r.stderr[-500:])
with open("launch631-preview.json", "w") as f:
    f.write(r.stdout)
