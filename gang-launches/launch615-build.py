import json, subprocess
args = ["gang", "create",
  "--name", "Captain Pepe",
  "--symbol", "CAPEPE",
  "--buy-tax", "0", "--sell-tax", "0",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreie7c2rl2vmglg7uiw3svcmlbkhhduudnolx4fbeacv2vx2afwdmmm",
  "--twitter", "https://x.com/morsyxbt/status/2122950889388589421?a=AdLqSGARpINZXLxSYOk&s=19",
  "--description", "Captain Pepe - the captain is on deck. Zero tax, full speed ahead. All hands on the gang.",
  "--note", "Captain Pepe. Zero tax. Full speed ahead.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-900:])
print("STDERR tail:", r.stderr[-300:])
with open("launch615-preview.json", "w") as f:
    f.write(r.stdout)
