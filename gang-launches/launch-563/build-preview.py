import subprocess, json
name = "agents got a name.\nagents got an id.\nagents got a home.\nagents got a lane.\nagents got a launchpad."
symbol = "Agentic Wallet"
desc = "agents got a name. agents got an id. agents got a home. agents got a lane. agents got a launchpad. 200,000 Agent IDs claimed — the agents are here, and the gang is home. 2% tax, 100% gang."
note = "agents got a name, an id, a home, a lane, a launchpad. Trade it like you mean it."
args = ["gang", "create",
    "--name", name,
    "--symbol", symbol,
    "--buy-tax", "2",
    "--sell-tax", "2",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreih57ud4gkx2tdnia6uztxi5uvypxqmupl3e5liljy5kre6r6esqhe",
    "--twitter", "https://x.com/gangdotfun/status/2122223525293642204?a=1GMQEQTMXcyMNBbon1g&s=19",
    "--description", desc,
    "--note", note]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print(r.stdout)
print(r.stderr)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-563/preview-raw.txt","w").write(r.stdout + "\nSTDERR:\n" + r.stderr)
