import subprocess
args = ["gang", "create",
    "--name", "Gang Rock N'Roll",
    "--symbol", "GRN",
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "9",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreidls75pjfw4p3fvgydrobsxtgrf5x2q3bzqdhm5tbhuwpu6mwngqa",
    "--description", "Gang Rock N'Roll — turn it up, the gang plays loud. Flaming guitar, yellow mask, zero tax. 0% tax, 100% gang.",
    "--note", "Gang Rock N'Roll. Turn it up, play it loud. Trade it like you mean it."]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode); print(r.stdout); print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-570/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
