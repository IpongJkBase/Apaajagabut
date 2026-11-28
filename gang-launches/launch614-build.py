import json, subprocess
args = ["gang", "create",
  "--name", "The White House",
  "--symbol", "WASHINGTON",
  "--buy-tax", "0", "--sell-tax", "0",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiexnjfgsbpbhb2p4hd5jj5px47mrzpxzmmwhfh3gkdi3heltlie6a",
  "--description", "The White House - Pepe takes the podium. Zero tax, all power. Washington runs the gang now.",
  "--note", "The White House. Zero tax. Pepe at the podium.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-900:])
print("STDERR tail:", r.stderr[-300:])
with open("launch614-preview.json", "w") as f:
    f.write(r.stdout)
