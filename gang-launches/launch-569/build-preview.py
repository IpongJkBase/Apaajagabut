import subprocess
args = ["gang", "create",
    "--name", "Gang BNB",
    "--symbol", "GBNB",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreigcflrc7s3bgracgfa2ox7l5j2q43kk6kacvie56wnicx4m26e5ny",
    "--description", "Gang BNB — the gang takes BNB's diamond and makes it theirs. Gold gem, yellow mask, zero tax. 0% tax, 100% gang.",
    "--note", "Gang BNB. The diamond is ours now. Trade it like you mean it."]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode); print(r.stdout); print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-569/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
