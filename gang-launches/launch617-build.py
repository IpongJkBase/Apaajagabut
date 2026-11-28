import json, subprocess
args = ["gang", "create",
  "--name", "TripleS",
  "--symbol", "SSS",
  "--buy-tax", "0", "--sell-tax", "0",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiccsvxdnuvfnme7agsrlguxohhfeluycb3tyc5fl5swzwbq7yx66e",
  "--description", "TripleS - three S, one gang. Zero tax, triple the energy. Three times the send.",
  "--note", "TripleS. Zero tax. Triple the send.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-500:])
print("STDERR tail:", r.stderr[-300:])
with open("launch617-preview.json", "w") as f:
    f.write(r.stdout)
