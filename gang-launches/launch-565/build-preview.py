import subprocess, json
name = "Gang Tattoo"
symbol = "GT"
desc = "Gang Tattoo — inked in, never out. Every tattoo tells the gang's story, every line is permanent. The gang wears its ink with pride. 1% tax, 100% gang."
note = "Gang Tattoo. Inked in, never out. Trade it like you mean it."
args = ["gang", "create",
    "--name", name,
    "--symbol", symbol,
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreidexy66t4xw7yalntn7o3ov5naykot54xbyumoger537erwqwprtu",
    "--description", desc,
    "--note", note]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print(r.stdout)
print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-565/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
