import subprocess, json
name = "WBTC"
symbol = "WBTC"
desc = "WBTC — wrapped in gold, backed by the gang. The Bitcoin spirit, the gang way. Zero tax, full position, 100% gang."
note = "WBTC. Wrapped in gold, backed by the gang. Trade it like you mean it."
args = ["gang", "create",
    "--name", name,
    "--symbol", symbol,
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreiauw23u6k5n3hr6fkwwbrjfmfi2kumkuazcuqftlvpdtuo7pof7ve",
    "--description", desc,
    "--note", note]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print(r.stdout)
print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-567/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
