import json, subprocess
raw = 11202104817247498  # exact WBNB balance after claim #1
hex_amt = format(raw, '064x')
input_data = '0x2e1a7d4d' + hex_amt
print('amount hex:', input_data)
args = ["baw", "contract-call", "preview",
  "--binanceChainId", "56",
  "--from", "0x24491f76eB28D72c8C3Bf60642715541414C4052",
  "--to", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--value", "0",
  "--inputData", input_data,
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-1500:])
print("STDERR tail:", r.stderr[-500:])
with open("supergangagent-unwrap1-preview.json", "w") as f:
    f.write(r.stdout)
