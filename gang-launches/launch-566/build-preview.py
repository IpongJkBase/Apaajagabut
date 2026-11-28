import subprocess, json
name = "baseposition"
symbol = "Base Position"
desc = "baseposition — take your position, hold the line. The gang doesn't chase, it positions. Zero tax, full position, 100% gang."
note = "baseposition. Take your position. Trade it like you mean it."
args = ["gang", "create",
    "--name", name,
    "--symbol", symbol,
    "--buy-tax", "0",
    "--sell-tax", "0",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreihse4lmyshsqwzkuv5zcs5dcun7dpa7fukudxurm6ew2bioiz5hmy",
    "--twitter", "https://x.com/gangdotfun/status/2122531606439346616",
    "--description", desc,
    "--note", note]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print(r.stdout)
print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-566/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
