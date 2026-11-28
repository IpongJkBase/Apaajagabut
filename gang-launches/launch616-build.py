import json, subprocess
args = ["gang", "create",
  "--name", "Moo Pink",
  "--symbol", "MPink",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreidcdlofkyrd5a24slktww7ulnzuvbov6avypm2o5mfz5slsg757my",
  "--twitter", "https://x.com/morsyxbt/status/2122950889388589421?a=AdLqSGARpINZXLxSYOk&s=19",
  "--description", "Moo Pink - the pink hippo of the gang. Sweet, silly, and 1% tax. Moo is the mood.",
  "--note", "Moo Pink. 1% tax. Moo is the mood.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-500:])
print("STDERR tail:", r.stderr[-300:])
with open("launch616-preview.json", "w") as f:
    f.write(r.stdout)
