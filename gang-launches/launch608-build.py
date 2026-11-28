import json, subprocess
args = ["gang", "create",
  "--name", "556",
  "--symbol", "556",
  "--buy-tax", "0", "--sell-tax", "0",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiejobhyubfvjuqdtdfbmnqepx5oj4rv53lhiyuaqv6zxrddd6ffyu",
  "--description", "556 - three digits, one gang. Zero tax, pure momentum. The number speaks for itself.",
  "--note", "556. Zero tax. Full send.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-900:])
print("STDERR tail:", r.stderr[-300:])
with open("launch608-preview.json", "w") as f:
    f.write(r.stdout)
