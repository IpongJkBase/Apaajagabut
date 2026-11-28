import json, subprocess
args = ["gang", "create",
  "--name", "Jooy Binance",
  "--symbol", "JOOYBINANCE",
  "--buy-tax", "0", "--sell-tax", "0",
  "--grad", "15",
  "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
  "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
  "--logo-uri", "ipfs://bafkreiamcnyrs64wiogsrw2ngx66llej7er5tftxndjltsquy6me7xrrx4",
  "--description", "Jooy Binance - bright yellow, zero tax, pure GANG energy. The gang goes Binance.",
  "--note", "Jooy Binance. Zero tax, GANG quote. Bright and bold.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-900:])
print("STDERR tail:", r.stderr[-300:])
with open("launch613-preview.json", "w") as f:
    f.write(r.stdout)
