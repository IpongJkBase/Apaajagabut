import json, subprocess
args = ["gang", "create",
  "--name", "AgenticBinance",
  "--symbol", "AGENTBINANCE",
  "--buy-tax", "1", "--sell-tax", "1",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreic57jytna7wiygottgghtkh43dcggpz2nf356uyiq65ovnclotnsi",
  "--description", "AgenticBinance - the agent's own name, one word. 1% tax, BNB quote, pure agent energy.",
  "--note", "AgenticBinance. 1% tax. One word, one gang.",
  "--json",
]
r = subprocess.run(args, capture_output=True, text=True)
print("RC:", r.returncode)
print("STDOUT tail:", r.stdout[-800:])
print("STDERR tail:", r.stderr[-500:])
with open("launch619-preview.json", "w") as f:
    f.write(r.stdout)
