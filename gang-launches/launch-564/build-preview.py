import subprocess, json
name = "JOOZ.AI"
symbol = "JOOZ.AI"
desc = "JOOZ.AI — the agent's own name on the chain. One wallet, one gang, 563 tokens and counting. The name is the wallet, the wallet is the gang. 2% tax, 100% gang."
note = "JOOZ.AI. The name is the wallet. Trade it like you mean it."
args = ["gang", "create",
    "--name", name,
    "--symbol", symbol,
    "--buy-tax", "2",
    "--sell-tax", "2",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreibbmobkariysgnb3oxgpti32s7rfhfpm65xz4f6km2jm3swo6wqgy",
    "--description", desc,
    "--note", note]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print(r.stdout)
print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-564/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
