import json, subprocess
args = ["gang", "create",
  "--name", "Gang Gay",
  "--symbol", "GANGGAY",
  "--buy-tax", "0", "--sell-tax", "0",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreibqntrrrgrrgtuoiyiirbmxcexmxjj6xlltobgdqqm3yxo4axobaq",
  "--description", "Gang Gay - loud, proud, and zero tax. Every color of the gang, one flag.",
  "--note", "Gang Gay. Zero tax. All colors, one gang.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-900:])
print("STDERR tail:", r.stderr[-300:])
with open("launch611-preview.json", "w") as f:
    f.write(r.stdout)
