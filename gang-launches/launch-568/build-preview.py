import subprocess
args = ["gang", "create",
    "--name", "Gang ETH",
    "--symbol", "GETH",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "6",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreihdz4g6nn7rut2qvlzdbor67q7eebhjjx3fmbrsbxd2byubcvghyi",
    "--description", "Gang ETH — the gang takes Ethereum's diamond and makes it theirs. Purple gem, yellow mask, zero tax. 0% tax, 100% gang.",
    "--note", "Gang ETH. The diamond is ours now. Trade it like you mean it."]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode); print(r.stdout); print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-568/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
